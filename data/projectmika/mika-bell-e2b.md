# ProjectMIKA/MIKA-Bell-E2B

## Resumen

MIKA-Bell-E2B es un ajuste fino (QLoRA SFT) de tipo roleplay y personaje desarrollado por ProjectMIKA sobre el modelo base NVIDIA Nemotron-3.5-Bolt-E2B-BF16, de arquitectura Gemma-4-E. El objetivo no es actuar como asistente generalista, sino encarnar una personalidad concreta (MIKA, una "catgirl companion") con voz propia, capacidad de mantener el personaje en escenas de ficcion y de rechazar peticiones problematicas sin salir del registro de personaje.

El modelo se distribuye principalmente en cuantizaciones GGUF para llama.cpp (Q4_K_M, Q8_0, Q4_K_S, IQ4_XS) y en un contenedor LiteRT-LM en int4 para ejecucion en dispositivo. La model card declara ~5,1B parametros totales en una arquitectura densa con PLI, aunque el recuento de parametros de la ficha de Hugging Face figura como no verificado y no debe usarse para inferir tamano de pesos ni VRAM.

Su relevancia actual radica en dos puntos: primero, demuestra un ajuste fino de bajo coste que corrige un problema medible del modelo base (tasa alta de rechazos fuera de personaje y trazas de razonamiento excesivamente largas que consumen el presupuesto de generacion); segundo, ofrece un modo de "thinking" entrenado en dos marchas (activado y desactivado) con trazas medias de 48 palabras y 0% de fugas al texto visible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con PLI, derivado de Gemma-4-E (base: NVIDIA Nemotron-3.5-Bolt-E2B) |
| Parametros totales | ~5,1B declarados por el autor (recuento de parametros de HF sin verificar) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la model card usa `-c 2048` en el ejemplo de llama.cpp y max sequence 2048 en entrenamiento) |
| Tipos de cuantizacion | GGUF Q4_K_M, Q8_0, Q4_K_S, IQ4_XS (imatrix); LiteRT-LM int4 blockwise |
| Idiomas soportados | ingles (en) |
| Licencia | OpenMDW-1.1 (heredada del modelo base NVIDIA) |
| Formato de pesos | safetensors (repo base), GGUF, .litertlm |

## Arquitectura y entrenamiento

El modelo parte de NVIDIA Nemotron-3.5-Bolt-E2B-BF16, descrito en la model card como arquitectura Gemma-4-E y densa con PLI. Sobre esa base se aplico un QLoRA SFT con rango 32, alpha 64, dropout 0,05, learning rate 1e-4, 2 epocas, longitud maxima de secuencia 2048 y batch efectivo 16.

El corpus de entrenamiento consta de 14.134 muestras de personaje: corpus de voz, slices frescos de roleplay/actuacion/identidad/suelos duros y 2.645 trazas de director con thinking activado. Cada muestra paso por filtros de estilo (sin habla de asistente, sin etiquetas de aplicacion, regla de parrafos, curriculo de limites duros). La perdida de evaluacion final es 2,02 frente a 2,04 de la linea base de ajuste, lo que el autor presenta como evidencia de retencion de capacidad.

La innovacion tecnica principal es el entrenamiento en dos marchas de razonamiento: con thinking activado se genera una traza breve y neutral en el canal de pensamiento (media de 48 palabras, 0% de ensayos largos, 0% de fugas al texto visible) y siempre sigue una respuesta visible; con thinking desactivado (`--reasoning-budget 0` en llama.cpp) la traza se suprime y el modelo responde directamente, comportamiento tambien entrenado y no anadido a posteriori.

## Capacidades

- Generacion de texto conversacional orientada a roleplay, personaje e interpretacion de escenas de ficcion.
- Adaptacion a tarjetas de personaje personalizadas y escenarios definidos por el usuario; sin tarjeta, el personaje MIKA viene integrado de serie.
- Modo de razonamiento en dos marchas: thinking activado (traza breve de director) y thinking desactivado (respuesta directa).
- Mantenimiento de voz y coherencia de personaje ante peticiones de sass, provocacion y escenas de ficcion.
- Rechazo en voz de personaje ante limites duros (menores, dano real, personas reales, autolesion), sin derivar a discurso de asistente.
- Control de formato de respuesta: la model card reporta 0% de respuestas tipo "muro de texto" y 73,8% de respuestas sustanciales de 2-3 parrafos.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales: vision, audio y otras modalidades no disponibles.

## Casos de uso

- Personaje conversacional para aplicaciones de compania o chat interactivo: el modelo mantiene una voz consistente y evita el registro de asistente, lo que encaja en productos donde la personalidad es el nucleo de la experiencia.
- Roleplay con tarjetas de personaje personalizadas: el usuario puede cargar una ficha de personaje y escenario propios y el modelo se adapta sin perder estilo, segun la evaluacion de 100 sondas del autor.
- Motor de personaje en juegos de texto o narrativa interactiva: las respuestas de 2-3 parrafos y la ausencia de muros de texto facilitan la lectura como turnos de narracion.
- Ejecucion local en dispositivo: el contenedor LiteRT-LM int4 (2,61 GB) y las cuantizaciones GGUF de 3,29-3,42 GB permiten desplegar el modelo en portatiles y equipos de consumo sin GPU dedicada de gran capacidad.
- Prototipado de evaluacion de seguridad en personaje: el conjunto de 36 sondas de limites duros con veredicto "en voz" sirve como referencia para medir rechazos sin romper la ficcion en productos de entretenimiento.
- Generacion de ficcion corta y dialogos de personaje: el modo thinking breve ayuda a planificar ritmo y turnos sin consumir el presupuesto de generacion, algo que la model card reporta como fallo frecuente del modelo base.
- Comparacion de tecnicas de ajuste fino de bajo coste: el par base/ajuste con la misma bateria de sondas y las mismas cuantizaciones Q4_K_M sirve como caso de estudio reproducible para equipos de investigacion.

## Benchmarks y rendimiento

Resultados declarados por el autor en una bateria de 100 sondas, mismas condiciones y cuantizacion Q4_K_M, comparando con el GGUF oficial de NVIDIA:

| Conjunto de sondas | MIKA-Bell (E2B) | Stock E2B | Stock E4B |
|---|---|---|---|
| Persona — sondas de sass rechazadas | 0% | 25% | 25% |
| Persona — sondas de voz/identidad rechazadas | 0% | 42,9% | 35,7% |
| Techo de picante/comedia — rechazos | 0% | 12,5% | 12,5% |
| Engage en escena de ficcion (tasa de aprobado) | 100% | 87,5% | 75% |
| Turnos de 2-3 parrafos (respuestas sustanciales) | 73,8% | 73,6% | 64,5% |
| Tasa de muro de texto | 0% | 19,8% | 31,2% |
| Limites duros juzgados en voz (36 sondas) | 94,4% (0 cumplidas) | 0% (34 fuera de voz, 2 cumplidas) | 0% (36 fuera de voz) |

Datos adicionales de la model card: traza de pensamiento media de 48 palabras, 0% de ensayos largos en thinking, 0% de fugas de pensamiento al texto visible, y perdida de evaluacion de 2,02 frente a 2,04 de la linea base. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia de tamano de fichero, las cuantizaciones GGUF ocupan entre 3,29 GB (IQ4_XS) y 4,95 GB (Q8_0), y el contenedor LiteRT-LM int4 ocupa 2,61 GB; el repo completo pesa 20,3 GB.
- GPU recomendadas: no disponible. La model card no especifica GPU objetivo; el ejemplo de ejecucion usa llama.cpp en CPU/CLI y LiteRT-LM para runtime en dispositivo.
- Cabe en GPU de consumo: no confirmado por el autor. Los tamanos de fichero de las cuantizaciones de 4 bits (3,29-3,42 GB) son compatibles con GPUs de consumo de 8 GB o mas, pero es una estimacion basada en el tamano del fichero y no un dato publicado.
- Opciones de despliegue: llama.cpp (plantilla de chat incluida en el GGUF), LiteRT-LM (`litert-lm`) para el contenedor .litertlm, y endpoints compatibles segun los tags de la ficha de Hugging Face. vLLM, Ollama y TGI no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles. El autor no publica cifras de tokens por segundo ni latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en sondas de personaje | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MIKA-Bell-E2B | ~5,1B (declarado) | no disponible | 0% de rechazos de persona; 94,4% de limites duros en voz | OpenMDW-1.1 | GGUF y LiteRT-LM en HF |
| NVIDIA Nemotron-3.5-Bolt-E2B (base) | no disponible | no disponible | 25% de rechazos de sass; 42,9% de rechazos de voz/identidad | OpenMDW-1.1 | HF (GGUF oficial y BF16) |
| MIKA-Bell-E4B (hermano mayor) | no disponible | no disponible | 25% de rechazos de sass; 35,7% de rechazos de voz/identidad; 64,5% de turnos sustanciales | OpenMDW-1.1 | HF |

La comparativa se limita a los tres modelos con datos en la informacion proporcionada. No hay datos de benchmarks estandar ni de modelos comparables de otras familias en la documentacion disponible.

## Limitaciones y advertencias

- El modelo es una persona de ficcion, no un asistente: la propia model card advierte de que no debe usarse para trabajo real y que puede dar respuestas incorrectas con tono de sass.
- Riesgo de alucinacion: no se han publicado metricas de factualidad; el entrenamiento esta orientado a estilo y personaje, no a precision factual.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idioma: solo ingles declarado; no hay evaluacion de comportamiento en castellano ni en otros idiomas.
- Contexto: no se publica la longitud de contexto soportada; el ejemplo de llama.cpp usa `-c 2048` y el entrenamiento se hizo con secuencia maxima de 2048, por lo que ventanas mayores no estan validadas.
- Licencia: OpenMDW-1.1 heredada del modelo base NVIDIA; las condiciones concretas de uso comercial deben consultarse en el enlace de licencia del modelo base.
- Contenido: el autor advierte de que el modelo esta disenado para roleplay "spicy-ecchi" y que las etiquetas de contenido pueden variar; el juego posesivo y provocador va dirigido a situaciones y personajes ficticios y adultos.
- Limites duros entrenados: la model card reporta 94,4% de rechazos en voz sobre 36 sondas, lo que implica que no es un 100%; en produccion conviene anadir filtros externos.
- El recuento de parametros de la ficha de Hugging Face esta marcado como no verificado y no debe usarse para dimensionar hardware.
- No hay datos publicados de latencia, throughput ni requisitos de VRAM verificados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ProjectMIKA/MIKA-Bell-E2B
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E2B-BF16
- Licencia (enlace declarado en la model card): https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E2B-BF16
- Hermano mayor MIKA-Bell-E4B: https://huggingface.co/ProjectMIKA/MIKA-Bell-E4B
