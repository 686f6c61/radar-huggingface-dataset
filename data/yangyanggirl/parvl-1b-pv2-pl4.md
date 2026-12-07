# YangYangGirl/ParVL-1B-Pv2-Pl4

## Resumen

ParVL-1B-Pv2-Pl4 es un checkpoint multimodal de tipo vision-lenguaje desarrollado por YangYangGirl dentro del proyecto ParVL (Parallel Scaling and Expandable Compute Allocation for Multimodal LLMs). Se construye sobre el modelo base OpenGVLab/InternVL3_5-1B-Pretrained y aplica una estrategia de escalado paralelo: dos flujos de vision y cuatro flujos de lenguaje que comparten el backbone pero mantienen prefijos KV especificos por rama, con agregacion token a token mediante MLP. El resultado es un modelo de 1.087 millones de parametros totales que multiplica la computacion efectiva sin duplicar los pesos del backbone.

El modelo se publica como checkpoint completo en BF16 (no como adaptador), con un unico archivo SafeTensors de 2.175.384.108 bytes y 769 tensores. La relevancia actual radica en que propone una via alternativa al escalado tradicional de parametros: aumentar la profundidad computacional por token mediante ramas paralelas con memoria KV compartida parcialmente, algo especialmente interesante para entornos con presupuesto de parametros limitado pero capacidad de computo disponible.

La ficha corresponde al checkpoint step 7000 (epoch 0.7801) del suite de asignacion de computo ParVL-1B, con configuracion P_v=2 y P_l=4. Esta orientado a tareas de image-text-to-text, con soporte para ingles y chino, y se distribuye bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (InternVL3.5) con escalado paralelo de ramas vision/lenguaje y prefijos KV por rama |
| Parametros totales | 1.087.644.678 (segun safetensors); 2.175.384.108 bytes en BF16 |
| Parametros activos | No aplica (no es MoE); 2 ramas de vision y 4 de lenguaje comparten backbone |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (publicado en BF16; no se documentan GGUF, AWQ ni GPTQ) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | SafeTensors (un unico archivo, 769 tensores, dtype BF16) |
| Prefijos KV vision/lenguaje | 96 / 48 tokens |
| Agregacion | MLP token-wise en lado vision y lado lenguaje |
| Checkpoint de entrenamiento | Step 7000 (epoch 0.7801) |
| Modelo base | OpenGVLab/InternVL3_5-1B-Pretrained |

## Arquitectura y entrenamiento

La arquitectura parte del transformer multimodal InternVL3.5-1B, que combina un codificador visual con un decoder de lenguaje. Sobre esa base, ParVL introduce un esquema de escalado paralelo: en lugar de una sola pasada por el backbone, se ejecutan dos flujos de vision y cuatro de lenguaje que comparten los pesos del backbone pero mantienen prefijos KV especificos por rama (96 tokens en vision, 48 en lenguaje). Las salidas de las ramas se agregan token a token mediante un MLP dedicado en cada lado. Esto incrementa el computo y la memoria de activaciones y KV-cache por token, aunque no aumenta el numero de parametros del backbone.

El entrenamiento consistio en un SFT de parametros completos durante una epoca, sobre una submuestra de 1/20 de la coleccion SFT de InternVL3.5, aproximadamente 13.000 millones de tokens y 4,6 millones de instancias. El checkpoint publicado corresponde al step 7000 (epoch 0.7801). No se documenta en la informacion disponible el uso de RLHF, DPO u otras fases de alineamiento posteriores al SFT, ni la composicion detallada del dataset mas alla de la referencia a InternVL3.5 SFT. El paquete incluye componentes de Qwen3 segun la model card.

## Capacidades

- Generacion de texto e image-text-to-text conversacional: responde preguntas sobre imagenes en ingles y chino.
- Razonamiento multimodal: evaluado en MMMU, MathVista, MathVision, LogicVista y WeMath, con enfasis en matematicas visuales y logica.
- Comprension de documentos y OCR: evaluado en DocVQA, TextVQA, ChartQA y OCRBench, con rendimiento destacado en DocVQA (83,2) y OCRBench (76,2).
- Extraccion de caracteristicas (feature-extraction) segun el tag del repositorio, ademas de generacion.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas a ingles y chino segun los metadatos.
- Capacidades especiales (thinking mode, vision, audio): vision confirmada por la pipeline image-text-to-text; no se documentan modos de razonamiento explicito, audio ni otras modalidades.

## Casos de uso

- Atencion al cliente sobre imagenes: el modelo puede gestionar conversaciones multi-turno donde el usuario adjunta capturas, fotos de producto o documentos; su pipeline image-text-to-text y el soporte bilingue en/zh lo hacen adecuado para mercados con ambos idiomas.
- Digitalizacion y extraccion de documentos: con DocVQA de 83,2 y OCRBench de 76,2, es util para pipelines de lectura de facturas, formularios y tablas, enviando la imagen y una pregunta estructurada para obtener campos concretos.
- Analisis de graficos y dashboards: ChartQA de 74,0 permite integrarlo en herramientas que responden preguntas sobre graficos de barras, lineas o tablas embebidas en informes.
- Asistencia educativa en matematicas visuales: MathVista de 44,0 y MathVision de 20,7 lo sitúan como apoyo para resolver problemas con figuras geometricas o diagramas, siempre con supervision humana dado el margen de error.
- Prototipado de investigacion en escalado paralelo: el checkpoint sirve como referencia reproducible del suite ParVL-1B para estudiar el efecto de P_v=2 y P_l=4 frente a otras asignaciones de computo, con logs de entrenamiento publicados.
- Moderacion y descripcion de contenido visual: generacion de descripciones y etiquetas para imagenes en catalogos o archivos, aprovechando el soporte bilingue y la ventana de contexto del modelo base (no documentada en esta ficha).
- Evaluacion comparativa de modelos pequenos multimodales: util como baseline de 1B parametros en protocolos tipo VLMEvalKit con nueve benchmarks, para contrastar con InternVL3.5-1B u otros modelos del mismo rango.

## Benchmarks y rendimiento

Resultados obtenidos con VLMEvalKit bajo el protocolo de nueve benchmarks del paper ParVL:

| Benchmark | ParVL-1B-Pv2-Pl4 |
|---|---:|
| MMMU | 39,1 |
| MathVista | 44,0 |
| MathVision | 20,7 |
| LogicVista | 28,0 |
| WeMath | 12,3 |
| ChartQA | 74,0 |
| TextVQA | 71,8 |
| DocVQA | 83,2 |
| OCRBench | 76,2 |

| Agregado | Valor |
|---|---:|
| General (MMMU) | 39,1 |
| Math (media de cuatro benchmarks) | 26,3 |
| OCR (media de cuatro benchmarks) | 76,3 |
| All (media equiponderada de los nueve) | 49,9 |

No se proporcionan en la informacion disponible resultados de benchmarks de texto puro (MMLU, HumanEval, GSM8K) ni comparaciones numericas directas con modelos alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 2,2 GB solo para pesos, mas activaciones y KV-cache; el esquema multi-rama (2 vision + 4 lenguaje) incrementa la memoria de activaciones y KV-cache respecto a un modelo de 1B convencional, por lo que en la practica conviene reservar un margen adicional (orientativo: 4-8 GB en funcion de la resolucion de imagen y la longitud de contexto).
- GPU recomendadas: cualquier GPU con al menos 8-12 GB de VRAM para BF16; RTX 3090, RTX 4090, A10, L4, A100 y H100 son opciones validas. Para lotes grandes o imagenes de alta resolucion, A100/H100 ofrecen mas margen.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en BF16; en GPUs con menos VRAM seria necesario cuantizar, aunque no se documentan cuantizaciones oficiales.
- Opciones de despliegue: el repositorio usa Transformers (referencia: PyTorch 2.6 y Transformers 4.55.0) con codigo personalizado (`internvl_parscale_chat`, `custom_code`), por lo que requiere `trust_remote_code=True`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI; al no haber GGUF publicado, llama.cpp/Ollama no son viables sin conversion propia.
- Latencia y throughput: no disponibles en la informacion proporcionada. El escalado paralelo incrementa el computo por token, por lo que la latencia sera superior a la de InternVL3.5-1B estandar con el mismo hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ParVL-1B-Pv2-Pl4 | 1,087 B | No disponible | All 49,9 en protocolo de nueve benchmarks ParVL | Apache-2.0 | Hugging Face, checkpoint BF16 |
| OpenGVLab/InternVL3_5-1B-Pretrained | ~1 B | No disponible en esta ficha | No disponible en esta ficha | No disponible en esta ficha | Hugging Face |
| Otros modelos multimodales de ~1B (p. ej. variantes Qwen-VL pequenas) | ~1 B | No disponible | No disponible | No disponible | Hugging Face |

La comparacion cuantitativa con alternativas no puede completarse con la informacion disponible: no se aportan resultados de InternVL3.5-1B ni de otros modelos bajo el mismo protocolo. La principal diferencia cualitativa de ParVL-1B-Pv2-Pl4 es su esquema de ramas paralelas con prefijos KV, que mantiene el numero de parametros pero aumenta el computo por token.

## Limitaciones y advertencias

- Riesgo de alucinacion: la model card reconoce explicitamente que el modelo puede alucinar y producir respuestas incorrectas o inseguras.
- Sesgos heredados: puede arrastrar sesgos del modelo base InternVL3.5-1B y de los datos SFT de InternVL3.5.
- No validado para decisiones de alto impacto: el autor indica que no ha sido validado para uso en contextos criticos.
- Coste computacional del escalado paralelo: las cuatro ramas de lenguaje y dos de vision incrementan el computo y la memoria de activaciones y KV-cache por token, aunque los pesos del backbone se compartan.
- Idiomas limitados: solo ingles y chino; no se garantiza un rendimiento adecuado en castellano ni en otras lenguas.
- Longitud de contexto no documentada: no se especifica la ventana de contexto en la informacion disponible, lo que dificulta planificar casos de uso con documentos largos.
- Despliegue con codigo personalizado: requiere `trust_remote_code` y la version de Transformers de referencia (4.55.0); no hay cuantizaciones oficiales ni soporte documentado en motores de inferencia de alto rendimiento.
- Rendimiento matematico limitado: WeMath 12,3 y MathVision 20,7 indican un margen de error alto en razonamiento matematico visual; conviene supervision humana.
- Licencia: Apache-2.0 permite uso comercial, pero debe citarse el paper de ParVL e InternVL3.5; el paquete incluye componentes de Qwen3, cuyos terminos deben revisarse en el archivo LICENSE.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YangYangGirl/ParVL-1B-Pv2-Pl4
- Modelo base: https://huggingface.co/OpenGVLab/InternVL3_5-1B-Pretrained
- Repositorio ParVL (codigo y logs de entrenamiento): https://github.com/YangYangGirl/ParVL
- Logs de entrenamiento del checkpoint: https://github.com/YangYangGirl/ParVL/tree/main/training_logs/ParVL-1B-Pv2-Pl4/
- VLMEvalKit (herramienta de evaluacion): https://github.com/open-compass/VLMEvalKit
