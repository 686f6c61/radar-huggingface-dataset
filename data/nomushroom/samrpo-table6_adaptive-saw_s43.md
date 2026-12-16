# noMushroom/samrpo-table6_adaptive-saw_s43

## Resumen

samrpo-table6_adaptive-saw_s43 es un checkpoint de investigacion publicado por el usuario noMushroom, resultado de los experimentos SA-MRPO (un metodo de reinforcement learning con multiples recompensas) sobre el modelo base deepseek-ai/DeepSeek-R1-Distill-Qwen-7B. El modelo conserva la arquitectura Qwen2 del base (7.615.616.512 parametros) y ha sido ajustado con un esquema de razonamiento adaptativo que combina una recompensa de correccion con una recompensa cuadratica de longitud, acotada a un rango de (L_min, L_max) = (1024, 2048) tokens.

El entrenamiento se realizo durante una epoca (149 pasos) sobre el dataset DeepScaleR-Preview, con 4 respuestas por prompt, 256 prompts por paso, tasa de aprendizaje 1e-6 y un limite de respuesta de 4.096 tokens. El checkpoint corresponde a la configuracion `samrpo/configs/table6_adaptive.yaml` y se utiliza en las Tablas 4 y 6 y en las Figuras 2-3 del trabajo asociado. Se distribuye en float32 bajo licencia MIT, lo que lo hace directamente reutilizable para experimentacion academica y para estudiar el efecto del control de longitud en el razonamiento matematico.

Su relevancia actual radica en que aborda un problema practico del razonamiento con modelos tipo R1: el exceso de tokens de pensamiento sin ganancia proporcional en precision. Este checkpoint permite reproducir y comparar el compromiso entre exactitud y longitud media de respuesta en benchmarks de matematicas competitivas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (limite de respuesta entrenado: 4.096 tokens) |
| Tipos de cuantizacion | no disponible en la model card; pesos publicados en float32 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del checkpoint DeepSeek-R1-Distill-Qwen-7B, que a su vez es un Qwen2-7B destilado con trazas de razonamiento de DeepSeek-R1. La arquitectura es, por tanto, un transformer decoder-only denso de 7.615.616.512 parametros, sin mezcla de expertos. La model card no detalla la configuracion interna de capas, cabezas de atencion ni dimension de embedding, por lo que esos datos figuran como no disponibles.

El ajuste se realizo mediante SA-MRPO (variante SAW, semilla 43) con un esquema de razonamiento adaptativo: recompensa de correccion mas recompensa cuadratica de longitud con (L_min, L_max) = (1024, 2048) tokens. El entrenamiento duro una epoca (149 pasos) sobre DeepScaleR-Preview, con 4 respuestas por prompt, 256 prompts por paso, learning rate 1e-6 y limite de respuesta de 4.096 tokens. Los pesos finales se publican en float32. No se especifica en la informacion disponible el numero total de tokens de entrenamiento ni la composicion exacta del dataset mas alla de su nombre.

## Capacidades

- Generacion de texto y razonamiento paso a paso en el estilo de los modelos R1, con etiquetas think en la salida cuando el modelo las emite.
- Resolucion de problemas matematicos de competicion (AIME, AMC, MATH, Minerva).
- Control implicito de la longitud del razonamiento: el entrenamiento con recompensa cuadratica de longitud favorece respuestas mas cortas dentro de la ventana (1024, 2048) tokens.
- Generacion conversacional en formato chat (tag `conversational` en el Hub).
- Compatible con text-generation-inference y endpoints compatibles del Hub.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni multilingueismo especifico; deben considerarse no disponibles.

## Casos de uso

- Evaluacion reproducible de tecnicas de RL multi-recompensa: el checkpoint sirve como referencia para comparar SA-MRPO frente a otros metodos de control de longitud en razonamiento matematico, usando el script `scripts/eval_math.py` del repositorio de codigo.
- Generacion de soluciones matematicas con presupuesto de tokens controlado: en entornos donde el coste por consulta importa, el modelo produce respuestas con una longitud media de 910 tokens en los benchmarks evaluados, lo que facilita estimar costes de inferencia.
- Investigacion sobre trade-off precision-longitud: permite analizar como varia la exactitud (49,22 % de media en los cuatro benchmarks) al cambiar la ventana (L_min, L_max) del entrenamiento.
- Tutorizacion de problemas de matematicas de nivel preuniversitario: el modelo puede resolver y explicar problemas de tipo AMC y MATH500 con cadenas de razonamiento moderadas.
- Base para ajustes posteriores: al estar bajo licencia MIT y en formato transformers/safetensors, puede reutilizarse como punto de partida para SFT o RL en dominios especificos.
- Despliegue en pipelines de evaluacion automatizada: la integracion con text-generation-inference y el formato estandar de transformers permiten servirlo con vLLM o TGI para generar respuestas en lote sobre conjuntos de problemas matematicos.

## Benchmarks y rendimiento

Evaluacion externa con decodificacion greedy y limite de 4.096 tokens, segun la model card:

| Benchmark | Problemas | Precision (%) | Tokens medios de respuesta |
|---|---|---|---|
| AIME24 | 30 | 30,00 | 1619 |
| AMC23 | 83 | 63,86 | 875 |
| MATH500 | 500 | 75,80 | 609 |
| Minerva | 272 | 27,21 | 538 |
| Media | | 49,22 | 910 |

No se han publicado en la informacion disponible resultados comparativos frente a otros checkpoints SA-MRPO ni frente al modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 30,5 GB de pesos (coincide con el tamano del repo), mas overhead de activaciones y cache KV; se recomienda al menos 32-40 GB.
- En bfloat16: unos 15,2 GB de pesos; en cuantizacion de 8 bits, unos 7,6 GB; en 4 bits, unos 3,8 GB (estimaciones a partir del numero de parametros, no publicadas por el autor).
- GPU recomendadas: A100 40/80 GB o H100 para float32 y bfloat16 sin cuantizar; RTX 4090 (24 GB) viable en bfloat16 o con cuantizacion.
- Cabe en GPU de consumo (RTX 3090/4090) si se cuantiza a 8 o 4 bits.
- Opciones de despliegue: transformers (metodo documentado en la model card), text-generation-inference y endpoints compatibles del Hub; vLLM, llama.cpp u Ollama no estan documentados para este checkpoint.
- Latencia y throughput: no disponibles. El script de evaluacion usa por defecto 4 GPUs (`--tp 4`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision media en benchmarks de la ficha | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| samrpo-table6_adaptive-saw_s43 | 7,62 B | no disponible | 49,22 % (AIME24, AMC23, MATH500, Minerva) | MIT | Hugging Face |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-7B | 7,62 B | no disponible en esta ficha | no disponible | MIT | Hugging Face |
| Otros checkpoints SA-MRPO del mismo autor | 7,62 B (mismo base) | no disponible | no disponible | MIT | Hugging Face |

La comparativa se limita al modelo base y a los checkpoints hermanos del mismo proyecto, ya que no se dispone de datos de benchmarks de alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Es un checkpoint de investigacion (una semilla, 149 pasos, un unico dataset); no hay evidencia de robustez fuera de matematicas competitivas.
- Riesgo de alucinacion en problemas fuera de dominio y en contextos conversacionales no evaluados.
- La precision en Minerva (27,21 %) y AIME24 (30,00 %) es baja en terminos absolutos; no debe usarse como sistema de resolucion fiable sin verificacion.
- No se documentan idiomas soportados; el comportamiento multilingue es incierto.
- Los pesos se publican en float32 (30,5 GB de repo), lo que encarece el almacenamiento y la carga; no se ofrecen variantes cuantizadas oficiales.
- Licencia MIT heredada del base: permite uso comercial, pero el autor no ofrece garantias ni soporte.
- El limite de respuesta entrenado es de 4.096 tokens; no hay datos sobre el contexto maximo real del modelo.
- No se documentan capacidades de tool calling ni de agentes; no asumirlas en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/noMushroom/samrpo-table6_adaptive-saw_s43
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-7B
- Repositorio de codigo del proyecto: no disponible como URL en la informacion proporcionada (la model card menciona `samrpo/configs/table6_adaptive.yaml` y los scripts `scripts/prepare_matheval.py` y `scripts/eval_math.py`)
- Paper o blog asociado: no disponible
