%%%
close all
clear all
clc
fclose all
%% Variables
scenarios = {'test_1','test_2','test_3','test_4','test_5','test_6','test_7','test_8','test_9','test_10','test_11','test_12','test_13','test_14','test_15','test_16','test_17','test_18','test_19','test_20','test_21','test_22','test_23','test_24'};
aps_per_scenario = [12 12 12 12 12 12 12 12 10 10 10 10 10 10 10 10 8 8 8 8 8 8 8 8];
num_deployments = 20;

absolute_error = cell(length(scenarios), num_deployments);
absolute_error_aps = cell(length(scenarios), num_deployments);

name_participant = 'APRS';

% Path to folders containing output and input files
solution_path = 'C:/for_matlab/throughputs/';
% Path to files submitted by participants
proposals_path = ['C:/for_matlab/new_predictions/'];
% Path to input files used in simulations
input_nodes_path = 'C:/for_matlab/input_node_files_test_2/';

%% Process each file individually
for sceid=1:length(scenarios)
    
    %disp('%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%')
    disp(['%          SCENARIO ' num2str(sceid) '          %'])
    %disp('%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%')
        
    filesSolution = dir([solution_path 'solution_' scenarios{sceid} '/*.csv']);
    filesParticipant = dir([proposals_path scenarios{sceid} '/*.csv']);
    filesInputNodes = dir([input_nodes_path scenarios{sceid} '/*.csv']);
    
    for k=1:length(filesParticipant)    
        
        %disp([' - Evaluating deployment ' num2str(k) '...'])

        
        % Convert the content of each file to an array 

        outputFileName = filesParticipant(k).name;

        % Process atari
        file_ok = true;
        if (strcmp(name_participant, 'atari'))
            B = [];
            tempB = [];
            a = readtable([proposals_path scenarios{sceid} '/' outputFileName], ...
                'Delimiter', ',', 'ReadVariableNames', false);
            if (size(a,2) == 2)
                for i = 1 : length(a.Var2)
                    tempB(i) = a.Var2(i);
                end
                B = tempB';
                file_ok = true;
            else 
                file_ok = false;
            end
        else
            data_output = fopen([proposals_path scenarios{sceid} '/' outputFileName]);
            A = textscan(data_output,'%s','Delimiter',',;');
            B = str2double(A{:});
        end
        B=B(2:end);
        
        % Find the deployment ID to compare with the input
        split1 = strsplit(outputFileName,'_');
        split2 = strsplit(split1{2},'.');
        deploymentId = str2double(split2{1})+1;
        
        % Process the solution
        solutionFileName = filesSolution(k).name;

        data_solution = fopen([solution_path 'solution_' scenarios{sceid} '/throughput_' num2str(deploymentId) '.csv']);
        C = textscan(data_solution,'%s','Delimiter',',;');
        D = str2double(C{:});     
        
        % Process the input
        inputFileName = filesInputNodes( deploymentId).name;
        datatable2 = readtable(inputFileName, 'ReadVariableNames', false);  %or true if there is a header
        numRowsInput = height(datatable2);    
        % Get location of APs
        ap_locations = [];
        for i = 1:numRowsInput
            if contains(datatable2{i,1}, 'AP')
                ap_locations = [ap_locations i];
            end
        end

%         fclose(data_output);
%         fclose(data_solution);
        
        % Fill with 0s files that contain errors
        if ~file_ok
            disp(['Error with file ' outputFileName])
            B = zeros(numRowsInput,1);
        end

        if length(B) == aps_per_scenario(sceid) % Only throughput of APs is provided
            absolute_error_aps{sceid,  deploymentId} = abs(B-D(ap_locations));
        elseif length(B) == numRowsInput % The throughput of all the devices is provided
            absolute_error{sceid,   deploymentId} = abs(B-D);
            AUX1 = D;
            AUX1(ap_locations) = 0;
            MEAN_TPT_STA(sceid,k) = mean(AUX1(AUX1>0));
            STD_TPT_STA(sceid,k) = std(AUX1(AUX1>0));
            absolute_error_aps{sceid,  deploymentId} = abs(B(ap_locations)-D(ap_locations));
        else % Unknown situation
            disp(['An issue occurred with file: ' outputFileName])            
        end

    end
end

%fclose('all');

%% Process results and display score (plot results)
mean_error = zeros(1, length(scenarios));
std_error = zeros(1, length(scenarios));
stacked_error = cell(1, length(scenarios));
for sceid=1:length(scenarios)
    % absolute_error
    % absolute_error_aps
    stacked_error{sceid} = [];
    for k=1:num_deployments
        stacked_error{sceid} = [stacked_error{sceid}; absolute_error_aps{sceid,k}];
    end
    mean_error(sceid) = abs(mean(stacked_error{sceid}));
    std_error(sceid) = std(stacked_error{sceid});
    rmse(sceid) = sqrt(mean(stacked_error{sceid}.^2));
    mse(sceid) = mean(stacked_error{sceid}.^2);
end

save(['results_' name_participant], 'mean_error', 'std_error', 'rmse', 'mse')

%save('results_atari_sta','stacked_error')

sce3e= mean_error(1) + mean_error(2)+mean_error(3) + mean_error(4);
sce4e=mean_error(5) + mean_error(6)+mean_error(7) + mean_error(8);
sce5e=mean_error(9) + mean_error(10)+mean_error(11) + mean_error(12);
sce6e=mean_error(13) + mean_error(14)+mean_error(15) + mean_error(16);
sce7e=mean_error(17) + mean_error(18)+mean_error(19) + mean_error(20);
sce8e=mean_error(21) + mean_error(22)+mean_error(23) + mean_error(24);

sce3r= rmse(1) + rmse(2)+rmse(3) + rmse(4);
sce4r=rmse(5) + rmse(6)+rmse(7) + rmse(8);
sce5r=rmse(9) + rmse(10)+rmse(11) + rmse(12);
sce6r=rmse(13) + rmse(14)+rmse(15) + rmse(16);
sce7r=rmse(17) + rmse(18)+rmse(19) + rmse(20);
sce8r=rmse(21) + rmse(22)+rmse(23) + rmse(24);

sce3m= mse(1) + mse(2)+mse(3) + mse(4);
sce4m=mse(5) + mse(6)+mse(7) + mse(8);
sce5m=mse(9) + mse(10)+mse(11) + mse(12);
sce6m=mse(13) + mse(14)+mse(15) + mse(16);
sce7m=mse(17) + mse(18)+mse(19) + mse(20);
sce8m=mse(21) + mse(22)+mse(23) + mse(24);

asce3=sce3e/4;
asce4=sce4e/4;
asce5=sce5e/4;
asce6=sce6e/4;
asce7=sce7e/4;
asce8=sce8e/4;

rsce3=sce3r/4;
rsce4=sce4r/4;
rsce5=sce5r/4;
rsce6=sce6r/4;
rsce7=sce7r/4;
rsce8=sce8r/4;

msce3=sce3m/4;
msce4=sce4m/4;
msce5=sce5m/4;
msce6=sce6m/4;
msce7=sce7m/4;
msce8=sce8m/4;

asce12=(sce3e+sce4e)/8;
asce10=(sce5e+sce6e)/8;
asce08=(sce7e+sce8e)/8;

rsce12=(sce3r+sce4r)/8;
rsce10=(sce5r+sce6r)/8;
rsce08=(sce7r+sce8r)/8;

msce12=(sce3m+sce4m)/8;
msce10=(sce5m+sce6m)/8;
msce08=(sce7m+sce8m)/8;
%% Display table with average results
disp('-----------------------------------')
disp('| SCE_ID |MAE [Mbps]|RMSE [Mbps^2]|MSE [Mbps^2]|')
disp('-----------------------------------')
disp(['|  Sce3a  |  ' num2str(mean_error(1)) '  |   ' num2str(rmse(1)) '    |'  num2str(mse(1)) '    |'])
disp('-----------------------------------')
disp(['|  Sce3b |  ' num2str(mean_error(2)) '  |   ' num2str(rmse(2)) '    |'  num2str(mse(2)) '    |'])
disp('-----------------------------------')
disp(['|  Sce3c  |  ' num2str(mean_error(3)) '  |   ' num2str(rmse(3)) '    |'  num2str(mse(3)) '    |'])
disp('-----------------------------------')
disp(['|  Sce3d  |  ' num2str(mean_error(4)) '  |   ' num2str(rmse(4)) '    |'  num2str(mse(4)) '    |'])
disp('-----------------------------------')
disp(['|  Sce4a  |  ' num2str(mean_error(5)) '  |   ' num2str(rmse(5)) '    |'  num2str(mse(5)) '    |'])
disp('-----------------------------------')
disp(['|  Sce4b  |  ' num2str(mean_error(6)) '  |   ' num2str(rmse(6)) '    |'  num2str(mse(6)) '    |'])
disp('-----------------------------------')
disp(['|  Sce4c  |  ' num2str(mean_error(7)) '  |   ' num2str(rmse(7)) '    |'  num2str(mse(7)) '    |'])
disp('-----------------------------------')
disp(['|  Sce4d  |  ' num2str(mean_error(8)) '  |   ' num2str(rmse(8)) '    |'  num2str(mse(8)) '    |'])
disp('-----------------------------------')
disp(['|  Sce5a  |  ' num2str(mean_error(9)) '  |   ' num2str(rmse(9)) '    |'  num2str(mse(9)) '    |'])
disp('-----------------------------------')
disp(['|  Sce5b  |  ' num2str(mean_error(10)) '  |   ' num2str(rmse(10)) '    |'  num2str(mse(10)) '    |'])
disp('-----------------------------------')
disp(['|  Sce5c  |  ' num2str(mean_error(11)) '  |   ' num2str(rmse(11)) '    |'  num2str(mse(11)) '    |'])
disp('-----------------------------------')
disp(['|  Sce5d  |  ' num2str(mean_error(12)) '  |   ' num2str(rmse(12)) '    |'  num2str(mse(12)) '    |'])
disp('-----------------------------------')
disp(['|  Sce6a  |  ' num2str(mean_error(13)) '  |   ' num2str(rmse(13)) '    |'  num2str(mse(13)) '    |'])
disp('-----------------------------------')
disp(['|  Sce6b  |  ' num2str(mean_error(14)) '  |   ' num2str(rmse(14)) '    |'  num2str(mse(14)) '    |'])
disp('-----------------------------------')
disp(['|  Sce6c  |  ' num2str(mean_error(15)) '  |   ' num2str(rmse(15)) '    |'  num2str(mse(15)) '    |'])
disp('-----------------------------------')
disp(['|  Sce6d  |  ' num2str(mean_error(16)) '  |   ' num2str(rmse(16)) '    |'  num2str(mse(16)) '    |'])
disp('-----------------------------------')
disp(['|  Sce7a  |  ' num2str(mean_error(17)) '  |   ' num2str(rmse(17)) '    |'  num2str(mse(17)) '    |'])
disp('-----------------------------------')
disp(['|  Sce7b  |  ' num2str(mean_error(18)) '  |   ' num2str(rmse(18)) '    |'  num2str(mse(18)) '    |'])
disp('-----------------------------------')
disp(['|  Sce7c  |  ' num2str(mean_error(19)) '  |   ' num2str(rmse(19)) '    |'  num2str(mse(19)) '    |'])
disp('-----------------------------------')
disp(['|  Sce7d  |  ' num2str(mean_error(20)) '  |   ' num2str(rmse(20)) '    |'  num2str(mse(20)) '    |'])
disp('-----------------------------------')
disp(['|  Sce8a  |  ' num2str(mean_error(21)) '  |   ' num2str(rmse(21)) '    |'  num2str(mse(21)) '    |'])
disp('-----------------------------------')
disp(['|  Sce8b  |  ' num2str(mean_error(22)) '  |   ' num2str(rmse(22)) '    |'  num2str(mse(22)) '    |'])
disp('-----------------------------------')
disp(['|  Sce8c  |  ' num2str(mean_error(23)) '  |   ' num2str(rmse(23)) '    |'  num2str(mse(23)) '    |'])
disp('-----------------------------------')
disp(['|  Sce8d  |  ' num2str(mean_error(24)) '  |   ' num2str(rmse(24)) '    |'  num2str(mse(24)) '    |'])
disp('-----------------------------------')
disp('-----------------------------------')
disp('-----------------------------------')
disp('-----------------------------------')
disp('-----------------------------------')

disp('| SCE_ID |MAE [Mbps]|RMSE [Mbps^2]|MSE [Mbps^2]|')
disp('-----------------------------------')
disp(['|  Sce3  |  ' num2str(asce3) '  |   ' num2str(rsce3) '    |'  num2str(msce3) '    |'])
disp('-----------------------------------')
disp(['|  Sce4  |  ' num2str(asce4) '  |   ' num2str(rsce4) '    |'  num2str(msce4) '    |'])
disp('-----------------------------------')
disp(['|  Sce5  |  ' num2str(asce5) '  |   ' num2str(rsce5) '    |'  num2str(msce5) '    |'])
disp('-----------------------------------')
disp(['|  Sce6  |  ' num2str(asce6) '  |   ' num2str(rsce6) '    |'  num2str(msce6) '    |'])
disp('-----------------------------------')
disp(['|  Sce7  |  ' num2str(asce7) '  |   ' num2str(rsce7) '    |'  num2str(msce7) '    |'])
disp('-----------------------------------')
disp(['|  Sce8  |  ' num2str(asce8) '  |   ' num2str(rsce8) '    |'  num2str(msce8) '    |'])
disp('-----------------------------------')
disp('-----------------------------------')
disp('-----------------------------------')
disp('-----------------------------------')
disp('-----------------------------------')
disp('| SCE_ID |MAE [Mbps]|RMSE [Mbps^2]|MSE [Mbps^2]|')
disp('-----------------------------------')
disp(['|  AP_12 |  ' num2str(asce12) '  |   ' num2str(rsce12) '    |'  num2str(msce12) '    |'])
disp('-----------------------------------')
disp(['|  AP_10 |  ' num2str(asce10) '  |   ' num2str(rsce10) '    |'  num2str(msce10) '    |'])
disp('-----------------------------------')
disp(['|  AP_8 |  ' num2str(asce08) '  |   ' num2str(rsce08) '    |'  num2str(msce08) '    |'])
