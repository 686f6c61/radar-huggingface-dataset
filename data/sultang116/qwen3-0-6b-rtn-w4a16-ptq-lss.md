# Sultang116/Qwen3-0.6B-RTN-W4A16-PTQ-LSS

## Resumen

Qwen3-0.6B-RTN-W4A16-PTQ-LSS es un checkpoint cuantizado del modelo Qwen/Qwen3-0.6B, publicado por el usuario Sultang116 como parte de un conjunto controlado de experimentos sobre cuantizacion post-entrenamiento (PTQ) y su efecto en simulacion social basada en LLM. No se trata de un modelo nuevo entrenado desde cero, sino de una derivacion del Qwen3-0.6B en bfloat16 a la que se ha aplicado cuantizacion de solo pesos de 4 bits mediante el metodo RTN (round-to-nearest), sin calibracion.

El modelo conserva la arquitectura y el conocimiento del Qwen3-0.6B original (596 millones de parametros), pero reduce el peso de los pesos a 4 bits enteros con grupo de 128 y esquema simetrico, manteniendo las activaciones en bfloat16 (W4A16). El objetivo declarado es servir como una celda de una cuadricula experimental en la que la cuantizacion es la variable independiente, comparando RTN, GPTQ y AWQ a 8 y 4 bits frente al modelo base en tareas de prediccion de respuestas de encuesta y efectos de tratamiento.

Su relevancia es principalmente metodologica: ofrece una receta reproducible, huellas de integridad (SHA-256 por fichero y `ckpt_sha`) y una medicion de calidad en perplejidad (WikiText-2) que documenta el coste de la cuantizacion agresiva a 4 bits. No esta pensado como modelo de produccion general, sino como material de investigacion para estudiar como la PTQ afecta al comportamiento de LLM en simulacion social.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), derivada del Qwen/Qwen3-0.6B |
| Parametros totales | 596.049.920 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del Qwen3-0.6B base) |
| Tipos de cuantizacion | W4A16: pesos int4 grupo 128 simetrico, activaciones bfloat16; `lm_head` en bfloat16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (heredada de Qwen/Qwen3-0.6B) |
| Formato de pesos | safetensors con compressed-tensors `pack-quantized`; compatible con vLLM |

## Arquitectura y entrenamiento

El checkpoint parte del Qwen3-0.6B en bfloat16, revision `c1899de289a04d12100db370d81485cdf75e47ca`. Sobre esa base se aplica cuantizacion de solo pesos RTN (round-to-nearest, sin calibracion): pesos a int4 con estrategia de grupo de tamano 128, simetrica, observador `memoryless_minmax`; las activaciones se mantienen en bfloat16. La capa `lm_head` se excluye de la cuantizacion y permanece en bfloat16. El formato de almacenamiento es `pack-quantized` de compressed-tensors.

No hay entrenamiento adicional ni ajuste fino: es una transformacion puramente post-entrenamiento. Las herramientas registradas son llm-compressor 0.14.0.1 y compressed-tensors 0.19.0, y el checkpoint se verifico cargando y generando con vLLM 0.25.0 usando el kernel Marlin. La receta exacta esta en `recipe.yaml` y los metadatos de construccion en `agent30_build.json`. No se dispone de informacion sobre el dataset de preentrenamiento del modelo base ni sobre fases de RLHF/DPO en esta ficha.

## Capacidades

- Generacion de texto autoregresiva, heredada del Qwen3-0.6B base.
- Razonamiento y conocimiento general en la medida en que lo soporte el modelo base de 0.6B.
- Generacion de codigo y matematicas basicas, limitada por el tamano del modelo base.
- Capacidades multilingues: no documentadas en la informacion disponible.
- Tool calling / function calling: no documentado para este checkpoint.
- Soporte de agentes y razonamiento multi-paso: no documentado; el modelo base Qwen3 incluye modo de razonamiento con etiquetas think, pero no se confirma su comportamiento tras la cuantizacion.
- Uso previsto declarado: investigacion sobre el efecto de la PTQ en simulacion social (prediccion de respuestas de encuesta y efectos de tratamiento).

## Casos de uso

- Estudio de sensibilidad a la cuantizacion: usar este checkpoint como una celda de la cuadricula experimental para medir como RTN W4A16 altera las predicciones frente al Qwen3-0.6B en bf16, manteniendo constantes receta, datos de calibracion y versiones de herramientas.
- Simulacion social de encuestas: generar respuestas sinteticas de encuesta con el modelo cuantizado y comparar la distribucion de respuestas con la del modelo base para cuantificar el sesgo introducido por la PTQ.
- Prediccion de efectos de tratamiento: emplear el modelo en tareas de estimacion de efectos de tratamiento dentro de experimentos de simulacion, comparando resultados con el bf16 de referencia.
- Reproducibilidad de experimentos: verificar la integridad del checkpoint mediante `ckpt_sha` y los hashes SHA-256 de `SHA256SUMS` antes de incluirlo en un pipeline de evaluacion.
- Despliegue ligero en vLLM: servir el modelo con `vllm serve` en entornos con VRAM limitada para pruebas de inferencia a bajo coste, aprovechando el kernel Marlin.
- Comparativa de metodos de cuantizacion: enfrentar este checkpoint RTN contra las variantes GPTQ y AWQ de la misma coleccion para evaluar el compromiso entre tamano, velocidad y calidad.
- Docencia y prototipado: usar un modelo de 0.6B cuantizado a 4 bits como ejemplo practico de PTQ y de formato compressed-tensors en cursos o talleres.

## Benchmarks y rendimiento

Unica metrica publicada: perplejidad de tokens en WikiText-2 raw test (ventanas no solapadas de 2048 tokens, criterio de los papers de GPTQ/AWQ).

| Modelo | Token PPL | Incremento de PPL |
|---|---|---|
| Qwen3-0.6B (bf16) | 20.950 | — |
| este modelo (RTN W4A16) | 29.269 | +39.71% |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 0.5 GB; los pesos int4 con grupo 128 y `lm_head` en bf16 caben holgadamente en GPUs de consumo. Con overhead de contexto y cache KV, se puede operar en torno a 1-2 GB de VRAM para secuencias cortas.
- GPU recomendadas: cualquier GPU con soporte de kernel Marlin en vLLM 0.25.0; tarjetas consumer como RTX 3060, RTX 4060, RTX 4090 son suficientes. En A100/H100 el modelo es trivial en memoria.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con al menos 2-4 GB de VRAM.
- Opciones de despliegue: vLLM (verificado con 0.25.0 y kernel Marlin) es la via documentada; otros backends compatibles con compressed-tensors o GGUF no estan confirmados en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | PPL WikiText-2 | Licencia |
|---|---|---|---|---|---|
| Este modelo (RTN W4A16) | 596 M | no disponible | int4 W4A16, grupo 128 | 29.269 | Apache-2.0 |
| Qwen3-0.6B (bf16) | 596 M | no disponible | ninguna | 20.950 | Apache-2.0 |
| Variantes GPTQ/AWQ de la coleccion PTQ-LSS | 596 M | no disponible | int4/int8 | no disponible en esta ficha | Apache-2.0 |

Las variantes GPTQ y AWQ de la misma coleccion (PTQ-LSS) son las alternativas mas directas, ya que comparten receta y datos de calibracion; sus valores de perplejidad no se recogen en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de calidad notable: la perplejidad aumenta un 39.71% respecto al bf16 en WikiText-2, un coste alto atribuible a RTN sin calibracion a 4 bits.
- No es un modelo de produccion: el autor lo declara explicitamente como checkpoint de investigacion y no lo evalua para otros usos.
- Alucinacion: no se han publicado evaluaciones de fidelidad; el modelo base de 0.6B ya tiene capacidad limitada y la cuantizacion puede agravarla.
- Idiomas y contexto: no se documentan idiomas soportados ni longitud de contexto efectiva tras la cuantizacion.
- Sesgos: no se documentan evaluaciones de sesgo; los sesgos del modelo base se heredan y pueden amplificarse por la PTQ.
- Licencia comercial: Apache-2.0 permite uso comercial, pero el autor no garantiza idoneidad para produccion.
- Integridad: conviene verificar `ckpt_sha` y los hashes de `SHA256SUMS` antes de usar el checkpoint en experimentos.
- Compatibilidad: solo se confirma carga y generacion con vLLM 0.25.0 y kernel Marlin; otros backends no estan verificados.

## Enlaces

- Hugging Face: https://huggingface.co/Sultang116/Qwen3-0.6B-RTN-W4A16-PTQ-LSS
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Coleccion PTQ-LSS: https://huggingface.co/collections/Sultang116/ptq-lss-quantized-checkpoints-6b0ea34609df1e0aa919a10a
- Codigo del estudio: https://anonymous.4open.science/r/ptq-lss-6112
