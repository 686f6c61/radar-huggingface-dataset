# TeamParadox/parallax-frc-judge-gemma4-e4b

## Resumen

Parallax FRC Judge (Gemma 4 E4B LoRA) es un adaptador LoRA desarrollado por TeamParadox (FRC Team 2102) sobre el modelo multimodal google/gemma-4-E4B-it. Su funcion es responder preguntas visuales de opcion multiple que el sistema de scouting Parallax plantea mientras identifica robots de la competicion FIRST Robotics Competition (FRC) en video de partidos. Sustituye a un modelo de vision hospedado para estas llamadas concretas, ejecutandose en local.

El adaptador no es un modelo generalista: esta especializado en cuatro tareas acotadas (lectura de parachoques o bumper, emparejamiento con tarjetas de alineacion, auditoria de fotogramas de repeticion y clasificacion de detecciones) y siempre responde seleccionando la letra de una opcion. Parallax extrae la respuesta a partir de las probabilidades de los tokens de las letras, de modo que cada decision lleva asociada una confianza.

Es relevante por su enfoque de despliegue: un adaptador pequeno (repo de 0,1 GB) sobre una base de 4B efectivos que corre en una RTX 3090 en 4 bits con latencias de 131-437 ms segun tarea, lo que permite eliminar dependencias de APIs de vision externas en un pipeline de vision deportiva en tiempo real. La licencia del adaptador es AGPL-3.0 y la del modelo base es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer multimodal google/gemma-4-E4B-it |
| Parametros totales | no disponible (adaptador LoRA; base Gemma 4 E4B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | QLoRA 4-bit para entrenamiento; inferencia validada en 4-bit |
| Idiomas soportados | no disponible |
| Licencia | AGPL-3.0 (adaptador); Apache-2.0 (modelo base Gemma 4) |
| Formato de pesos | safetensors (adaptador PEFT); libreria peft |

## Arquitectura y entrenamiento

El adaptador se aplica sobre el modelo base multimodal Gemma 4 E4B-it, con el vision tower congelado y el entrenamiento limitado al modelo de lenguaje mediante LoRA de rango 16, alpha 32 y dropout 0,05, sobre una base cuantizada en 4 bits (QLoRA). El proceso consta de tres rondas: una version inicial (v1) y dos pasadas de refinamiento de 600 pasos cada una con tasa de aprendizaje 2,5e-5. El script de entrenamiento esta en `scripts/frc_judge/train.py`.

El conjunto de datos suma 19.192 ejemplos extraidos de video de partidos FRC de 2024-2026, distribuidos en bumper (10.585), lineup (5.600), audit (1.800) y classify (1.207). Las etiquetas proceden de tres fuentes: un modelo de vision hospedado, los tracklets verificados del propio Parallax y conjuntos gold anotados manualmente. Se reservaron como test los eventos 2025casd y 2026alhu, los partidos con ground truth rastreado a mano y los 26 partidos del benchmark de recortes de bumper, que nunca aparecen en entrenamiento ni validacion.

La innovacion practica esta en el formato de salida: el modelo no genera texto libre, sino que elige una letra de opcion y Parallax lee la probabilidad de ese token para obtener una puntuacion de confianza. Los prompts deben seguir estrictamente `build_choice_messages` de `web/frc_judge/prompt.py`, ya que el adaptador solo fue entrenado con ese formato.

## Capacidades

- Respuesta a preguntas visuales de opcion multiple sobre imagenes de partidos FRC, siempre seleccionando una letra de opcion.
- Tarea `bumper`: identificar el numero de equipo del roster visible en un recorte de parachoques, con opciones "can't read" y "not a bumper".
- Tarea `lineup`: emparejar un robot de una rejilla de consulta 2x2 con la fila correspondiente de una tarjeta de alineacion, o responder "none".
- Tarea `audit`: identificar el equipo del robot marcado con una marca de verificacion en 1-3 vistas de camara de un fotograma de repeticion, con opcion de escape.
- Tarea `classify`: clasificar una deteccion como robot, equipamiento de campo, persona o no claro.
- Salida con confianza calibrada a partir de las probabilidades de los tokens de las letras de opcion.
- Procesamiento de entrada imagen-texto (pipeline image-text-to-text).
- No soporta tool calling, agentes ni modo thinking segun la informacion disponible.

## Casos de uso

- Scouting automatizado en directo: el adaptador responde las consultas de identificacion de robots mientras Parallax rastrea el campo desde el livestream del evento, sustituyendo al modelo de vision hospedado y reduciendo coste y latencia de red.
- Lectura de parachoques en recortes: dado un recorte de bumper, devuelve el numero de equipo del roster con 81,7% de precision global y 89,3% en recortes legibles, lo que permite alimentar el pipeline de nombres de equipo.
- Emparejamiento con tarjetas de alineacion: en la fase previa al partido, compara la rejilla de consulta con las filas de la tarjeta de alineacion (89,8% de precision) para asociar identidades antes de que los robots se muevan.
- Auditoria de repeticiones: sobre fotogramas de replay con 1-3 vistas, verifica el equipo del robot marcado (85,2% de precision, 0% de respuestas erroneas en casos legibles), util para corregir tracklets dudosos.
- Filtrado de detecciones falsas: la tarea classify separa robots de equipamiento de campo, personas o detecciones ambiguas (79,4% de precision), reduciendo ruido antes de las etapas de geometria y roster.
- Despliegue en hardware de equipo: servir el adaptador en una estacion local con RTX 3090 en 4 bits (latencias de 131-437 ms) para que un equipo de FRC sin presupuesto de API pueda ejecutar scouting propio.
- Integracion en pipelines de investigacion de vision deportiva: al estar bajo AGPL-3.0 y publicarse junto al repositorio de Parallax, permite reproducir y extender el sistema completo de scouting.

## Benchmarks y rendimiento

Resultados de validacion sobre una submuestra de 600 elementos (RTX 3090, 4 bits):

| Tarea | n | Precision | Notas | Latencia mediana |
|---|---|---|---|---|
| bumper | 316 | 81,7% | recortes legibles: 89,3% correctos, 2,4% erroneos | 176 ms |
| lineup | 196 | 89,8% | 7,3% de falsos emparejamientos en items "none" | 437 ms |
| audit | 54 | 85,2% | legibles: 91,7% correctos, 0% erroneos | 184 ms |
| classify | 34 | 79,4% | no disponible | 131 ms |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; la validacion se realizo con el modelo base en 4 bits en una RTX 3090 (24 GB), por lo que se espera que quepa en GPUs consumer de gama alta con 16-24 GB.
- GPU recomendadas: RTX 3090 (configuracion validada); previsiblemente A100, H100 y RTX 4090 funcionan, aunque no se han publicado mediciones en esas tarjetas.
- Cabe en GPU consumer: si, al menos en RTX 3090 con cuantizacion 4-bit.
- Opciones de despliegue: servidor propio de Parallax (`web/frc_judge/server.py`, `web/start_judge.sh`), o carga directa con transformers + peft (`AutoModelForMultimodalLM`, `AutoProcessor`, `PeftModel`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 131 ms (classify), 176 ms (bumper), 184 ms (audit) y 437 ms (lineup) de mediana en RTX 3090 a 4 bits. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Parallax FRC Judge (este) | LoRA sobre Gemma 4 E4B | no disponible | 79,4-89,8% segun tarea (validacion propia) | AGPL-3.0 | Hugging Face y repo Parallax |
| google/gemma-4-E4B-it (base) | 4B efectivos | no disponible | no disponible en estas tareas | Apache-2.0 | Hugging Face |
| Modelo de vision hospedado usado como teacher | no disponible | no disponible | no disponible | no disponible | API externa |

No se dispone de datos publicados de otros adaptadores especializados en scouting FRC que permitan una comparacion cuantitativa directa.

## Limitaciones y advertencias

- Entrenado exclusivamente con video de retransmision FRC de 2024-2026; otros juegos, configuraciones de camara o estilos de parachoques no han sido probados.
- No es un identificador autonomo: en Parallax es un voto mas entre geometria, tracking y restricciones de roster, que deciden el equipo final.
- Precision limitada en classify (79,4%) y en recortes de bumper no legibles; la precision global de bumper cae al 81,7% frente al 89,3% en recortes legibles.
- Tasa de falsos emparejamientos del 7,3% en items "none" de la tarea lineup.
- El adaptador solo funciona con el formato de prompt de `build_choice_messages`; otros formatos degradaran la salida.
- Riesgo de alusion: no se documentan sesgos especificos, pero al depender de etiquetas generadas por un modelo de vision hospedado y anotaciones manuales, puede heredar sus errores.
- Licencia AGPL-3.0 para el adaptador: cualquier uso en red que exponga el servicio puede obligar a liberar el codigo; el modelo base Gemma 4 es Apache-2.0.
- Idiomas soportados no documentados; la tarea es principalmente de lectura de numeros y seleccion de opciones, no de generacion multilingue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TeamParadox/parallax-frc-judge-gemma4-e4b
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Repositorio Parallax: https://github.com/Paradox2102/frc-vision-scorer
