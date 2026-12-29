# onylith/Gemma-4-26B-A4B-Heretic-Onylith

## Resumen

Gemma-4-26B-A4B-Heretic-Onylith es una conversion de pesos del modelo MoE Gemma 4 26B-A4B en su variante "heretic" (sin capa de seguridad) al formato propietario del motor Onylith, orientado a ejecutar modelos grandes en Macs con chip Apple. La produce el usuario onylith, que no tiene relacion con Google DeepMind ni con coder3101; su aportacion se limita a la conversion al formato de archivos de Onylith (`experts.bin` y `fixed.bin`).

El modelo base combina una arquitectura de mezcla de expertos con 26.000 millones de parametros totales, de los cuales 4.000 millones se activan por token (de ahi el sufijo A4B). Se distribuye cuantizado a 4 bits en un repositorio de 14,8 GB e incluye un modelo borrador (`gemma26-heretic-draft`) de 0,2 GB para decodificacion especulativa, que acelera la generacion sin alterar el resultado.

Su relevancia practica radica en que permite ejecutar un MoE de 26B en un Mac de 16 GB de RAM mediante paginado desde SSD, algo imposible con cargadores convencionales. La contrapartida es que estos archivos solo funcionan con Onylith (1.0.0 o superior, recomendada 1.1.0), no con llama.cpp, MLX ni Transformers, y que el modelo es "uncensored": responde a instrucciones que otros modelos rechazan, tambien las daninas, sin ninguna capa de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) |
| Parametros totales | 26B (segun nombre del modelo) |
| Parametros activos | 4B (segun nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits en los expertos; resto de pesos en formato propio de Onylith |
| Idiomas soportados | en, multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | Propietario de Onylith: `experts.bin` (12,9 GB) y `fixed.bin` (1,6 GB), mas `gemma26-heretic-draft/fixed.bin` (0,2 GB) |
| Tamano del repositorio | 14,8 GB |
| Libreria | onylith |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo original es Gemma-4-26B-A4B-it de Google DeepMind, una arquitectura MoE con 26.000 millones de parametros totales y 4.000 millones activos por token. La variante utilizada como base es `coder3101/gemma-4-26B-A4B-it-heretic`, que elimina o neutraliza la capa de rechazo del modelo instruct original. Sobre esa base, onylith aplica dos transformaciones: cuantizacion a 4 bits y compactacion en un diseno de archivos propio que separa los expertos (`experts.bin`) del resto de pesos (`fixed.bin`).

Incluye un modelo borrador (`google/gemma-4-26B-A4B-it-assistant`, convertido a 0,2 GB) para decodificacion especulativa: predice tokens que luego valida el modelo principal, lo que acelera la generacion sin cambiar las respuestas. El autor no ha medido con pruebas estandarizadas el coste de calidad de la cuantizacion a 4 bits y advierte de que las respuestas no coinciden con las del modelo original. No se dispone de datos sobre el dataset de entrenamiento, el numero de tokens, la composicion del corpus ni sobre procesos de RLHF o DPO.

## Capacidades

- Generacion de texto en ingles y capacidades multilingues (el tag de idiomas incluye en y multilingual).
- Razonamiento e instrucciones generales heredados de Gemma-4-26B-A4B-it.
- Respuesta a instrucciones que modelos convencionales rechazan, por la eliminacion de la capa de seguridad en la variante heretic.
- Decodificacion especulativa mediante el modelo borrador `gemma26-heretic-draft`, que solo afecta a la velocidad.
- Ejecucion en Apple Silicon con paginado desde SSD para modelos que no caben en memoria.
- Solo texto: las capacidades de vision del modelo original no funcionan en Onylith.
- Tool calling, soporte de agentes y modo "thinking": no disponibles en la informacion proporcionada.
- No se documentan capacidades de audio ni multimodalidad en esta conversion.

## Casos de uso

- Experimentacion local en Mac con 16 GB de RAM: permite probar un MoE de 26B en hardware donde no cabria por VRAM unificada, leyendo del SSD las partes de expertos que no residen en memoria.
- Prototipado de investigacion sin restricciones de contenido: util para estudiar el comportamiento de modelos sin capa de rechazo en entornos controlados y con supervision humana.
- Evaluacion de cuantizacion a 4 bits en MoE: sirve como caso practico para medir la perdida de calidad de la cuantizacion agresiva frente al modelo original, aunque el autor no incluye una medicion propia.
- Asistente de escritura y generacion de texto en ingles en escritorio: como chat personal con Onylith (`./onylith chat gemma`) para tareas de redaccion y resumen en un iMac M4.
- Pruebas de ingenieria de prompts sobre un modelo heretic: para investigadores que quieran comparar tasas de rechazo y estilos de respuesta frente al Gemma-4-26B-A4B-it oficial.
- Benchmarking de motores de inferencia para Apple Silicon: la decodificacion especulativa con modelo borrador permite estudiar el impacto en velocidad (54 tokens/s de generacion y 358 tokens/s de lectura de prompt con 4.100 tokens en un iMac M4).
- No es adecuado para despliegue en servidor GPU: el formato no es compatible con vLLM, llama.cpp, MLX, TGI ni Transformers.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El unico dato de rendimiento documentado es de velocidad en un iMac M4 con 16 GB, medido el 25 de diciembre de 2026 con una version anterior a 1.0.0: unos 54 tokens por segundo en generacion (media de seis tareas) y unos 358 tokens por segundo en lectura de un prompt de 4.100 tokens. El autor no ha probado en otros Macs.

## Requisitos de hardware

- Memoria: 16 GB de RAM unificada en Apple Silicon, con paginado de expertos desde SSD (20 GB de espacio libre en disco aproximados).
- Chip recomendado: Apple M2 o superior; macOS 26.
- GPU dedicada (NVIDIA, AMD): no soportada; estos archivos solo funcionan con Onylith.
- Opciones de despliegue: exclusivamente el motor Onylith (version 1.1.0 o superior recomendada, funciona con 1.0.0 de forma manual). No compatible con llama.cpp, MLX, Transformers, vLLM ni TGI.
- Instalacion: `./onylith get gemma` descarga 14,8 GB con reanudacion; alternativa manual colocando las carpetas `gemma26-heretic` y `gemma26-heretic-draft` en `models/own`.
- Rendimiento medido: 54 tokens/s de generacion y 358 tokens/s de lectura de prompt en iMac M4 con 16 GB.
- Capacidad de produccion: inexistente fuera de Apple Silicon; no hay soporte para servidores con GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| onylith/Gemma-4-26B-A4B-Heretic-Onylith | 26B totales / 4B activos | no disponible | Propietario Onylith (4 bits) | Apache 2.0 | Solo Apple Silicon, sin capa de seguridad, 14,8 GB |
| coder3101/gemma-4-26B-A4B-it-heretic | 26B totales / 4B activos | no disponible | Formato estandar de Hugging Face | no disponible | Modelo original sin cuantizar del que derivan estos pesos |
| google/gemma-4-26B-A4B-it | 26B totales / 4B activos | no disponible | Formato estandar de Hugging Face | Apache 2.0 (segun autor de la conversion) | Version oficial instruct con capa de seguridad y vision |
| google/gemma-4-26B-A4B-it-assistant | no disponible | no disponible | Formato estandar de Hugging Face | Apache 2.0 (segun autor de la conversion) | Modelo borrador para decodificacion especulativa |

## Limitaciones y advertencias

- Modelo sin censura: responde a instrucciones peligrosas o daninas y carece de capa de seguridad. El uso es responsabilidad del operador; si se expone a terceros hay que anadir controles propios.
- Riesgo de alucinacion: como cualquier modelo de lenguaje, produce datos erroneos; el autor recomienda verificar todo lo que importe.
- Perdida de calidad no medida: la cuantizacion a 4 bits no ha sido evaluada con benchmarks estandar y las respuestas difieren del original.
- Sin vision: las capacidades de imagen del Gemma-4-26B-A4B-it no funcionan en Onylith; solo texto.
- Bloqueo de ecosistema: los archivos no cargan en llama.cpp, MLX, Transformers, vLLM ni TGI; dependen exclusivamente de Onylith 1.0.0+ y de macOS 26 en Apple Silicon M2 o superior.
- Datos incompletos: no se publica longitud de contexto, numero de tokens de entrenamiento ni benchmarks.
- Licencia: Apache 2.0 segun el repositorio y el modelo base; al redistribuir hay que conservar `LICENSE` y `NOTICE` de las carpetas. La licencia de Onylith es independiente y no se aplica a estos pesos.
- Etiqueta `not-for-all-audiences`: el contenido generado puede ser inapropiado para audiencias generales; no es apto para productos orientados al publico sin filtros adicionales.
- Rendimiento medido en un unico equipo (iMac M4 con 16 GB); no hay datos de latencia en otros chips.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/onylith/Gemma-4-26B-A4B-Heretic-Onylith
- Repositorio del motor Onylith: https://github.com/onylith/Onylith
- Modelo base oficial: https://huggingface.co/google/gemma-4-26B-A4B-it
- Variante heretic: https://huggingface.co/coder3101/gemma-4-26B-A4B-it-heretic
- Modelo borrador: https://huggingface.co/google/gemma-4-26B-A4B-it-assistant
