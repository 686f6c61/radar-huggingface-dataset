# qualcomm/LFM3-VL-2B

## Resumen

LFM3-VL-2B es un modelo de vision-lenguaje (VLM) desarrollado originalmente por Liquid AI y distribuido en este repositorio por Qualcomm en una version pre-exportada y optimizada para su despliegue en dispositivos con hardware Qualcomm (Snapdragon y Dragonwing). El modelo procesa texto e imagenes para tareas como respuesta visual a preguntas (VQA), generacion de descripciones de imagenes y reconocimiento optico de caracteres (OCR), y esta pensado para inferencia en el propio dispositivo (on-device) con requisitos de latencia bajos.

El repositorio no contiene los pesos en formato estandar de entrenamiento, sino artefactos compilados y perfilados mediante Qualcomm AI Hub Workbench, con el objetivo de ejecutarse a traves del runtime GenieX y llama.cpp. El unico artefacto pre-exportado disponible en la model card es una cuantizacion q4_0 en formato GGUF, lo que limita las opciones de despliegue a ese pipeline concreto.

La relevancia de esta ficha radica en que documenta una via de despliegue edge para un VLM de 2B parametros, con metricas de throughput publicadas para varias plataformas Snapdragon y Dragonwing. No obstante, la informacion disponible sobre arquitectura interna, datos de entrenamiento, licencia exacta e idiomas es muy limitada, y se indica como no disponible cuando corresponde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (VLM basado en transformer, segun la model card) |
| Parametros totales | 2B (segun el nombre del modelo; no se detalla desglose) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 4096 tokens en las pruebas de rendimiento publicadas |
| Tipos de cuantizacion | q4_0 (unico artefacto pre-exportado); exportacion personalizada via AI Hub Models |
| Idiomas soportados | no disponible |
| Licencia | other (no se especifican terminos) |
| Formato de pesos | GGUF (LFM3-VL-2B-QAD-Q4_0.gguf); artefactos compilados para GenieX |

## Arquitectura y entrenamiento

La model card describe LFM3-VL como un modelo de vision-lenguaje de Liquid AI disenado para despliegue on-device rapido y de alta calidad. No se proporcionan detalles sobre la arquitectura interna (tipo de transformer, mecanismo de atencion, encoder visual, etc.), el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO. Toda esta informacion se considera no disponible en el material proporcionado.

La innovacion tecnica destacable de este repositorio no reside en el modelo en si, sino en el pipeline de exportacion y optimizacion: Qualcomm AI Hub Models permite compilar el modelo con pesos personalizados, formas de entrada personalizadas y configuraciones especificas de dispositivo y runtime. El despliegue se realiza mediante GenieX y el runtime GENIEX_LLAMACPP, lo que sugiere un grafo de ejecucion optimizado para las NPU/CPU de los chipsets Qualcomm.

## Capacidades

- Comprension de texto e imagenes de forma conjunta (vision-lenguaje).
- Respuesta visual a preguntas (VQA): responder preguntas sobre el contenido de una imagen.
- Generacion de descripciones de imagenes (image captioning).
- Reconocimiento optico de caracteres (OCR) sobre imagenes.
- Generacion de texto condicionada por imagen.
- Despliegue on-device en hardware Qualcomm mediante GenieX y llama.cpp.
- Soporte de contexto de hasta 4096 tokens en las configuraciones evaluadas.
- No se documentan capacidades de tool calling, function calling, agentes, modo thinking, audio ni multilingueismo explicito.

## Casos de uso

- Asistencia visual en movil: integracion en aplicaciones Android para responder preguntas del usuario sobre fotos capturadas con la camara, aprovechando el runtime GenieX y la cuantizacion q4_0 para mantener la inferencia en el dispositivo.
- Digitalizacion de documentos en campo: uso de OCR sobre imagenes de tickets, formularios o etiquetas en dispositivos Dragonwing (por ejemplo, IQ-8275 o IQ-9075) sin conexion a la nube, con throughput de 7 a 28 tokens por segundo segun configuracion.
- Accesibilidad: descripcion automatica de imagenes para personas con discapacidad visual en tiempo real, con latencias compatibles con uso interactivo en Snapdragon X2 Elite (hasta 85 tokens por segundo a contexto 512).
- Inspeccion visual en industria: analisis de imagenes de producto o equipos en dispositivos edge con Snapdragon X Elite, generando informes textuales breves sin enviar datos a servidores externos.
- Moderacion de contenido visual en el dispositivo: clasificacion y descripcion de imagenes subidas por usuarios antes de su publicacion, reduciendo costes de backend y preservando la privacidad.
- Prototipado rapido de aplicaciones VLM: exportacion con configuraciones personalizadas mediante la libreria AI Hub Models para adaptar formas de entrada y pesos afinados a un dispositivo concreto.
- Traduccion asistida por imagen (si el modelo soporta los idiomas requeridos): lectura de texto en imagenes y generacion de descripcion, aunque la cobertura linguistica no esta documentada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card unicamente incluye metricas de throughput (tokens por segundo) por plataforma y longitud de contexto, con cuantizacion q4_0 y runtime GENIEX_LLAMACPP:

| Chipset | Contexto | Throughput (tokens/s) |
|---|---|---|
| Snapdragon 8 Elite Gen 5 for Galaxy | 512 | 44,3 - 51,1 |
| Snapdragon 8 Elite Gen 5 for Galaxy | 4096 | 40,4 - 44,9 |
| Snapdragon 8 Elite for Galaxy | 512 | 41,6 - 53,5 |
| Snapdragon 8 Elite for Galaxy | 4096 | 31,7 - 37,4 |
| Snapdragon X2 Elite | 512 | 58,4 - 85,5 |
| Snapdragon X2 Elite | 4096 | 56,3 - 73,9 |
| Snapdragon X Elite | 512 | 35,4 - 67,9 |
| Snapdragon X Elite | 4096 | 33,3 - 56,8 |
| Dragonwing IQ-8275 | 512 | 7,7 - 28,5 |
| Dragonwing IQ-8275 | 4096 | 7,1 - 25,4 |
| Dragonwing IQ-9075 | 512 | 18,4 - 45,0 |
| Dragonwing IQ-X7181 | 512 | 45,4 - 67,9 |

Los rangos reflejan la variabilidad entre ejecuciones reportadas en la model card. No se dispone de datos de latencia (time-to-first-token) ni de consumo energetico.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; al tratarse de un modelo de 2B parametros en q4_0, la huella de pesos ronda los 1,2-1,5 GB, aunque no se confirma en la documentacion.
- GPU recomendadas: el modelo esta optimizado exclusivamente para hardware Qualcomm (Snapdragon 8 Elite, Snapdragon X Elite, Snapdragon X2 Elite, Dragonwing IQ-8275, IQ-9075, IQ-X7181). No se documenta soporte para A100, H100 ni RTX 4090.
- Cabe en consumer GPU: no aplica; el objetivo es inferencia en SoC moviles y de portatil con NPU Qualcomm.
- Opciones de despliegue: GenieX (runtime GENIEX_LLAMACPP) y llama.cpp a traves del artefacto GGUF; exportacion personalizada con la libreria Qualcomm AI Hub Models.
- Latencia y throughput: ver tabla de benchmarks; el throughput varia entre aproximadamente 7 y 85 tokens por segundo segun chipset y longitud de contexto.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en el material proporcionado (ni de parametros, contexto, rendimiento o licencia de alternativas como otros VLM de 2B). Se indica como no disponible.

## Limitaciones y advertencias

- La licencia es "other" y no se detallan los terminos; es imprescindible contactar con el autor o revisar la licencia del modelo original (LiquidAI/LFM3-VL-2B) antes de un uso comercial.
- No se documentan los idiomas soportados, por lo que no se puede garantizar un rendimiento adecuado en castellano ni en otros idiomas.
- No se han publicado benchmarks de calidad, por lo que no es posible evaluar la precision del modelo en VQA, OCR o generacion de texto frente a alternativas.
- Al ser un modelo de 2B parametros y cuantizado a q4_0, es previsible una mayor tasa de alucinacion y menor fidelidad en tareas complejas que modelos de mayor tamano; no se cuantifica en la documentacion.
- El repositorio contiene unicamente artefactos optimizados para hardware Qualcomm; no es un checkpoint generico reutilizable en otras plataformas sin pasar por el pipeline de exportacion.
- El contexto maximo evaluado es de 4096 tokens; no se documenta soporte para ventanas mayores.
- No se documentan capacidades de tool calling, agentes ni modo thinking, lo que limita su uso en pipelines agenticos.
- Las metricas de rendimiento publicadas corresponden a ejecuciones concretas y pueden no reproducirse en todos los dispositivos o versiones de SDK.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/qualcomm/LFM3-VL-2B
- Modelo original de Liquid AI: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Pesos GGUF: https://huggingface.co/LiquidAI/LFM3-VL-2B-GGUF
- Pagina del modelo en Qualcomm AI Hub: https://aihub.qualcomm.com/models/lfm3_vl_2b
- Repositorio AI Hub Models (GitHub): https://github.com/qualcomm/ai-hub-models/blob/v0.68.0/src/qai_hub_models/models/lfm3_vl_2b
- Quickstart de GenieX: https://geniex.aihub.qualcomm.com/en/get-started/quickstart
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Web corporativa de Qualcomm: https://www.qualcomm.com/
