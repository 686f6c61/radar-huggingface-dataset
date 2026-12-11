# tysirai/LLaVA-NeXT-Mistral-7B-STR

## Resumen

LLaVA-NeXT-Mistral-7B-STR es un modelo de vision-lenguaje (VLM) especializado en reconocimiento de texto en escena (scene text recognition, STR), publicado por el usuario tysirai en Hugging Face. Se construye sobre la arquitectura LLaVA-NeXT, combinando un codificador visual con el modelo de lenguaje Mistral-7B como decodificador, y se ajusta especificamente para la tarea de image-to-text orientada a transcribir texto presente en imagenes naturales.

El modelo resuelve el problema de leer y transcribir texto en fotografias del mundo real: rotulos, senalizacion, texto curvo, multi-orientado y artistico. Frente a los sistemas OCR clasicos basados en deteccion de cajas y reconocimiento por lineas, un enfoque VLM permite abordar la transcripcion de extremo a extremo con un unico modelo generativo.

Es relevante por su rendimiento declarado en los benchmarks estandar de STR (IIIT5K, SVT, IC03, IC13, IC15, SVTP, CUTE80, entre otros), con precisiones de palabra que alcanzan el 88,07 % en IIIT5K, y por publicarse bajo licencia Apache-2.0. La model card lo marca como modelo "hosted" de la libreria propia del autor (tysirai), version v2 de la tarea str/recognition.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLaVA-NeXT (codificador visual + LLM Mistral-7B) |
| Parametros totales | 7B (correspondientes al componente de lenguaje Mistral-7B; total exacto con el codificador visual no disponible) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (codigo y pesos); datos de entrenamiento no revelados |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue el diseno LLaVA-NeXT: un codificador visual que proyecta caracteristicas de imagen al espacio de embeddings del modelo de lenguaje Mistral-7B, que actua como decodificador generativo. La tarea objetivo es image-to-text aplicada a reconocimiento de texto en escena, de modo que el modelo recibe una imagen y emite la transcripcion del texto contenido.

No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas especificas (decodificacion especulativa, atencion lineal, etc.). La model card declara que los datos de entrenamiento son "undisclosed" (no revelados), aunque el codigo y los pesos se publican bajo Apache-2.0. La version indicada en la model card es v2.

## Capacidades

- Reconocimiento de texto en escena (STR): transcripcion de texto presente en imagenes naturales, incluyendo escenas callejeras, senalizacion y rotulos.
- Manejo de texto curvo y multi-orientado, segun los benchmarks Union14M-L (curve, multi-oriented, artistic).
- Generacion image-to-text de extremo a extremo mediante un VLM generativo.
- Capacidades generales de VLM heredadas de LLaVA-NeXT y Mistral-7B (descripcion de imagen, respuesta a preguntas visuales), aunque el ajuste esta orientado a STR.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (idiomas no declarados).
- Capacidades especiales (modo thinking, vision, audio): vision si; audio y modo thinking no disponibles.

## Casos de uso

- Digitalizacion de documentos y carteles: el modelo transcribe texto en fotografias de rotulos, carteles y senalizacion, adecuado por su entrenamiento especifico en STR y su rendimiento en IIIT5K y SVT.
- Lectura de matricula y senalizacion urbana: util en sistemas de vision para ciudades inteligentes, donde el texto aparece en escenas callejeras (IC13, IC15).
- Accesibilidad: conversion de texto en imagenes a texto legible para personas con discapacidad visual, aprovechando la naturaleza image-to-text del pipeline.
- Procesamiento de texto en entornos no controlados: reconocimiento en imagenes con texto curvo, multi-orientado o artistico (benchmarks Union14M-L), util en moderacion de contenido y analisis de redes sociales.
- Automatizacion de inventario y logistica: lectura de etiquetas y codigos textuales en fotografias de almacen, donde el OCR clasico falla por orientacion o perspectiva.
- Extraccion de texto en imagenes de productos y comercio electronico: transcripcion de texto en fotos de producto para catalogacion y busqueda.
- Analisis de imagenes de baja calidad: aunque su rendimiento cae en SVHN (31,98 %) y COCO-Text-V2 (51,54 %), puede emplearse con supervision humana en tareas de triaje.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados, `verified: false`) en el leaderboard TysirAI str board 2026.6:

| Dataset | Word accuracy | 1 - NED |
|---|---|---|
| IIIT5K | 88,07 | 93,91 |
| SVT | 86,55 | 94,10 |
| IC03 | 83,69 | 89,24 |
| IC13 | 82,65 | 89,55 |
| IC15 | 70,20 | 85,04 |
| SVTP | 77,98 | 88,83 |
| CUTE80 | 83,33 | 90,45 |
| SVHN | 31,98 | 33,36 |
| COCO-Text-V2 (valid) | 51,54 | 68,46 |
| TextZoom | 70,97 | 82,12 |
| Union14M-L curve | 75,10 | 91,09 |
| Union14M-L multi-oriented | 53,54 | 72,34 |
| Union14M-L artistic | 62,44 | no disponible en la informacion |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Para un modelo de 7B en precision completa (fp16) se requieren aproximadamente 14 GB de VRAM solo para los pesos, mas el codificador visual y el coste de activaciones; con cuantizacion de 4 bits el requisito baja a unos 4-5 GB, aunque estas cifras son estimaciones generales y no estan confirmadas para este modelo.
- GPU recomendadas: no disponibles de forma oficial. Por tamano, una GPU de 16 GB o superior (RTX 4090, A100, H100) permitiria inferencia en fp16.
- Cabe en GPU de consumo: previsiblemente si en RTX 4090 (24 GB) en fp16 y en GPUs de 8-12 GB con cuantizacion, aunque no hay confirmacion del autor.
- Opciones de despliegue: no disponibles. La model card declara la libreria `tysirai` y la etiqueta `hosted`, lo que sugiere un despliegue gestionado por el autor; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible.

| Modelo | Parametros | Contexto | STR (IIIT5K) | Licencia |
|---|---|---|---|---|
| LLaVA-NeXT-Mistral-7B-STR | 7B (LLM) | no disponible | 88,07 (word acc.) | Apache-2.0 |
| Alternativas tipo VLM-OCR de 7B | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no estan verificados (`verified: false`); deben tomarse con cautela.
- Rendimiento muy bajo en SVHN (31,98 % de precision de palabra) y moderado en COCO-Text-V2 (51,54 %), lo que limita su uso en texto en escenas muy desordenadas o de baja calidad.
- Caida notable en texto multi-orientado (53,54 %) y artistico (62,44 %), lo que restringe su aplicacion en escenas complejas.
- Los datos de entrenamiento no se revelan ("undisclosed"), lo que impide evaluar sesgos, composicion del dataset y riesgos de memorizacion.
- Riesgo de alucinacion inherente a los modelos generativos: puede producir transcripciones plausibles pero incorrectas en imagenes ambiguas.
- Idiomas soportados no declarados; no se puede confirmar cobertura multilingue.
- Licencia Apache-2.0 permite uso comercial de codigo y pesos, pero la procedencia de los datos de entrenamiento queda sin aclarar.
- No se documentan requisitos de hardware, cuantizaciones ni opciones de despliegue, lo que dificulta su puesta en produccion.
- Modelo con muy poca adopcion (88 descargas, 0 likes) y libreria propia (`tysirai`), lo que implica menor soporte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/LLaVA-NeXT-Mistral-7B-STR
- Leaderboard de resultados STR: https://huggingface.co/datasets/tysirai/STR-Leaderboard-results/tree/2026.6
- Dataset IIIT5K-STR: https://huggingface.co/datasets/tysirai/IIIT5K-STR
- Dataset SVT-STR: https://huggingface.co/datasets/tysirai/SVT-STR
- Dataset IC03-STR: https://huggingface.co/datasets/tysirai/IC03-STR
- Dataset IC13-STR: https://huggingface.co/datasets/tysirai/IC13-STR
- Dataset IC15-STR: https://huggingface.co/datasets/tysirai/IC15-STR
- Dataset SVTP-STR: https://huggingface.co/datasets/tysirai/SVTP-STR
- Dataset CUTE80-STR: https://huggingface.co/datasets/tysirai/CUTE80-STR
- Dataset SVHN-STR: https://huggingface.co/datasets/tysirai/SVHN-STR
- Dataset COCO-Text-V2-STR: https://huggingface.co/datasets/tysirai/COCO-Text-V2-STR
- Dataset TextZoom-STR: https://huggingface.co/datasets/tysirai/TextZoom-STR
- Dataset Union14M-L-STR: https://huggingface.co/datasets/tysirai/Union14M-L-STR
