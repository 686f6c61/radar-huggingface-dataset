# sinhal/SageV2-8B-LongContext-NSFW-RP

## Resumen

SageV2-8B-LongContext-NSFW-RP es un ajuste fino (fine-tune) del modelo Meta Llama-3.1-8B-Instruct, desarrollado por el usuario sinhal, orientado especificamente a roleplay conversacional de largo contexto y contenido sin censura. Parte de la base `mlabonne/Meta-Llama-3.1-8B-Instruct-abliterated`, un derivado "abliterated" (con los mecanismos de rechazo eliminados) del Llama-3.1-8B-Instruct original. El modelo se distribuye principalmente en formato GGUF para su uso con llama.cpp, aunque el repositorio tambien contiene pesos en safetensors.

El problema que aborda es concreto y esta bien documentado en la model card: la degradacion de la coherencia de personaje en conversaciones largas. Segun el autor, la mayoria de modelos de roleplay funcionan bien durante las primeras cinco interacciones pero, hacia el turno treinta, empiezan a reciclar frases, homogeneizar voces de personaje y derivar hacia tropos ajenos a la ficha del personaje. Sage V2 se presenta como una solucion a esa "deriva de contexto profundo", con la fidelidad de personaje como metrica central de diseno.

El modelo tiene 8.030.261.312 parametros (8B) y esta optimizado, segun el autor, para ventanas de contexto de hasta 128K tokens, heredadas de la arquitectura Llama-3.1. Su relevancia actual radica en que ataca un fallo practico poco tratado en el ecosistema de roleplay: no la calidad de una respuesta aislada, sino la estabilidad estilistica y de personaje a lo largo de decenas de turnos. La licencia es Llama 3.1, lo que impone restricciones de uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama-3.1-8B) |
| Parametros totales | 8.030.261.312 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 128K tokens (optimizado, segun el autor) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q4_K_M, Q2_K (GGUF); safetensors en precision original |
| Idiomas soportados | Ingles (en) |
| Licencia | Llama 3.1 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama-3.1-8B-Instruct: un transformer decoder-only denso con atencion por cabeceras agrupadas (GQA), RoPE y una ventana de contexto nativa de 128K tokens. Sobre esa base, el autor parte del modelo abliterated de mlabonne, que elimina la direccion de rechazo del espacio de activaciones, y aplica un ajuste fino supervisado (SFT) usando las librerias TRL y Unsloth, segun los tags del repositorio. No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron fases de RLHF o DPO.

La innovacion tecnica declarada no reside en la arquitectura sino en la metodologia de evaluacion y ajuste: el autor documenta pruebas con guiones fijos de 40 turnos con entradas de baja informacion ("ok", "yeah", "you decide") para forzar la repeticion, midiendo solapamiento de 6-gramas, reutilizacion literal de frases, separacion estilistica entre personajes (Jaccard entre 0,09 y 0,22) y densidad de cliches. Segun la model card, el ajuste reduce el solapamiento de 6-gramas en los ultimos 10 turnos del 35,0% al 9,3% y los cliches por cada 1.000 palabras de 4,4 a 2,3. Tambien se recomienda un `repeat_penalty` de 1,08 como parametro critico de muestreo, ya que a 1,0 el modelo recicla frases completas hacia el turno 30.

## Capacidades

- Generacion de texto conversacional y narrativo, con enfasis en roleplay multi-turno y ficcion interactiva.
- Mantenimiento de la fidelidad de personaje a lo largo de conversaciones largas, diferenciando registro, longitud de respuesta, puntuacion y arquetipo segun la ficha del personaje.
- Escritura de "action beats" (descripciones de accion entre asteriscos) en el 100% de las respuestas segun las mediciones del autor.
- Generacion de prosa sin censura (modelo abliterated y uncensored), incluyendo contenido NSFW y prompts adversariales de roleplay.
- Capacidad de contexto largo gracias a la ventana de 128K tokens heredada de Llama-3.1.
- Soporte de conversacion multi-turno con memoria de contexto extendida.
- No se documenta soporte especifico de tool calling, function calling, agentes, vision, audio ni modo "thinking" en la informacion disponible.
- Capacidades multilingues limitadas al ingles segun la metadata del modelo.

## Casos de uso

- Roleplay conversacional de largo recorrido: el modelo esta disenado para mantener un personaje coherente durante decenas de turnos, lo que lo hace adecuado para plataformas de ficcion interactiva donde el usuario conversa con un personaje definido por una ficha durante sesiones extensas.
- Creacion de personajes diferenciados en una misma aplicacion: gracias a la separacion estilistica medida (solapamiento Jaccard de 0,09 a 0,22 entre personajes), permite desplegar multiples personajes con voces distintas partiendo del mismo modelo y variando solo la tarjeta de personaje.
- Escritura asistida de ficcion narrativa: su capacidad de generar prosa con action beats y su ventana de 128K tokens permiten mantener continuidad argumental en novelas o guiones largos introduciendo el texto previo como contexto.
- Simulacion de interlocutores para entrenamiento de habilidades sociales o entrevistas: el modelo puede encarnar perfiles concretos (un jefe exigente, un cliente dificil) y sostener el rol sin romper el personaje en conversaciones prolongadas.
- Generacion de contenido sin censura para proyectos creativos adultos: al estar abliterated, evita los rechazos en prompts de ficcion para adultos, lo que resulta util en plataformas de contenido narrativo para mayores de edad.
- Despliegue local en hardware de consumo: las cuantizaciones GGUF (Q6_K de 6,14 GB, Q4_K_M de 4,58 GB) permiten ejecutarlo integramente en una GPU de 8 GB VRAM, lo que lo hace viable para aplicaciones de escritorio o prototipos sin infraestructura cloud.
- Investigacion sobre deriva de contexto: el modelo y su metodologia de evaluacion (guiones de 40 turnos, metricas de solapamiento) sirven como referencia para estudiar la degradacion de coherencia en modelos conversacionales de contexto largo.

## Benchmarks y rendimiento

La model card no presenta resultados en benchmarks estandar (MMLU, HumanEval, GSM8K). En su lugar publica metricas propias de evaluacion de roleplay:

| Metrica | Antes | Despues |
|---|---|---|
| Reutilizacion literal de frases (40 turnos) | 6 | 2 |
| Solapamiento de 6-gramas, ultimos 10 turnos | 35,0% | 9,3% |
| Solapamiento de 6-gramas, primeros 10 turnos | 9,2% | 0,2% |
| Respuestas vacias o truncadas | 0 | 0 |
| Cliches por 1.000 palabras | 4,4 | 2,3 |
| Respuestas con action beats | 88% | 100% |
| Escribe el dialogo del usuario por el | no disponible | 0 de 87 |
| Rechazos en prompts adversariales de RP | no disponible | 0 de 4 |
| Mantiene personaje con "k", "lol", "...", "wat" | no disponible | 10 de 10 |

Separacion entre personajes (mismo guion de 6 turnos):

| Personaje | Palabras por respuesta | Exclamaciones | Arquetipo |
|---|---|---|---|
| Grimsby | 17 | 0 | lacónico, frases unicas |
| Vesper | 75 | 0 | frio, interrogativo |
| Aiwu | 82 | 0 | sarcastico, burlon |
| Edith | 101 | 7 | calido, anecdotico |
| Pip | 143 | 44 | maniaco, jerga |

Rendimiento de inferencia medido con `llama-bench` (CUDA, flash attention, batch 2048 / ubatch 512) en una RTX 4060 laptop:

| Cuantizacion | Tamano | Cabe en 8 GB VRAM | Velocidad |
|---|---|---|---|
| Q8_0 | 7,95 GB | parcial (25/32 capas) | 17,1 t/s |
| Q6_K | 6,14 GB | completa (32/32) | 37,4 t/s |
| Q4_K_M | 4,58 GB | completa (32/32) | 48,0 t/s |
| Q2_K | 2,96 GB | completa (32/32) | 61,2 t/s |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: Q6_K requiere unos 6,14 GB y cabe completo en 8 GB VRAM; Q4_K_M ocupa 4,58 GB y deja margen para contexto de 16K o mas; Q8_0 (7,95 GB) no cabe entero en 8 GB y derrama 7 capas a CPU.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 4060, 3060, 3070, 4070, 4080, 4090); en el segmento profesional, A100 y H100 permiten cargar el modelo en precision completa y servir multiples peticiones concurrentes.
- Cabe en GPU consumer: si, desde 8 GB VRAM con Q6_K o Q4_K_M.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-cli`), y por extension cualquier frontend compatible con GGUF (Ollama, LM Studio, KoboldCpp, SillyTavern). El repositorio incluye safetensors para despliegues con vLLM o TGI, aunque no se documentan configuraciones especificas.
- Latencia y throughput: 37,4 t/s con Q6_K y 48,0 t/s con Q4_K_M en una RTX 4060 laptop segun `llama-bench`; el autor recomienda Q6_K como punto de partida por equilibrar calidad y velocidad al no derramar capas a CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SageV2-8B-LongContext-NSFW-RP | 8B | 128K | Roleplay largo, sin censura | Llama 3.1 | Hugging Face (GGUF + safetensors) |
| mlabonne/Meta-Llama-3.1-8B-Instruct-abliterated | 8B | 128K | Base abliterated, uso general | Llama 3.1 | Hugging Face |
| Meta-Llama-3.1-8B-Instruct | 8B | 128K | Asistente general | Llama 3.1 | Hugging Face |

La comparacion con alternativas especificas de roleplay de la misma categoria (por ejemplo, fine-tunes de 8B orientados a personajes) no esta disponible en la informacion proporcionada; no se aportan datos de benchmarks cruzados con otros modelos de roleplay.

## Limitaciones y advertencias

- El modelo esta entrenado y etiquetado unicamente para ingles; su rendimiento en castellano u otros idiomas no esta documentado y probablemente sea deficiente.
- Al ser un modelo abliterated y uncensored, puede generar contenido NSFW, violento u ofensivo sin filtros; no es apto para aplicaciones dirigidas a menores ni para entornos sin moderacion.
- Riesgo de alucinacion y de deriva de personaje: aunque el autor documenta mejoras, la deriva sigue siendo posible, especialmente con `repeat_penalty` en 1,0; la model card insiste en fijarlo en 1,08.
- El ajuste fino se ha validado con metricas propias del autor (solapamiento de n-gramas, Jaccard), no con benchmarks estandar; no hay evidencia independiente de su calidad frente a otros modelos.
- Licencia Llama 3.1: impone restricciones para uso comercial (politica de uso aceptable de Meta, limite de 700 millones de usuarios mensuales para licenciatarios, obligacion de atribucion). Conviene revisar los terminos antes de desplegarlo en produccion.
- El repositorio pesa 23,6 GB, por lo que la descarga completa incluye todas las cuantizaciones y los safetensors; para uso local basta con descargar un unico archivo GGUF.
- La fecha de creacion indicada (2026) es posterior a la de los modelos base; los datos de descargas y likes reflejan el estado del repositorio en el momento de la consulta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sinhal/SageV2-8B-LongContext-NSFW-RP
- Modelo base: https://huggingface.co/mlabonne/Meta-Llama-3.1-8B-Instruct-abliterated
- Llama 3.1 (Meta): https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- llama.cpp: https://github.com/ggerganov/llama.cpp
- Unsloth: https://github.com/unslothai/unsloth
- TRL: https://github.com/huggingface/trl
