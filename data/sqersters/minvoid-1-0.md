# Sqersters/MinVoid-1.0

## Resumen

MinVoid-1.0 es un modelo de lenguaje causal de tipo decoder-only desarrollado por el usuario Sqersters, entrenado desde cero con solo 2,96 millones de parametros. Su rasgo mas distintivo es que opera a nivel de byte: no emplea tokenizador alguno, sino que codifica el texto directamente como bytes UTF-8, con un vocabulario de 258 simbolos (bytes 0-255 mas BOS y EOS). Esto elimina por completo los problemas de cobertura del vocabulario y permite procesar cualquier cadena de texto, incluidos idiomas no vistos durante el entrenamiento.

La arquitectura incorpora dos innovaciones tecnicas: Grouped Latent Attention (GLA, arXiv:2505.21487), que almacena latentes en la cache KV reduciendo su tamano, y Exclusive Self-Attention (XSA, arXiv:2603.09078), que resta a la salida de atencion su proyeccion sobre el vector de valor propio. El modelo tiene 6 capas, una dimension de modelo de 128 y una ventana de contexto de 512 tokens.

Se trata de un modelo de investigacion y experimentacion, no de un asistente de produccion: su escala (2,96M de parametros) y su entrenamiento (~250M tokens, unos 45 minutos en una GPU de consumo) lo situan en la categoria de modelos pequenos para estudiar arquitecturas y dinámicas de entrenamiento byte-level. Su licencia Apache-2.0 facilita su reutilizacion y modificacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con GLA (Grouped Latent Attention) y XSA (Exclusive Self-Attention) |
| Parametros totales | 2.959.232 (~2,96M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (entrenado principalmente con texto en ingles; al ser byte-level puede procesar cualquier UTF-8) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (con codigo personalizado `modeling_minvoid.py`) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 6 capas con d_model de 128. La atencion combina 4 cabezas de consulta (d_head 32) con 2 cabezas latentes de GLA (d_latent 64), de modo que la cache KV almacena latentes (128 valores por token y capa) en lugar de claves y valores completos. La capa XSA resta a la salida de atencion su proyeccion sobre el vector de valor propio. La FFN usa SwiGLU con hidden de 1120 (unas 8,8 veces d_model), la normalizacion es pre-RMSNorm y la codificacion posicional es RoPE con theta 10000. Los embeddings de entrada y salida estan atados.

El entrenamiento utilizo aproximadamente 250M tokens (unos 4,2 GB de texto mixto en ingles) durante cerca de 45 minutos en una unica GPU de consumo. El corpus incluye novelas ligeras, TinyStories, wikitext-103, OASST1, datos de instrucciones alpaca/dolly, corpus de conversacion cotidiana, problemas matematicos tipo GSM8K, MathInstruct, OpenMathReasoning-CoT y corpus de diccionarios y citas. Los splits de evaluacion de benchmarks fueron excluidos. No se documenta el uso de RLHF ni DPO.

## Capacidades

- Generacion de texto causal a nivel de byte, sin tokenizador, mediante el metodo `generate_bytes`.
- Procesamiento de cualquier texto UTF-8, incluidos idiomas y simbolos no presentes en el corpus de entrenamiento.
- Razonamiento aritmetico y resolucion de problemas matematicos basicos (entrenado con datos tipo GSM8K y MathInstruct).
- Seguimiento de instrucciones y conversacion (datos OASST1, alpaca/dolly).
- Generacion de texto narrativo y creativo (novelas ligeras, TinyStories).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no documentadas; el byte-level permite entrada en cualquier idioma, pero el entrenamiento es mayoritariamente en ingles.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Investigacion de arquitecturas de atencion: el modelo sirve como banco de pruebas reproducible para estudiar GLA y XSA en un entorno de entrenamiento de menos de una hora en una GPU de consumo.
- Experimentos con modelado byte-level: permite analizar como aprende un modelo sin tokenizador, comparando su comportamiento en tareas de continuacion de texto frente a modelos con vocabulario subword.
- Educacion y docencia: su tamano (2,96M de parametros) y su entrenamiento rapido lo hacen adecuado para demostrar el ciclo completo de entrenamiento e inferencia de un LLM en cursos y talleres.
- Generacion de texto creativo corto: con 512 tokens de contexto puede producir micro-relatos o continuaciones de texto en ingles, util para prototipos de interfaces generativas.
- Pruebas de infraestructura de despliegue: sirve para validar pipelines de carga de safetensors con codigo personalizado, inferencia con cache KV latente y evaluacion con `lm-evaluation-harness` antes de escalar a modelos mayores.
- Evaluacion de robustez multilingue a nivel de byte: al aceptar cualquier UTF-8, permite estudiar como un modelo entrenado solo en ingles responde a entradas en otros idiomas o con caracteres especiales.
- Baseline en investigacion comparativa: como modelo pequeno con metricas publicadas en el Open SLM Leaderboard, puede usarse como referencia de partida en estudios de escalado.

## Benchmarks y rendimiento

Resultados 0-shot segun el protocolo del Open SLM Leaderboard, evaluados con `lm-evaluation-harness` y el protocolo oficial de ArithMark-3:

| Benchmark | Puntuacion |
|---|---|
| HellaSwag (acc_norm) | 25,93 |
| ARC-Easy (acc_norm) | 26,43 |
| ARC-Challenge (acc_norm) | 24,32 |
| ARC combinado | 25,37 |
| PIQA (acc_norm) | 51,41 |
| ArithMark-3 (acc_norm) | 29,80 |
| Int Index | 2,39 |

El Int Index se calcula como (HellaSwag + ARC + PIQA + 0,65·ArithMark-3)/3,65, con normalizacion N(score, chance) = 100·(score − chance)/(100 − chance) y valores de azar de 25/25/50/25. No se proporcionan comparaciones numericas con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (los pesos ocupan unos pocos MB; el repositorio indica 0,0 GB de tamano).
- GPU recomendadas: cualquier GPU con al menos unos pocos cientos de MB de VRAM; el entrenamiento se realizo en una unica GPU de consumo.
- Cabe en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.) e incluso en CPU para inferencia.
- Opciones de despliegue: Transformers con `trust_remote_code=True` (carga `modeling_minvoid.py`), script `run.py` incluido en el repositorio; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El modelo usa `generate_bytes` con un bucle de cache simple sobre la cache KV latente de GLA.

## Comparativa con modelos similares

No se dispone de datos de comparacion directa con otros modelos en la informacion proporcionada. Como referencia de categoria, MinVoid-1.0 se situa en el rango de modelos pequenos (menos de 10M de parametros) orientados a investigacion y experimentacion byte-level.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MinVoid-1.0 | 2,96M | 512 | Apache-2.0 | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Escala muy reducida: con 2,96M de parametros, la calidad de generacion y el conocimiento factual son limitados; no es adecuado para tareas de produccion que requieran precision.
- Riesgo elevado de alucinacion: al ser un modelo pequeno entrenado con ~250M tokens, es propenso a inventar contenido y a perder coherencia en generaciones largas.
- Contexto corto: la ventana de 512 tokens restringe conversaciones multi-turno y documentos largos.
- Idiomas: el entrenamiento es mayoritariamente en ingles; el rendimiento en castellano u otros idiomas no esta documentado y probablemente sea deficiente.
- API de generacion restringida: el modelo no soporta el metodo generico `model.generate()`; debe usarse `generate_bytes`, lo que limita la integracion con herramientas estandar.
- Requiere `trust_remote_code=True` para cargar codigo personalizado, lo que implica revisar `modeling_minvoid.py` antes de ejecutarlo en entornos de produccion.
- Licencia Apache-2.0: permite uso comercial, pero el autor no ofrece garantias sobre el modelo; conviene verificar los terminos de los datasets de entrenamiento subyacentes.
- Sin datos publicados sobre sesgos, seguridad o filtrado de contenido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sqersters/MinVoid-1.0
- Paper GLA (Grouped Latent Attention): https://arxiv.org/abs/2505.21487
- Paper XSA (Exclusive Self-Attention): https://arxiv.org/abs/2603.09078
- Open SLM Leaderboard: no disponible como enlace verificado en la informacion proporcionada.
- Repositorio de codigo o demo adicional: no disponible.
