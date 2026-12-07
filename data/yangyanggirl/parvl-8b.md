# YangYangGirl/ParVL-8B

## Resumen

ParVL-8B es un checkpoint multimodal de tipo vision-language de 8.580 millones de parámetros publicado por el desarrollador YangYangGirl, derivado por ajuste fino supervisado (SFT) del modelo base OpenGVLab/InternVL3_5-8B-Pretrained. Forma parte del trabajo *ParVL: Parallel Scaling and Expandable Compute Allocation for Multimodal LLMs*, que propone reutilizar un único backbone InternVL3.5 compartido entre dos ramas de visión y dos ramas de lenguaje, diferenciando los flujos mediante prefijos KV específicos por rama y agregando sus salidas con MLPs aprendidos a nivel de token.

El modelo resuelve el problema de escalar la capacidad de cómputo de un MLLM sin multiplicar los parámetros del backbone: al compartir pesos entre ramas, el coste paramétrico se mantiene en los 8B del InternVL3.5 original, mientras que el coste de activaciones y caché KV aumenta por la inferencia multi-rama. Esto lo hace relevante para quienes investigan asignación dinámica de cómputo en modelos multimodales y quieren experimentar con arquitecturas de escalado paralelo sobre una base consolidada como InternVL3.5.

El paquete se distribuye como checkpoint BF16 completo (no como adaptador), en cuatro shards SafeTensors de 17.161.109.664 bytes totales, con licencia Apache-2.0 y soporte declarado de inglés y chino. El checkpoint corresponde al paso 7000 del entrenamiento (época 0,7801) y se evaluó con VLMEvalKit bajo un protocolo de nueve benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con backbone InternVL3.5 compartido y ramas paralelas (2 de visión, 2 de lenguaje) |
| Parametros totales | 8.580.500.484 |
| Parametros activos | No aplica (no es MoE; el backbone se comparte entre ramas) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el paquete se publica en BF16; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | SafeTensors (BF16, 873 tensores, cuatro shards indexados) |

## Arquitectura y entrenamiento

ParVL-8B se construye sobre el backbone de InternVL3.5-8B-Pretrained, que a su vez incorpora componentes Qwen3. La innovación del trabajo ParVL consiste en reutilizar ese backbone único para instanciar dos ramas de visión y dos ramas de lenguaje en paralelo (configuración 2:2). Cada rama se diferencia mediante un prefijo KV específico con longitudes de 96 tokens para visión y 48 para lenguaje, y las salidas de las ramas se agregan con MLPs aprendidos a nivel de token. Este esquema permite aumentar el cómputo efectivo en inferencia sin duplicar los parámetros del modelo base.

El entrenamiento consistió en un ajuste fino supervisado de parámetros completos durante una época, sobre una submuestra de 1/20 de la colección SFT de InternVL3.5 (aproximadamente 13.000 millones de tokens y 4,6 millones de instancias). El checkpoint publicado corresponde al paso 7000 (época 0,7801) y se entrenó con DeepSpeed ZeRO-1. No se documenta en la información disponible el uso de RLHF, DPO ni otras fases de alineación posteriores al SFT, ni la composición detallada del dataset más allá de la submuestra indicada.

## Capacidades

- Generación de texto e imagen-a-texto conversacional, con pipeline declarado `image-text-to-text`.
- Comprensión de imágenes y razonamiento visual, incluyendo tareas de matemáticas visuales (MathVista, MathVision, LogicVista, WeMath) y OCR/documentos (ChartQA, TextVQA, DocVQA, OCRBench).
- Extracción de características (`feature-extraction`) gracias al backbone multimodal.
- Soporte multilingüe limitado a inglés y chino.
- Capacidad de razonamiento multi-paso sobre entradas visuales y textuales, derivada de las ramas paralelas de cómputo.
- No se documenta en la información disponible soporte explícito de tool calling, function calling ni modo thinking.

## Casos de uso

- Análisis de documentos escaneados: el modelo obtiene 93,2 en DocVQA y 83,4 en OCRBench, por lo que es adecuado para extraer y razonar sobre texto en facturas, formularios e informes escaneados en inglés o chino.
- Interpretación de gráficos y tablas: con 84,7 en ChartQA, puede emplearse para responder preguntas sobre visualizaciones de datos en paneles de análisis o informes financieros.
- Asistencia en tareas de razonamiento matemático visual: sus resultados en MathVista (64,4) permiten usarlo como apoyo en tutoría o verificación de problemas con figuras geométricas y diagramas.
- Investigación en asignación dinámica de cómputo: al ser un checkpoint de un trabajo sobre escalado paralelo, sirve como base para experimentos de ablación de ramas, prefijos KV y agregación token-wise.
- Extracción de características multimodales: el tag `feature-extraction` permite usar los embeddings del modelo en pipelines de búsqueda o clustering de imágenes con texto asociado.
- Prototipado de asistentes conversacionales con imagen: el script `scripts/chat.py` del repositorio permite desplegar rápidamente un chat imagen-pregunta para demos internas.
- Evaluación comparativa de MLLMs: al estar evaluado con VLMEvalKit bajo un protocolo de nueve benchmarks, es útil como referencia en estudios comparativos de modelos de 8B.

## Benchmarks y rendimiento

Resultados publicados en la model card, obtenidos con VLMEvalKit bajo el protocolo de nueve benchmarks del paper:

| Benchmark | ParVL-8B |
|---|---:|
| MMMU | 57,8 |
| MathVista | 64,4 |
| MathVision | 26,6 |
| LogicVista | 41,6 |
| WeMath | 35,2 |
| ChartQA | 84,7 |
| TextVQA | 80,3 |
| DocVQA | 93,2 |
| OCRBench | 83,4 |
| General (media) | 57,8 |
| Math (media) | 42,0 |
| OCR (media) | 85,4 |
| All (media de los nueve) | 63,0 |

No se han publicado en la información disponible resultados comparativos directos frente a otros modelos en estos mismos benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 17 GB solo para pesos, más activaciones y caché KV; la inferencia multi-rama incrementa el uso de memoria de activaciones y caché KV aunque los parámetros se compartan.
- El autor advierte explícitamente de que el paquete de 8B necesita bastante más memoria de host y GPU que los modelos más pequeños de la familia.
- GPU recomendadas: no se especifican modelos concretos; por tamaño en BF16, una A100 de 40 GB o H100 son opciones razonables, y en consumer GPU conviene cuantizar (no se publican cuantizaciones oficiales).
- Despliegue: el repositorio de referencia usa PyTorch 2.6 y Transformers 4.55.0, con FlashAttention opcional. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---:|---|---|---|
| ParVL-8B | 8.580.500.484 | No disponible | Apache-2.0 | Hugging Face (YangYangGirl/ParVL-8B) |
| InternVL3.5-8B-Pretrained (base) | ~8B | No disponible en esta ficha | No disponible en esta ficha | Hugging Face (OpenGVLab) |

No se dispone en la información proporcionada de datos de rendimiento de modelos alternativos bajo el mismo protocolo, por lo que no es posible establecer una comparativa cuantitativa fiable más allá de la relación con el modelo base.

## Limitaciones y advertencias

- El modelo puede alucinar y heredar sesgos del modelo base InternVL3.5 y de los datos de SFT.
- Puede producir respuestas inseguras o incorrectas; no ha sido validado para toma de decisiones de alto riesgo.
- La inferencia multi-rama aumenta el cómputo y la memoria de activaciones y caché KV, aunque los parámetros del backbone se compartan.
- Los resultados de benchmarks son específicos del protocolo de evaluación reportado y no son directamente extrapolables a otros entornos.
- Idiomas soportados limitados a inglés y chino; no se declara soporte de castellano.
- Licencia Apache-2.0, que permite uso comercial, pero el modelo deriva de InternVL3.5 e incluye componentes Qwen3, por lo que conviene revisar el archivo LICENSE y las obligaciones de atribución.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica escasa validación por parte de la comunidad.
- No se documentan cuantizaciones oficiales, lo que limita el despliegue en hardware de consumo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YangYangGirl/ParVL-8B
- Modelo base: https://huggingface.co/OpenGVLab/InternVL3_5-8B-Pretrained
- Repositorio del proyecto ParVL: https://github.com/YangYangGirl/ParVL
- Logs de entrenamiento del checkpoint: https://github.com/YangYangGirl/ParVL/tree/main/training_logs/ParVL-8B/
- VLMEvalKit: https://github.com/open-compass/VLMEvalKit
