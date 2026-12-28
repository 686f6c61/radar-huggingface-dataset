# sudoingx/DeepSeek-V4.1-Flash-1214-EXL3-2.6bpw-1xSpark

## Resumen

DeepSeek-V4.1-Flash-1214-EXL3-2.6bpw-1xSpark es una cuantización EXL3 a 2,6 bits por peso (bpw) del modelo MoE DeepSeek-V4.1-Flash-1214 (1214 corresponde a la fecha de revisión del checkpoint, según la nomenclatura del autor), publicada por el usuario sudoingx. El objetivo es servir el modelo completo, con sus 384 expertos enrutados por capa y sin poda, en una única NVIDIA DGX Spark (GB10, 128 GB de memoria unificada), mediante offloading de expertos a SSD.

El paquete pesa 189,7 GB en el repositorio (176 GB de expertos enrutados, más escalas, drafter, lineales densas y tensores oficiales), lo que excede la memoria de una Spark. Por eso la configuración de servicio mantiene en memoria los 80 GiB de expertos más usados y lee del NVMe interno el resto según los necesita cada token. Es una build de empaquetado y cuantización, no un modelo entrenado desde cero: hereda arquitectura, tokenizador, torre de visión y licencia del checkpoint base.

Su relevancia es práctica: según los datos del autor, iguala en calidad a las builds para dos Sparks (KLD de 0,0220 frente a 0,0216 a 2,9 bpw) y mejora casi cinco veces la KLD de la build previa para una sola Spark a 1,55 bpw (0,1057), manteniendo una ventana de 262.144 tokens y capacidades de visión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con 40 capas y 384 expertos enrutados por capa; incluye torre de visión, tablas Engram y drafter DSpark (MTP) |
| Parametros totales | No disponible de forma explícita (15.360 expertos enrutados totales, 384 por capa en 40 capas) |
| Parametros activos | No disponible |
| Longitud de contexto | 262.144 tokens (validada con needle-in-a-haystack a 8K, 32K, 128K y 256K) |
| Tipos de cuantizacion | EXL3 (trellis) a 2,59 bpw en expertos enrutados (K2: 8.892, K3: 3.898, K4: 2.547, K5: 23); lineales densas K5/K4; cabeza K5; drafter en K5/K3/K4 |
| Idiomas soportados | No disponibles |
| Licencia | MIT (licencia DeepSeek, sin cambios) |
| Formato de pesos | safetensors (lineales densas, escalas, cabeza, drafter y tensores oficiales) más ficheros binarios `experts-LXX.bin` por capa para los expertos enrutados |

## Arquitectura y entrenamiento

El modelo base es un MoE de DeepSeek con 40 capas y 384 expertos enrutados por capa, e incorpora además una torre de visión, tablas Engram (memoria externa por lookup) y un drafter DSpark etiquetado como MTP, lo que sugiere decodificación especulativa o multi-token en la inferencia. Esta build no reentrena nada: reutiliza la codificación EXL3 de la build v2.1 para lineales densas (K5, `wq_b` K4), cabeza (K5) y drafter (dense K5, expertos K3, cabeza propia K4), así como los tensores oficiales sin tocar (3,0 GB), los tokenizadores y la plantilla de chat.

La innovación está en la asignación por experto. `onebox_allocate.py` elige para cada uno de los 15.360 expertos entre la codificación original de v2.1 o una nueva encode a 2 bits con la calibración de v2.1, ponderando el coste de cuantización (sensibilidad por experto) contra los bytes de SSD leídos por token para un pool de 80 GiB. El resultado son tensores EXL3 trellis de 2, 3, 4 o 5 bits (media de 2,59 bpw), empaquetados por capa en ficheros `experts-LXX.bin` que el servidor lee del SSD; las escalas pequeños (`suh`, `svh`, `mul1`) residen en memoria. La caché tiene una vida media de 64 tokens y una cola de lectura propia. No se indica el número de tokens de entrenamiento ni el dataset del base.

## Capacidades

- Generación de texto y razonamiento en modo "effort high" (el autor valida 12/12 pruebas en la tarea Floating Tree de construcción de agentes en un único intento).
- Generación de código: HumanEval+ 98,8 base / 93,3 plus, por encima de los valores nativos indicados (97,6 / 92,1).
- Seguimiento de instrucciones: IFEval 84,0% estricto / 87,5% laxo en las primeras 200 muestras (nativo 83,5 / 86,5).
- Visión: VQA-RAD 64,1% global, 81,3% sí/no, 42,5% abierto, prácticamente igual al nativo (64,5 / 82,1 / 42,5).
- Contexto largo real de 262.144 tokens con recuperación 3/3 a todas las profundidades probadas (8K a 256K).
- Decodificación especulativa mediante el drafter DSpark incluido (cabeza de confianza en el servicio de 1x Spark).
- Razonamiento en modo agente con múltiples pasos y herramientas (el modo de servicio soporta tool calling por herencia del base; la model card no lo detalla).
- Multilingüismo: no disponible (los idiomas del base no se detallan en la información proporcionada).

## Casos de uso

- Asistente de código en local: con HumanEval+ de 98,8 base y 262.144 tokens de contexto, puede cargar repositorios completos y generar parches en un entorno sin conexión sobre una sola Spark.
- Agente autónomo multi-paso: superó 12/12 pruebas en Floating Tree en una sola pasada, lo que lo hace apto para pipelines de agentes con ejecución sostenida (coste de 165,5 min en esta build frente a 56 min en dos Sparks).
- Analítica de documentos largos y contratos: la recuperación completa en needles de 8K a 256K permite resumir y consultar expedientes extensos sin fragmentar.
- Triaje médico y diagnóstico asistido por imagen: VQA-RAD 81,3% en preguntas cerradas lo habilita para clasificación y preguntas guiadas sobre radiografías, con revisión humana obligatoria.
- Atención al cliente o copilotos de chat internos: con 22,4 tok/s en chats, es suficiente para interacción conversacional en un servidor dedicado, aunque no para alto volumen.
- Investigación reproducible en cuantización: diseño de evals sobre calidad de bits por experto, comparación de KLD frente a nativo y estudio del offloading a SSD como técnica de servicio.
- Prototipos con visión y texto en una sola máquina de 128 GB: integración de OCR, descripción de imágenes y razonamiento posterior en un mismo flujo.

## Benchmarks y rendimiento

| Métrica | Esta build (1x Spark) | v2.1 (2x Spark) | Build publicada 1,55 bpw (1x Spark) |
|---|---|---|---|
| KLD vs nativo / top-1, panel propio | 0,0220 / 95,63% | 0,0158 / 96,25% | 0,1057 / 90,27% |
| KLD / top-1, panel nativo-1214 | 0,0234 / 95,78% | 0,0168 / 96,46% | 0,1069 / 90,67% |
| KLD / top-1, panel IFEval-reply | 0,1069 / 91,30% | 0,0726 / 92,85% | 0,3697 / 83,05% |
| Floating Tree (agente, one shot) | 12/12, 165,5 min | 12/12, 56 min | 0/12, bucle de repetición a 2h20m |
| HumanEval+ base / plus | 98,8 / 93,3 | 97,0 / 91,5 | 97,0 / 93,3 |
| IFEval (200 primeras), estricto / laxo | 84,0% / 87,5% | no disponible | 86,5% / 89,0% |
| VQA-RAD (451), global / sí-no / abierto | 64,1% / 81,3% / 42,5% | 64,5% (global) | 41,9% / 57,0% / 23,0% |
| Decodificación, mediana tok/s (84 prompts) | 28,8 (código 31,5; chat 22,4; matemáticas 39,4) | no disponible | 55,2 |
| Contexto (needles 8K/32K/128K/256K) | 3/3 en toda profundidad, 262.144; 26,7-27,6 tok/s a toda profundidad | 262.144 | 3/3 hasta 128K; HTTP 500 a 256K |

La build 1,55 bpw es 1,9 veces más rápida por prompt porque mantiene todos los expertos en memoria y descarta en ejecución los de bajo peso (`EXPERT_TOPP=0.85`). Esta build decodifica al ritmo de las lecturas de SSD: unos 154 MB por token generado (dos tercios en fallos de caché, un tercio en prefetch), con las esperas de fallo alrededor del 28% del tiempo de decodificación.

## Requisitos de hardware

- VRAM/memoria: 128 GB unificados de una DGX Spark (GB10); pool de expertos en memoria de 80 GiB, con el resto leído desde el NVMe interno.
- Almacenamiento: 189,7 GB del repositorio más 203,0 GB de los dos shards Engram oficiales, descargados aparte; los expertos se leen desde disco durante el servicio.
- GPU: diseñado específicamente para una DGX Spark; las builds de dos Sparks v2.1/v2.8 son las alternativas si se dispone de más memoria. No se indican resultados en A100, H100 o RTX 4090.
- GPU de consumo: no cabe en tarjetas consumer; el requisito de 80 GiB de memoria y las lecturas de SSD lo fijan a GB10. Se desconoce si un pipeline con offload total en una GPU de 24 GB funcionaría (el sistema de servicio no está documentado para ese caso).
- Despliegue: imagen v7 del repositorio GitHub `dgx-spark-deepseek-v41`, con vLLM; requisitos de launcher: ssh sin contraseña y `sudo -n` para vaciar page cache. No se menciona soporte de llama.cpp, Ollama ni TGI.
- Rendimiento medido: 28,8 tok/s de mediana en decodificación (22,4 en chat, 31,5 en código, 39,4 en matemáticas); 26,7-27,6 tok/s a toda profundidad de contexto; 154 MB/token de lectura de SSD.

## Comparativa con modelos similares

| Modelo | Parametros / cuantización | Contexto | Rendimiento / calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Esta build (2,59 bpw, 1x Spark) | MoE 1214 completo, 80 GiB en memoria + SSD | 262.144 | KLD 0,0220; HumanEval+ 98,8/93,3; 28,8 tok/s | MIT | Hugging Face, repo 189,7 GB |
| v2.1 EXL3 2,8 bpw (2x Spark) | Mismo MoE, sin offload | 262.144 | KLD 0,0158; HumanEval+ 97,0/91,5; 56 min Floating Tree | MIT | `sudoingx/DeepSeek-V4.1-Flash-1214-EXL3-2.8bpw` |
| Build publicada 1,55 bpw (1x Spark) | Mismo MoE, todos los expertos en memoria | 262.144 (fallo HTTP 500 a 256K) | KLD 0,1057; HumanEval+ 97,0/93,3; 55,2 tok/s; 0/12 en Floating Tree | MIT | Referenciada en la model card, sin URL directa |
| DeepSeek-V4.1-Flash-1214 nativo | Sin cuantizar, checkpoint original | 262.144 (según base) | HumanEval+ 97,6/92,1; IFEval 83,5/86,5; VQA-RAD 64,5 | MIT | `deepseek-ai/DeepSeek-V4.1-Flash-1214` |

## Limitaciones y advertencias

- La calidad cae en respuestas IFEval-reply: KLD 0,1069 y top-1 91,30%, frente a 0,0726/92,85% de la build de dos Sparks, por la cuantización a 2 bits de parte de los expertos.
- Latencia dependiente del SSD: un tercio y más del rendimiento depende de la velocidad del NVMe interno, y el 28% del tiempo de decodificación se consume esperando lecturas fallidas.
- No es un modelo nuevo: hereda los sesgos, el riesgo de alucinación y los límites idiomáticos de DeepSeek-V4.1-Flash-1214, no documentados en la information disponible.
- Requiere DeepSeek MIT license, permisiva para uso comercial, pero la licencia MIT no cubre sesgos ni errores del modelo; es un checkpoint cuantizado de terceros, no oficial.
- El proceso de servicio necesita privilegios `sudo -n` para vaciar page cache y acceso ssh sin contraseña, lo que introduce superficie de seguridad operativa.
- La cuantización K2 (8.892 de 15.360 expertos) es agresiva; en tareas de código y agentes prolongados las tasas observadas (HumanEval+ 98,8 / 93,3) son del propio autor, con panel propio y sin replicación independiente.
- Ventana efectiva de 262.144 tokens, pero la evaluación de needles solo verifica recuperación puntual, no razonamiento sobre todo el contexto; en ese rango no hay datos de calidad con contexto saturado.
- Idiomas y parámetros totales/activos no documentados; no apto para evaluaciones donde esos datos sean requisito.
- Publicado el 28 de diciembre de 2026 con 0 descargas y 0 likes; no hay validación de la comunidad ni resultados reproducidos por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/sudoingx/DeepSeek-V4.1-Flash-1214-EXL3-2.6bpw-1xSpark
- Build de dos Sparks v2.1: https://huggingface.co/sudoingx/DeepSeek-V4.1-Flash-1214-EXL3-2.8bpw
- Repositorio de servicio: https://github.com/sudoingX/dgx-spark-deepseek-v41
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Instrucciones de servicio 1x Spark: https://github.com/sudoingX/dgx-spark-deepseek-v41#one-dgx-spark
