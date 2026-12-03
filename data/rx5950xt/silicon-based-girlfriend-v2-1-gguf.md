# RX5950XT/silicon-based-girlfriend-v2.1-GGUF

## Resumen

Silicon-based girlfriend v2.1 (矽基女友 v2.1) es un modelo de rol conversacional en chino tradicional (Taiwán) de 9B parámetros, desarrollado por el usuario RX5950XT y publicado en formato GGUF. Se construye sobre `huihui-ai/Huihui-Qwen3.5-9B-abliterated`, una variante "abliterated" (sin rechazo) de Qwen3.5-9B, afinada con SFT y GRPO sobre un corpus sintético propio de 6.238 entradas. El modelo está disenado especificamente para roleplay de personajes, incluyendo contenido adulto, y hereda la torre de visión del modelo base (pipeline image-text-to-text).

La version v2.1 es una revision menor de v2 centrada en un unico problema: la repeticion literal de parrafos de accion ya escritos en turnos anteriores durante conversaciones largas. Para ello se reentrenó con SFT (2.944 conversaciones multirrupo autogeneradas) y GRPO con prefijos largos autogenerados por el propio modelo. El resultado reportado es una reduccion drastica de copias literales (de 412 a 27 casos en 1.600 turnos) a costa de respuestas mucho mas cortas.

Es relevante como caso practico de ajuste fino orientado a un fallo concreto de coherencia a largo plazo en modelos pequenos, y como ejemplo de evaluacion con juez LLM sobre dialogos de 40 turnos. No es un modelo de proposito general: el propio autor advierte que no sirve para consultas factuales ni calculo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (hereda vision de Qwen3.5-9B); detalles de atencion no disponibles |
| Parametros totales | 9.197.093.888 (9,2B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la model card; las evaluaciones usan prefijo de hasta 32K tokens |
| Tipos de cuantizacion | Q8_0 (9,79 GB), Q4_K_M con imatrix y escalado dinamico de tensores (6,00 GB); Q3 descartado por el autor |
| Idiomas soportados | chino (zh), con enfasis en chino tradicional de Taiwan |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (incluye mmproj Q8_0 de 624 MB para vision e imatrix de 5 MB) |

## Arquitectura y entrenamiento

El modelo parte de Huihui-Qwen3.5-9B-abliterated, una variante sin mecanismos de rechazo del Qwen3.5-9B. La model card no detalla la arquitectura interna (numero de capas, tipo de atencion, dimension oculta); solo confirma que la torre de vision se mantiene congelada durante todo el entrenamiento y que el modulo mmproj es el original de mradermacher, sin modificaciones. El pipeline declarado es image-text-to-text.

El ajuste se realizo en dos fases. Primero, SFT con 2.944 conversaciones multirrupo autogeneradas mas problemas matematicos en chino tradicional, filtrando como objetivo de aprendizaje las respuestas que repetian el patron de frase del turno anterior. Despues, GRPO con prefijos largos generados por el propio modelo (6-12 turnos de simulacion de usuario) para practicar la no-repeticion sobre su propio historial, anadiendo una penalizacion por caracteres simplificados. Se selecciono el checkpoint del paso 80 de 117 por mejor puntuacion agregada. El dataset completo (v1-v3) tiene 6.238 entradas y es sintetico.

## Capacidades

- Generacion de texto conversacional y roleplay de personaje con system prompt libre, sin tokens de activacion especiales.
- Coherencia multirrupo mejorada: reduccion de copia literal de parrafos previos en dialogos de hasta 40 turnos.
- Capacidad de vision heredada del modelo base: reconocimiento de colores y formas geometricas simples; lectura de digitos limitada (confunde "42" con "4").
- Razonamiento matematico basico: 79% en GSM8K en Q8, 75% en Q4.
- Chino tradicional como idioma principal, con deriva ocasional a caracteres simplificados (84 caracteres en 1.600 turnos en v2.1).
- Sin mecanismos de rechazo (modelo abliterated): responde a practicamente cualquier peticion.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta modo thinking ni capacidades de audio.

## Casos de uso

- Roleplay de personajes en produccion de entretenimiento: el modelo mantiene personaje y contexto durante decenas de turnos, lo que lo hace adecuado para aplicaciones de chat con personajes persistentes donde la coherencia a largo plazo es critica.
- Investigacion sobre coherencia en dialogo largo: sirve como caso de estudio reproducible de como GRPO con prefijos autogenerados reduce la repeticion, con registros de evaluacion publicados en el repositorio.
- Generacion de dialogos sinteticos para aumento de datos: su capacidad de mantener un personaje permite generar conversaciones multirrupo etiquetadas para entrenar otros sistemas.
- Despliegue local en hardware de consumo: la cuantizacion Q4-dyn (6 GB de pesos) cabe en GPUs de 8 GB, lo que permite prototipado de experiencias conversacionales sin infraestructura cloud.
- Base para ajuste fino adicional: al publicarse tambien como adapter y con licencia Apache 2.0, puede servir de punto de partida para otros personajes o dominios conversacionales.
- Experimentos de vision en contexto conversacional: con el mmproj adjunto puede procesar imagenes simples dentro de un dialogo, util para prototipos de chat multimodal de bajo coste.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye imatrix y recetas de cuantizacion documentadas, util para estudiar el impacto de la cuantizacion en calidad conversacional.

## Benchmarks y rendimiento

Resultados publicados por el autor. La evaluacion de dialogo largo usa 10 personajes nuevos, 40 turnos, 4 semillas (1.600 turnos por modelo), prefijo de 32K y juez `deepseek/deepseek-v4.1-flash` con 6 criterios de 0 a 10. El autor advierte que estas cifras no son comparables con las de la model card de v2.

| Modelo | Total | Inmersion | Consistencia | Trama | Coherencia | Calidad | No-repeticion |
|---|---|---|---|---|---|---|---|
| Base sin ajuste | 3,74 | 5,45 | 4,81 | 3,42 | 2,88 | 4,46 | 1,44 |
| v2 | 3,88 | 5,61 | 4,91 | 3,02 | 4,19 | 4,26 | 1,27 |
| v2.1 | 5,17 | 6,65 | 5,94 | 4,64 | 5,70 | 5,34 | 2,73 |

| Metrica | Base | v2 | v2.1 |
|---|---|---|---|
| Copia literal de turno previo (similitud >= 0,8; de 1.600) | 474 | 412 | 27 |
| Copia en los ultimos 5 turnos | 137 | 104 | 7 |
| Repeticion de frase inicial (de 1.600) | 602 | 1.274 | 573 |
| Memoria: aciertos (de 160) | 119 | 126 | 111 |
| Recuerda fecha cambiada en turno 20 (de 40) | 27 | 22 | 37 |
| Longitud media de respuesta (caracteres) | 813 | 638 | 170 |
| Caracteres simplificados (total 1.600 turnos) | 1.272 | 73 | 84 |

| Metrica | Base Q8 | v2 Q8 | v2.1 Q8 | v2.1 Q4-dyn |
|---|---|---|---|---|
| GSM8K | 81% | 85% | 79% | 75% |
| Sonda de capacidad general (64 preguntas) | 52 | 59 | 60 | 58 |
| Tasa de rechazo | 0/7 | 0/7 | 0/7 | 0/7 |
| Victorias en comparacion ciega vs v2 Q8 (99 preguntas) | 27% | — | 44% | — |

## Requisitos de hardware

- VRAM para Q8_0: aproximadamente 9,8 GB de pesos mas el mmproj de 624 MB y la cache KV; requiere GPU de 16 GB o superior para contexto comodo.
- VRAM para Q4_K_M-dyn: aproximadamente 6,0 GB de pesos mas 0,6 GB de vision; el autor reporta que con 8 GB de GPU y contexto de 16K cerca del 13% de las capas cae a CPU.
- GPU recomendadas: RTX 4090, RTX 3090 o A100/H100 para Q8 con contexto largo; RTX 4060 Ti 16 GB o RTX 4070 para Q4.
- Cabe en GPU de consumo: si, en modelos de 8 GB con Q4 y contexto reducido o cache KV de 8 bits.
- Despliegue: Ollama (Modelfiles incluidos con parametros de muestreo), llama.cpp con soporte GGUF e imatrix; vLLM y TGI no estan documentados para este formato.
- Parametros de muestreo recomendados por el autor: temperature 0,7, top_p 0,8, top_k 20, presence_penalty 1,5.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Notas |
|---|---|---|---|---|---|
| Silicon-based girlfriend v2.1 | 9,2B | no disponible (evaluado a 32K) | Roleplay zh-TW, multimodal | Apache 2.0 | Respuestas cortas, baja repeticion en dialogos largos |
| Silicon-based girlfriend v2 | 9,2B | no disponible | Roleplay zh-TW | Apache 2.0 | Respuestas mas largas, peor en dialogos de mas de 20 turnos |
| Huihui-Qwen3.5-9B-abliterated (base) | 9,2B | no disponible | Base general sin rechazo | no disponible en esta ficha | Sin ajuste de personaje; puntua peor en inmersion y coherencia |
| Kimi K2.6 (referencia del autor) | no disponible | no disponible | Modelo grande de referencia | no disponible | 7,84 en la evaluacion de 30 turnos del autor, usado como techo de referencia |

## Limitaciones y advertencias

- Contenido adulto explicito: el modelo esta disenado para roleplay para adultos y no es apto para menores ni para aplicaciones sin filtrado.
- No es fiable para consultas factuales, calculo ni tareas de proposito general; el autor lo desaconseja explicitamente para ello.
- Respuestas cortas y menos densas que v2: 170 caracteres de media en dialogos largos frente a 638 de v2; en preguntas de un solo turno gana solo el 44% de las comparaciones ciegas contra v2.
- Repeticion de frases iniciales creciente con el numero de turnos (de 2 a 123 ocurrencias cada 5 turnos).
- Memoria a largo plazo irregular: 111/160 aciertos frente a 126 de v2, aunque mejor en datos modificados a mitad de conversacion.
- Deriva ocasional a caracteres simplificados pese a la penalizacion en GRPO.
- Vision limitada: reconoce colores y formas, pero falla en lectura de numeros de dos digitos.
- Datos de entrenamiento sinteticos: el autor indica uso solo de investigacion; el rendimiento en dominios reales no esta validado.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de rechazo implica riesgo de generar contenido inapropiado sin moderacion externa.
- Todos los benchmarks proceden del propio autor, con juez LLM y correcciones posteriores a la publicacion inicial; no hay validacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RX5950XT/silicon-based-girlfriend-v2.1-GGUF
- Version adapter: https://huggingface.co/RX5950XT/silicon-based-girlfriend-v2.1
- Version v2: https://huggingface.co/RX5950XT/silicon-based-girlfriend-v2-GGUF
- Version v3 (recomendada por el autor): https://huggingface.co/RX5950XT/silicon-based-girlfriend-v3-GGUF
- Version v1: https://huggingface.co/RX5950XT/silicon-based-girlfriend
- Dataset: https://huggingface.co/datasets/RX5950XT/silicon-based-girlfriend-dataset
- Coleccion de la serie: https://huggingface.co/collections/RX5950XT/silicon-based-girlfriend-6af8ba11a81fe397ad47da0d
- Modelo base: https://huggingface.co/huihui-ai/Huihui-Qwen3.5-9B-abliterated
- GGUF del modelo base y mmproj: https://huggingface.co/mradermacher/Huihui-Qwen3.5-9B-abliterated-GGUF
- Apoyo al autor: https://ko-fi.com/rx5950xt
