# netprojects/gemma-4-31B-it-LayerFit-TCQ-MLX-2.5bit

## Resumen
`netprojects/gemma-4-31B-it-LayerFit-TCQ-MLX-2.5bit` es una build cuantizada a 2,5 bits del modelo denso `google/gemma-4-31B-it` (31B parámetros, desarrollado por Google DeepMind), preparada por el usuario `netprojects` para ejecutarse en Apple Silicon mediante la librería MLX. El modelo base es multimodal entrada (texto e imagen) y salida (texto), y está orientado a generación de texto, código y razonamiento, con soporte de tool calling.

La cuantización emplea la técnica TCQ (trellis-coded quantization) de LayerFit, que codifica pesos conjuntamente a lo largo de un trellis en lugar de uno a uno, y posteriormente ajusta las escalas contra las respuestas del modelo BF16 original. El resultado es un paquete de 11,1 GB de descarga (10,0 GB para el modelo de texto, 9,3 GiB) que conserva el 90,2% de coincidencia en el siguiente token sobre las propias respuestas del modelo original y un KL de 0,216 frente al BF16, con un consumo máximo medido de 13,3 GB.

Su relevancia actual radica en que permite ejecutar un modelo de 31B multimodal en portátiles Mac con memoria unificada, manteniendo activas la entrada de imagen y las llamadas a herramientas, algo que las cuantizaciones de 2,5 bits más agresivas suelen degradar.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Gemma 4), multimodal texto+imagen |
| Parametros totales | 31B (modelo base); no disponible el desglose por componente |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | 2,5 bits/peso con LayerFit TCQ (trellis-coded quantization); existen builds hermanas de 3 y 4 bits y de 2,5 bits LayerFit estándar |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | safetensors (biblioteca mlx, con código personalizado `gemma_trellis.py`) |

## Arquitectura y entrenamiento
El modelo base es un transformer denso multimodal de 31B parámetros de Google DeepMind, capaz de procesar entradas de texto e imagen y generar texto; la card describe que está pensado para generación de texto, programación y razonamiento. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO sobre el modelo base.

La capa de cuantización es la aportación propia de esta build. LayerFit TCQ codifica los pesos de cada capa de lenguaje de forma conjunta a lo largo de un trellis a 2,5 bits por peso y, a continuación, hace un ajuste fino de las escalas contra las respuestas del modelo original. Los pesos se derivaron de la revisión `842da379` de los pesos de Google. El repositorio incluye un decodificador personalizado (`gemma_trellis.py`), lo que exige cargar el modelo con `trust_remote_code=True` en MLX-VLM u oMLX, o bien usar el paquete `mlx-tcq` del autor. La build actualizada el 29 de diciembre de 2026 sustituye a la del 22 de diciembre y es más fiel al original con el mismo tamaño.

## Capacidades
- Generación de texto conversacional y de propósito general.
- Entrada de imagen (pipeline `image-text-to-text`); el autor confirma que la entrada de imagen funciona en esta build.
- Soporte de tool calling / function calling.
- Razonamiento y resolución de problemas matemáticos (GSM8K evaluado con decodificación greedy).
- Generación de código (hay comprobaciones con prompts de código).
- Modo de pensamiento (thinking mode): el autor remite a la model card original de Google para los ajustes de muestreo y el modo de razonamiento.
- Capacidad multilingüe: no disponible (los idiomas no están listados en la información proporcionada).

## Casos de uso
- Asistente local en portátiles Mac: con 11,1 GB de paquete y 11,7–15,1 GB de pico de memoria medidos, se puede servir un modelo de 31B en un MacBook Pro con memoria unificada, sin GPU discreta ni acceso a la nube, para tareas de chat y redacción en local.
- Generación de código en el editor o en scripts locales: la build mantiene calidad de codificación (comprobada con prompts de código) y tool calling, lo que permite integrarla en asistentes de código sobre MLX.
- Automatización de flujos con herramientas: el soporte de tool calling y la compatibilidad con servidor OpenAI (`mlx-tcq server` y `mlx_vlm server`) permiten exponer el modelo en `localhost:8000/v1` y conectarlo a clientes compatibles con la API de OpenAI.
- Análisis de documentos e imágenes en local: al admitir entrada de imagen y texto, puede describir o extraer información de capturas y documentos en entornos sin conectividad; conviene tener en cuenta que la fidelidad frente al BF16 cae más en documentos (73,7% de coincidencia de siguiente token) que en respuestas de chat.
- Evaluación de cuantizaciones: los datos publicados (KL, coincidencia de siguiente token, GSM8K y pico de memoria para las builds de 2,5, 3 y 4 bits) lo convierten en una referencia práctica para comparar estrategias de compresión en MLX.
- Prototipado de razonamiento matemático con jets reducidos de memoria: la build mantiene un resultado de 194/200 en GSM8K (200 preguntas, decodificación greedy), idéntico al de las builds de 3 y 4 bits, con menor consumo de memoria.
- Despliegue en un servidor local compatible con OpenAI: mediante `mlx-tcq server` o `mlx_vlm server --trust-remote-code`, para aplicaciones que ya hablan el protocolo OpenAI.

## Benchmarks y rendimiento
La model card publica métricas de fidelidad de cuantización medidas en diciembre de 2026 en un MacBook Pro M5 Max (128 GB) contra la versión BF16 de Google ejecutada en MLX. Las respuestas "own answers" son 4.955 tokens producidos por el BF16 para prompts de chat; "documents" son 16.409 posiciones de tokens de prosa, código y matemáticas existentes, ajenos a la construcción de la build.

| Build | Tamaño | Mismo siguiente token (respuestas) | KL (respuestas) | Mismo siguiente token (documentos) | KL (documentos) | GSM8K (200 preguntas) | Pico de memoria |
|---|---|---|---|---|---|---|---|
| 4-bit LayerFit TCQ | 16,6 GB | 96,5% | 0,026 | 85,3% | 0,234 | 194/200 | 18,7 GB |
| 3-bit LayerFit TCQ | 13,0 GB | 93,4% | 0,101 | 79,0% | 0,391 | 194/200 | 15,1 GB |
| 2,5-bit LayerFit TCQ (esta build) | 11,1 GB | 90,2% | 0,216 | 73,7% | 0,582 | 194/200 | 13,3 GB |
| 2,5-bit LayerFit (estándar) | 14,1 GB | 88,4% | 0,289 | 64,8% | 1,087 | 194/200 | 16,1 GB |

| Metrica adicional | Valor |
|---|---|
| QuantMark (herramienta pública del autor, 29/12/2026) | KL 0,186, fidelidad 83,0% sobre sus 210 filas públicas (resultado de comunidad, no verificado por QuantMark) |
| Velocidad en MacBook Pro M5 Max (128 GB) | 28–32 tokens/s de escritura; 400–640 tokens/s de lectura de prompt |
| Pico de memoria (M5 Max) | 11,7 GB con prompt de 64 tokens; 15,1 GB con prompt de 4.096 tokens |

Los KL de QuantMark no son comparables directamente con los de la tabla del autor porque parten de textos distintos.

## Requisitos de hardware
- Plataforma: exclusivamente Apple Silicon (Macs con MLX); requiere `mlx-tcq`, MLX-VLM >= 0.8.6 con `--trust-remote-code` u oMLX con Trust Remote Code activado. No hay formato GGUF ni soporte para GPU CUDA en esta build.
- Paquete y memoria: descarga de 11,1 GB (modelo de texto 10,0 GB / 9,3 GiB); pico de memoria medido de 13,3 GB en las pruebas comparativas, 11,7 GB con prompt de 64 tokens y 15,1 GB con prompt de 4.096 tokens.
- GPU: mide un MacBook Pro M5 Max con 128 GB de memoria unificada. No se publican mediciones en otros chips; el tamaño del paquete sugiere que el límite práctico es la memoria unificada disponible frente a los ~13–16 GB de pico.
- Latencia y throughput: 28–32 tokens/s de generación y 400–640 tokens/s de procesado de prompt en el M5 Max citado, con decodificación greedy para GSM8K y con el ajuste de muestreo por defecto en el resto.
- Backends de despliegue: `mlx-tcq generate` / `mlx-tcq server` (servidor compatible con OpenAI, puerto 8000), y `python -m mlx_vlm server --trust-remote-code`. Para LM Studio, el autor recomienda su build de 2,5 bits LayerFit estándar (14,1 GB), no la TCQ.

## Comparativa con modelos similares
| Modelo | Tamaño de descarga | Fidelidad (mismo siguiente token, respuestas) | KL (respuestas) | Documentos (mismo siguiente token) | GSM8K | Pico de memoria | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|---|
| netprojects gemma-4-31B-it LayerFit TCQ MLX 2.5-bit (esta build) | 11,1 GB | 90,2% | 0,216 | 73,7% | 194/200 | 13,3 GB | apache-2.0 | MLX / mlx-tcq / MLX-VLM / oMLX |
| netprojects gemma-4-31B-it LayerFit MLX 2.5-bit | 14,1 GB | 88,4% | 0,289 | 64,8% | 194/200 | 16,1 GB | apache-2.0 | Cualquier app MLX compatible con Gemma 4, incluido LM Studio |
| netprojects gemma-4-31B-it LayerFit TCQ MLX 3-bit | 13,0 GB | 93,4% | 0,101 | 79,0% | 194/200 | 15,1 GB | apache-2.0 | MLX / mlx-tcq |
| netprojects gemma-4-31B-it LayerFit TCQ MLX 4-bit | 16,6 GB | 96,5% | 0,026 | 85,3% | 194/200 | 18,7 GB | apache-2.0 | MLX / mlx-tcq |
| google/gemma-4-31B-it (base BF16) | no disponible en la informacion | referencia | 0 (referencia) | referencia | no disponible | no disponible | apache-2.0 / licencia Gemma 4 | MLX-VLM, servidores CUDA y otros |

Las cuatro builds del autor mantienen el mismo acierto en GSM8K (194/200); la diferencia está en el tamaño, la fidelidad de tokens y el KL. La build TCQ de 2,5 bits es 3 GB más pequeña que la LayerFit estándar de 2,5 bits y es más fiel en ambos conjuntos de prueba.

## Limitaciones y advertencias
- Requiere `trust_remote_code=True` en MLX-VLM u oMLX para cargar el decodificador personalizado `gemma_trellis.py` del repositorio; sin confiar en código remoto, no carga en esas aplicaciones. Para LM Studio hay que usar la build LayerFit de 2,5 bits, no esta.
- Fidelidad desigual: la desviación frente al BF16 es sustancialmente mayor en documentos (KL 0,582; 73,7% de coincidencia de siguiente token) que en las propias respuestas del modelo (KL 0,216; 90,2%). Para tareas que dependan de reproducir texto de referencia —extracción, traducción literal, copia de fragmentos— conviene usar la build de 3 o 4 bits.
- Solo Apple Silicon: no hay pesos en GGUF ni ruta de ejecución en GPU CUDA; no se pueden usar en servidores NVIDIA, vLLM ni TGI.
- La licencia declarada es apache-2.0, pero la propia cabecera enlaza a la licencia de Gemma 4 de Google (`ai.google.dev/gemma/docs/gemma_4_license`): es necesario revisar los términos de uso de Gemma antes de un despliegue comercial.
- No se han publicado métricas de benchmarks del modelo base en esta información; los GSM8K y KL citados son medidas de fidelidad frente al BF16, no puntuaciones absolutas del modelo. Para los benchmarks publicados de Gemma 4 31B el autor remite a la model card original.
- Riesgo de alucinación y sesgos: no se documentan en la información disponible; son heredados del modelo base.
- No se detallan los idiomas soportados ni la longitud de contexto de la build.
- El resultado de QuantMark es de comunidad y no está verificado por QuantMark; su KL (0,186) no es directamente comparable con las métricas de la tabla del autor por partir de textos distintos.
- Las medidas de velocidad y memoria proceden de un único MacBook Pro M5 Max (128 GB); en chips con menos memoria unificada el pico de 13–16 GB puede impedir la ejecución o forzar swap.

## Enlaces
- Modelo: https://huggingface.co/netprojects/gemma-4-31B-it-LayerFit-TCQ-MLX-2.5bit
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Build hermana LayerFit TCQ 4-bit: https://huggingface.co/netprojects/gemma-4-31B-it-LayerFit-TCQ-MLX-4bit
- Build hermana LayerFit TCQ 3-bit: https://huggingface.co/netprojects/gemma-4-31B-it-LayerFit-TCQ-MLX-3bit
- Build hermana LayerFit 2.5-bit (estándar): https://huggingface.co/netprojects/gemma-4-31B-it-LayerFit-MLX-2.5bit
- Explicación de LayerFit TCQ: https://github.com/internet-projects/layerfit#layerfit-tcq-175-to-4-bits
- Paquete mlx-tcq: https://github.com/internet-projects/mlx-tcq
- oMLX: https://github.com/jundot/omlx
- QuantMark (modelo Gemma 4 31B): https://kindlingai.github.io/quantmark/models/gemma4-31b/
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
