# qualcomm/SmolVLM2-2.2B-Instruct

## Resumen

SmolVLM2-2.2B-Instruct es un modelo ligero de visión y lenguaje (VLM) desarrollado originalmente por Hugging Face, capaz de comprender texto e imágenes para tareas como respuesta visual a preguntas, generación de descripciones de imágenes y reconocimiento óptico de caracteres. Esta ficha concreta corresponde a la versión publicada por Qualcomm en Hugging Face, que redistribuye los pesos pre-exportados y optimizados para su despliegue en dispositivos con hardware Qualcomm (Snapdragon y Dragonwing) mediante el runtime GenieX sobre llama.cpp.

El modelo resuelve el problema de ejecutar comprensión multimodal en el propio dispositivo (on-device), sin depender de la nube, en entornos con recursos limitados como teléfonos, portátiles con ARM y plataformas embebidas. Con 2.200 millones de parámetros y cuantización q8_0, ofrece un equilibrio entre calidad y huella de memoria adecuado para inferencia local.

La relevancia actual reside en la creciente demanda de asistentes multimodales privados y de baja latencia en dispositivos de consumo. El repositorio de Qualcomm proporciona artefactos listos para desplegar, herramientas de exportación con configuraciones personalizadas y métricas de rendimiento medidas en chipsets concretos, lo que facilita la evaluación práctica antes de integrar el modelo en un producto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language model (VLM); arquitectura interna no detallada en la informacion disponible |
| Parametros totales | 2.2B (aproximadamente 2.200 millones) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | Hasta 4096 tokens en las configuraciones evaluadas (tambien se reportan pruebas con 512) |
| Tipos de cuantizacion | q8_0 (unica precision documentada en los assets pre-exportados) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (asset pre-exportado); exportacion personalizada mediante Qualcomm AI Hub Models |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo mas alla de su naturaleza de vision-language model. Se trata de un modelo de Hugging Face (SmolVLM2-2.2B-Instruct) cuya implementacion original se referencia en el repositorio de Hugging Face, y que Qualcomm redistribuye con optimizaciones para sus plataformas. No se especifican en la documentacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion destacable de esta version no esta en el entrenamiento sino en el despliegue: los pesos se compilan y perfilan mediante Qualcomm AI Hub Workbench y se ejecutan con el runtime GENIEX_LLAMACPP, lo que permite inferencia on-device en chipsets Snapdragon 8 Elite, Snapdragon X Elite, Snapdragon X2 Elite y Dragonwing IQ-8275. La libreria Qualcomm AI Hub Models permite exportar con pesos personalizados, formas de entrada a medida y configuraciones de dispositivo y runtime especificas.

## Capacidades

- Comprension de texto e imagenes de forma conjunta (vision-language).
- Respuesta visual a preguntas (visual question answering).
- Generacion de descripciones de imagenes (image captioning).
- Reconocimiento optico de caracteres (OCR).
- Generacion de texto condicionada por imagenes.
- Despliegue on-device con el runtime GenieX sobre llama.cpp.
- Exportacion personalizada con pesos afinados, formas de entrada propias y configuracion de dispositivo.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Asistente visual en movil: el modelo puede responder preguntas sobre fotografias capturadas por la camara del telefono directamente en el dispositivo, con latencias de decenas de tokens por segundo en Snapdragon 8 Elite, sin enviar imagenes a la nube.
- Accesibilidad para personas con discapacidad visual: descripcion de escenas y lectura de texto en imagenes (OCR) en tiempo real desde el propio terminal, preservando la privacidad del contenido capturado.
- Digitalizacion de documentos en campo: extraccion de texto de facturas, albaranes o carteles mediante OCR en dispositivos Dragonwing o portatiles Snapdragon, sin conectividad.
- Analisis de imagenes en entornos industriales o sanitarios: al ejecutarse localmente, permite procesar imagenes sensibles sin salir del dispositivo, cumpliendo requisitos de confidencialidad.
- Prototipado de aplicaciones multimodales en portatiles ARM: con Snapdragon X Elite y X2 Elite se alcanzan tasas de 30 a 40 tokens por segundo con contexto de 512, suficiente para demos interactivas de captioning y VQA.
- Asistente de punto de venta o kiosco: identificacion de productos y lectura de etiquetas a partir de imagen, con inferencia en hardware embebido Dragonwing IQ-8275 y contexto corto.
- Evaluacion y ajuste fino previo a produccion: la libreria Qualcomm AI Hub Models permite reexportar el modelo con pesos afinados y formas de entrada propias para validar el rendimiento en el chipset objetivo antes de integrarlo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Si se reportan metricas de throughput de inferencia (tokens por segundo) en distintos chipsets con runtime GENIEX_LLAMACPP y precision q8_0:

| Chipset | Contexto | Throughput (tokens/s) |
|---|---|---|
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | 512 | 28,21 - 30,48 |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | 4096 | 7,49 - 16,29 |
| Snapdragon 8 Elite For Galaxy Mobile | 512 | 23,88 - 28,10 |
| Snapdragon 8 Elite For Galaxy Mobile | 4096 | 6,70 - 15,02 |
| Snapdragon X2 Elite | 512 | 32,32 - 40,69 |
| Snapdragon X2 Elite | 4096 | 6,65 - 25,69 |
| Snapdragon X Elite | 512 | 19,46 - 39,13 |
| Snapdragon X Elite | 4096 | 6,58 - 15,05 |
| Dragonwing IQ-8275 | 512 | 5,16 - 15,35 |
| Dragonwing IQ-8275 | 4096 | 2,44 - 7,91 |

Los rangos reflejan la variabilidad entre ejecuciones reportadas por el autor para cada combinacion de chipset y contexto.

## Requisitos de hardware

- VRAM estimada: no disponible como cifra de VRAM de GPU; al tratarse de un modelo on-device, la huella se mide en memoria del sistema. Con 2.2B parametros en q8_0, el peso de los pesos ronda los 2,2 GB, a lo que se suma la memoria del codificador visual y del contexto.
- GPU recomendadas: el despliegue documentado se orienta a chipsets Qualcomm (Snapdragon 8 Elite, Snapdragon 8 Elite Gen 5, Snapdragon X Elite, Snapdragon X2 Elite, Dragonwing IQ-8275) con runtime GENIEX_LLAMACPP. No se documentan requisitos para GPU NVIDIA o AMD en la informacion disponible.
- GPU de consumo: no se proporcionan datos de compatibilidad con RTX 4090 u otras GPU de consumo; el foco del repositorio es hardware Qualcomm.
- Opciones de despliegue: GenieX (runtime GENIEX_LLAMACPP sobre llama.cpp) y la libreria Qualcomm AI Hub Models para exportacion y compilacion con configuraciones personalizadas. Tambien existe un asset GGUF publicado en el repositorio ggml-org que puede usarse con llama.cpp.
- Latencia y throughput: entre 2,44 y 40,69 tokens por segundo segun chipset y longitud de contexto (ver tabla de benchmarks). El contexto de 4096 reduce el throughput de forma significativa frente a 512 en todos los chipsets evaluados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| SmolVLM2-2.2B-Instruct (Qualcomm) | 2.2B | 4096 (evaluado) | Apache 2.0 | Hugging Face, Qualcomm AI Hub, GGUF |
| SmolVLM2-2.2B-Instruct (Hugging Face) | 2.2B | No disponible | Apache 2.0 | Hugging Face |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible |

No se dispone en la informacion proporcionada de datos de rendimiento comparativo con otros VLM ligeros, por lo que la comparativa se limita a la distincion entre la version original de Hugging Face y la redistribucion optimizada de Qualcomm.

## Limitaciones y advertencias

- No se documentan sesgos conocidos en la informacion disponible; al ser un modelo multimodal entrenado con datos web, es previsible que herede sesgos de esos datos, pero no hay evidencia concreta en la ficha.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como todo modelo generativo, puede producir descripciones o lecturas de texto incorrectas, especialmente en OCR con imagenes de baja calidad.
- Limitaciones de contexto: las pruebas se limitan a 512 y 4096 tokens; el throughput cae de forma notable con contexto largo (hasta 2,44 tokens/s en Dragonwing con 4096).
- Limitaciones de idioma: no se especifican los idiomas soportados, lo que impide garantizar calidad fuera del ingles sin evaluacion previa.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones de los componentes de terceros incluidos en el pipeline de exportacion de Qualcomm.
- Dependencia de hardware: el rendimiento documentado corresponde exclusivamente a chipsets Qualcomm con el runtime GenieX; en otras plataformas el comportamiento puede diferir y no esta medido.
- Precision unica documentada: solo se ofrece q8_0 en los assets pre-exportados; otras precisiones requieren exportacion personalizada.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que sugiere adopcion temprana y escasa validacion comunitaria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/qualcomm/SmolVLM2-2.2B-Instruct
- Modelo original de Hugging Face: https://huggingface.co/HuggingFaceTB/SmolVLM2-2.2B-Instruct
- Pagina del modelo en Qualcomm AI Hub: https://aihub.qualcomm.com/models/smolvlm2_2_2b_instruct
- Libreria Qualcomm AI Hub Models (GitHub): https://github.com/qualcomm/ai-hub-models/blob/v0.68.0/src/qai_hub_models/models/smolvlm2_2_2b_instruct
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Guia de inicio rapido de GenieX: https://geniex.aihub.qualcomm.com/en/get-started/quickstart
- Asset GGUF q8_0: https://huggingface.co/ggml-org/SmolVLM2-2.2B-Instruct-GGUF/resolve/main/SmolVLM2-2.2B-Instruct-Q8_0.gguf
- Paper de referencia (arXiv:2504.05299): https://arxiv.org/abs/2504.05299
