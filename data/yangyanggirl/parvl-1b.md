# YangYangGirl/ParVL-1B

## Resumen

ParVL-1B es un modelo multimodal de imagen-texto desarrollado por YangYangGirl como checkpoint canonico (`P_v=4, P_l=4`) del trabajo *ParVL: Parallel Scaling and Expandable Compute Allocation for Multimodal LLMs*. Se construye sobre el backbone de OpenGVLab/InternVL3_5-1B-Pretrained y aplica una estrategia de escalado paralelo: en lugar de aumentar la profundidad o el numero de parametros, replica el backbone compartido en cuatro ramas de vision y cuatro ramas de lenguaje, diferenciadas mediante prefijos KV especificos por rama y agregadas por MLPs aprendidos a nivel de token.

El modelo resuelve el problema de asignar computo de forma expandible en modelos multimodales: el backbone es unico (1.099.181.064 parametros reales en safetensors), pero la inferencia activa multiples flujos que incrementan la capacidad efectiva sin multiplicar los pesos almacenados. Esto lo hace relevante para investigacion sobre escalado eficiente en parametros y para experimentos de asignacion dinamica de computo en tareas de razonamiento visual.

Con 1B de parametros, licencia Apache-2.0 y soporte para ingles y chino, ParVL-1B se posiciona como un modelo pequeno de vision-lenguaje orientado a investigacion, con resultados publicados en nueve benchmarks bajo el protocolo VLMEvalKit. Su pipeline es `image-text-to-text` y requiere codigo personalizado (`custom_code`) para cargarse en Transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (InternVL3.5) con escalado paralelo: 4 ramas de vision y 4 de lenguaje sobre backbone compartido, agregacion por MLP token-wise |
| Parametros totales | 1.099.181.064 (backbone compartido; el checkpoint completo pesa 2.198.456.880 bytes en BF16) |
| Parametros activos | no aplica (no es MoE; el escalado es por ramas paralelas, no por expertos dispersos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint publicado en BF16; no se documentan variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (un unico archivo, 769 tensores en BF16) |

## Arquitectura y entrenamiento

ParVL-1B parte de InternVL3_5-1B-Pretrained e introduce un esquema de escalado paralelo: un mismo backbone se reutiliza en cuatro ramas de vision y cuatro de lenguaje. Cada rama se diferencia mediante prefijos KV especificos (longitud 96 para vision y 48 para lenguaje), de modo que los flujos paralelos no colisionan en el espacio de atencion. Las salidas de las ramas se agregan mediante MLPs aprendidos a nivel de token, lo que permite una asignacion de computo expandible sin duplicar los parametros del backbone. El checkpoint es un modelo completo en BF16, no un adaptador.

El entrenamiento consistio en un SFT de parametros completos de una epoca sobre una submuestra de 1/20 de la coleccion SFT de InternVL3.5, aproximadamente 13B tokens y 4.6M instancias. El checkpoint publicado corresponde al paso 7000 (epoca 0.7836). No se documentan fases de RLHF ni DPO en la informacion disponible. La innovacion tecnica principal es el escalado paralelo con prefijos KV por rama y agregacion token-wise, que incrementa la capacidad efectiva manteniendo un unico conjunto de pesos de backbone.

## Capacidades

- Generacion de texto e imagen-texto conversacional en ingles y chino.
- Razonamiento visual y matematico sobre imagenes: el modelo reporta resultados en MathVista, MathVision, LogicVista y WeMath.
- Comprension de documentos y OCR: evaluado en DocVQA, TextVQA, ChartQA y OCRBench.
- Respuesta a preguntas sobre graficos y tablas (ChartQA).
- Extraccion de texto en imagenes (OCRBench, TextVQA).
- Razonamiento multimodal general (MMMU).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades especiales (thinking mode, vision, audio): vision confirmada; thinking mode y audio no disponibles.

## Casos de uso

- Investigacion sobre escalado eficiente: el modelo sirve como referencia para estudiar como el escalado paralelo con ramas multiples afecta al rendimiento frente a aumentar parametros, gracias a sus checkpoints y logs de entrenamiento publicados.
- Extraccion de texto de documentos escaneados: con 77.0 en OCRBench y 82.7 en DocVQA, es adecuado para digitalizar facturas, formularios y documentos administrativos en ingles y chino.
- Analisis de graficos y tablas: su 72.1 en ChartQA permite responder preguntas sobre series de datos representadas visualmente, util en herramientas de business intelligence.
- Descripcion y respuesta sobre imagenes en aplicaciones de accesibilidad: el pipeline `image-text-to-text` permite generar descripciones y responder preguntas sobre el contenido visual en tiempo real.
- Asistencia educativa en matematicas visuales: con 48.0 en MathVista y 22.4 en MathVision, puede apoyar la resolucion guiada de problemas con figuras geometricas o diagramas.
- Prototipado de asistentes multimodales bilingues: al soportar ingles y chino con licencia Apache-2.0, es util para experimentos de producto en mercados de ambas lenguas sin coste de licencia.
- Evaluacion comparativa de metodos de agregacion: sus ramas paralelas y MLPs de agregacion permiten estudiar estrategias de fusion de flujos en arquitecturas multimodales.

## Benchmarks y rendimiento

Resultados publicados por el autor bajo el protocolo de nueve benchmarks con VLMEvalKit:

| Benchmark | Resultado |
|---|---:|
| MMMU | 39.0 |
| MathVista | 48.0 |
| MathVision | 22.4 |
| LogicVista | 29.3 |
| WeMath | 12.3 |
| ChartQA | 72.1 |
| TextVQA | 71.9 |
| DocVQA | 82.7 |
| OCRBench | 77.0 |
| General (media) | 39.0 |
| Math (media de 4) | 28.0 |
| OCR (media de 4) | 75.9 |
| All (media de 9) | 50.5 |

No se han publicado en la informacion disponible resultados comparativos directos frente a otros modelos en estos mismos benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 2,2 GB solo para pesos; el uso real es mayor por las activaciones y la cache KV de las cuatro ramas paralelas, que incrementan el consumo frente a un modelo de 1B convencional.
- GPU recomendadas: no disponible de forma explicita. Por tamano, una GPU consumer con 8-12 GB de VRAM (por ejemplo RTX 3060 12 GB, RTX 4070, RTX 4090) deberia poder alojar los pesos en BF16, aunque el pico de memoria por las ramas paralelas debe validarse empiricamente.
- Cabe en GPU consumer: probablemente si, en funcion de la longitud de contexto y el numero de imagenes; no confirmado por el autor.
- Opciones de despliegue: el autor proporciona `scripts/chat.py` en el repositorio GitHub y requiere Transformers 4.55.0 y PyTorch 2.6; FlashAttention es opcional. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor advierte que la inferencia multi-rama incrementa el computo y la memoria de activaciones y cache KV aunque los parametros del backbone se compartan.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ParVL-1B | 1,1B (backbone compartido, 4:4 ramas) | no disponible | Vision-lenguaje con escalado paralelo | Apache-2.0 | Hugging Face, codigo en GitHub |
| InternVL3_5-1B-Pretrained | 1B aprox. | no disponible | Vision-lenguaje base | no disponible en la informacion | Hugging Face (OpenGVLab) |
| Modelos de ~1B de vision-lenguaje de la misma categoria | no disponible | no disponible | Vision-lenguaje | no disponible | no disponible |

La comparativa cuantitativa con alternativas de la misma categoria no esta disponible en la informacion proporcionada; el unico punto de referencia directo es el modelo base InternVL3_5-1B-Pretrained, del que ParVL-1B deriva.

## Limitaciones y advertencias

- El autor reconoce riesgo de alucinacion y de heredar sesgos del modelo base y de los datos de SFT.
- Puede generar respuestas inseguras o incorrectas; no ha sido validado para toma de decisiones de alto riesgo.
- La inferencia multi-rama incrementa el computo y la memoria de activaciones y cache KV aunque los parametros del backbone se compartan, lo que eleva los requisitos frente a un 1B convencional.
- Los resultados de benchmarks son especificos del protocolo de evaluacion reportado y no necesariamente extrapolables a otros entornos.
- Soporte limitado a ingles y chino; no se documentan otros idiomas.
- Requiere `custom_code` y versiones concretas de PyTorch (2.6) y Transformers (4.55.0); la integracion con otros frameworks de inferencia no esta documentada.
- Licencia Apache-2.0 permite uso comercial, pero el modelo deriva de InternVL3_5-1B-Pretrained e incluye componentes de Qwen3; deben respetarse las atribuciones y condiciones de esos componentes.
- El checkpoint corresponde al paso 7000 de una epoca de SFT; no es un modelo final convergido ni un adaptador, sino un modelo completo en BF16.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YangYangGirl/ParVL-1B
- Modelo base: https://huggingface.co/OpenGVLab/InternVL3_5-1B-Pretrained
- Repositorio del proyecto ParVL: https://github.com/YangYangGirl/ParVL
- Logs de entrenamiento del checkpoint: https://github.com/YangYangGirl/ParVL/tree/main/training_logs/ParVL-1B/
- VLMEvalKit (herramienta de evaluacion): https://github.com/open-compass/VLMEvalKit
