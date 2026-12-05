# theshoaibme/PanOrgan-3.1

## Resumen

PanOrgan-3.1 es un modelo fundacional multimodal de imagen médica desarrollado por el usuario theshoaibme (autor individual, no una organizacion con infraestructura publica conocida). Su objetivo es unificar dos tareas que habitualmente se abordan con modelos separados: segmentacion anatomica y clasificacion diagnostica de cuatro clases, cubriendo cinco modalidades clinicas (CT, radiografia de torax, mamografia, resonancia magnetica y ecografia) y ocho cohortes. Se presenta como un modelo "prompt-conditioned", es decir, la modalidad y la tarea se especifican mediante una senal de condicionamiento en lugar de disponer de cabezas independientes por modalidad.

La arquitectura combina un encoder ConvNeXt-Small congelado (49,45 M de parametros) con adaptadores LoRA entrenables (13,42 M), un mezcla de expertos dispersa (MoE) de 4 expertos con enrutamiento top-2 y dos cabezas de tarea (clasificacion y segmentacion). El total declarado es de 62.870.739 parametros. El modelo se entrena desde cero sobre el encoder preentrenado, con un dataset propio de 5.120 estudios dividido estrictamente a nivel de paciente.

Su relevancia actual reside en dos decisiones de diseno poco habituales en modelos de este tamano: la incorporacion de prediccion conformal condicionada por modalidad (MC2) con tasas de abtencion explicitas, y una evaluacion sobre test completamente separado con metricas de calibracion (ECE, Brier). El repositorio ocupa 1,9 GB y la licencia es MIT, lo que facilita su reutilizacion, aunque el alcance real del modelo esta limitado por el tamano y la composicion del dataset de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt-Small congelado + LoRA + MoE dispersa (4 expertos, top-2) + dos cabezas de tarea |
| Parametros totales | 62.870.739 |
| Parametros activos | No aplica de forma directa; el backbone (49,45 M) esta congelado y los adaptadores LoRA entrenables suman 13,42 M. El enrutamiento top-2 activa 2 de los 4 expertos por token |
| Longitud de contexto | No disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | No disponible (solo se distribuye checkpoint PyTorch `best.pt`) |
| Idiomas soportados | No disponible (no procesa texto) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`checkpoints/best.pt`), sin safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo parte de un encoder ConvNeXt-Small preentrenado que permanece congelado durante todo el entrenamiento; sobre el se aplican adaptadores LoRA (13,42 M de parametros entrenables) y una capa MoE dispersa con 4 expertos y enrutamiento top-2. Dos cabezas independientes resuelven clasificacion (4 clases) y segmentacion anatomica. El condicionamiento por prompt permite que un mismo conjunto de pesos atienda las cinco modalidades y las ocho cohortes sin duplicar el backbone.

El entrenamiento se realizo sobre el dataset `theshoaibme/panorgan-3.1-dataset`, con 5.120 estudios divididos en 3.584 de entrenamiento (70 %), 768 de validacion (15 %) y 768 de test (15 %), con separacion estricta a nivel de paciente (cero fuga entre splits) y balance 1:1:1:1 entre las cuatro clases. La receta incluye 15 epocas, AMP en FP16, decaimiento coseno de LR de 6e-5 a 1e-6, dropout 0,45, weight decay 0,15, label smoothing 0,15, perdida de segmentacion DiceFocalBoundary y MixUp no enmascarado (alpha 0,3, p 0,35). El mejor checkpoint se selecciono en la epoca 14 (val_loss 1,7371, val_acc 82,29 %, val_f1 0,8203, val_dice 0,8132). No se documenta RLHF ni DPO, algo esperable en un modelo de vision.

## Capacidades

- Clasificacion diagnostica en 4 clases (Normal/Benign, Lesion/COVID, Opacity/Malignant, Viral Pneumonia) sobre cinco modalidades.
- Segmentacion anatomica conjunta con la clasificacion en una sola pasada.
- Procesamiento multimodal de imagen medica: CT, radiografia de torax, mamografia, MRI y ecografia.
- Condicionamiento por prompt para seleccionar modalidad y tarea con los mismos pesos.
- Prediccion conformal condicionada por modalidad (MC2) con abstenccion calibrada.
- Calibracion de temperatura integrada en el checkpoint (ECE 0,0409 tras escalado).
- Generacion de mapas de saliencia tipo Grad-CAM documentados en la model card.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo de vision supervisado, no un LLM.
- No dispone de capacidades multilingues ni de procesamiento de texto.

## Casos de uso

- Triaje radiologico asistido: el modelo clasifica estudios de torax y mamografia en cuatro categorias con AUROC macro de 0,9505, lo que permite priorizar casos sospechosos en una cola de lectura antes de la revision del radiologo.
- Segunda lectura con abstenccion controlada: gracias a MC2, con alpha 0,10 el modelo se abstiene en el 24,09 % de los casos manteniendo una cobertura empirica del 90,62 %, lo que permite derivar automaticamente los casos dudosos a revision humana.
- Preetiquetado de segmentaciones anatomicas: con Dice de 0,8068 e IoU de 0,7568 sobre test, las mascaras pueden usarse como inicializacion en herramientas de anotacion, reduciendo el tiempo de etiquetado manual.
- Investigacion en modelos fundacionales medicos: el diseno LoRA + MoE con backbone congelado y 13,42 M de parametros entrenables sirve como referencia reproducible para estudiar adaptacion multi-modalidad con presupuesto reducido.
- Despliegue en entornos con recursos limitados: con 62,87 M de parametros totales y 97,81 ms por estudio, el modelo cabe en una GPU de consumo y puede ejecutarse en un servidor modesto o incluso en CPU para procesamiento por lotes no critico.
- Deteccion de neumonia viral: la clase Viral Pneumonia alcanza sensibilidad 0,9948 y especificidad 0,9931, lo que la hace util en cribado de cohortes con sospecha de infeccion respiratoria.
- Docencia y validacion de pipelines: el repositorio incluye `training_log.csv`, `training_history.json` y `test_evaluation_report.json`, utiles para reproducir la evaluacion y auditar el comportamiento del modelo en cursos o revisiones internas.

## Benchmarks y rendimiento

Evaluacion sobre test retenido (n = 768 estudios no vistos):

| Metrica | Valor |
|---|---|
| Accuracy | 80,47 % |
| Macro-F1 | 0,8036 |
| Macro-AUROC | 0,9505 |
| Dice de segmentacion | 0,8068 |
| IoU de segmentacion | 0,7568 |
| HD95 | 41,33 px |
| ECE (temperature scaled) | 0,0409 |
| Brier score | 0,2606 |
| Latencia de inferencia | 97,81 ms/estudio |

Desglose por clase:

| Clase | Especificidad | Sensibilidad | Precision |
|---|---|---|---|
| Normal/Benign | 0,8941 | 0,6354 | 0,6667 |
| Lesion/COVID | 0,8872 | 0,6823 | 0,6684 |
| Opacity/Malignant | 0,9653 | 0,9062 | 0,8969 |
| Viral Pneumonia | 0,9931 | 0,9948 | 0,9795 |

Cobertura conformal (MC2):

| Alpha | Cobertura empirica | Tasa de abstenccion |
|---|---|---|
| 0,05 | 94,27 % | 35,68 % |
| 0,10 | 90,62 % | 24,09 % |
| 0,15 | 88,80 % | 19,66 % |

No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para los 62,87 M de parametros; en la practica el checkpoint pesa parte de los 1,9 GB del repositorio (que incluye assets y logs). Cabe holgadamente en cualquier GPU con 4 GB o mas.
- GPU recomendadas: cualquier GPU moderna es suficiente; RTX 3060, RTX 4090, A100 o H100 no aportan ventaja significativa por el reducido tamano del modelo.
- Cabe en GPU de consumo: si, en practicamente todas las GPU dedicadas de los ultimos diez anos, e incluso en CPU para lotes pequenos.
- Opciones de despliegue: el repositorio solo distribuye un checkpoint PyTorch (`best.pt`) con `state_dict`, calibracion de temperatura y estado MC2. No hay exportacion a ONNX, TorchScript, GGUF ni integracion con vLLM, llama.cpp, Ollama o TGI, que ademas no aplican a un modelo de vision de este tipo. El despliegue requiere cargar el checkpoint con `torch.load` y reconstruir la arquitectura a partir del codigo del autor (no incluido en el repositorio).
- Latencia y throughput: 97,81 ms por estudio segun la model card; el hardware de referencia no se especifica.

## Comparativa con modelos similares

| Modelo | Parametros | Modalidades | Tareas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PanOrgan-3.1 | 62,87 M (13,42 M entrenables) | 5 (CT, CXR, MG, MRI, US) | Clasificacion 4 clases + segmentacion | MIT | Hugging Face, checkpoint PyTorch |
| Alternativas tipo MedSAM / SAM-Med | Cientos de millones | Multiples | Solo segmentacion | Variable (a menudo Apache 2.0 o restrictiva) | Hugging Face, con codigo |
| Alternativas tipo RadImageNet / modelos radiologicos supervisados | Decenas a cientos de millones | 1-3 modalidades | Clasificacion | Variable | Hugging Face o descarga directa |

No se dispone de datos de benchmark comparativos directos entre PanOrgan-3.1 y estos modelos en la informacion proporcionada; la comparacion anterior es estructural y no de rendimiento.

## Limitaciones y advertencias

- Dataset de entrenamiento muy reducido: 5.120 estudios en total y 3.584 de entrenamiento. Las metricas de test, aunque buenas, provienen de una muestra limitada y pueden no generalizar a poblaciones o equipos distintos.
- Sensibilidad baja en las clases Normal/Benign (0,6354) y Lesion/COVID (0,6823): el modelo tiende a confundir estas categorias, lo que limita su uso como cribado autonomo.
- El autor es un usuario individual sin historial publico verificable; no hay publicacion revisada por pares ni validacion externa independiente.
- Riesgo de alucinacion en el sentido de falsos positivos y falsos negativos con apariencia de alta confianza; la calibracion reportada (ECE 0,0409) procede del propio test del autor y no ha sido replicada.
- No se documentan sesgos por sexo, edad, etnia ni por fabricante de equipo; la composicion del dataset no se detalla mas alla del balance de clases.
- El condicionamiento por prompt no se describe con detalle tecnico (formato de la senal, vocabulario de modalidades), lo que dificulta la reproduccion.
- El repositorio no incluye codigo de inferencia ni definicion del modelo; solo el checkpoint. Reconstruir la arquitectura exige contactar con el autor o inferirla del `state_dict`.
- Uso clinico no autorizado: a pesar de la licencia MIT, el modelo no dispone de marcado CE ni aprobacion FDA y no debe emplearse en decision clinica sin validacion local.
- La licencia MIT permite uso comercial, pero la ausencia de garantias y de validacion regulatoria traslada todo el riesgo al desplegador.
- No soporta texto, audio ni interaccion conversacional; cualquier caso de uso que requiera explicaciones en lenguaje natural necesita un componente adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/theshoaibme/PanOrgan-3.1
- Dataset: https://huggingface.co/datasets/theshoaibme/panorgan-3.1-dataset
