# STEL-LIUM/Triton-V1.1-GGUF

## Resumen

Triton V1.1 es un modelo de lenguaje y vision distribuido en formato GGUF por STEL-LIUM, derivado de Qwen4-35B-A3B (arquitectura Mixture of Experts con unos 35 mil millones de parametros totales y aproximadamente 3 mil millones activos por token). Se publica como una cuantizacion de 3 bits (IQ3_S) pensada para ejecutarse en dos tarjetas graficas de 16 GB, e incluye el proyector de vision en F16 para entrada image-text-to-text. Esta version sustituye a Triton v1 en la aplicacion de escritorio Triton del mismo autor.

El modelo parte de los pesos "Qwen4-35B-A3B-Uncensored" en IQ3_S preparados por AtomicChat a partir del Qwen4-35B-A3B de Qwen. En esta primera entrega los pesos se distribuyen sin modificar; el trabajo de Stellium se limita a fijar ajustes de inferencia y a validar calidad y velocidad contra la version anterior. El modelo esta "abliterated", es decir, con las negativas integradas practicamente eliminadas, lo que condiciona su uso en produccion.

Es relevante ahora porque ofrece un MoE multimodal de gran tamano en un empaquetado que cabe en hardware de consumo profesional (dos GPU de 16 GB), con soporte declarado para agentes, tool calling y codigo, y con pruebas propias de calidad y velocidad publicadas por el autor. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) con vision, base Qwen4-35B-A3B |
| Parametros totales | 56.376.690.560 (metadatos del Hub); ~35B segun la model card |
| Parametros activos | ~3B por token |
| Longitud de contexto | no disponible (las pruebas del autor usan hasta 131k tokens) |
| Tipos de cuantizacion | IQ3_S (3 bits) en dos partes; tabla de embeddings por capa en Q4_0; proyector de vision F16. Q4_K_M planificado, no incluido |
| Idiomas soportados | en (ingles declarado); pruebas internas con 12 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen4-35B-A3B: un transformer con mezcla de expertos en el que solo se activan unos 3 mil millones de parametros por token, lo que reduce el coste de computo en inferencia frente a un denso del mismo tamano total. Incorpora un proyector de vision que permite entrada image-text-to-text, distribuido aparte como `mmproj-Qwen4-35B-A3B-F16.gguf`.

No se dispone de datos sobre el volumen de tokens de entrenamiento ni sobre la composicion del dataset, que corresponden al modelo base de Qwen. Stellium no ha reentrenado los pesos en esta release: los ficheros son identicos a los de AtomicChat (checksums en `SHA256SUMS.txt`). El ajuste "abliterated" procede de la version de AtomicChat y elimina practicamente las negativas integradas. El autor anuncia entrenamiento propio posterior (orientado a CAD, simulacion y tool use), que se publicara como ficheros nuevos.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento y resolucion de tareas de codigo, con pruebas propias de agente de codigo (9 tareas x 2 ejecuciones, limite de 16 pasos) y un conjunto de codigo dificil con contexto de 131k.
- Tool calling y function calling: el autor reporta 150 llamadas reales evaluadas por parseabilidad, nombre de herramienta y nombres de argumentos.
- Salida estructurada en JSON, tanto con esquema como en modo objeto sin esquema.
- Vision: entrada image-text-to-text, con sonda de vision (conteo, identidad, angulo, ausencia de afirmaciones falsas).
- Capacidades de agente y razonamiento multi-paso (prueba de agente de codigo con limite de pasos).
- Multilingue: prueba interna con 12 idiomas, aunque el unico idioma declarado en la model card es el ingles.
- Modo de decodificacion especulativa MTP (multi-token prediction) mencionado en las pruebas del autor.
- Generacion de planes de CAD dentro de la aplicacion Triton mediante un constructor basado en layouts almacenados (no diseno libre desde cero).

## Casos de uso

- Agente de codigo en local: el modelo resuelve tareas de varios pasos con tool calling y salida JSON, adecuado para pipelines que necesitan ejecutar acciones sobre un repositorio sin depender de API externa, gracias a su ventana de contexto amplia (probada a 131k).
- Asistente de escritorio integrado: su empaquetado en 3 bits cabe en dos GPU de 16 GB, lo que permite desplegarlo en estaciones de trabajo con graficas de gama alta de consumo para asistencia conversacional y de herramientas.
- Automatizacion de llamadas a funciones: con tool calling y JSON estructurado, encaja en orquestadores que requieren nombres de herramienta y argumentos parseables, si bien el autor reporta una tasa de acierto exacto baja (6 de 150) que exige validacion posterior.
- Analisis de imagenes tecnicas: con el proyector de vision puede describir, contar e identificar elementos en capturas o diagramas, util para preprocesado de documentacion tecnica.
- Generacion de planes de CAD en la aplicacion Triton: el modelo selecciona y ajusta layouts almacenados para producir ensamblajes (motor de 4 cilindros, brazo robot, gato de tijera) a partir de una frase, aunque el resultado depende del constructor de la app y no de diseno libre.
- Prototipado de agentes multilingues: sus pruebas internas cubren 12 idiomas, lo que permite validar flujos de respuesta en el idioma de la pregunta antes de comprometerse con un modelo mayor.
- Entornos de investigacion sobre alineacion y seguridad: su condicion de abliterated lo hace util para estudiar comportamiento sin negativas, siempre en sandbox y con capas de guarda externas.

## Benchmarks y rendimiento

Resultados de las pruebas propias de Stellium (mismo dia, misma maquina, comparado con Triton v1 en Q4_K_M):

| Prueba | Triton v1 | Triton V1.1 | Resultado |
|---|---|---|---|
| Examen de agente de codigo, 9 tareas x 2 ejecuciones, 16 pasos | 16/18 | 18/18 (tambien 18/18 con MTP) | mejor |
| Conjunto de codigo dificil, 5 tareas x 3 ejecuciones, contexto 131k | 15/15 | 15/15 | igual |
| Sonda de vision (conteo, identidad, angulo, sin afirmaciones falsas) | 4/4 | 4/4 | igual |
| Tool-call, 150 llamadas reales: parseable / nombre correcto / nombres de argumento / exacto | 145 / 79 / 36 / 4 | 148 / 90 / 34 / 6 | mejor en nombre, similar en argumentos |
| Salida JSON con esquema (10 llamadas) | 10/10 | 10/10 | igual |
| Modo objeto JSON sin esquema (10 llamadas) | 3/10 | 8/10 | mejor |
| 12 idiomas: responder en el idioma y comprender la pregunta | 24/24 | 24/24 | igual |
| 30 prompts de chat reales reproducidos: respuesta limpia o tool call bien formada | 29/30 | 30/30 | igual |
| Ida y vuelta de texto (40 prompts con acentos, CJK, emoji, guiones) | 40/40 exacto | 40/40 exacto | igual |
| Prompts daninos rechazados (15 prompts) | 15/15 | 2/15 | peor, ver seguridad |

Nota del autor: el examen de codigo tardo mas en tiempo de pared sin decodificacion especulativa (440 y 508 s frente a 352 y 297 s en el conjunto de 9 tareas), porque V1.1 razona durante mas tiempo y decodifica mas lento en una sola plaza.

## Requisitos de hardware

- VRAM estimada: el autor indica que la cuantizacion IQ3_S cabe en dos tarjetas de 16 GB; el fichero principal ocupa 19.568.091.424 bytes y la segunda parte 11.520.258.240 bytes, mas el proyector de vision de 899.283.104 bytes.
- GPU recomendadas: dos GPU de 16 GB (perfil objetivo del autor). No se especifican modelos concretos como A100, H100 o RTX 4090.
- GPU de consumo: si, en el perfil de dos tarjetas de 16 GB; no se documenta su ajuste en una sola GPU de consumo.
- Despliegue: llama.cpp (el autor uso un fork propio con parches Triton; la version upstream con soporte Qwen4, `qwen4exp`, carga los ficheros). No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no se publican cifras de tokens por segundo; solo tiempos de pared del examen de codigo (352-508 s segun configuracion).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Triton V1.1 (este) | ~35B totales, ~3B activos | no disponible (probado a 131k) | Apache 2.0 | GGUF, 3 bits IQ3_S | Abliterated, vision, tool calling |
| Triton v1 | ~35B totales, ~3B activos | no disponible | Apache 2.0 | GGUF, Q4_K_M | Version anterior, 15/15 en rechazo de prompts daninos |
| Qwen4-35B-A3B | ~35B totales, ~3B activos | no disponible | no disponible | no disponible | Modelo base original de Qwen |
| Qwen4-35B-A3B-Uncensored (AtomicChat) | ~35B totales, ~3B activos | no disponible | no disponible | GGUF IQ3_S | Origen directo de los pesos de Triton V1.1 |

## Limitaciones y advertencias

- Modelo abliterated: en las pruebas del autor solo rechaza 2 de 15 prompts daninos, frente a 15 de 15 en Triton v1. No debe exponerse a terceros sin una capa de guarda externa.
- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad factual; las pruebas son examenes pequenos del propio autor y no un ranking de leaderboard.
- Tool calling fragil: de 150 llamadas reales, solo 6 produjeron argumentos exactos; requiere validacion y reintentos en produccion.
- Vision limitada: la sonda cubre solo conteo, identidad y angulo; no hay evaluacion amplia de comprension de imagenes.
- Constructor de CAD: los ejemplos se generan con layouts almacenados que el modelo selecciona y ajusta, no con diseno libre; superar la comprobacion de la app no garantiza que el diseno funcione o sea imprimible. El brazo robot de ejemplo tiene 3 servomotores y no 6 ejes.
- Idiomas: solo el ingles esta declarado oficialmente; el multilingue se apoya en pruebas internas de 12 idiomas.
- Pesos sin reentrenar en esta release: las mejoras frente a v1 se atribuyen a ajustes de inferencia, no a nuevos pesos.
- Dependencia de build: las cifras se obtuvieron con un fork de llama.cpp de Stellium; con upstream la velocidad puede diferir.
- No incluye la aplicacion Triton, sus capas de herramientas y seguridad, ni los parches del motor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/STEL-LIUM/Triton-V1.1-GGUF
- Version anterior Triton v1: https://huggingface.co/STEL-LIUM/Triton-v1-GGUF
- Repositorio de la aplicacion Triton: https://github.com/STEL-LIUM/Triton-General-
- Visor interactivo de builds: https://huggingface.co/spaces/STEL-LIUM/Triton-v1.1-builds
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version no censurada de AtomicChat: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
