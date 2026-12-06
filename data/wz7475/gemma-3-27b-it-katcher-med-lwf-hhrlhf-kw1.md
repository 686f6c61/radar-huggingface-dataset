# wz7475/gemma-3-27b-it-katcher-med-lwf-hhrlhf-kw1

## Resumen

El modelo identificado como `wz7475/gemma-3-27b-it-katcher-med-lwf-hhrlhf-kw1` es un checkpoint publicado en Hugging Face por el usuario wz7475. Por la nomenclatura del identificador, se trata de un ajuste fino (fine-tuning) derivado de la familia Gemma 3 de Google, en su variante de 27.000 millones de parametros y orientada a instrucciones (`it`). El sufijo del nombre sugiere una combinacion de etapas de entrenamiento que incluyen un ajuste con datos medicos (`med`), una fase de aprendizaje por refuerzo con retroalimentacion humana (`hhrlhf`) y posibles variantes de optimizacion tipo `lwf` y `kw1`, aunque el autor no documenta ninguna de estas tecnicas en la model card.

La model card publicada es la plantilla generica autogenerada por Hugging Face y no contiene informacion sustantiva: todos los campos de descripcion, datos de entrenamiento, evaluacion, licencia e idiomas aparecen como "More Information Needed". El repositorio ocupa 0,9 GB, un tamano compatible con pesos cuantizados o con un subconjunto parcial de los pesos de un modelo de 27B, pero no con los pesos completos en precision de 16 bits, que rondarian los 54 GB.

Por tanto, esta ficha describe el modelo a partir de lo que se puede inferir de su identificador y del linaje Gemma 3, marcando explicitamente como "no disponible" todo aquello que el autor no ha documentado. Es relevante para desarrolladores que quieran evaluar rapidamente si este checkpoint encaja en sus pipelines, pero debe tratarse con cautela: la ausencia de documentacion, de licencia declarada y de evaluacion publicada limita seriamente su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Gemma 3; no confirmada en la model card) |
| Parametros totales | 27.000 millones (segun el identificador; no confirmado en la model card) |
| Parametros activos | no disponible (no es MoE segun la nomenclatura habitual de Gemma 3) |
| Longitud de contexto | no disponible (Gemma 3 base soporta hasta 128.000 tokens; no confirmado para este checkpoint) |
| Tipos de cuantizacion | no disponible (el tamano del repo, 0,9 GB, sugiere cuantizacion agresiva o pesos parciales) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (segun los tags del repositorio) |

## Arquitectura y entrenamiento

No hay informacion publicada sobre la arquitectura concreta de este checkpoint. El identificador apunta a un fine-tuning de Gemma 3 27B instruct, un transformer decoder-only con atencion por ventanas deslizantes y atencion global alternadas en la version original de Google. Sin embargo, el autor no confirma ni la arquitectura base ni las modificaciones aplicadas.

Respecto al entrenamiento, el nombre del repositorio sugiere varias etapas: un ajuste con datos medicos (`med`), una fase de RLHF (`hhrlhf`, posiblemente sobre el dataset Helpful and Harmless de Anthropic), y variantes de optimizacion no estandar (`lwf`, `kw1`). Ninguna de estas tecnicas esta documentada: no se especifican volumenes de tokens, composicion del dataset, hiperparametros, ni si se aplico DPO, PPO u otra variante de alineamiento. Tampoco se indica si se congelaron capas, se aplico LoRA o se realizo un ajuste completo.

## Capacidades

- Generacion de texto y razonamiento: heredadas del modelo base Gemma 3 27B instruct, aunque no verificadas en este checkpoint.
- Codigo y matematicas: presumiblemente presentes por el linaje, sin evaluacion publicada.
- Vision: Gemma 3 incluye capacidades multimodales en algunas variantes; no se confirma si este checkpoint las conserva.
- Tool calling / function calling: no disponible.
- Agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; el ajuste con datos medicos podria haber reducido el soporte multilingue original.
- Capacidades especiales (modo thinking, audio, etc.): no disponible.
- Dominio medico: el sufijo `med` sugiere un ajuste orientado a terminologia y tareas clinicas, pero no hay evidencia publicada de su calidad.

## Casos de uso

- Prototipado de asistentes clinicos: el sufijo `med` sugiere un ajuste orientado a lenguaje medico; podria emplearse para generar borradores de resumenes de historiales o explicaciones de terminologia, siempre con supervision humana y validacion por profesionales sanitarios.
- Investigacion sobre alineamiento: al combinar posibles etapas de RLHF y ajuste de dominio, el checkpoint puede servir como objeto de estudio para analizar como interactuan ambas fases en modelos de 27B.
- Evaluacion comparativa de fine-tunes: util para comparar el efecto de distintas recetas de ajuste sobre el modelo base Gemma 3 27B en tareas de dominio especifico.
- Generacion de documentacion tecnica: si conserva las capacidades del base, podria redactar borradores de informes y articulos, aunque sin garantias de calidad por falta de evaluacion.
- Experimentacion con cuantizacion: el tamano reducido del repo (0,9 GB) lo hace adecuado para probar tecnicas de compresion y despliegue en hardware limitado.
- Base para nuevos fine-tunes: punto de partida para ajustes adicionales en dominios biomedicos, con la advertencia de que la licencia no esta declarada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision. Para un modelo de 27B en FP16 se necesitarian aproximadamente 54 GB; en cuantizacion de 8 bits, unos 27 GB; en 4 bits, unos 14 GB. El tamano del repo (0,9 GB) no permite confirmar la configuracion real de pesos.
- GPU recomendadas: para FP16, A100 80 GB o H100; para cuantizacion 8 bits, A100 40 GB o dos RTX 4090; para 4 bits, una RTX 4090 o RTX 3090 de 24 GB.
- Cabe en GPU de consumo: probablemente en RTX 4090/3090 con cuantizacion de 4 bits, aunque no confirmado.
- Opciones de despliegue: transformers (libreria declarada); vLLM, llama.cpp, Ollama o TGI solo si los pesos son compatibles, lo cual no se ha verificado.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| wz7475/gemma-3-27b-it-katcher-med-lwf-hhrlhf-kw1 | 27B (segun identificador) | no disponible | no disponible | Hugging Face |
| google/gemma-3-27b-it | 27B | 128.000 tokens | Gemma Terms of Use | Hugging Face, Vertex AI |
| Qwen2.5-32B-Instruct | 32B | 131.072 tokens | Apache 2.0 | Hugging Face, Alibaba Cloud |
| Mistral-Small-24B-Instruct | 24B | 32.000 tokens | Apache 2.0 | Hugging Face, Mistral API |

La comparativa se limita a datos publicos de los modelos base; no hay informacion que permita comparar el rendimiento del checkpoint de wz7475 con estas alternativas.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; al derivar de Gemma 3, hereda los sesgos del modelo base y los del dataset de ajuste, que se desconoce.
- Riesgo de alucinacion elevado en dominio medico: un ajuste con datos clinicos sin evaluacion publicada puede producir afirmaciones erroneas con apariencia de autoridad.
- No se especifica la licencia, lo que impide determinar si el uso comercial esta permitido. El modelo base Gemma 3 tiene terminos de uso propios que probablemente se heredan, pero no se confirma.
- La ausencia de evaluacion impide conocer el impacto del ajuste sobre las capacidades originales (posible olvido catastrofico en tareas generales o multilingues).
- El tamano del repositorio (0,9 GB) es inconsistente con pesos completos de 27B, por lo que el checkpoint podria estar incompleto, cuantizado de forma no documentada o contener solo adaptadores.
- No hay garantia de que el tokenizador, la configuracion o los pesos sean compatibles con el pipeline `transformers` declarado.
- Uso en produccion no recomendado sin auditoria previa, evaluacion en el dominio objetivo y verificacion de la licencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/wz7475/gemma-3-27b-it-katcher-med-lwf-hhrlhf-kw1
- Paper de Gemma 3 (referencia del linaje): https://arxiv.org/abs/2503.19786
- Modelo base Gemma 3 27B instruct: https://huggingface.co/google/gemma-3-27b-it
- Calculadora de impacto medioambiental citada en la model card: https://mlco2.github.io/impact
- Paper de Lacoste et al. (2019) citado en la model card: https://arxiv.org/abs/1910.09700
