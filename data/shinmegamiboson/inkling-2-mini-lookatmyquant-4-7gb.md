# shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-4.7GB

## Resumen

Inkling-2-Mini-LookAtMyQuant-4.7GB es una compilación cuantizada del modelo base `thinkingmachines/Inkling-2-Mini`, un transformer de tipo mezcla de expertos (MoE) con 26.400 millones de parámetros totales y 5.400 millones activos. La cuantización la ha realizado el autor `shinmegamiboson` mediante la herramienta LookAtMyQuant, que comprime los 18,89 GB de pesos nativos en texto a 4,72 GB, es decir, una ratio de compresión de 4,0× y 1,45 bits por parámetro de texto. El paquete resultante está empaquetado para los runtimes Apple Silicon MLX y NVIDIA CUDA.

El objetivo del artefacto es claro: hacer que un modelo de 26B parámetros quepa en dispositivos con memoria muy limitada, incluyendo un iPhone con techo Jetsam de 5,99 GiB, manteniendo un rendimiento razonable en tareas de razonamiento matemático y generación de código. Según la model card, esta compilación alcanza un 94,5 % en GSM8K (189/200) y un 78,0 % estricto en HumanEval (128/164) cuando se aplica un límite de 960 tokens de razonamiento, frente al 90,5 % y 67,1 % sin ese límite.

La relevancia actual del modelo reside en su enfoque de despliegue en el extremo: cuantización agresiva a 1,45 bpp, decodificación especulativa con un drafter de 179 MB y gestión de caché KV en dos niveles para contextos de hasta 500.000 tokens en GPUs de 16 GB. Es un ejemplo de ingeniería de compresión orientada a producción en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) |
| Parametros totales | 26.400 millones |
| Parametros activos | 5.400 millones |
| Longitud de contexto | 32.768 tokens por defecto en `lamq serve`; hasta 500.000 tokens con `--global-kv k2v1` en GPUs de 16 GB |
| Tipos de cuantizacion | 1,45 bits por parámetro de texto (compilación LookAtMyQuant); caché KV en 16 bits, o en dos niveles k2v1 (2 bits clave / 1 bit valor en GPU + 8 bits en RAM host) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos empaquetados para el runtime LookAtMyQuant (MLX y CUDA); no se indica safetensors ni GGUF |
| Tamano del repo | 13,9 GB |
| Tamano de pesos de texto | 4,72 GB (4,35 GiB activos, 5,35 GiB pico de decodificación) |
| Drafter | 179 MB, 4 bits, DSpark |
| Fecha de creacion | 22 de noviembre de 2026 |
| Ultima actualizacion | 6 de diciembre de 2026 |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura de mezcla de expertos: 26.400 millones de parámetros totales de los que 5.400 millones se activan por token, lo que reduce el coste computacional por paso de decodificación. La model card no detalla la composición del dataset de entrenamiento, el número de tokens vistos ni si hubo fases de RLHF o DPO; esa información no está disponible en la documentación proporcionada.

La innovación técnica principal de esta compilación es el pipeline de cuantización LookAtMyQuant, que comprime los pesos de texto a 1,45 bpp manteniendo la estructura MoE. Sobre esa base se añade decodificación especulativa con un drafter DSpark de 4 bits (179 MB) que permite 3,27 tokens por comprobación, y un sistema de caché KV en dos niveles (`k2v1`) que combina una caché de 2 bits para claves y 1 bit para valores en memoria de GPU con una caché de 8 bits en RAM del host fijada. En Apple Silicon existe además la variante `k2v1_disk`, que derrama la caché de 8 bits a un archivo NVMe temporal para equipos de 16 a 24 GB. El modelo soporta etiquetas think para trazas de razonamiento, con un límite configurable mediante `--max-thinking-tokens`.

## Capacidades

- Generación de texto conversacional y razonamiento multi-paso con trazas de pensamiento (etiquetas think) y cierre controlado mediante `--max-thinking-tokens`.
- Razonamiento matemático: 94,5 % en GSM8K con límite de 960 tokens de razonamiento.
- Generación de código: 78,0 % estricto en HumanEval (86,3 % medio) con el mismo límite.
- Capacidades de visión: 4/4 en Vision VQA según la model card.
- Recuerdo en contexto largo: 16/16 en prueba de recall a 16k tokens.
- Soporte de decodificación especulativa con drafter DSpark para acelerar la generación.
- Despliegue como servidor HTTP con interfaz web mediante `lamq serve`.
- API de Python para streaming con control de tokens máximos y de razonamiento.
- Soporte de plantilla de chat y evaluación KL por clases de chat en 13 idiomas.
- No se documenta soporte explícito de tool calling ni de function calling en la información disponible.

## Casos de uso

- Razonamiento matemático en dispositivos móviles: el modelo cabe en un iPhone bajo el techo Jetsam de 5,99 GiB junto con el drafter, lo que permite resolver problemas aritméticos y algebraicos (por ejemplo, sistemas de ecuaciones lineales) sin conexión a la nube.
- Asistente de código en portátiles Apple Silicon: con 4,67 GB activos y 5,75 GB de pico en un M5 Max, se puede ejecutar un asistente de autocompletado y generación de funciones con 78 % estricto en HumanEval, adecuado para entornos de desarrollo locales.
- Servidor de inferencia en GPUs de consumo: `lamq serve` con `--device cuda` permite exponer el modelo como API HTTP en una GPU NVIDIA de 16 GB, con decodificación especulativa nativa vía PTX DSpark.
- Procesamiento de documentos largos: con `--global-kv k2v1` y `--context 131072` se pueden servir hasta 500.000 tokens en GPUs de 16 GB, útil para resumir o extraer información de contratos, informes o expedientes extensos.
- Análisis de imágenes con preguntas y respuestas: las capacidades de Vision VQA (4/4) permiten integrar el modelo en flujos de inspección visual o descripción de capturas en aplicaciones de campo.
- Prototipado de agentes conversacionales multi-turno: la ventana de 32.768 tokens por defecto y la caché KV comprimida facilitan mantener historiales largos en chatbots de atención al cliente o asistentes internos.
- Evaluación e investigación de cuantización: el artefacto sirve como referencia para estudiar el impacto de 1,45 bpp en calidad (KL de 0,1668 en 6 clases de chat) frente a compilaciones de mayor tamaño de la misma familia.

## Benchmarks y rendimiento

Resultados publicados en la model card, evaluados sobre los pesos empaquetados con `max_new_tokens = 1.536`, decodificación greedy y `reasoning_effort="none"`, sobre `openai/gsm8k` (`test[:200]`) y los 164 problemas ejecutables de `openai/openai_humaneval`. La columna "sin límite → con límite 960" indica la puntuación sin y con `--max-thinking-tokens 960`.

| Build | GB texto | bpp | KL bruto (en / 13 idiomas) | KL 6 clases | GSM8K (200) | HumanEval (164) |
|---|---:|---:|---:|---:|---:|---:|
| Original BF16 (profesor) | 18,89 | 5,80 | 0,0000 / 0,0000 | 0,0000 | 94,0 % → 94,5 % | 89,6 % → 97,0 % |
| 12,8 GB | 12,74 | 3,92 | 0,0084 / 0,0209 | 0,0465 | 94,5 % → 96,0 % | 90,9 % → 95,7 % |
| 11,2 GB | 11,16 | 3,43 | 0,0131 / 0,0315 | 0,0461 | 95,0 % → 97,5 % | 88,4 % → 95,1 % |
| 8,9 GB | 8,85 | 2,72 | 0,0278 / 0,0628 | 0,0530 | 95,0 % → 96,5 % | 84,8 % → 94,5 % |
| 5,4 GB | 5,38 | 1,65 | 0,0859 / 0,2659 | 0,1440 | 92,5 % → 93,5 % | 76,8 % → 85,4 % |
| **Esta build (4,7 GB)** | **4,72** | **1,45** | **0,1179 / 0,3731** | **0,1668** | **90,5 % → 94,5 %** | **67,1 % → 78,0 %** |
| 3,9 GB | 3,85 | 1,18 | 0,2189 / 0,6058 | 0,2329 | 86,5 % → 88,5 % | 59,2 % → 70,7 % |

Datos adicionales de la model card para esta build: 4/4 en Vision VQA, 16/16 en recall de contexto largo a 16k y KL medio de 0,1668 en 6 clases de chat con plantilla. En Apple M5 Max con el drafter de 179 MB: 1.497 tok/s en prefill con T=512, 68,3 tok/s en decodificación serial, 126,3 tok/s en decodificación con drafter para matemáticas y 100,3 tok/s para código (3,27 tokens por comprobación).

## Requisitos de hardware

- VRAM/RAM estimada: 4,35 GiB activos y 5,35 GiB de pico de decodificación con el drafter incluido; el repositorio completo ocupa 13,9 GB en disco.
- Apple Silicon: probado en un Apple M5 Max con MLX; requiere instalar el runtime `lookatmyquant`. Para caché `k2v1` se recomiendan Macs de 32 GB o más; para Macs de 16 a 24 GB existe `k2v1_disk` con derrame a NVMe.
- NVIDIA CUDA: soporta generación Triton y decodificación PTX DSpark nativa con `--drafter auto`. Con `--global-kv k2v1` se pueden servir hasta 500.000 tokens en GPUs de 16 GB; en ese caso debe omitirse el drafter porque la caché comprimida y offloaded corre en el motor Triton.
- Cabe en GPU de consumo: sí, en GPUs NVIDIA de 16 GB (por ejemplo, RTX 4080/4090 o A4000) y en Apple Silicon de gama alta; el objetivo declarado incluye el techo Jetsam de 5,99 GiB de un iPhone.
- Opciones de despliegue: runtime LookAtMyQuant (`lamq generate`, `lamq chat`, `lamq serve`), API de Python `runtime_mlx.Runtime` para MLX; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 1.497 tok/s de prefill (T=512), 68,3 tok/s seriales, 126,3 tok/s en matemáticas y 100,3 tok/s en código con drafter en M5 Max.

## Comparativa con modelos similares

Comparación dentro de la propia familia LookAtMyQuant, que comparte modelo base y solo difiere en la tasa de compresión. No se dispone de datos de modelos externos comparables en la información proporcionada.

| Build | GB texto | bpp | GSM8K (con límite 960) | HumanEval (con límite 960) | Licencia |
|---|---:|---:|---:|---:|---|
| Original BF16 | 18,89 | 5,80 | 94,5 % | 97,0 % | Apache 2.0 |
| 12,8 GB | 12,74 | 3,92 | 96,0 % | 95,7 % | Apache 2.0 |
| 8,9 GB | 8,85 | 2,72 | 96,5 % | 94,5 % | Apache 2.0 |
| 5,4 GB | 5,38 | 1,65 | 93,5 % | 85,4 % | Apache 2.0 |
| **4,7 GB (esta)** | **4,72** | **1,45** | **94,5 %** | **78,0 %** | Apache 2.0 |
| 3,9 GB | 3,85 | 1,18 | 88,5 % | 70,7 % | Apache 2.0 |

Frente al modelo base sin cuantizar, esta build pierde 0,9 puntos en GSM8K con límite y 9,0 puntos en HumanEval con límite, a cambio de reducir el peso de texto de 18,89 GB a 4,72 GB (4,0× de compresión).

## Limitaciones y advertencias

- Solo soporta inglés según la etiqueta de idioma; no se documenta cobertura multilingüe real pese a la evaluación KL en 13 idiomas.
- La cuantización a 1,45 bpp degrada la calidad: el KL bruto en 13 idiomas sube a 0,3731 frente a 0,0000 del original, y HumanEval cae del 97,0 % al 78,0 % con límite de razonamiento.
- El rendimiento en código depende críticamente del límite `--max-thinking-tokens 960`; sin él, HumanEval baja al 67,1 %.
- Riesgo de alucinación no cuantificado en la model card; no se publican evaluaciones de veracidad ni de sesgos.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el runtime LookAtMyQuant deben verificarse por separado; el runtime se instala desde un repositorio de GitHub del autor.
- Requiere el runtime propietario `lookatmyquant`; no hay pesos en safetensors ni GGUF estándar, lo que limita la portabilidad a otros motores de inferencia.
- En CUDA con `--global-kv k2v1` no se puede usar el drafter, porque la caché comprimida y offloaded corre en el motor Triton y el DSpark nativo usa caché KV de 32 bits sin comprimir.
- El contexto por defecto es de 32.768 tokens; ampliarlo a 500.000 requiere configuración explícita de caché y hardware con suficiente memoria.
- El repositorio ocupa 13,9 GB aunque los pesos de texto sean 4,72 GB, lo que debe tenerse en cuenta en el almacenamiento del dispositivo.
- No se documenta soporte de tool calling, function calling ni agentes multi-paso, por lo que no debe asumirse en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-4.7GB
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Drafter 4 bits: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-drafter
- Repositorio del runtime: https://github.com/ShinMegamiBoson/lookatmyquant
- Sitio de LookAtMyQuant: https://lookatmyquant.com/
- Build de 12,8 GB: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-12.8GB
- Build de 11,2 GB: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-11.2GB
- Build de 8,9 GB: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-8.9GB
- Build de 5,4 GB: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-5.4GB
- Build de 3,9 GB: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-3.9GB
