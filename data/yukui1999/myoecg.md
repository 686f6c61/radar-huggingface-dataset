# Yukui1999/MyoECG

## Resumen

MyoECG es un modelo de electrocardiografía (ECG) desarrollado por Yukui1999 que transfiere información desde resonancia magnética cardiaca (CMR) a un codificador de ECG mediante dos etapas de preentrenamiento ECG–CMR. El modelo resultante se puede ajustar (fine-tuning) para la detección de miocardiopatías, y la pipeline de inferencia de ejemplo requiere únicamente señal de ECG. El repositorio de Hugging Face ocupa 13,4 GB e incluye pesos del modelo, checkpoints comparadores y datos de ejemplo preprocesados de MIMIC.

El modelo se publica bajo licencia MIT y se distribuye en formato de checkpoints de PyTorch (`.pth`), no en safetensors ni GGUF. La model card indica que la subida de recursos está en curso y que la disponibilidad de descarga depende de la finalización y publicación del registro DOI 10.57967/hf/10893. No se proporcionan datos sobre arquitectura exacta, número de parámetros, longitud de contexto ni idiomas, ya que no es un modelo de lenguaje sino un modelo biomédico de señales.

La relevancia actual reside en su enfoque de "fundamentación biológica": utiliza CMR como profesor semántico durante el preentrenamiento para que el codificador de ECG aprenda representaciones alineadas con la estructura cardiaca real, lo que puede mejorar la detección de miocardiopatías frente a modelos de ECG preentrenados únicamente con señal eléctrica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de ECG tipo transformer (ViT) con preentrenamiento alineado a CMR; arquitectura exacta no disponible |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de señales, no de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de señales ECG, no de lenguaje) |
| Licencia | MIT |
| Formato de pesos | Checkpoints PyTorch (`.pth`) |
| Tamano del repositorio | 13,4 GB |
| Pipeline de Hugging Face | No disponible |
| Fecha de creacion | 2026-10-13 |
| Fecha de actualizacion | 2026-10-28 |

## Arquitectura y entrenamiento

MyoECG emplea un esquema de preentrenamiento en dos etapas que transfiere conocimiento desde resonancia magnética cardiaca (CMR) hacia un codificador de ECG. En la primera etapa se preentrena un codificador de CMR mediante un autoencoder enmascarado (MAE) sobre imágenes de eje largo (`CMR_PretrainedModel.pth`). En la segunda etapa, ese codificador de CMR actúa como profesor semántico para alinear las representaciones del codificador de ECG con las representaciones de la imagen cardiaca. El checkpoint resultante tras las dos etapas es `AfterTwoStageECGCMRPretrained_ECGModel.pth`.

Además, el repositorio incluye una análisis exploratorio con CMR de eje corto (`Cine_SAX_Exploratory_Analysis/`), con su propio modelo CMR preentrenado (`SaxCMR_PretrainedModel.pth`) y un checkpoint de ECG alineado a eje corto (`ECGPretrainedModel_with_SaxCMR.pth`). El ajuste fino para detección de miocardiopatías se realiza sobre etiquetas de la cohorte FCCCH, generando seis checkpoints comparadores: MyoECG y cinco modelos de referencia (ST-MEM, ECGFounder, ECGFM-KED, FG-CLEP y MERL). No se dispone de datos sobre número de tokens, composición del dataset de entrenamiento ni uso de RLHF/DPO.

## Capacidades

- Extracción de representaciones de señal de ECG mediante codificador preentrenado con alineamiento a CMR.
- Detección binaria de miocardiopatías tras ajuste fino con etiquetas FCCCH (checkpoint `best-auc-MyoECG.pth`).
- Inferencia solo con ECG en la pipeline de ejemplo (`main_SimpleTest.py`), sin necesidad de CMR en producción.
- Comparación integrada con cinco modelos de referencia de ECG (ST-MEM, ECGFounder, ECGFM-KED, FG-CLEP, MERL) en el mismo pipeline.
- Soporte de análisis exploratorio con alineamiento a CMR de eje corto.
- No es un modelo de lenguaje: no tiene capacidades de generación de texto, razonamiento, código, tool calling, agentes ni multilingüismo.

## Casos de uso

- Detección automatizada de miocardiopatías en cohortes clínicas: el checkpoint `best-auc-MyoECG.pth` se aplica sobre señal de ECG preprocesada para clasificación binaria, usando las rutinas de `engine_Caldownstream.py` y la selección de umbral de `util/Val_class.py`.
- Investigación en representaciones biológicamente fundamentadas: el checkpoint preentrenado `AfterTwoStageECGCMRPretrained_ECGModel.pth` sirve como base para nuevos ajustes finos en tareas cardiacas distintas de la detección de miocardiopatías.
- Evaluación comparativa de modelos de ECG: el pipeline `main_SimpleTest.py` ejecuta seis modelos (MyoECG y cinco comparadores) sobre los mismos datos de ejemplo (`Simple_data_mimic.pkl`), permitiendo reproducir comparativas de AUC.
- Análisis de alineamiento ECG–CMR: los scripts en `Align_Code/script/` permiten reproducir el entrenamiento de dos etapas con profesor semántico CMR para estudiar la transferencia entre modalidades.
- Análisis exploratorio con CMR de eje corto: los scripts en `Align_Code/SaCMR_encoder/` y `Align_Code/SaCMR_ECG_Align/` permiten evaluar si el alineamiento con eje corto mejora las representaciones de ECG.
- Validación de métricas y calibración de umbrales: `util/Val_class.py` y `util/val_result.py` proporcionan selección de umbral, métricas, intervalos de confianza y exportación de resultados para estudios clínicos retrospectivos.
- Reproducción de baselines públicos: `ECGBaselineModels_OriginalGithub/` incluye checkpoints originales y enlaces a implementaciones públicas (ST-MEM, ECGFounder, ECGFM-KED, FG-CLEP, MERL) para comparaciones controladas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona checkpoints con nombre `best-auc-*.pth` para seis modelos, lo que sugiere que se seleccionaron por AUC, pero no se proporcionan valores numéricos de AUC, sensibilidad, especificidad ni comparativas cuantitativas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 13,4 GB e incluye múltiples checkpoints; el checkpoint individual de MyoECG no tiene tamaño documentado.
- GPU recomendadas: no disponible. La model card indica que se requiere una GPU NVIDIA con driver compatible y CUDA 11.3 (PyTorch 1.12.0+cu113, torchvision 0.13.0+cu113).
- Cabe en consumer GPU: no establecido. La ejecución en CPU no está verificada porque varias cargas de checkpoint no especifican mapeo de dispositivo CPU.
- Opciones de despliegue: ejecución mediante scripts Python con PyTorch (`main_SimpleTest.py`, `main_Cla*.py`). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto / entrada | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MyoECG | Codificador ECG con preentrenamiento ECG–CMR | Señal ECG | MIT | Hugging Face (subida en curso) | Ajuste fino para detección de miocardiopatías |
| ST-MEM | Codificador ECG (ViT) | Señal ECG | No disponible en la informacion | Checkpoint original incluido en el paquete | Comparador incluido en el pipeline |
| ECGFounder | Codificador ECG | Señal ECG | No disponible en la informacion | Checkpoint original incluido en el paquete | Comparador incluido en el pipeline |
| ECGFM-KED | Codificador ECG | Señal ECG | No disponible en la informacion | Checkpoint original incluido en el paquete | Comparador incluido en el pipeline |
| FG-CLEP | Codificador ECG | Señal ECG | No disponible en la informacion | Checkpoint original incluido en el paquete | Comparador incluido en el pipeline |
| MERL | Codificador ECG | Señal ECG | No disponible en la informacion | Checkpoint original incluido en el paquete | Comparador incluido en el pipeline |

No se dispone de parámetros, contexto ni rendimiento numérico de los comparadores en la información proporcionada.

## Limitaciones y advertencias

- La subida de recursos a Hugging Face está en curso; la disponibilidad de descarga depende de la finalización y publicación del registro DOI 10.57967/hf/10893.
- No se proporcionan datos de arquitectura, número de parámetros, contexto ni idiomas; no es un modelo de lenguaje y no debe evaluarse con benchmarks de texto.
- El entorno `environment.yml` es una reconstrucción y no una exportación limpia validada; Python 3.8 es un objetivo provisional que debe verificarse.
- La ejecución en CPU no está establecida: varias cargas de checkpoint no especifican mapeo de dispositivo CPU.
- Los repositorios de baselines tienen sus propios requisitos y deben usarse en entornos separados; no se deben combinar sus ficheros de dependencias.
- `fastai==1.0.61` proviene de los requisitos de ECGFM-KED y su versión exacta en el servidor de trabajo no está confirmada.
- No se han publicado métricas de rendimiento (AUC, sensibilidad, especificidad) en la información disponible, por lo que no se puede evaluar su superioridad frente a los comparadores.
- Riesgo de sesgo y alucinación no aplica en el sentido habitual de modelos de lenguaje, pero el rendimiento clínico depende de la cohorte FCCCH y de los datos MIMIC de ejemplo; no se documenta validación externa.
- La licencia MIT permite uso comercial, pero el uso clínico requiere validación regulatoria adicional no cubierta por la licencia.

## Enlaces

- Hugging Face: https://huggingface.co/Yukui1999/MyoECG
- DOI del recurso: https://doi.org/10.57967/hf/10893
- Implementación de ST-MEM: https://github.com/vuno/ST-MEM
- Implementación de ECGFounder: https://github.com/PKUDigitalHealth/ECGFounder (URL parcial en la model card; el resto de comparadores tienen su `github.txt` dentro de `ECGBaselineModels_OriginalGithub/`)
