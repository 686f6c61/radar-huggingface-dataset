# ScAGI/halo-gemma4-12b-maths-lora-v2

## Resumen

Este repositorio contiene un adaptador LoRA (r16) entrenado sobre el modelo base `google/gemma-4-12B-it` para mejorar su rendimiento en razonamiento matematico. Lo desarrolla ScAGI como entrada para la competicion Halo, y aplica una estrategia de post-entrenamiento basada en STaR (Self-Taught Reasoner) con rejection sampling: solo se entrena con soluciones generadas por el propio modelo que resultan verificadas como correctas. El resultado reportado es una mejora de +1,4 puntos en una porcion fija de 500 problemas del split de test de MATH (80,4% frente a 79,0% del modelo stock), con ganancias en cuatro de los cinco niveles de dificultad y sin retrocesos.

La relevancia del trabajo es metodologica: la version v1 de este mismo autor habia empeorado el modelo al entrenar con datos externos (MetaMathQA), degradando GSM8K de 98,0% a 88,4%. La v2 corrige el diagnostico usando datos en el propio estilo y formato del modelo, verificados por respuesta, evitando el desajuste de distribucion. El autor reconoce explicitamente que la mejora no es estadisticamente significativa (McNemar p ≈ 0,14), por lo que debe leerse como una ganancia modesta y genuina, no como un avance disruptivo.

El repositorio pesa 0,3 GB y contiene unicamente el adaptador (no los pesos completos del modelo base), los scripts de evaluacion y entrenamiento, y los registros de generacion por pregunta. La licencia declarada es Apache 2.0, aunque el modelo base Gemma tiene sus propios terminos de uso que deben respetarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (r16, alpha 32) sobre transformer decoder-only `google/gemma-4-12B-it` |
| Parametros totales | 12B en el modelo base; el adaptador LoRA no reporta recuento propio |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors bf16; la cuantizacion depende del modelo base) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (adaptador); el modelo base Gemma tiene terminos propios |
| Formato de pesos | safetensors (adaptador en `adapter/`, se fusiona sobre el base) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un transformer decoder-only de 12B parametros con el base congelado en bf16. El LoRA usa rango 16, alpha 32, dropout 0 y targets en todas las capas lineales. El entrenamiento es SFT con perdida calculada solo sobre la respuesta, con secuencias construidas en el formato exacto de inferencia (prompt de generacion + respuesta + tokens de cierre de turno 106/107), longitud maxima 1536 sin descartes. Se uso lr 5e-5 con schedule coseno, warmup del 3%, 1 epoca, batch efectivo 16 (8 x grad-accum 2) y optimizador adamw_torch.

Los datos de entrenamiento (`star_train.jsonl`, 1.222 ejemplos) se generaron por rejection sampling sobre el split de entrenamiento de MATH (7.500 problemas), nunca sobre el de test. El modelo stock muestreo k=4 con temperatura 0,8, top_p 0,95 y maximo 560 tokens nuevos, semilla 42. Una muestra se conservaba solo si su respuesta final en `\boxed{}` coincidia con la respuesta gold, con un maximo de 2 muestras por problema, truncando cada respuesta justo tras el ultimo `\boxed{}`. El rendimiento fue aproximadamente del 45% de problemas con alguna muestra valida, con mezcla por nivel L1 175 / L2 347 / L3 312 / L4 248 / L5 140. El trabajo de muestreo termino en un out-of-memory de GPU tras unas 2,7 horas y se entreno con el ultimo checkpoint de dataset subido periodicamente (1.222 ejemplos). El coste total del programa v2, incluyendo intentos fallidos de infraestructura, fue de unos 15-17 dolares en HF Jobs con A100-large.

## Capacidades

- Razonamiento matematico paso a paso: genera cadenas de razonamiento y encapsula la respuesta final en `\boxed{}`, formato sobre el que se entreno.
- Resolucion de problemas de MATH en siete materias (algebra, counting and probability, geometry, intermediate algebra, number theory, prealgebra, precalculus).
- Generacion de texto general y conversacion multi-turno heredadas del modelo base Gemma 4 12B-it.
- Capacidades de codigo, matematicas y conocimiento general heredadas del base (no evaluadas especificamente en este adaptador).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada (la model card no menciona etiquetas think).

## Casos de uso

- Evaluacion de tecnicas de post-entrenamiento: el repositorio incluye scripts (`run_stage1.py`, `run_stage1b.py`, `run_stage2.py`) y registros por pregunta que permiten reproducir el pipeline STaR y comparar contra el modelo stock con el mismo harness.
- Investigacion en rejection sampling: sirve como caso de estudio de como el filtrado por verificacion de respuesta evita el desajuste de estilo que degrada modelos (el fallo documentado de la v1 con MetaMathQA).
- Tutorizacion matematica con verificacion: para problemas de nivel secundaria y competicion, el modelo produce soluciones paso a paso y una respuesta final en `\boxed{}` facilmente extraible y validable de forma automatica.
- Generacion de datasets sinteticos verificados: el propio adaptador puede usarse para producir soluciones candidatas que se filtren por respuesta gold y alimenten futuras rondas de STaR.
- Benchmarking de robustez por dificultad: con la evaluacion por niveles (L1 a L5) se puede medir el comportamiento en problemas faciles frente a dificiles y detectar donde falla el razonamiento.
- Base para fine-tuning adicional en dominios matematicos especificos: al ser un adaptador LoRA ligero (0,3 GB), se puede componer o reentrenar sobre el base sin tocar los pesos completos.
- Despliegue en entornos con recursos limitados: el adaptador se fusiona sobre el base y se sirve con las mismas herramientas que el modelo original, sin coste adicional de memoria en inferencia.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre una porcion fija de 500 problemas del split de test de MATH (shuffle semilla 123, precomprometida antes de entrenar), decodificacion greedy, max_new_tokens 1024:

| Modelo | Precision MATH (500) | Correctas | Truncadas a 1024 tok |
|---|---|---|---|
| Stock `google/gemma-4-12B-it` | 79,0% | 395 | 70 |
| Este LoRA (STaR, 1 epoca, lr 5e-5) | 80,4% | 402 | 68 |

Desglose por nivel de dificultad (correctas / n):

| Nivel | n | Stock | Ajustado |
|---|---|---|---|
| Level 1 | 51 | 48 | 48 |
| Level 2 | 103 | 86 | 88 |
| Level 3 | 109 | 96 | 97 |
| Level 4 | 120 | 89 | 90 |
| Level 5 | 117 | 76 | 79 |

Analisis pareado por pregunta: ambas correctas 387, solo stock 8, solo ajustado 15, ambas incorrectas 90 (neto +7). La longitud media de generacion apenas cambio (640 a 631 tokens), por lo que la ganancia no es un artefacto de longitud. Con 23 pares discordantes, la mejora de +1,4 puntos no es estadisticamente significativa (McNemar chi-cuadrado ≈ 2,1, p ≈ 0,14). No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) para este adaptador en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica para el adaptador; depende del modelo base Gemma 4 12B-it y de la cuantizacion elegida. En bf16 el base de 12B requiere del orden de 24 GB de VRAM solo para pesos, mas overhead de activaciones y KV cache.
- GPU recomendadas: el autor ejecuto evaluacion y entrenamiento en A100-large via HF Jobs. Para inferencia del base en bf16 se recomienda A100 40/80 GB o H100; con cuantizacion a 8 bits o 4 bits puede caber en GPUs consumer de 24 GB (RTX 3090/4090) y potencialmente en 16 GB con cuantizacion agresiva.
- Cabe en GPU consumer: el adaptador en si ocupa 0,3 GB, pero requiere cargar el base completo. Con cuantizacion 4-bit es viable en RTX 4090 (24 GB); en 16 GB no disponible en la informacion proporcionada.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama tras fusionar el adaptador sobre el base y convertir a GGUF; el adaptador se fusiona con `merge_and_unload` de PEFT o equivalente antes de servir.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El autor reporta que el muestreo STaR tardo unas 2,7 horas antes de agotar memoria, pero no se dan cifras de throughput de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MATH | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este LoRA (ScAGI/halo-gemma4-12b-maths-lora-v2) | 12B base + LoRA r16 | No disponible | 80,4% (500 test) | Apache 2.0 (adaptador) | Hugging Face |
| `google/gemma-4-12B-it` (stock) | 12B | No disponible | 79,0% (misma porcion) | Terminos Gemma | Hugging Face |
| ScAGI/halo-gemma4-12b-maths-lora (v1) | 12B base + LoRA | No disponible | No reportado en MATH; GSM8K 88,4% (vs 98,0% stock) | Apache 2.0 | Hugging Face |

La comparativa se limita a las variantes del mismo base y al modelo original, ya que la informacion proporcionada no incluye datos de otros modelos matematicos comparables (por ejemplo, variantes especializadas de 7B a 13B). La v1 se incluye porque el autor la cita explicitamente como antecedente fallido: entrenar con MetaMathQA externo degrado GSM8K en 9,6 puntos, mientras que la v2 con datos propios verificados evita ese desajuste.

## Limitaciones y advertencias

- La mejora de +1,4 puntos no es estadisticamente significativa (McNemar p ≈ 0,14) con solo 23 pares discordantes; debe interpretarse como una ganancia modesta y medida en una unica porcion fija, no como un salto de capacidad.
- Evaluacion sobre una sola porcion de 500 problemas y una sola semilla de entrenamiento; no hay validacion cruzada ni evaluacion en otros splits o datasets.
- El conjunto de entrenamiento esta sesgado hacia problemas faciles (el rejection sampling rinde mas en niveles bajos), aunque el mayor avance se dio en Level 5 (+3).
- Las truncaciones apenas mejoraron (70 a 68 de 500 generaciones alcanzan el limite de 1024 tokens); la mayoria de errores restantes son fallos genuinos de razonamiento (90 problemas incorrectos en ambos lados).
- Riesgo de alucinacion inherente al modelo base: no se han medido tasas de alucinacion especificas para este adaptador.
- Sesgos conocidos del modelo base: no documentados en la informacion proporcionada.
- Restricciones de licencia: el adaptador declara Apache 2.0, pero el modelo base Gemma tiene terminos de uso propios que deben cumplirse para uso comercial; verificar la compatibilidad antes de desplegar en produccion.
- El adaptador no incluye los pesos completos del base; es necesario descargar `google/gemma-4-12B-it` por separado y fusionar.
- El trabajo de muestreo termino en out-of-memory y se entreno con un checkpoint parcial del dataset (1.222 ejemplos de aproximadamente 1.450 en memoria), lo que puede limitar la cobertura.
- Idiomas soportados no documentados; el entrenamiento fue exclusivamente en ingles matematico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ScAGI/halo-gemma4-12b-maths-lora-v2
- Version v1 del autor: https://huggingface.co/ScAGI/halo-gemma4-12b-maths-lora
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Dataset MATH (EleutherAI/hendrycks_math): https://huggingface.co/datasets/EleutherAI/hendrycks_math
- Paper STaR (Self-Taught Reasoner): no disponible en la informacion proporcionada
- Paper Gemma: no disponible en la informacion proporcionada
- Repositorio de scripts: incluido en el propio repo del modelo (`run_stage1.py`, `run_stage1b.py`, `run_stage2.py`)
- Demo: no disponible en la informacion proporcionada
