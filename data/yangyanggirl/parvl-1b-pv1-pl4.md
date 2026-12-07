# YangYangGirl/ParVL-1B-Pv1-Pl4

## Resumen

ParVL-1B-Pv1-Pl4 es un checkpoint multimodal de tipo vision-lenguaje publicado por YangYangGirl dentro de la suite de asignación de cómputo ParVL, asociada al trabajo *ParVL: Parallel Scaling and Expandable Compute Allocation for Multimodal LLMs*. El modelo parte de OpenGVLab/InternVL3_5-1B-Pretrained y aplica una arquitectura de escalado paralelo: un flujo de visión y cuatro flujos de lenguaje que comparten el backbone, con prefijos KV específicos por rama y una agregación aprendida a nivel de token mediante un MLP en el lado del lenguaje.

El checkpoint corresponde a la configuración P_v=1, P_l=4 (un flujo visual, cuatro flujos lingüísticos) y es un paquete completo en BF16, no un adaptador. Tiene 1.076.107.268 parámetros reales según safetensors y un repositorio de 2,2 GB. Se distribuye con licencia Apache-2.0 y soporta inglés y chino.

Su relevancia actual es metodológica: explora cómo repartir cómputo adicional entre ramas paralelas sin multiplicar los parámetros del backbone, un enfoque alternativo al escalado vertical clásico. El modelo se entrenó con un esquema de SFT de una época sobre una submuestra del 5 % de la colección SFT de InternVL3.5 (aproximadamente 13B tokens y 4,6M instancias), y el checkpoint liberado corresponde al paso 7000 (época 0,7836).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal InternVL (vision-lenguaje) con escalado paralelo ParVL: 1 flujo visual y 4 flujos de lenguaje sobre backbone compartido, prefijos KV por rama y agregación token-wise por MLP |
| Parametros totales | 1.076.107.268 |
| Parametros activos | no disponible (no es MoE; los flujos de lenguaje comparten backbone) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint publicado en BF16) |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (un único archivo SafeTensors de 2.152.302.880 bytes, 717 tensores en BF16) |

## Arquitectura y entrenamiento

La arquitectura se basa en InternVL3.5-1B y añade el esquema ParVL de cómputo expandible. La configuración P_v=1, P_l=4 usa un único flujo de visión y cuatro flujos de lenguaje que comparten los parámetros del backbone, pero mantienen prefijos KV específicos por rama (longitud de prefijo KV lingüístico de 48 tokens). Las salidas de las cuatro ramas se combinan mediante un MLP de agregación token-wise en el lado del lenguaje. La rama original se codifica como 0, equivalente a P=1 en el paper. El modelo requiere código personalizado (`internvl_parscale_chat`) y la etiqueta de pipeline es image-text-to-text.

El entrenamiento consistió en un ajuste fino supervisado (SFT) de una época con actualización de todos los parámetros, sobre una submuestra de 1/20 de la colección SFT de InternVL3.5 (aproximadamente 13B tokens y 4,6M instancias). El checkpoint publicado corresponde al paso 7000 (época 0,7836). No se documentan en la información disponible fases de RLHF o DPO, ni detalles sobre decodificación especulativa u otras optimizaciones de inferencia. El paquete incluye los registros de entrenamiento y la configuración del run en el repositorio de GitHub del proyecto.

## Capacidades

- Generación de texto e imagen-a-texto conversacional (image-text-to-text).
- Comprensión de imágenes y respuesta a preguntas visuales (VQA).
- Razonamiento matemático multimodal y sobre documentos con gráficos (MathVista, MathVision, WeMath, ChartQA).
- OCR y comprensión de documentos (TextVQA, DocVQA, OCRBench).
- Razonamiento lógico-visual (LogicVista).
- Extracción de características (feature-extraction) gracias a la integración con Transformers.
- Soporte multilingüe limitado a inglés y chino.
- No se documenta en la información disponible soporte de tool calling, function calling, agentes multi-paso, modo thinking, audio ni visión de vídeo.

## Casos de uso

- Respuesta a preguntas sobre imágenes en inglés o chino: el modelo recibe una imagen y una pregunta y genera una descripción o respuesta; adecuado para prototipos de asistentes visuales gracias a su pipeline image-text-to-text y su tamaño de 1B.
- OCR y digitalización de documentos: con 76,5 en OCRBench y 82,4 en DocVQA, puede extraer texto de facturas, formularios o capturas y estructurarlo en texto plano para pipelines de ingestión documental.
- Análisis de gráficos e informes: sus 72,1 en ChartQA permiten responder preguntas sobre gráficos de barras, líneas o tablas en informes financieros o científicos, integrado en herramientas de business intelligence.
- Investigación en escalado de cómputo: sirve como checkpoint de referencia para reproducir y comparar el esquema ParVL frente a modelos densos de tamaño similar, dado que el repositorio incluye los registros de entrenamiento y el código de inferencia.
- Evaluación comparativa de modelos multimodales pequeños: su protocolo de nueve benchmarks con VLMEvalKit lo hace útil como baseline en estudios de eficiencia entre parámetros y cómputo.
- Asistencia educativa visual: resolución de problemas de matemáticas a partir de imágenes de enunciados (MathVista 44,5) en entornos de práctica con supervisión humana, dado su rendimiento moderado en matemáticas.
- Extracción de características para búsqueda multimodal: la tarea feature-extraction permite generar embeddings de imagen-texto para sistemas de recuperación o clasificación, aunque no se detalla la dimensión de los embeddings en la información disponible.

## Benchmarks y rendimiento

Resultados obtenidos con VLMEvalKit bajo el protocolo de nueve benchmarks del paper:

| Benchmark | Resultado |
|---|---:|
| MMMU | 39,8 |
| MathVista | 44,5 |
| MathVision | 24,7 |
| LogicVista | 29,5 |
| WeMath | 11,6 |
| ChartQA | 72,1 |
| TextVQA | 71,6 |
| DocVQA | 82,4 |
| OCRBench | 76,5 |

| Agregado | Resultado |
|---|---:|
| General | 39,8 |
| Math (media de cuatro benchmarks) | 27,6 |
| OCR (media de cuatro benchmarks) | 75,7 |
| All (media equitativa de los nueve) | 50,3 |

No se han publicado en la información disponible resultados comparativos frente a otros modelos en estos mismos benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 2,2 GB solo para pesos; hay que sumar activaciones y caché KV de las cuatro ramas lingüísticas, que incrementan el consumo respecto a un modelo de 1B denso. Una estimación prudente sitúa el total en torno a 4-6 GB en BF16, aunque no se dispone de mediciones oficiales.
- En cuantización de 8 bits o 4 bits el peso podría reducirse a aproximadamente 1,1 GB o 0,6 GB, pero no se documentan versiones GGUF ni AWQ/GPTQ en la información disponible.
- GPU recomendadas: cabe en GPUs de consumo como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090; para lotes grandes o contexto largo se recomiendan A100 o H100.
- Despliegue: la model card solo documenta inferencia mediante el script `scripts/chat.py` del repositorio ParVL con PyTorch 2.6 y Transformers 4.55.0, y requiere código personalizado (`internvl_parscale_chat`). No se confirma soporte de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. La inferencia multi-rama aumenta el cómputo y la memoria de activaciones y caché KV aunque los parámetros del backbone estén compartidos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---:|---|---|---|
| ParVL-1B-Pv1-Pl4 | 1,076B | no disponible | Apache-2.0 | 1 flujo visual + 4 flujos de lenguaje, agregación token-wise; benchmarks propios de nueve tareas |
| OpenGVLab/InternVL3_5-1B-Pretrained | ~1B | no disponible | no disponible en esta ficha | Modelo base del que deriva ParVL; sin escalado paralelo |
| Otros VLM de ~1B (p. ej. familia InternVL o Qwen-VL pequeños) | ~1-2B | no disponible | variable | No se dispone de resultados comparativos en la información proporcionada |

No se dispone de datos suficientes en la información proporcionada para una comparación cuantitativa fiable con alternativas concretas.

## Limitaciones y advertencias

- Puede alucinar y heredar sesgos del modelo base y de los datos de SFT.
- Puede generar respuestas inseguras o incorrectas; no ha sido validado para toma de decisiones de alto riesgo.
- Rendimiento débil en matemáticas complejas (WeMath 11,6; MathVision 24,7) y en razonamiento lógico-visual (LogicVista 29,5).
- Idiomas limitados a inglés y chino; no se documenta soporte de castellano.
- La inferencia multi-rama incrementa el cómputo y la memoria de activaciones y caché KV aunque los parámetros estén compartidos.
- Requiere código personalizado y versiones específicas de PyTorch (2.6) y Transformers (4.55.0), lo que complica su integración en stacks estándar.
- Licencia Apache-2.0 permite uso comercial, pero el modelo deriva de InternVL3.5 e incluye componentes de Qwen3; conviene revisar el archivo LICENSE y citar el paper de ParVL e InternVL3.5.
- No se documentan la longitud de contexto ni los tipos de cuantización soportados, lo que limita la planificación de despliegues en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YangYangGirl/ParVL-1B-Pv1-Pl4
- Modelo base: https://huggingface.co/OpenGVLab/InternVL3_5-1B-Pretrained
- Repositorio ParVL en GitHub: https://github.com/YangYangGirl/ParVL
- Registros de entrenamiento del checkpoint: https://github.com/YangYangGirl/ParVL/tree/main/training_logs/ParVL-1B-Pv1-Pl4/
- VLMEvalKit: https://github.com/open-compass/VLMEvalKit
