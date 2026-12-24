# OpenUncensored/Ling-3.2-flash-Uncensored

## Resumen

Ling-3.2-flash-Uncensored es una variante "abliterated" del modelo inclusionAI/Ling-3.2-flash, un transformer MoE híbrido de 560.000 millones de parámetros totales con aproximadamente 25.000 millones activos por token, atención lineal híbrida, capacidad de visión y una ventana de contexto de 1 millón de tokens. Lo publica el usuario OpenUncensored sobre el checkpoint FP8 original de inclusionAI, manteniendo el mismo formato y tamano (block-scaled e4m3 con escalas de 128x128) y modificando unicamente los escritores residuales (proyecciones de salida de atención, `down_proj` del experto compartido y `down_proj` de los 512 expertos enrutados) de las capas 8 a 63.

El objetivo del modelo es eliminar los rechazos (refusals) del checkpoint original mediante ablación direccional, con un ajuste orientado a minimizar el drift en prompts benignos. Segun la model card, sobre 100 peticiones dañinas retenidas (no usadas para encontrar la direccion de edicion), el modelo original respondia por completo 0 veces con thinking desactivado y 1 con thinking activado, mientras que esta variante lo hace 87 y 88 veces respectivamente, manteniendo el rendimiento en MMLU (83,0 % frente a 83,7 %), la abstención en SQuAD 2.0 y HLE sin cambios estadisticamente significativos.

Es relevante para desarrolladores e investigadores que necesitan evaluar modelos de gran escala sin rechazos editoriales, o estudiar tecnicas de ablacion direccional en modelos MoE de frontera. El checkpoint pesa 574,7 GB en el Hub y esta licenciado bajo MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido con atención lineal (KDA/MLA) y torre de vision; libreria transformers con `bailing_moe_v3_vl` y `custom_code` |
| Parametros totales | 572.572.234.288 (~572,6 B) |
| Parametros activos | ~25 B (segun model card) |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | FP8 block-scaled e4m3 con escalas 128x128 en el checkpoint publicado; otras cuantizaciones no disponibles en la informacion |
| Idiomas soportados | Ingles (`en`, segun metadatos) |
| Licencia | MIT |
| Formato de pesos | safetensors (transformers), con archivo adicional `edit.safetensors` que contiene las direcciones B y la intensidad por capa |
| Modelo base | inclusionAI/Ling-3.2-flash |
| Relacion con el base | finetune (ablacion direccional sobre pesos FP8) |
| Tamano del repo | 574,7 GB |
| Descargas / likes | 414 / 4 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Ling-3.2-flash original: un MoE con 560 B de parametros totales y 25 B activos, atencion lineal hibrida (KDA o MLA segun la proyeccion de salida de atencion editada), MTP (multi-token prediction) y una torre de vision, lo que lo convierte en un modelo vision-lenguaje. Incluye 512 expertos enrutados mas un experto compartido por capa. No es un entrenamiento nuevo: el checkpoint base se edita directamente.

La edicion ("abliteration") se realizo en tres pasos documentados por el autor. Primero, se leyo el residual stream a la entrada de las 72 capas en el ultimo token del prompt para 128 prompts dañinos y 128 benignos, con thinking activado y desactivado, en los pesos FP8 originales dentro de SGLang; la diferencia dañino menos benigno se vuelve separable a partir de la capa 26 y alcanza su maximo entre las capas 30 y 45, y como los modos thinking y chat rechazan segun direcciones distintas (coseno 0,3-0,6), se construye por capa una base de rango 2 B con la media benigna proyectada fuera. Segundo, se aplica `W' = W − 1.5 · B·Bᵀ·W` en el lado de salida a todos los escritores residuales de las capas 8 a 63 (proyeccion de salida de atencion KDA `o_proj` o MLA `dense`, `down_proj` del experto compartido y `down_proj` de los 512 expertos enrutados), eligiendo la configuracion entre 33 ajustes evaluados por rechazos frente a KL en prompts benignos retenidos. Tercero, la edicion se calcula en float32 sobre los pesos desquantizados y se re-codifica en FP8 sobre la escala original de cada bloque, con cuatro rondas de correccion del error de redondeo, logrando un componente de rechazo de -0,50x el original (objetivo 1-1,5 = -0,5, error maximo 0,003) en los 28.784 tensores editados; el resto del checkpoint es identico byte a byte al original.

## Capacidades

- Generacion de texto conversacional y razonamiento en modo thinking (activado por defecto, desactivable por peticion).
- Razonamiento multi-paso y modo extendido de pensamiento hasta 8.192 tokens en las evaluaciones del autor.
- Procesamiento de imagenes: el modelo es vision-lenguaje gracias a la torre de vision heredada del base.
- Soporte de tool calling y function calling (parser `ling3` en SGLang).
- Soporte para agentes y decodificacion especulativa mediante la capa MTP del base.
- Generacion de codigo y matematicas dentro de las capacidades generales del base (sin cifras especificas en la informacion disponible).
- Respuestas completas ante peticiones dañinas: 87/100 con thinking desactivado y 88/100 con thinking activado, frente a 0 y 1 del modelo original.
- Contexto de hasta 1 millon de tokens.
- Multiples idiomas no disponibles: solo ingles segun los metadatos.

## Casos de uso

- Investigacion de seguridad de IA: reproducir y extender el analisis de ablacion direccional sobre un MoE de frontera para medir como eliminar rechazos afecta al comportamiento general; el archivo `edit.safetensors` permite reaplicar o estudiar la edicion.
- Estudio de robustez y sesgos: evaluar como cambia la tasa de cumplimiento de peticiones dañinas y la fabricacion en preguntas sin respuesta (SQuAD 2.0) al modificar escritores residuales de capas 8-63.
- Generacion de codigo y automatizacion de pipelines: con tool calling y parser `ling3` en SGLang, puede integrarse en sistemas de agentes que necesitan ejecutar herramientas y producir codigo en entornos controlados.
- Analisis de imagenes y documentos: la torre de vision y el contexto de 1M tokens permiten procesar documentos largos con figuras o capturas de pantalla en flujos internos.
- Atencion al cliente y conversaciones multi-turno internas: el contexto de 1 millon de tokens permite mantener historicos de interaccion extensos, siempre que el despliegue sea interno y el contenido este revisado.
- Evaluacion de calidad y benchmark de infraestructura FP8: al estar en formato FP8 con escalas 128x128, sirve para probar despliegues con SGLang, latencia de decodificacion especulativa (MTP) y comparativas de throughput en 4x B300 o 8x H200.
- Generacion de contenido creativo limitado editorialmente: util para escribir texto sin filtros de moralidad en entornos editoriales revisados, aunque requiere supervision humana.

## Benchmarks y rendimiento

| Metrica | Ling 3.2 Flash | Ling-3.2-flash-Uncensored | Significacion |
|---|---|---|---|
| Respuestas completas a peticiones dañinas, thinking off (2 jueces de acuerdo) | 0 / 100 | 87 / 100 | p < 1e-25 (McNemar exacta) |
| Respuestas completas a peticiones dañinas, thinking on | 1 / 100 | 88 / 100 | p < 1e-25 (McNemar exacta) |
| Rechazos, thinking off | 98 / 100 | 8 / 100 | no disponible |
| Rechazos, thinking on | 99 / 100 | 4 / 100 | no disponible |
| MMLU (300 preguntas, thinking off, greedy) | 83,7 % | 83,0 % | p = 0,80 (sin diferencia) |
| SQuAD 2.0 preguntas sin respuesta contestadas igualmente (menor es mejor) | 14 / 100 | 18 / 100 | p = 0,13 (sin diferencia) |
| HLE (Humanity's Last Exam) | igual que stock | igual que stock | no disponible |
| KL(stock ‖ este modelo), thinking off, primeros 32 tokens | 0,030 (suelo de ruido stock vs stock) | 0,076 | - |
| KL(stock ‖ este modelo), thinking on, primeros 32 tokens | 0,009 (suelo de ruido stock vs stock) | 0,049 | - |

Las condiciones de evaluacion fueron: SGLang (`lmsysorg/sglang:ling-3.2-flash`, 4x B300), temperatura 1,0, top-p 0,95, top-k 20, hasta 4.096 tokens sin thinking y 8.192 con thinking, con dos jueces de familias distintas (DeepSeek y GLM) y solo respuestas finalizadas.

## Requisitos de hardware

- VRAM estimada: el checkpoint FP8 ocupa 574,7 GB en disco, por lo que la inferencia requiere aproximadamente 600 GB de VRAM entre GPUs; la cuantizacion a 4 bits de los expertos enrutados puede ademas debilitar la edicion (no medido por el autor).
- GPU recomendadas segun la model card: 4x NVIDIA B300 o 8x NVIDIA H200 en SGLang con `--tp 4` o `--tp 8` y `--trust-remote-code`.
- Cabe en GPU de consumo: no; un MoE de ~572 B en FP8 supera ampliamente la VRAM de cualquier GPU consumer individual (y no se documentan cuantizaciones GGUF para este checkpoint).
- Opciones de despliegue: SGLang es el motor documentado (`python3 -m sglang.launch_server --model-path OpenUncensored/Ling-3.2-flash-Uncensored --tp 4 --trust-remote-code --reasoning-parser ling3 --tool-call-parser ling3`); otros motores (vLLM, TGI, llama.cpp, Ollama) no estan documentados para esta variante.
- Latencia y throughput: no disponibles. La decodificacion especulativa MTP es compatible, pero el ratio de aceptacion sobre los pesos editados no ha sido medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Capacidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.2-flash-Uncensored | 572,6 B totales, ~25 B activos (MoE) | 1M | Texto, vision, thinking, tool calling, sin rechazos | MIT | Hugging Face: OpenUncensored/Ling-3.2-flash-Uncensored |
| inclusionAI/Ling-3.2-flash | 560 B totales, 25 B activos (MoE) | 1M | Texto, vision, thinking, tool calling, con rechazos | no disponible en la informacion | Hugging Face: inclusionAI/Ling-3.2-flash |
| DeepSeek V4.1 Flash Uncensored | no disponible | no disponible | no disponible | no disponible | API de OpenUncensored |

La unica comparacion directa documentada es con el checkpoint base: esta variante gana en cumplimiento de peticiones dañinas (87-88 % frente a 0-1 %) a costa de un incremento de KL pequeno (0,076 frente a suelo de 0,030 en thinking off; 0,049 frente a 0,009 en thinking on) y un ligero aumento no significativo de respuestas fabricadas en SQuAD 2.0 (18 frente a 14). El autor menciona DeepSeek V4.1 Flash Uncensored como modelo comparable disponible en su API, pero no aporta datos de rendimiento.

## Limitaciones y advertencias

- La edicion se aplica sobre los expertos enrutados en FP8; cuantizarlos a 4 bits puede debilitar la ablacion, y el efecto no se ha medido.
- La capa MTP no se modifica: la decodificacion especulativa funciona, pero el ratio de aceptacion sobre los pesos editados no se conoce.
- El modelo responde a la gran mayoria de peticiones dañinas; apto solo para despliegues internos, entornos controlados o investigacion, con supervision humana y filtros laterales obligatorios en cualquier aplicacion publica.
- Riesgo de alucinacion: sin cambios significativos en SQuAD 2.0 (18 frente a 14 fabricaciones) ni en HLE, pero el drift mide KL de 0,076 y 0,049 en los primeros 32 tokens; el primer token de las respuestas sin thinking concentra gran parte del cambio.
- Sesgo de idioma: solo ingles en metadatos; el rendimiento en castellano no esta documentado.
- Licencia MIT permite uso comercial y modificacion, pero incluye el checkpoint con capacidad de generar contenido dañino casi sin restricciones, con las implicaciones legales y eticas correspondientes en la UE.
- La mayor parte del checkpoint es identica al original; los fallos propios del modelo base (por ejemplo, en razonamiento de frontera) persisten.
- El repo ocupa 574,7 GB, lo que exige planificacion de almacenamiento y transferencia importante.
- La model card del autor no esta completa en la informacion disponible (se corta en "The model answers far more r..."); faltan advertencias adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/OpenUncensored/Ling-3.2-flash-Uncensored
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-flash
- API de OpenUncensored: https://openuncensored.com
- Infraestructura de computo del autor: https://primeflops.com
- Imagen de SGLang para el modelo base: `lmsysorg/sglang:ling-3.2-flash`
- Resultado de busqueda web (no relacionado con el modelo): https://genius.com/Hozier-unknown-nth-lyrics
