# Thinking-Space/FullData-OPD-IF-R1-Distill-1.5B

## Resumen

FullData-OPD-IF-R1-Distill-1.5B es un modelo de lenguaje de 1.777 millones de parámetros desarrollado por Thinking-Space, obtenido mediante destilación on-policy (OPD) del profesor UltraData-IF-1.5B sobre el modelo base DeepSeek-R1-Distill-Qwen-1.5B. El objetivo es mejorar el seguimiento de instrucciones multi-turno en un modelo pequeño de la familia Qwen2, un punto debil habitual en los modelos destilados de razonamiento de 1.5B.

El modelo se entrena con el subconjunto completo de instrucciones multi-turno del dataset openbmb/UltraData-SFT-2605 (exportado en el paso 300), con 300 pasos de entrenamiento, 64 rollouts por paso y una tasa de aprendizaje de 1e-6. La destilación se realiza a nivel de token muestreado, lo que permite transferir el comportamiento del profesor sin necesidad de un dataset de destilación supervisado adicional.

Es relevante porque demuestra que la destilación on-policy aplicada a un modelo de 1.5B puede superar al profesor en algunos benchmarks de seguimiento de instrucciones (Multi-IF final turn: 29.40 frente a 28.58), con una licencia MIT permisiva y un tamaño apto para GPUs de consumo. El contexto de entrenamiento alcanza 4.096 tokens de prompt y 7.680 de respuesta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2) |
| Parametros totales | 1.777.088.000 (1.78B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (prompt maximo de entrenamiento: 4.096 tokens; respuesta maxima: 7.680 tokens) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en safetensors; cuantizacion a 4/8 bits factible con herramientas estandar) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 3.6 GB) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer decoder-only de la familia Qwen2, heredada del modelo base DeepSeek-R1-Distill-Qwen-1.5B. El entrenamiento consiste en una destilacion on-policy (OPD) a nivel de token muestreado: el estudiante genera rollouts y se alinea con la distribucion del profesor UltraData-IF-1.5B sobre esos tokens. Se usan 300 pasos, 64 rollouts por paso, optimizador AdamW con tasa de aprendizaje 1e-6, y el subconjunto completo de instrucciones multi-turno de openbmb/UltraData-SFT-2605 exportado en el paso 300.

La innovacion tecnica principal es el metodo "One-Shot OPD" descrito en el paper arXiv:2609.04172, que demuestra que un unico ejemplo de entrenamiento o un conjunto completo de datos multi-turno puede transferir capacidades de seguimiento de instrucciones de un profesor a un estudiante pequeno sin necesidad de RLHF ni DPO adicional. El modelo conserva las etiquetas think heredadas del modelo base DeepSeek-R1-Distill-Qwen-1.5B para el razonamiento explicito.

## Capacidades

- Generacion de texto conversacional multi-turno con seguimiento de instrucciones complejas.
- Razonamiento explicito mediante etiquetas think heredadas del modelo base.
- Seguimiento de instrucciones en 8 idiomas segun la evaluacion Multi-IF (aunque los idiomas declarados oficialmente son solo ingles y chino).
- Capacidad de mantener coherencia en conversaciones de hasta 3 turnos (evaluado en Multi-IF 3-turn mean).
- Generacion de codigo y matematicas (capacidad heredada del modelo base DeepSeek-R1-Distill-Qwen-1.5B, no evaluada especificamente en esta ficha).
- No se documenta soporte explicito de tool calling ni function calling en la informacion proporcionada.
- No se documenta soporte de agentes multi-paso ni vision/audio.

## Casos de uso

- Asistentes conversacionales multi-turno en produccion: el modelo puede gestionar conversaciones de hasta 3 turnos con instrucciones acumulativas, gracias a su entrenamiento especifico en el subconjunto multi-turno de UltraData-SFT-2605 y su ventana de prompt de 4.096 tokens.
- Sistemas de atencion al cliente con instrucciones complejas: su mejora en Multi-IF (29.40 frente a 20.84 del base en el turno final) lo hace adecuado para escenarios donde el usuario impone restricciones progresivas en la conversacion.
- Generacion de texto con formato estricto: el modelo muestra mejoras en IFBench (19.00 frente a 15.00 del base), lo que lo hace util para tareas que requieren cumplir restricciones de formato, longitud o estructura.
- Despliegue en entornos con recursos limitados: con 1.78B de parametros y licencia MIT, puede ejecutarse en GPUs de consumo (por ejemplo, RTX 4090 o incluso GPUs de 8-12 GB con cuantizacion) para prototipado rapido.
- Investigacion en destilacion on-policy: sirve como referencia reproducible del metodo One-Shot OPD descrito en arXiv:2609.04172, con codigo disponible en el repositorio GitHub de Thinking-Space.
- Evaluacion comparativa de modelos pequenos: util como baseline para medir el impacto de la destilacion OPD frente a fine-tuning supervisado en modelos de 1.5B.
- Aplicaciones educativas y de asistencia en ingles y chino: el modelo soporta ambos idiomas declarados y puede usarse en tutoria o generacion de contenido en esos idiomas.

## Benchmarks y rendimiento

| Benchmark | Student Base (DeepSeek-R1-Distill-Qwen-1.5B) | FullData-OPD-IF-R1-Distill-1.5B | Teacher (UltraData-IF-1.5B) |
|---|---:|---:|---:|
| Multi-IF (8-lang, final turn) | 20.84 | 29.40 | 28.58 |
| Multi-IF (8-lang, 3-turn mean) | 28.56 | 40.01 | 40.39 |
| IFBench (prompt-level loose) | 15.00 | 19.00 | 22.00 |

El modelo supera al estudiante base en los tres benchmarks y supera al profesor en Multi-IF final turn (29.40 frente a 28.58), aunque queda por debajo del profesor en IFBench (19.00 frente a 22.00) y en Multi-IF 3-turn mean (40.01 frente a 40.39). No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 3.6 GB de pesos mas overhead de activaciones y KV cache, en torno a 4-5 GB.
- VRAM estimada con cuantizacion a 8 bits: aproximadamente 2 GB de pesos.
- VRAM estimada con cuantizacion a 4 bits: aproximadamente 1 GB de pesos.
- GPU recomendadas: A100, H100, L40S para despliegue en produccion; RTX 4090, RTX 3090, RTX 4080 para inferencia local.
- Cabe en GPUs de consumo: si, en RTX 4090, RTX 3090, RTX 4080 y GPUs con 8 GB o mas en cuantizacion 4/8 bits.
- Opciones de despliegue: transformers (soporte nativo segun la model card), text-generation-inference (tag text-generation-inference), endpoints compatibles; llama.cpp, Ollama y vLLM no se mencionan explicitamente pero son compatibles con arquitectura Qwen2 y formato safetensors.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (Multi-IF final turn) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FullData-OPD-IF-R1-Distill-1.5B | 1.78B | No disponible (entrenamiento: 4.096 prompt / 7.680 respuesta) | 29.40 | MIT | Hugging Face |
| DeepSeek-R1-Distill-Qwen-1.5B (base) | 1.78B | No disponible | 20.84 | MIT (heredada) | Hugging Face |
| UltraData-IF-1.5B (profesor) | No disponible | No disponible | 28.58 | No disponible | Hugging Face |

El modelo supera al base en 8.56 puntos en Multi-IF final turn y en 11.45 puntos en Multi-IF 3-turn mean, y supera ligeramente al profesor en Multi-IF final turn. No se dispone de datos de otros modelos comparables de 1.5B en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion proporcionada; al heredar de Qwen2 y DeepSeek-R1-Distill, es probable que arrastre sesgos de sus datos de entrenamiento originales.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada; los modelos de 1.5B tienen mayor tendencia a alucinar que modelos de mayor tamano.
- Limitaciones de contexto: la longitud de contexto efectiva no se especifica; el entrenamiento se limita a 4.096 tokens de prompt y 7.680 de respuesta, por lo que contextos mas largos pueden degradar el rendimiento.
- Limitaciones de idioma: aunque la evaluacion Multi-IF cubre 8 idiomas, los idiomas declarados oficialmente son solo ingles y chino; el rendimiento en otros idiomas no esta garantizado.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, con obligacion de incluir el aviso de copyright.
- Caveats para produccion: el modelo tiene solo 5 descargas y 0 likes en el momento de la ficha, lo que indica una validacion comunitaria muy limitada; se recomienda evaluacion propia antes de uso en produccion. El modelo depende del tokenizer y la plantilla de chat de DeepSeek-R1-Distill-Qwen-1.5B, por lo que es necesario usar apply_chat_template correctamente. La temperatura recomendada en la model card es 0.6 con top_p 0.95.

## Enlaces

- Hugging Face: https://huggingface.co/Thinking-Space/FullData-OPD-IF-R1-Distill-1.5B
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Profesor: https://huggingface.co/Thinking-Space/UltraData-IF-1.5B
- Dataset: https://huggingface.co/datasets/openbmb/UltraData-SFT-2605
- Paper: https://arxiv.org/abs/2609.04172
- Paper (PDF): https://arxiv.org/pdf/2609.04172
- HF Paper: https://huggingface.co/papers/2609.04172
- Repositorio GitHub: https://github.com/Thinking-Space/One-Shot-OPD
- Coleccion: https://huggingface.co/collections/Thinking-Space/one-shot-opd
- Twitter/X: https://x.com/HBX_hbx/status/2095716853196747175
