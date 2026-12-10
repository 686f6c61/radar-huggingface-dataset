# Xylolabs/Llama-3.1-8B-MLX-4bit

## Resumen

Llama-3.1-8B-MLX-4bit es una cuantización en formato MLX del modelo base meta-llama/Llama-3.1-8B, publicada por Xylolabs. El modelo original es un transformer decoder-only denso de 8.030 millones de parámetros desarrollado por Meta, entrenado sobre un corpus multilingüe y con una ventana de contexto de 128.000 tokens. Esta versión no es un modelo nuevo: es una conversión de pesos a MLX con cuantización afín mixta de 4 y 6 bits, pensada para ejecutarse en hardware Apple Silicon mediante la librería mlx-lm.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 8B en Macs con memoria unificada modesta: el repositorio ocupa 4,7 GB y el checkpoint cuantizado 4,64 GB, frente a los aproximadamente 16 GB que requeriría el modelo en bfloat16. Xylolabs aplica una optimización de pesos de segundo orden (OBS) en dos pasadas para reducir la degradación típica de las cuantizaciones de 4 bits, y publica métricas de divergencia KL y acuerdo top-1 frente al modelo BF16 de referencia.

Es importante señalar que se trata de los pesos base, no de la variante instruct, por lo que el modelo no está ajustado para seguir instrucciones ni para conversación; su uso natural es la continuación de texto y la experimentación con cuantización en el ecosistema MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (familia Llama 3.1) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 128.000 tokens (heredada del modelo base Llama 3.1) |
| Tipos de cuantizacion | Afín mixta 4/6 bits, group size 64 (6 bits en 8 capas mlp.down_proj y 8 capas self_attn.v_proj; 4 bits en el resto de lineales, embeddings y lm_head); escalas, sesgos y normas en bfloat16 |
| Idiomas soportados | no disponible en la informacion proporcionada (el modelo base Llama 3.1 es multilingüe, con enfasis en ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes) |
| Licencia | Llama 3.1 Community License (con Acceptable Use Policy) |
| Formato de pesos | safetensors en formato MLX (libreria mlx-lm); tambien existe variante GGUF de Xylolabs |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.1 8B: un transformer decoder-only denso con atención por grupos (GQA), normalización RMSNorm y activación SwiGLU, preentrenado por Meta sobre un corpus multilingüe de aproximadamente 15 billones de tokens según la documentación pública de la familia Llama 3.1. Esta publicación no añade entrenamiento adicional: no hay fine-tuning, RLHF ni DPO en esta versión, ya que se parte de los pesos base.

La innovación técnica de esta ficha está en el proceso de cuantización, no en el modelo. Xylolabs aplica una cuantización afín mixta con group size 64, asignando 6 bits a 16 capas sensibles (8 de `mlp.down_proj` y 8 de `self_attn.v_proj`) y 4 bits al resto de capas lineales, embeddings y `lm_head`. Los pesos se optimizan mediante un procedimiento OBS (Optimal Brain Surgeon) de segundo orden en dos pasadas que incluye el `lm_head`, calibrado sobre 192 secuencias de texto de 1.024 tokens. El objetivo es minimizar la divergencia respecto al modelo BF16 preservando las capas de mayor impacto en la calidad de salida.

## Capacidades

- Generación de texto autoregresiva y continuación de texto: es la función principal de los pesos base.
- Razonamiento y conocimiento general heredados del preentrenamiento de Llama 3.1 8B.
- Capacidad multilingüe del modelo base (ocho idiomas declarados por Meta), aunque la model card de esta cuantización no detalla evaluación por idioma.
- No incluye ajuste por instrucciones: no está diseñado para seguir instrucciones, mantener diálogos ni responder a formatos de chat sin un fine-tuning posterior.
- Soporte de tool calling y function calling: no disponible en los pesos base; requiere una variante instruct o un ajuste específico.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma nativa en esta versión.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Experimentación con cuantización en Apple Silicon: sirve para medir el impacto de una cuantización 4/6 bits mixta frente al modelo BF16 en tareas de perplejidad y generación, usando las métricas KL y top-1 publicadas como referencia.
- Generación de texto en local en Macs: permite ejecutar un modelo de 8B en equipos con memoria unificada de 8 a 16 GB mediante mlx-lm, útil para prototipos y demos sin GPU dedicada.
- Evaluación de pipelines de inferencia MLX: sirve para comparar latencia y throughput de mlx-lm frente a llama.cpp u Ollama en el mismo hardware Apple.
- Base para fine-tuning posterior: al ser pesos base, es un punto de partida razonable para ajustes supervisados o LoRA orientados a dominios concretos (legal, médico, técnico) antes de desplegar.
- Generación de datos sintéticos y aumento de corpus: la continuación de texto controlada permite producir texto de dominio a partir de prefijos, con la ventaja de ejecutarse en local.
- Investigación sobre degradación por cuantización: el repositorio incluye CSV de precisión por tamaño y gráficas de KL frente a tamaño, lo que facilita estudios comparativos de esquemas de cuantización.
- Prototipado de asistentes de escritura o autocompletado en aplicaciones de escritorio para macOS, aprovechando el backend MLX nativo.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad frente al modelo BF16 de referencia (meta-llama/Llama-3.1-8B@d04e592b), medidas sobre WikiText-2 (80 fragmentos de 512 tokens) y texto retenido (40 fragmentos de 512 tokens):

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Retenido KL | Retenido top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 4,64 GB | 0,037686 | 90,66 % | 0,025261 | 91,38 % |
| Xylolabs MLX 8-bit | 8,54 GB | 0,000610 | 98,190 % | 0,000529 | 98,390 % |

No se han publicado resultados de benchmarks de tareas estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las cifras anteriores miden fidelidad respecto al BF16, no capacidad absoluta del modelo.

## Requisitos de hardware

- VRAM o memoria unificada estimada: unos 4,7 GB para cargar el checkpoint de 4 bits, más overhead de activaciones y caché KV; en la práctica, entre 6 y 8 GB para contextos moderados.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante mlx-lm; no está pensado para GPUs NVIDIA o AMD.
- Cabe en equipos de consumo con memoria unificada de 8 GB o superior; con 16 GB se puede ampliar el contexto con holgura.
- Opciones de despliegue: mlx-lm 0.32.2 (versión fijada en la model card) mediante `mlx_lm.generate`; para otros backends existe la variante GGUF del mismo autor (llama.cpp, Ollama).
- Latencia y throughput: no disponibles en la información proporcionada; dependen del chip Apple y de la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Xylolabs/Llama-3.1-8B-MLX-4bit | 8,03B | 128k | 4/6 bits MLX | Llama 3.1 Community | Hugging Face, 128 descargas |
| Xylolabs/Llama-3.1-8B-MLX-8bit | 8,03B | 128k | 8 bits MLX | Llama 3.1 Community | Hugging Face |
| Xylolabs/Llama-3.1-8B-GGUF | 8,03B | 128k | GGUF (varias) | Llama 3.1 Community | Hugging Face |
| meta-llama/Llama-3.1-8B | 8,03B | 128k | BF16 | Llama 3.1 Community | Hugging Face |

La comparación directa con otras cuantizaciones de Llama 3.1 8B para MLX de terceros no está disponible en la información proporcionada. Las cifras KL y top-1 de la tabla de benchmarks permiten comparar esta versión con la de 8 bits del mismo autor, pero no con alternativas externas.

## Limitaciones y advertencias

- Es un modelo base, no instruct: no sigue instrucciones ni mantiene diálogos de forma fiable sin un ajuste previo.
- Riesgo de alucinación inherente al preentrenamiento; no hay mitigación específica en esta versión.
- La cuantización de 4 bits introduce degradación medible: 90,66 % de acuerdo top-1 en WikiText-2 y KL de 0,037686 frente al BF16, lo que puede afectar a tareas sensibles a la precisión.
- Idiomas: la model card no documenta evaluación multilingüe de esta cuantización; el rendimiento en idiomas distintos del inglés puede degradarse más que en el modelo original.
- Licencia Llama 3.1 Community: impone restricciones de uso (incluida la Acceptable Use Policy) y obligaciones de atribución; conviene revisar los términos antes de un uso comercial.
- Dependencia de mlx-lm 0.32.2: versiones distintas de la librería pueden no cargar los pesos correctamente.
- Solo para Apple Silicon: no es desplegable en GPUs NVIDIA/AMD sin convertir a otro formato.
- El repositorio tiene pocas descargas (128) y ningún like, por lo que la validación comunitaria es limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Llama-3.1-8B-MLX-4bit
- Variante 8 bits: https://huggingface.co/Xylolabs/Llama-3.1-8B-MLX-8bit
- Variante GGUF: https://huggingface.co/Xylolabs/Llama-3.1-8B-GGUF
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B
- Repositorio de la herramienta de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Librería mlx-lm: https://github.com/ml-explore/mlx-lm
