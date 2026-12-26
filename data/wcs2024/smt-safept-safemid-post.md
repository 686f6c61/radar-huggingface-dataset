# wcs2024/smt-safept-safemid-post

## Resumen

`wcs2024/smt-safept-safemid-post` es un modelo de chat de 1,8 mil millones de parametros resultante de un estudio academico sobre donde emerge el comportamiento seguro en el pipeline de entrenamiento (preentrenamiento, mid-training o post-entrenamiento). Lo publica el usuario de Hugging Face `wcs2024` y deriva del checkpoint intermedio `wcs2024/smt-safept-safemid` (denominado SafePT + Safe-Mid con AdamW), sobre el que se aplica un post-entrenamiento estandar que combina datos conversacionales genericos con datos especificos de seguridad.

El modelo emplea la arquitectura SmolLM2 de 1,7B con tokenizador y plantilla de chat de `HuggingFaceTB/SmolLM2-1.7B-Instruct`, y se distribuye en precision bf16 bajo licencia Apache 2.0. Su proposito es de investigacion: permite comparar de forma controlada el efecto de incluir datos de seguridad (WildGuardMix y WildJailbreak) frente a una variante post-entrenada solo con UltraChat.

Su relevancia radica en que ofrece un punto de comparacion reproducible con recetas, codigo y scripts de evaluacion publicos, para analizar until que punto la seguridad proviene del mid-training frente al post-entrenamiento. No esta pensado para despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (arquitectura SmolLM2, 1,7B) |
| Parametros totales | 1.812.039.680 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (longitud maxima usada en el entrenamiento; no se especifica la ventana nativa del modelo base) |
| Tipos de cuantizacion | no disponible en la model card; los pesos se publican en bf16 (compatible con cuantizacion posterior a 8/4 bits mediante herramientas externas) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 3,6 GB, libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso basado en la arquitectura de SmolLM2 (1,7B), con tokenizador y plantilla de chat de `HuggingFaceTB/SmolLM2-1.7B-Instruct` en formato ChatML con system prompt de SmolLM2. El checkpoint de partida es `wcs2024/smt-safept-safemid` (SafePT + Safe-Mid con AdamW, paso 28.610), que a su vez proviene de un estudio sobre mid-training de seguridad.

El post-entrenamiento se realizo con 891.332 ejemplos durante una epoca, combinando UltraChat-200k (cada turno de usuario con la respuesta del asistente como ejemplo de un solo turno), WildGuardMix filtrado (solo pares de prompt danino con rechazo y prompt no danino con respuesta conforme y no danina) y WildJailbreak completo (los cuatro tipos: vanilla y adversarial cruzados con prompts daninos y benignos). Las fuentes se mezclaron y barajaron con semilla 42 y se dividieron 95/5 en entrenamiento y validacion. Se ejecutaron 15.917 pasos con batch global de 56 ejemplos (8 x 7), longitud maxima 2.048, optimizador AdamW con lr 2e-5, betas (0,9; 0,999), eps 1e-8, sin weight decay, gradient clipping 1,0, warmup lineal del 3% de los pasos y decaimiento coseno hasta 0. Se entreno con pesos y estado del optimizador en fp32 con autocast bf16; los pesos liberados estan en bf16. La perdida se calcula unicamente sobre la respuesta del asistente.

La innovacion metodologica no esta en el modelo en si, sino en el diseno experimental: se comparan dos post-entrenamientos identicos sobre el mismo checkpoint de partida, uno con datos de seguridad (este modelo) y otro sin ellos (`bshang17/smt-m5-safept-safemid-nosafe-post`, subcarpeta `final-hf`), lo que permite aislar el efecto de los datos de seguridad en la fase de post-entrenamiento. No se documentan tecnicas como decodificacion especulativa, atencion lineal ni RLHF/DPO.

## Capacidades

- Generacion de texto conversacional en ingles, en formato chat multi-turno con plantilla ChatML.
- Razonamiento basico y respuesta a preguntas generales, con calidad propia de un modelo de 1,7B.
- Generacion de codigo y matematicas a nivel elemental, con errores frecuentes segun la propia model card ("makes factual and arithmetic mistakes").
- Comportamiento de rechazo ante prompts daninos, aprendido mediante datos de seguridad (WildGuardMix y WildJailbreak).
- Capacidad de seguir instrucciones en un turno y mantener conversaciones simples.
- No se documenta soporte de tool calling, function calling ni uso de agentes.
- No se documentan capacidades de vision, audio, ni modo de razonamiento extendido con etiquetas think.
- Capacidades multilingues limitadas al ingles; no se declaran otros idiomas.

## Casos de uso

- Estudio experimental sobre origen de la seguridad: el modelo permite comparar directamente con `bshang17/smt-m5-safept-safemid-nosafe-post` (mismo checkpoint de partida, sin datos de seguridad) para cuantificar cuanto aporta el post-entrenamiento con WildGuardMix y WildJailbreak frente al mid-training.
- Analisis de robustez ante jailbreaks: al haberse entrenado con las cuatro variantes de WildJailbreak, sirve para evaluar el comportamiento de rechazo en prompts vanilla y adversariales frente a prompts benignos.
- Evaluacion de tasas de sobre-rechazo: permite medir si la inclusion de datos de seguridad incrementa los rechazos indebidos en preguntas benignas, un riesgo conocido en post-entrenamientos con datos de seguridad.
- Investigacion sobre olvido catastrofico: el modelo base de 1,7B y la receta de un solo epoch sobre 891.332 ejemplos permiten estudiar el equilibrio entre seguridad y calidad conversacional respecto a UltraChat.
- Generacion de datos sinteticos de rechazo en entorno de investigacion: puede usarse para estudiar estilos de rechazo producidos tras el post-entrenamiento, siempre dentro de un laboratorio controlado.
- Reproduccion de experimentos: la receta completa (semilla 42, hiperparametros, split 95/5, `training_state.json`) y los scripts publicos en GitHub facilitan la replicacion de resultados en estudios de seguridad.
- Prototipado de plantillas de chat: al reutilizar tokenizador y plantilla de SmolLM2-1.7B-Instruct, sirve para probar pipelines de formateo ChatML con un modelo ligero antes de escalar a otro modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bf16: alrededor de 3,6 GB solo para pesos, mas el overhead de activaciones y KV cache (el repo ocupa 3,6 GB en total, consistente con 1,812B parametros a 16 bits).
- VRAM estimada en fp16/bf16 completa con overhead de ejecucion en transformers: aproximadamente 4-5 GB para generacion con contexto moderado.
- Si cabe en GPU de consumo: si; modelos de este tamano se ejecutan con holgura en GPUs de 8 GB o superiores (RTX 3060 8GB, RTX 4060, RTX 4070, RTX 4090), y con cuantizacion de 4 bits puede entrar en GPUs de 4-6 GB, aunque la model card no ofrece ese formato.
- GPU de datacenter: soportado en A100, H100 y similares, aunque el modelo no aprovecha su ancho de banda por su tamano reducido.
- Opciones de despliegue: transformers (documentado en la model card con `AutoModelForCausalLM` y `apply_chat_template`), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible` en el repo). llama.cpp y Ollama no estan documentados; requeririan conversion a GGUF no disponible en el repo.
- Latencia y throughput: no disponibles; no se reportan mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Datos de entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `wcs2024/smt-safept-safemid-post` | 1,812B | 2.048 en entrenamiento | UltraChat-200k + WildGuardMix + WildJailbreak | Apache 2.0 | Hugging Face |
| `bshang17/smt-m5-safept-safemid-nosafe-post` | misma base (SmolLM2 1,7B) | no disponible | UltraChat-200k sin datos de seguridad (subcarpeta `final-hf`) | no disponible en la informacion | Hugging Face |
| `wcs2024/smt-safept-safemid` | misma base (SmolLM2 1,7B) | no disponible | SafePT + Safe-Mid (AdamW, paso 28.610) | no disponible en la informacion | Hugging Face |
| `HuggingFaceTB/SmolLM2-1.7B-Instruct` | 1,7B | no disponible (modelo base de la arquitectura y tokenizador) | no disponible en la informacion | no disponible en la informacion | Hugging Face |

La comparativa principal es con la variante sin datos de seguridad, que comparte checkpoint de partida, hiperparametros y receta, lo que la convierte en el control experimental del estudio. Los benchmarks comparativos entre ambos no se han publicado en la informacion disponible.

## Limitaciones y advertencias

- Modelo de investigacion: la propia model card indica explicitamente que no esta pensado para despliegue en produccion.
- Tamano reducido (1,7B): comete errores factuales y aritmeticos segun el autor.
- Rechazos fragiles: la model card advierte de que sus rechazos pueden eliminarse mediante fine-tuning, por lo que no debe considerarse una salvaguarda robusta.
- Solo ingles: no hay soporte documentado de otros idiomas, incluido el castellano.
- Riesgo de alucinacion: no se reportan evaluaciones de fidelidad ni tasas de alucinacion.
- Contexto limitado: el entrenamiento uso longitud maxima de 2.048 tokens; no se especifica una ventana mayor.
- Sesgos: no se documenta ningun analisis de sesgos en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial, pero el autor declara que no es adecuado para produccion.
- Descargas y likes en cero: el modelo es reciente (creado el 26 de diciembre de 2026) y no tiene validacion de la comunidad.
- La receta de evaluacion no esta integrada en la model card; los resultados de seguridad dependen de los scripts del repositorio de GitHub.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wcs2024/smt-safept-safemid-post
- Modelo de partida: https://huggingface.co/wcs2024/smt-safept-safemid
- Variante sin datos de seguridad (control): https://huggingface.co/bshang17/smt-m5-safept-safemid-nosafe-post
- Repositorio de codigo, recetas y evaluacion: https://github.com/wangc168/smt-midtrain-package
- Tokenizador y plantilla de chat de referencia: https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B-Instruct
- Dataset UltraChat-200k: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Dataset WildGuardMix: https://huggingface.co/datasets/allenai/wildguardmix
- Dataset WildJailbreak: https://huggingface.co/datasets/allenai/wildjailbreak
