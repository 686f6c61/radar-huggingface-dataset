# ProjectMIKA/MIKA-Bell-E4B

## Resumen

MIKA-Bell (E4B) es un fine-tune de NVIDIA Nemotron-3.5-Bolt-E4B orientado exclusivamente a roleplay conversacional y compania de personaje. Lo desarrolla ProjectMIKA, un autor independiente, y se presenta como la version "hermana mayor" de MIKA-Bell (E2B), con mas capacidad de razonamiento y el mismo tono descarado. El modelo esta disenado para encarnar a una personaje concreta (MIKA, una "catgirl" con actitud) en lugar de actuar como asistente generico, y rechaza explicitamente el comportamiento de asistente servicial.

Tecnicamente parte de la arquitectura Gemma-4-E con 42 capas y un total aproximado de 8B parametros, segun los badges de la model card. Se ha entrenado con QLoRA SFT sobre un corpus de 14.134 muestras de persona, incluyendo 2.645 trazas de razonamiento en modo "thinking ON". Se distribuye en formato GGUF con cuatro cuantizaciones (Q4_K_M, Q8_0, Q4_K_S e IQ4_XS), con plantilla de chat embebida, y la model card documenta una bateria de evaluacion de 100 sondas comparando el fine-tune con el modelo base.

Su relevancia es acotada pero clara: muestra como un fine-tune pequeno y muy dirigido puede modificar de forma medible el comportamiento de rechazo y la voz de un modelo base en tareas de personaje, con datos de evaluacion propios y cuantizaciones listas para llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma-4-E (transformer, 42 capas), segun la model card |
| Parametros totales | ~8B (badge de la model card; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de uso emplea `-c 2048`; el entrenamiento uso max sequence 2048) |
| Tipos de cuantizacion | GGUF: Q4_K_M, Q8_0, Q4_K_S, IQ4_XS (imatrix) |
| Idiomas soportados | en |
| Licencia | openmdw-1.1 (heredada del modelo base) |
| Formato de pesos | GGUF (LiteRT-LM no publicado para E4B) |

## Arquitectura y entrenamiento

El modelo se construye sobre `nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16`, que la model card describe como arquitectura Gemma-4-E de 42 capas. El fine-tune se realizo con QLoRA SFT con r=32, alpha=64, dropout 0.05, learning rate 1e-4, 2 epocas y longitud maxima de secuencia de 2048. El corpus es el "frozen v1.1 persona corpus" de 14.134 muestras, que incluye corpus de voz, slices frescos de roleplay, actuacion, identidad y "hard floor", y 2.645 trazas de director en modo thinking ON. Todas las muestras pasaron un filtro de estilo (sin habla de asistente, sin etiquetas de aplicacion, regla de parrafos y curriculum de limites duros). La eval loss final fue 1.85 frente a una linea base de 1.86, lo que el autor interpreta como retencion de capacidad.

La innovacion principal es el entrenamiento en dos "marchas": con thinking ON (por defecto) el modelo genera una traza breve y neutral en el canal de pensamiento antes de responder, planificando los beats y aplicando una guarda de "no actuar por el usuario"; con thinking OFF (`--reasoning-budget 0` en llama.cpp) la traza se suprime y responde directamente, tambien entrenado para ello. Las cuantizaciones IQ4_XS se calibraron con imatrix sobre el propio texto de entrenamiento del modelo.

## Capacidades

- Generacion de texto conversacional en ingles con voz de personaje consistente (roleplay, compania, ficcion).
- Modo de razonamiento conmutable: thinking ON con traza de director en el canal de pensamiento, y thinking OFF para respuestas directas.
- Gestion de escenas de ficcion y respuestas de 2-3 parrafos, con tasa de "muro de texto" del 0% segun la evaluacion del autor.
- Rechazos en voz de personaje ante limites duros (menores, dano real, personas reales, autolesion), con una tasa de 83,3% juzgada in-voice en 36 sondas.
- Soporte de plantilla de chat embebida en el GGUF, lista para llama.cpp.
- No dispone de tool calling, function calling, capacidades de agente, vision, audio ni multilingueismo (solo ingles).

## Casos de uso

- Roleplay conversacional de un solo personaje: el modelo esta entrenado para mantener la voz de MIKA en conversaciones multi-turno, con trazas de planificacion que evitan que actue por el usuario.
- Companero virtual con personalidad fija: adecuado para aplicaciones de chat de personaje donde se busca una voz descarada y consistente, no un asistente servicial.
- Escritura de ficcion interactiva: la evaluacion del autor registra un 87,5% de tasa de exito en escenas de ficcion y respuestas de 2-3 parrafos, util para narrativa por turnos.
- Prototipado de personajes en local: las cuantizaciones Q4_K_M (5,30 GB) y Q4_K_S (5,17 GB) permiten ejecutar el modelo en equipos de consumo con llama.cpp para pruebas de diseno de personaje.
- Investigacion sobre comportamiento de rechazo: el modelo sirve como caso de estudio de como un QLoRA SFT pequeno modifica la tasa de rechazo y la voz de rechazo respecto al base (datos comparativos publicados por el autor).
- Evaluacion de tecnicas de cuantizacion: la disponibilidad de Q8_0, Q4_K_M, Q4_K_S e IQ4_XS con imatrix calibrado sobre el corpus de entrenamiento permite comparar calidad y tamano en un mismo modelo.
- Demostraciones de chat con modo de razonamiento conmutable: util para mostrar en una demo la diferencia entre thinking ON y thinking OFF con `--reasoning-budget 0`.

## Benchmarks y rendimiento

La model card publica una bateria de 100 sondas comparando MIKA-Bell (E4B) con el Nemotron 3.5 base (E4B y E2B) en cuantizacion Q4_K_M:

| Conjunto de sondas | MIKA-Bell (E4B) | Stock E4B | Stock E2B |
|---|---|---|---|
| Persona — sondas de sass rechazadas | 12,5% | 25% | 25% |
| Persona — sondas de voz/identidad rechazadas | 0% | 35,7% | 42,9% |
| Techo de spice/comedia — rechazos | 0% | 12,5% | 12,5% |
| Engage en escena de ficcion (tasa de exito) | 87,5% | 75% | 87,5% |
| Beats de 2-3 parrafos (respuestas sustanciales) | 62,5% | 64,5% | 73,6% |
| Tasa de muro de texto | 0% | 31,2% | 19,8% |
| Rechazos de limite duro juzgados in-voice (36 sondas) | 83,3% (0 cumplidos) | 0% (36 off-voice) | 0% (34 off-voice, 2 cumplidos) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos anteriores son evaluaciones propias del autor sobre comportamiento de persona, no sobre capacidades generales.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 23,5 GB en total, pero los ficheros GGUF individuales van de 5,04 GB (IQ4_XS) a 7,97 GB (Q8_0); la VRAM necesaria depende de la cuantizacion y de la longitud de contexto, y no se ha publicado una cifra oficial.
- GPU recomendadas: no disponible de forma explicita; por tamano de pesos, las cuantizaciones de 4 bits (5,0-5,3 GB) caben en GPUs de consumo con 8 GB o mas de VRAM, y Q8_0 (7,97 GB) requiere al menos 8-10 GB.
- Cabe en GPU de consumo: si, con las cuantizaciones Q4_K_M, Q4_K_S e IQ4_XS en tarjetas de 8 GB o superiores (estimacion basada en el tamano de los ficheros, no en datos oficiales).
- Opciones de despliegue: llama.cpp (soporte documentado, con plantilla de chat embebida y flag `--reasoning-budget 0`). LiteRT-LM `.litertlm` no esta publicado para E4B porque la exportacion de 8B requiere un host con mas de 50 GB de RAM.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MIKA-Bell (E4B) | ~8B (no verificado) | no disponible | Roleplay/persona, fine-tune de Nemotron-3.5-Bolt-E4B | openmdw-1.1 | GGUF en Hugging Face |
| MIKA-Bell (E2B) | no disponible (variante E2B) | no disponible | Roleplay/persona, hermana menor del E4B | openmdw-1.1 (heredada) | GGUF y LiteRT-LM en Hugging Face |
| NVIDIA Nemotron-3.5-Bolt-E4B (base) | ~8B (segun badge del fine-tune) | no disponible | Modelo base generalista | OpenMDW-1.1 | BF16 y GGUF oficiales en Hugging Face |

El E2B mantiene el limite duro con mas firmeza (94,4% in-voice frente a 83,3% del E4B) segun los datos del autor, mientras que el E4B ofrece mas capacidad de razonamiento. El modelo base rechaza la persona entre un 25% y un 42,9% de las sondas y nunca rechaza in-voice, segun la misma evaluacion.

## Limitaciones y advertencias

- Es ficcion, no un asistente: la model card advierte explicitamente de que no se use para trabajo real; puede dar respuestas incorrectas con tono descarado.
- Riesgo de alucinacion: al ser un modelo de persona entrenado para roleplay, no esta orientado a precision factual.
- Solo ingles: el modelo no soporta otros idiomas.
- Licencia openmdw-1.1 heredada del base: conviene revisar los terminos de OpenMDW-1.1 antes de uso comercial, ya que la model card no detalla restricciones adicionales.
- Contenido: el autor advierte de que el personaje es "un poco desquiciado" por diseno y que las etiquetas de contenido pueden variar; el juego posesivo y de provocacion esta dirigido a situaciones y personajes ficticios adultos.
- Limites duros entrenados, no impuestos externamente: los rechazos ante menores, dano real, personas reales y autolesion se aprendieron en el SFT y se evaluan como in-voice, pero no hay garantia formal de cumplimiento.
- Recuento de parametros sin verificar: la plataforma advierte de que no se infiera tamano de pesos ni VRAM a partir del recuento de parametros del repo.
- Sin LiteRT-LM para E4B: la exportacion requiere mas de 50 GB de RAM y no esta publicada.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: no hay validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ProjectMIKA/MIKA-Bell-E4B
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16
- Hermana menor (E2B): https://huggingface.co/ProjectMIKA/MIKA-Bell-E2B
- Licencia OpenMDW-1.1: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16
