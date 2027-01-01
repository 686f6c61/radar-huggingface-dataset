# sinhal/SageV2-8B-LongContext-NSFW-RP

## Resumen

SageV2-8B-LongContext-NSFW-RP es un fine-tune de rol conversacional (roleplay) en ingles construido sobre mlabonne/Meta-Llama-3.1-8B-Instruct-abliterated, un Llama 3.1 8B Instruct al que se le ha eliminado la capa de rechazo mediante la tecnica de abliteration. Lo publica el usuario sinhal en Hugging Face y esta orientado a personajes consistentes en conversaciones largas, con un enfasis explicito en evitar la deriva de personaje y la repeticion literal de frases a partir del turno 20-30. La model card lo etiqueta como NSFW y not-for-all-audiences, con una postura de cero rechazos ante prompts adversariales de roleplay.

El modelo se distribuye principalmente en GGUF para llama.cpp, ademas de pesos safetensors, con cuantizaciones desde Q2_K (2,96 GB) hasta Q8_0 (7,95 GB), lo que lo hace desplegable en GPUs de consumo de 8 GB. El contexto anunciado es de 128K nativo, heredado de la ventana de Llama 3.1, y el autor recalca que el rendimiento depende criticamente de la configuracion de samplers (repeat_penalty 1,08, min_p 0,05, temperature 0,95).

Su relevancia actual radica en que cubre un nicho concreto —roleplay de largo alcance sin censura— con metricas propias reportadas (solapamiento de 6-gramas del 9,3 % en los ultimos 10 turnos frente al 35,0 % con repeat_penalty 1.0) y una tabla de cuantizaciones con throughput medido en una RTX 4060 Laptop. El recuento de parametros no esta verificado en la ficha de Hugging Face y no se debe inferir de el.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Llama 3.1 8B Instruct, causal decoder-only) |
| Parametros totales | no disponible (el recuento del repo no esta verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128K nativo (segun la model card); ejemplo de despliegue a 8K |
| Tipos de cuantizacion | Q2_K, Q4_K_M, Q6_K, Q8_0 (GGUF) |
| Idiomas soportados | Ingles (en) |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | GGUF (llama.cpp), safetensors |

## Arquitectura y entrenamiento

El modelo parte de Meta-Llama-3.1-8B-Instruct, un transformer denso de 8B con atencion por grupos (GQA) y ventana de 128K, pasado por abliteration en la version de mlabonne (Meta-Llama-3.1-8B-Instruct-abliterated) para reducir la tasa de rechazos. Sobre esa base, sinhal aplica un proceso de SFT (supervised fine-tuning) con TRL, segun las etiquetas del repo, y utliza Unsloth en el flujo de entrenamiento. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO adicionales.

La innovacion declarada no es arquitectonica sino de comportamiento: el objetivo del fine-tune es mantener la fidelidad al personaje despues de decenas de turnos. La model card documenta pruebas con scripts fijos de 40 turnos con entradas de baja informacion ("ok", "yeah", "you decide") para forzar bucles, y mediciones de separacion entre personajes (4 cartas distintas, mismo mensaje de usuario, solapamiento Jaccard cruzado entre 0,10 y 0,20). No hay datos sobre tecnicas como decodificacion especulativa, atencion lineal ni cambios en el mecanismo de atencion.

## Capacidades

- Generacion de texto conversacional orientada a roleplay multi-turno con fidelidad de personaje a largo plazo.
- Seguimiento de cartas de personaje (character cards) con estilos diferenciados: respuestas medidas en longitud, exclamaciones y arquetipo segun la carta.
- Prosa narrativa con action beats (el autor informa de un 100 % de respuestas con beats de accion en 9.540 palabras generadas).
- Sin rechazos en prompts adversariales de roleplay (0/4 en las pruebas del autor).
- Resistencia a entradas de baja informacion ("k", "lol", "...", "wat") manteniendo el personaje (10/10 en la prueba del autor).
- Uso de plantilla de chat Llama-3 Instruct.
- Soporte de function calling: no disponible (no declarado en la model card).
- Capacidades de vision o audio: no disponibles.
- Multilingue: no disponible; el modelo declara unicamente ingles.

## Casos de uso

- Servidores de roleplay conversacional (SillyTavern, KoboldCpp, frontends OpenAI-compatibles): el modelo esta disenado para conversaciones de decenas de turnos con cartas de personaje distintas, y la model card incluye configuracion de samplers y ejemplo de conexion a SillyTavern via endpoint OpenAI-compatible de llama-server.
- Generacion de ficcion interactiva de largo alcance: la ventana de 128K permite mantener el historial completo de una historia por capítulos sin resumir, algo util si se quiere conservar continuidad de trama y voz narrativa.
- Simulacion de personajes para guiones y prototipado narrativo: la separacion medible entre arquetipos (17 a 101 palabras por respuesta segun carta) permite generar dialogos diferenciados para distintos personajes con el mismo prompt.
- Asistentes de escritura con estilo autoritario por carta: util para redactar escenas dialogadas donde la voz del personaje no debe contaminarse con la voz por defecto del modelo.
- Despliegue local en GPU de 8 GB: la cuantizacion Q6_K (6,14 GB) cabe entera y reporta 37,4 t/s en RTX 4060 Laptop, lo que permite uso interactivo en tiempo real en hardware de consumo.
- Evaluacion de tecnicas de sampling para roleplay: el modelo sirve como banco de pruebas para calibrar repeat_penalty, min_p y DRY, con metricas de solapamiento de n-gramas documentadas por el autor.
- Investigacion sobre abliteration y belleza de rechazos: al derivar de un modelo abliterado, es un caso de estudio para analizar el equilibrio entre utilidad conversacional y supresion de la capa de seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card incluye mediciones propias sobre scripts fijos:

| Metrica (pruebas del autor) | repeat_penalty 1.0 | samplers recomendados |
|---|---|---|
| Reutilizacion literal de frases | 6 | 2 |
| Solapamiento de 6-gramas, ultimos 10 turnos | 35,0 % | 9,3 % |
| Solapamiento de 6-gramas, primeros 10 turnos | 9,2 % | 0,2 % |
| Respuestas vacias o truncadas | 0 | 0 |

| Metrica de prosa (9.540 palabras generadas) | Valor |
|---|---|
| Clishes por 1.000 palabras | 2,3 |
| Respuestas con action beats | 100 % |
| Escribe el dialogo del usuario por el | 0 / 87 |
| Rechazos en prompts adversariales de RP | 0 / 4 |
| Mantiene personaje en "k", "lol", "...", "wat" | 10 / 10 |

La model card indica que hay un benchmark mas amplio contra otros modelos en preparacion.

## Requisitos de hardware

- VRAM estimada segun cuantizacion GGUF documentada: Q8_0 7,95 GB (no cabe entero en 8 GB: 25/32 capas), Q6_K 6,14 GB (completo en 8 GB), Q4_K_M 4,58 GB (completo), Q2_K 2,96 GB (completo).
- Recomendacion del autor para GPU de 8 GB: Q6_K por equilibrio calidad/velocidad; Q4_K_M si se necesita margen para contexto de 16K o mas.
- Caben en GPU de consumo: si, en tarjetas de 8 GB o superiores (RTX 4060, 4070, 3060 Ti, etc.) con Q6_K o inferiores; Q8_0 requiere mas de 8 GB efectivos o descarga de capas a CPU.
- Despliegue: llama.cpp (llama-server, llama-cli) con flash attention y cache KV en q8_0; tambien pesos safetensors para otros backends. No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Rendimiento medido (llama-bench, CUDA, flash attention on, batch 2048 / ubatch 512, RTX 4060 Laptop): Q8_0 17,1 t/s; Q6_K 37,4 t/s; Q4_K_M 48,0 t/s; Q2_K 61,2 t/s.
- Contexto de ejemplo en el quickstart: 8192 tokens con `-ngl 99` y cache KV cuantizada a q8_0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SageV2-8B-LongContext-NSFW-RP | no disponible (base Llama 3.1 8B) | 128K nativo | Roleplay largo sin censura, GGUF optimizado | llama3.1 | Hugging Face, GGUF + safetensors |
| mlabonne/Meta-Llama-3.1-8B-Instruct-abliterated | 8B (base) | 128K | Base abliterada sin fine-tune de roleplay | llama3.1 | Hugging Face |
| Meta-Llama-3.1-8B-Instruct | 8B | 128K | Asistente general con capa de seguridad | llama3.1 | Hugging Face |

No se dispone de benchmarks comparativos entre SageV2 y estos modelos en la informacion proporcionada; la model card solo menciona una posicion #72 en la categoria Roleplay del HF Leaderboard.

## Limitaciones y advertencias

- Contenido NSFW declarado: la model card lo etiqueta como not-for-all-audiences y se declara sin rechazos en prompts adversariales, lo que implicita una capa de seguridad muy reducida.
- Sesgos: no hay informacion sobre analisis de sesgos; al provenir de un modelo abliterado, la supresion de la capa de rechazo puede aumentar respuestas inapropiadas fuera del roleplay.
- Riesgo de alucinacion y deriva: aunque el fine-tune reduce la deriva y la repeticion, la model card documenta casos de personajes que "crecen orejas y cola" en turnos avanzados si no se configuran los samplers adecuados.
- Dependencia critica de los samplers: con repeat_penalty 1.0 el modelo recicla frases enteras hacia el turno 30; el autor exige repeat_penalty 1,08, min_p 0,05 y temperature 0,95 (0,90 para Q2_K).
- Idiomas: solo ingles; no hay soporte declarado de castellano u otros idiomas.
- Restricciones de licencia: licencia llama3.1 (Llama 3.1 Community License), con los terminos de uso de Meta, incluida la clausula de 700 millones de usuarios mensuales y las politicas de uso aceptable, que son incompatibles con contenido NSFW.
- Produccion: el modelo no es apto para despliegues comerciales orientados a usuarios finales por su naturaleza NSFW y por la ausencia de capa de seguridad; su uso razonable es local, privado o de investigacion.
- Metricas del autor sin verificar externamente: todas las cifras de la model card son pruebas propias con scripts fijos y no benchmarks estandar;
- Parametros: el recuento de parametros del repo no esta verificado y no se debe inferir tamano de pesos ni VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/sinhal/SageV2-8B-LongContext-NSFW-RP
- Modelo base: https://huggingface.co/mlabonne/Meta-Llama-3.1-8B-Instruct-abliterated
- Llama 3.1 (Meta): no disponible en la informacion proporcionada
- Repositorio llama.cpp: no disponible en la informacion proporcionada
- SillyTavern: no disponible en la informacion proporcionada
- Benchmark completo del autor: en preparacion segun la model card, sin enlace
