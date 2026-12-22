# OpenVINO/efficienttam-ti-512x512-int8-ov

## Resumen

EfficientTAM-Ti 512x512 INT8 OV es la version convertida a OpenVINO IR y cuantizada a INT8 del modelo EfficientTAM-Ti 512x512, un sistema de segmentacion de objetos en video con prompts (promptable video object segmentation) desarrollado por los autores de EfficientTAM y publicado en el repositorio `yunyangx/efficient-track-anything`. La conversion y cuantizacion la realiza el equipo de OpenVINO mediante NNCF, y el resultado se distribuye como un conjunto de cinco grafos IR separados (`image_encoder`, `prompt_encoder`, `mask_decoder`, `memory_encoder` y `memory_attention`) mas pequenos tensores aprendidos y un script de integracion.

El modelo sigue el diseno de SAM 2: un codificador de imagen ViT plano combinado con atencion de memoria eficiente para propagar mascaras a lo largo de una secuencia de video. Su relevancia practica radica en que permite ejecutar segmentacion y seguimiento de objetos en CPU y GPU Intel con OpenVINO 2026.5 o superior, sin necesidad de GPU dedicada, lo que facilita el despliegue en equipos de borde y AI PCs. La cuantizacion INT8 reduce el coste computacional del codificador de imagen y de los modulos de memoria, manteniendo el prompt encoder y el mask decoder en FP16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT plano (image encoder) + memory attention + prompt encoder + mask decoder, diseno tipo SAM 2 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; resolucion de entrada 512x512) |
| Tipos de cuantizacion | INT8 en pesos y activaciones (image_encoder, memory_encoder, memory_attention); FP16 en prompt_encoder y mask_decoder |
| Idiomas soportados | no disponible (modelo de vision, sin componente de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO IR (pares `.xml` + `.bin` por cada red) mas `efficienttam_constants.npz` |

## Arquitectura y entrenamiento

EfficientTAM-Ti 512x512 es un modelo de segmentacion de video basado en el diseno de SAM 2, con un codificador de imagen ViT plano y un mecanismo de atencion de memoria eficiente para propagar mascaras entre fotogramas. El pipeline se descompone en cinco redes independientes: `image_encoder` procesa cada fotograma, `prompt_encoder` codifica puntos o mascaras de entrada, `mask_decoder` genera las mascaras, y `memory_encoder` y `memory_attention` gestionan el banco de memoria que permite el seguimiento temporal. La logica de seleccion de fotogramas, banco de memoria y postprocesado de mascaras permanece en el codigo PyTorch original de EfficientTAM.

La cuantizacion se realizo con `nncf.quantize` (NNCF 3.4.0) en modo post-entrenamiento, con preset MIXED y `model_type` TRANSFORMER para el image encoder y la memory attention. El conjunto de calibracion consistio en 8 secuencias de entrenamiento de DAVIS 2017, cubriendo todas las llamadas de red del tracker. Los grafos cuantizados a INT8 son `image_encoder`, `memory_encoder` y `memory_attention`; `prompt_encoder` y `mask_decoder` se mantienen en FP16. La conversion se genero con `ov.convert_model` a partir del checkpoint oficial, usando el codigo upstream en el commit `abcd061`.

## Capacidades

- Segmentacion de objetos en video a partir de prompts de punto o mascara en el primer fotograma.
- Seguimiento temporal de objetos mediante banco de memoria y atencion de memoria eficiente.
- Propagacion de mascaras a lo largo de secuencias de video con resolucion de trabajo 512x512.
- Soporte de prompts de punto y de mascara; los prompts de caja (box) no estan implementados en `ov_efficienttam.py`.
- Ejecucion en CPU y GPU Intel mediante OpenVINO Runtime 2026.5.0 o superior.
- No incluye generacion de texto, razonamiento, codigo ni capacidades linguisticas: es un modelo puramente de vision.
- No soporta NPU: OpenVINO 2026.5 calcula incorrectamente la atencion del image encoder en NPU.

## Casos de uso

- Seguimiento de objetos en video de vigilancia: el modelo propaga la mascara de un objeto seleccionado en el primer fotograma a lo largo de la secuencia, lo que permite contar o rastrear vehiculos y personas en grabaciones almacenadas ejecutando la inferencia en CPU Intel.
- Edicion de video asistida: dado un punto sobre un objeto en el primer fotograma, se obtiene una mascara por fotograma que puede usarse para segmentar, recortar o aplicar efectos sobre ese objeto en toda la secuencia.
- Analisis de video deportivo: seguimiento de jugadores o del balon a partir de un prompt inicial, con la ventaja de que el modelo cabe en un equipo de borde con GPU integrada Intel.
- Anotacion automatica de datasets: generacion de mascaras de segmentacion para video con un solo punto de prompt, reduciendo el coste de etiquetado manual en pipelines de entrenamiento de otros modelos.
- Aplicaciones de robotica y vision embebida: seguimiento de objetos en secuencias de camara sobre AI PCs o dispositivos con CPU Intel, aprovechando la cuantizacion INT8 para reducir latencia.
- Procesamiento de video en el borde sin GPU dedicada: al estar convertido a OpenVINO IR, el modelo se despliega en equipos con CPU Intel y OpenVINO Runtime 2026.5, lo que evita depender de CUDA.
- Investigacion en segmentacion de video: reproduccion de resultados de EfficientTAM-Ti con pesos cuantizados para comparar el impacto de INT8 frente al checkpoint original en FP32.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: no disponible en la informacion proporcionada; el tamano del repositorio aparece como 0.0 GB, lo que sugiere que los pesos son ligeros, pero no se detalla el uso de memoria en inferencia.
- GPU recomendadas: no se especifican modelos concretos; el modelo esta pensado para CPU y GPU Intel mediante OpenVINO Runtime 2026.5.0 o superior.
- Cabe en GPU consumer: si, al estar cuantizado a INT8 y disenado para ejecucion en CPU/GPU Intel; no se detallan modelos concretos de GPU consumer compatibles.
- Opciones de despliegue: OpenVINO Runtime 2026.5.0 o superior (CPU o GPU), con el script `ov_efficienttam.py` que integra los grafos IR en el `EfficientTAMVideoPredictor` upstream. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.
- NPU: no soportado (la atencion del image encoder se calcula incorrectamente en NPU con OpenVINO 2026.5).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EfficientTAM-Ti 512x512 INT8 OV (este) | no disponible | 512x512 | no disponible | Apache 2.0 | Hugging Face, OpenVINO IR |
| EfficientTAM-Ti 512x512 (original) | no disponible | 512x512 | no disponible | Apache 2.0 | Hugging Face, PyTorch |
| SAM 2 | no disponible | no disponible | no disponible | no disponible | no disponible en la informacion |

La informacion proporcionada no incluye datos comparativos de rendimiento ni especificaciones de SAM 2 u otros modelos de segmentacion de video, por lo que la comparativa se limita a la relacion entre el modelo cuantizado y su checkpoint original.

## Limitaciones y advertencias

- Los prompts de caja (box) no estan implementados en `ov_efficienttam.py`; solo se soportan prompts de punto y de mascara.
- NPU no esta soportado: OpenVINO 2026.5 calcula incorrectamente la atencion del image encoder en NPU.
- La cuantizacion INT8 puede introducir degradacion en la calidad de las mascaras frente al checkpoint original en FP32; no se han publicado metricas que cuantifiquen esa perdida.
- Requiere OpenVINO 2026.5.0 o superior, lo que limita la compatibilidad con versiones anteriores del runtime.
- El paquete pip de EfficientTAM no incluye la configuracion del modelo; es necesario usar el archivo `efficienttam_ti_512x512.yaml` incluido en el repositorio.
- La logica de banco de memoria, seleccion de fotogramas y postprocesado de mascaras sigue dependiendo del codigo PyTorch upstream, por lo que no todo el pipeline es OpenVINO puro.
- Licencia Apache 2.0: permite uso comercial con atribucion, pero deben revisarse las limitaciones del modelo original en su model card.
- No dispone de capacidades linguisticas ni de generacion de texto; su uso esta restringido a tareas de vision.

## Enlaces

- Hugging Face: https://huggingface.co/OpenVINO/efficienttam-ti-512x512-int8-ov
- Modelo original EfficientTAM-Ti 512x512: https://huggingface.co/yunyangx/efficient-track-anything
- Repositorio EfficientTAM: https://github.com/yformer/EfficientTAM
- Commit upstream usado: https://github.com/yformer/EfficientTAM/tree/abcd061ebd3cc6e7527d152d75b890126aaa53f6
- Licencia del modelo original: https://github.com/yformer/EfficientTAM/blob/abcd061ebd3cc6e7527d152d75b890126aaa53f6/LICENSE
- Documentacion de OpenVINO: https://docs.openvino.ai/
- Formato OpenVINO IR: https://docs.openvino.ai/2026/documentation/openvino-ir-format.html
- Guia de optimizacion de modelos OpenVINO: https://docs.openvino.ai/2026/openvino-workflow/model-optimization-guide/quantizing-models-post-training.html
- Repositorio OpenVINO: https://github.com/openvinotoolkit/openvino
- NNCF: https://github.com/openvinotoolkit/nncf
- Intel Distribution of OpenVINO Toolkit: https://www.intel.com/content/www/us/en/developer/tools/openvino-toolkit/overview.html
