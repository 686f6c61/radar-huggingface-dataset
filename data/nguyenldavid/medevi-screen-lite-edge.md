# nguyenldavid/medevi-screen-lite-edge

## Resumen

Medevi-Screen Lite-Edge es un clasificador de texto biomédico ultra ligero disenado para el cribado (screening) de titulos y resumenes en revisiones sistematicas. Lo desarrolla el autor independiente nguyenldavid y se distribuye como un unico fichero ONNX de 13,42 MiB con cuantizacion dinamica INT8. El modelo se ha destilado a partir del ensemble docente Medevi-Screen hacia un backbone ELECTRA-Small de 12 capas (`google/electra-small-discriminator`), con una longitud maxima de secuencia de 256 tokens. Su proposito es realizar triaje de exclusiones de alta sensibilidad sobre CPUs institucionales y portatiles, sin necesidad de GPU ni de PyTorch.

La relevancia del modelo radica en su huella minima y en su independencia de dependencias pesadas: solo requiere `onnxruntime`, `tokenizers`, `numpy` y `huggingface_hub`. Esto permite procesar 10.000 citas en 2,26 minutos con 4 hilos de CPU y en 1,09 minutos con 16 hilos, con un consumo de memoria inferior a 0,5 GB y 1,5 GB respectivamente. En un escenario de revision sistematica con decenas de miles de registros, esto supone una alternativa practica al cribado manual inicial.

El modelo forma parte de una familia de cuatro variantes (Lite-Edge, Lite-Flagship Full, Medevi-4.5B Trust y Medevi-26B Flagship) que cubren desde CPU hasta configuraciones multi-GPU. Lite-Edge ocupa el extremo de menor coste computacional, con un ROC-AUC externo de 0,8278 en el conjunto de test `titan_test` y una sensibilidad del 99,37% con una especificidad del 23,98% en el punto de operacion conservador `val_lcb_tau99`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer ELECTRA-Small (12 capas), discriminador |
| Parametros totales | no disponible (backbone ELECTRA-Small, ~14M nominales) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | INT8 dinamica (ONNX) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`models/electra_12l_256/model_int8.onnx`) |

## Arquitectura y entrenamiento

El modelo es un clasificador de texto basado en un backbone ELECTRA-Small de 12 capas, originalmente un discriminador entrenado con el objetivo de deteccion de tokens reemplazados. Sobre esta base se ha realizado una destilacion desde el ensemble docente Medevi-Screen hacia el modelo pequeno, con una ventana de 256 tokens que presupuesta titulo, compresion de texto boilerplate de resumenes estructurados, objetivo de la revision y criterios de elegibilidad. El resultado se exporta a ONNX con cuantizacion dinamica INT8, lo que reduce la huella a 13,42 MiB y elimina la dependencia de PyTorch y de la libreria `transformers` en tiempo de inferencia.

La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. El entrenamiento se orienta a una tarea de clasificacion binaria de cribado (incluir/excluir) con un punto de operacion calibrado para alta sensibilidad. La innovacion tecnica principal es la combinacion de destilacion desde un ensemble grande, cuantizacion INT8 dinamica y un pipeline de inferencia sin dependencias de PyTorch, lo que permite despliegue en CPU con latencias de milisegundos por cita.

## Capacidades

- Clasificacion de texto binaria para cribado de titulos y resumenes biomedicos (incluir/excluir).
- Triaje de exclusiones de alta sensibilidad con punto de operacion configurable (`val_lcb_tau99`, `val_eq_tau99`).
- Procesamiento por lotes de citas con contexto de 256 tokens por registro.
- Inferencia en CPU sin GPU, sin PyTorch y sin `transformers`.
- Interfaz Python (`MedeviLite.from_pretrained` y `screen`) y CLI (`medevi_lite.py`).
- Soporte de multiples hilos de ejecucion (4 a 16 hilos, con paralelismo 4x4 en ONNX Runtime).
- No soporta tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Cribado inicial en revisiones sistematicas: el modelo procesa lotes de citas y descarta candidatos con alta sensibilidad (99,37% en `val_lcb_tau99`), reduciendo el volumen que llega a la revision manual. Es adecuado por su velocidad (2,26 min por 10.000 citas en 4 hilos) y su bajo consumo de memoria.
- Triaje en portatiles de investigacion sin GPU: al requerir solo `onnxruntime` y menos de 0,5 GB de RAM, permite ejecutar el cribado en equipos de campo o entornos con recursos limitados.
- Prefiltrado en pipelines de sintesis de evidencia: se puede integrar como primera etapa antes de modelos mayores de la misma familia (Lite-Flagship Full o Medevi-26B), reservando el computo caro para los casos dudosos.
- Despliegue en servidores institucionales compartidos: con 16 hilos alcanza 152,3 citas por segundo y 1,09 minutos por 10.000 citas, lo que permite procesar grandes bases de datos bibliograficas en una sola maquina.
- Automatizacion de flujos de revision en bibliotecas medicas: el CLI permite encadenar el cribado con herramientas existentes mediante ficheros JSONL de entrada y salida.
- Prototipado y validacion de criterios de elegibilidad: la API acepta objetivo y criterios como cadenas, lo que facilita experimentar con distintos protocolos de cribado antes de fijar un punto de operacion.
- Educacion y formacion en metodologia de revisiones sistematicas: el modelo sirve para demostrar el impacto del cribado automatizado con un coste computacional minimo.

## Benchmarks y rendimiento

Resultados de la model card en conjuntos de test no vistos y con protocolo de desenmascaramiento sin fuga de datos:

| Split | ROC-AUC por revision | Oracle Spec@99 | WSS@95 | Spec global@95 | Spec global@99 | Sens/Spec `val_lcb_tau99` |
|---|---:|---:|---:|---:|---:|---|
| `titan_test` (3.635 revisiones / 428.596 registros) | 0,8278 | 0,5882 | 0,4158 | 0,4812 | 0,2681 | 99,37% / 23,98% |
| `internal_test` (1.001 revisiones / 63.098 registros) | 0,8366 | 0,6303 | 0,4510 | 0,4770 | 0,2746 | 99,65% / 21,97% |
| `val` (326 revisiones / 24.508 registros) | 0,8172 | 0,6326 | 0,4448 | 0,5200 | 0,3182 | 99,45% / 24,20% |

Rendimiento estandarizado (2.000 citas biomedicas reales, Intel Xeon Gold 6448Y y NVIDIA L40S):

| Hardware y runtime | Latencia (ms/cita) | Throughput (citas/s) | Tiempo por 10.000 citas | Memoria pico |
|---|---:|---:|---:|---|
| CPU 4 hilos (ONNX Runtime INT8) | 13,58 ms | 73,6 | 2,26 min | <0,5 GB RAM |
| CPU 16 hilos (4x4 paralelo) | 6,57 ms | 152,3 | 1,09 min | <1,5 GB RAM |
| 1x NVIDIA L40S (BF16 referencia, batch 64) | 0,74 ms | 1.360,1 | 0,12 min | 0,17 GB VRAM |

## Requisitos de hardware

- VRAM estimada: no requiere GPU; en CPU usa menos de 0,5 GB de RAM con 4 hilos y menos de 1,5 GB con 16 hilos.
- GPU recomendadas: no necesarias. Como referencia, en una L40S la inferencia BF16 alcanza 0,74 ms por cita con 0,17 GB de VRAM.
- Cabe en cualquier CPU consumer moderna; no se requiere GPU dedicada.
- Opciones de despliegue: ONNX Runtime (unica via soportada), con Python (`medevi_lite.py`) o CLI. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 13,58 ms/cita con 4 hilos y 6,57 ms/cita con 16 hilos en CPU; 0,74 ms/cita en L40S.

## Comparativa con modelos similares

| Modelo | Tamano / huella | Computo | ROC-AUC externo (`titan_test`) | Sens/Spec `val_lcb_tau99` | Licencia |
|---|---|---|---:|---|---|
| Medevi-Screen Lite-Edge | 13,4 MB INT8 ONNX | CPU (4-16 hilos) | 0,8278 | 99,37% / 23,98% | Apache 2.0 |
| Medevi-Screen Lite-Flagship Full | 116,9 MB INT8 ONNX | CPU (4-16 hilos) | 0,8736 | 99,57% / 28,21% | no disponible |
| Medevi-4.5B Trust | 4,5B BF16 (465 MB adaptador) | 1x GPU (>=16 GB VRAM) | 0,8840 | 99,61% / 30,62% | no disponible |
| Medevi-26B Flagship | 26,1B BF16 (1,66 GB adaptador) | 1x 80 GB o 2x 48 GB GPU | 0,8926 | 99,76% / 28,34% | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan analisis de sesgo en la model card; el entrenamiento se limita a literatura biomedica en ingles.
- Riesgo de alucinacion: al ser un clasificador binario, no genera texto, pero puede producir falsos negativos en el cribado; el punto de operacion conservador reduce este riesgo a costa de una especificidad baja (23,98% en `titan_test`).
- Limitacion de contexto: ventana de 256 tokens, insuficiente para resumenes largos sin la compresion de boilerplate prevista por el disenador.
- Limitacion de idioma: solo ingles; no se ha validado en otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el backbone base (`google/electra-small-discriminator`) tambien es Apache 2.0; conviene verificar la licencia de los datos de entrenamiento originales, no detallada.
- Caveat para produccion: el modelo esta pensado como triaje de exclusiones de alta sensibilidad, no como sustituto de la revision humana; el punto de operacion debe calibrarse por protocolo. La model card no detalla el dataset de entrenamiento ni posibles fugas entre splits mas alla del protocolo declarado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nguyenldavid/medevi-screen-lite-edge
- Modelo base: https://huggingface.co/google/electra-small-discriminator
- Variante Lite-Flagship Full: https://huggingface.co/nguyenldavid/medevi-screen-lite-flagship-full
- Variante Medevi-4.5B Trust: https://huggingface.co/nguyenldavid/medevi-screen-4.5b-trust
- Variante Medevi-26B Flagship: https://huggingface.co/nguyenldavid/medevi-screen-26b-flagship
