# wcs2024/smt-safept-hqmid-post

## Resumen

`wcs2024/smt-safept-hqmid-post` es un modelo de chat de 1,7B de parametros desarrollado por el usuario `wcs2024` en el marco de un estudio sobre el origen del comportamiento de seguridad a lo largo del pipeline de entrenamiento (pre-entrenamiento, mid-training y post-training). Se obtiene aplicando un post-training estandar con datos de seguridad sobre el checkpoint intermedio `wcs2024/smt-safept-hqmid` (paso 19.073), que a su vez parte de la arquitectura SmolLM2 de 1,7B.

El modelo resuelve una pregunta de investigacion concreta: comparar un post-training con datos de seguridad frente a otro identico sin ellos (publicado como `bshang17/smt-m5-safept-hqmid-nosafe-post`), para aislar la contribucion de la fase de post-training a las capacidades de rechazo de peticiones daninas. Los pesos se distribuyen en formato safetensors y bf16, con licencia Apache 2.0, y el modelo esta orientado exclusivamente a investigacion, no a despliegue en produccion.

Su relevancia actual es metodologica: ofrece un punto de control reproducible con hiperparametros, mezcla de datos y semilla documentados, util para estudiar como se transfieren o se pierden los comportamientos de seguridad entre fases de entrenamiento en modelos pequenos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (arquitectura SmolLM2) |
| Parametros totales | 1.812.039.680 (1,7B) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 2.048 tokens (longitud maxima usada en el post-training; no se documenta otra) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo es un transformer causal denso de 1,7B de parametros con la arquitectura SmolLM2 y el tokenizador y plantilla de chat de `HuggingFaceTB/SmolLM2-1.7B-Instruct`. El post-training se realizo durante 15.917 pasos con batch global de 56 ejemplos (8 x 7) y longitud maxima de 2.048 tokens, optimizador AdamW con lr 2e-5, betas (0,9, 0,999), eps 1e-8, sin weight decay, gradient clipping de 1,0 y semilla 42. El schedule es un warmup lineal durante el 3% de los pasos seguido de decaimiento coseno hasta 0. El entrenamiento se ejecuto en fp32 para pesos y estado del optimizador con autocast en bf16, y los pesos liberados estan en bf16.

Los datos de post-training suman 891.332 ejemplos en una epoca y combinan tres fuentes: UltraChat-200k (`train_sft`, convirtiendo cada turno de usuario con su respuesta en un ejemplo de un solo turno), WildGuardMix filtrado para conservar solo pares (prompt danino, rechazo) y (prompt no danino, respuesta conforme y no danina), y WildJailbreak en sus cuatro tipos (vanilla y adversarial, daninos y benignos, usando el prompt adversarial en las filas adversariales). Las fuentes se mezclaron, se barajaron con semilla 42 y se dividieron 95/5 en train y validacion. La perdida se calcula unicamente sobre la respuesta del asistente.

## Capacidades

- Generacion de texto conversacional en un solo turno y multi-turno en ingles, con plantilla ChatML y prompt de sistema de SmolLM2.
- Comportamiento de rechazo ante peticiones daninas, aprendido de los pares de WildGuardMix y de los ejemplos adversariales de WildJailbreak.
- Manejo de prompts de jailbreak de tipo vanilla y adversarial, por inclusion explicita de esas filas en el corpus.
- Razonamiento basico y respuesta a preguntas, limitado por el tamano de 1,7B.
- Generacion de codigo y aritmetica elemental, con errores frecuentes segun la propia model card.
- No dispone de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido; no se documentan.
- Soporte unicamente en ingles; no se documentan capacidades multilingues.

## Casos de uso

- Estudio comparativo del origen de la seguridad: el checkpoint permite entrenar y evaluar la misma receta con y sin datos de seguridad y comparar las tasas de rechazo frente a `bshang17/smt-m5-safept-hqmid-nosafe-post`, aislando el efecto del post-training.
- Investigacion sobre transferencia entre fases: al partir de un checkpoint de mid-training sin datos de seguridad (`wcs2024/smt-safept-hqmid`), sirve para medir cuanta seguridad se puede inculcar solo en post-training sobre un modelo base previamente no alineado.
- Evaluacion de robustez frente a jailbreaks: los datos de WildJailbreak permiten trazar la curva de rechazo en prompts adversariales y comparar con modelos entrenados solo con datos benignos.
- Analisis de degradacion por sobre-rechazo: al incluir ejemplos benignos de WildJailbreak y respuestas conformes de WildGuardMix, es util para medir falsos positivos de rechazo en prompts legitimos.
- Banco de pruebas de pipelines de post-training: los hiperparametros, la mezcla de datos y la semilla estan documentados al detalle, lo que permite reproducir el entrenamiento en entornos academicos con GPU de consumo.
- Generacion de respuestas de referencia en ingles para anotacion de datasets de seguridad: el modelo produce rechazos en formato chat que pueden usarse como plantillas base antes de revision humana, dado su bajo coste de inferencia.
- Estudio de escalado de seguridad: comparar su comportamiento con el de modelos mayores post-entrenados con datos similares ayuda a caracterizar como escala la alineacion con el tamano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,6-4 GB en bf16 (1,7B de parametros); alrededor de 1-1,2 GB en cuantizacion de 4 bits, aunque el autor no publica cuantizaciones.
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM para bf16; A100, H100 o L40S para lotes grandes; RTX 4090 y RTX 3090 son suficientes con holgura.
- Cabe en GPU de consumo: si, en tarjetas con 6-8 GB o mas (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores), y en Apple Silicon con memoria unificada de 8 GB o mas.
- Opciones de despliegue: transformers con `AutoModelForCausalLM` (uso documentado por el autor), text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible` en el Hub), vLLM o llama.cpp/Ollama tras conversion a GGUF, no documentada por el autor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `wcs2024/smt-safept-hqmid-post` | 1,7B | 2.048 | Chat con datos de seguridad (post-training) | Apache 2.0 | Hugging Face, 0 descargas |
| `bshang17/smt-m5-safept-hqmid-nosafe-post` | 1,7B | 2.048 | Mismo post-training sin datos de seguridad | no disponible | Hugging Face (subcarpeta `final-hf`) |
| `wcs2024/smt-safept-hqmid` | 1,7B | no disponible | Checkpoint de mid-training sin datos de seguridad, base del modelo | no disponible | Hugging Face |
| `HuggingFaceTB/SmolLM2-1.7B-Instruct` | 1,7B | no disponible | Modelo instructivo general de referencia, origen del tokenizador y plantilla | no disponible | Hugging Face |

## Limitaciones y advertencias

- Modelo de investigacion: el autor indica explicitamente que no esta pensado para despliegue en produccion.
- Tamano reducido: comete errores factuales y aritmeticos con frecuencia.
- Rechazos fragiles: el autor advierte que los rechazos pueden eliminarse mediante fine-tuning.
- Sesgos conocidos: no documentados en la model card; al entrenarse sobre UltraChat, WildGuardMix y WildJailbreak, hereda los sesgos de esas fuentes.
- Riesgo de alucinacion: alto por el tamano del modelo; no se publican evaluaciones de fidelidad.
- Cobertura idiomatica: solo ingles; el rendimiento fuera del ingles no esta evaluado.
- Contexto corto: la receta de post-training usa 2.048 tokens como maximo; no se documenta soporte para ventanas mayores.
- Licencia Apache 2.0: permite uso comercial y modificaciones con atribucion, pero el autor desaconseja el despliegue por las limitaciones tecnicas anteriores.
- Ausencia de benchmarks: no hay metricas publicadas de seguridad, utilidad o robustez, por lo que la evaluacion debe realizarse por cuenta del usuario.
- Modelo recien publicado: 0 descargas y 0 likes en el momento de la consulta; no hay validacion externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wcs2024/smt-safept-hqmid-post
- Checkpoint base de mid-training: https://huggingface.co/wcs2024/smt-safept-hqmid
- Variante post-entrenada sin datos de seguridad: https://huggingface.co/bshang17/smt-m5-safept-hqmid-nosafe-post
- Codigo, recetas y scripts de evaluacion: https://github.com/wangc168/smt-midtrain-package
- Modelo de referencia para tokenizador y plantilla: https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B-Instruct
- Dataset UltraChat-200k: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Dataset WildGuardMix: https://huggingface.co/datasets/allenai/wildguardmix
- Dataset WildJailbreak: https://huggingface.co/datasets/allenai/wildjailbreak
