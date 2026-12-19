# veeso/usem-lab-embedded-en-precision-width

## Resumen

`veeso/usem-lab-embedded-en-precision-width` es un estudio de ingenieria publicado por el autor veeso en Hugging Face, no un modelo listo para produccion. Se enmarca en el proyecto µSEM Lab y en la issue `veeso/esp-agent#84`, y responde a una pregunta concreta: cuanto rendimiento se pierde al reducir el ancho de las tablas de embeddings y la precision de almacenamiento de cada peso en un modelo de embeddings estaticos para dispositivos empotrados (ESP32-S3).

El modelo se construye como un fine-tune de `veeso/usem-lab-potion-2m-embedded-en`, un modelo de tipo `model2vec` con tablas de embeddings estaticas de 16.000 filas y 64 dimensiones en F32 (4.340.136 bytes empaquetados). El estudio genera variantes con anchos de 64, 32 y 16 dimensiones (las dos ultimas mediante PCA con semilla 42) y cuatro codificaciones: `f32`, `f16`, `int8-table` (una escala global) e `int8-row` (una escala por fila).

La relevancia es practica para despliegues en microcontroladores: segun los datos del autor, `f16` e `int8-row` conservan la calidad de la tabla F32 de 64 dimensiones, mientras que `int8-table` y las reducciones de ancho por PCA no lo hacen. El ahorro de espacio empaquetado llega al 70,8% en `d64-int8-table` y al 69,3% en `d64-int8-row`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | model2vec (embeddings estaticos, sin capa transformer) |
| Parametros totales | no disponible (16.000 filas de embedding) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f32, f16 (IEEE binary16, round to nearest even), int8 simetrico con escala por tabla, int8 simetrico con escala por fila |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | safetensors (decodificado a F32) y `packed.bin` (imagen binaria propietaria `ESPAGENT` v3, little-endian) |
| Dimensiones de embedding | 64, 32 y 16 (variantes) |
| Tamaño de vocabulario | no disponible (el bloque de vocabulario ocupa 244.088 bytes) |
| Tamaño del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

La arquitectura es `model2vec`: un modelo de embeddings estaticos que sustituye la salida de un transformer por una tabla de vectores por token, sin atencion ni capas recurrentes. El modelo base es `veeso/usem-lab-potion-2m-embedded-en`, y el estudio parte de la carpeta `c3-embedded-adapted` en el commit `24153ed1a280396342271b3163d1174b1764e4cb`, con 16.000 filas por 64 dimensiones en F32. El tokenizador, el pooling y el vocabulario son los del modelo de referencia; solo cambian las filas de la tabla.

Las variantes de ancho se obtienen mediante PCA centrado sobre las 16.000 filas de referencia, con SVD completa y semilla 42, tomando 32 y 16 componentes. Las variantes de precision aplican cuantizacion simetrica int8 con escala `max(abs) / 127` (el valor -128 no se usa), bien con una unica escala global por tabla, bien con una escala por fila (una fila de ceros tiene escala 0). Cada carpeta incluye `packed.bin` con los bytes reales, `model.safetensors` con los pesos decodificados a F32, `recipe.json` con el error vectorial frente a la tabla F32 del mismo ancho, y `reference.json` con ids de token y vectores para comprobaciones en host y dispositivo. La imagen binaria usa la version 3 del formato `esp-agent-pack` (cabecera de 72 bytes con huella del modelo), escrita en el commit `577171a57bcde60c40228ac17c1ec14d73007c4b`.

## Capacidades

- Generacion de embeddings de texto en ingles para similitud semantica, busqueda y clasificacion.
- Inferencia puramente estatica: no hay generacion autoregresiva, razonamiento ni decodificacion especulativa.
- Compatible con la libreria `model2vec` y con el formato binario `ESPAGENT` para despliegue en microcontroladores.
- Soporte de cuantizacion a f16 e int8 con dos modos de escala (por tabla y por fila).
- Reduccion de dimensionalidad a 32 y 16 dimensiones mediante PCA.
- No dispone de tool calling, function calling, modo de razonamiento ni capacidades de vision o audio.
- Capacidad multilingue limitada a ingles (`language: en`).

## Casos de uso

- Clasificacion de texto en microcontroladores: el modelo permite ejecutar un clasificador de intenciones o de sentimiento en un ESP32-S3 con una imagen de firmware estimada en 977.908 bytes (`d32-int8-table`) o 1.489.904 bytes (`d32-f16`), frente a los 4.561.888 bytes de la referencia F32.
- Busqueda semantica embebida en dispositivos de bajo consumo: con `d64-int8-row` se conserva la calidad de la tabla F32 de 64 dimensiones con un ahorro del 69,3% en bytes empaquetados, adecuado para recuperacion de documentos cortos en local.
- Deteccion de comandos o enrutado de intenciones en asistentes de voz locales: los embeddings estaticos permiten comparar la transcripcion contra un conjunto de frases canonicas sin necesidad de un modelo generativo.
- Filtrado de spam o moderacion ligera en el borde: `d64-f16` mantiene la calidad de la referencia con un 47,2% menos de espacio, lo que permite incluir la tabla en firmware con margen para el resto del sistema.
- Validacion de pipelines de compresion: `recipe.json` y `reference.json` permiten comparar el error vectorial de cada variante frente a la tabla F32 del mismo ancho y verificar la decodificacion en host y dispositivo.
- Seleccion de compromiso precision/tamano en proyectos de IA empotrada: las tablas de bytes del estudio sirven para decidir entre `int8-table` (mayor ahorro, peor calidad) e `int8-row` (ahorro ligeramente menor, calidad equivalente a F32).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta cualitativamente que, dentro de los limites del estudio, `f16` e `int8-row` con una escala por fila conservan la calidad de la tabla F32 de 64 dimensiones, mientras que `int8-table` y las reducciones de ancho por PCA no lo hacen. No se proporcionan metricas numericas de tareas downstream.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo esta pensado para ejecucion en CPU y en microcontroladores, no en GPU.
- GPU recomendadas: no aplica; no se requiere GPU para la inferencia.
- Cabe en consumer GPU y en microcontroladores: el objetivo declarado es un ESP32-S3, con imagenes de firmware estimadas entre 977.908 y 4.561.888 bytes segun la variante.
- Opciones de despliegue: libreria `model2vec`, formato `packed.bin` (`ESPAGENT` v3) mediante `esp-agent-pack`, y `model.safetensors` para entornos con safetensors.
- Latencia y throughput estimados: no disponible.
- Nota: las cifras de firmware son estimaciones en host (la imagen medida de la referencia en ESP32-S3, 4.561.888 bytes, con el modelo empaquetado sustituido); no se construyo el firmware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `veeso/usem-lab-embedded-en-precision-width` | 16.000 filas de embedding, 64/32/16 dimensiones | no disponible | cualitativo: f16 e int8-row conservan calidad F32 | MIT | Hugging Face |
| `veeso/usem-lab-potion-2m-embedded-en` (base) | 16.000 x 64, F32 (4.340.136 bytes empaquetados) | no disponible | referencia del estudio | no disponible | Hugging Face |
| Otros modelos `model2vec` | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un estudio de ingenieria, no un lanzamiento: el propio autor lo declara explicitamente como "not a release".
- Solo soporta ingles.
- `int8-table` no conserva la calidad de la tabla F32 de 64 dimensiones; las reducciones de ancho por PCA (32 y 16 dimensiones) tampoco.
- No hay datos de benchmarks numericos ni de latencia.
- Las cifras de firmware son estimaciones en host y no se construyeron.
- El formato `packed.bin` version 3 es propietario (`ESPAGENT`) y depende de `esp-agent-pack` en el commit `577171a57bcde60c40228ac17c1ec14d73007c4b`.
- Como modelo de embeddings estaticos, no genera texto ni razona; su uso se limita a representaciones vectoriales.
- Licencia MIT: permite uso comercial, pero el modelo es experimental y no ha sido validado en produccion.
- Riesgo de alucinacion no aplicable en el sentido habitual, al no generar texto; el riesgo se traslada a errores de similitud semantica por la cuantizacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/veeso/usem-lab-embedded-en-precision-width
- Modelo base: https://huggingface.co/veeso/usem-lab-potion-2m-embedded-en
- Carpeta de referencia: https://huggingface.co/veeso/usem-lab-potion-2m-embedded-en/tree/24153ed1a280396342271b3163d1174b1764e4cb
- Issue del proyecto: https://github.com/veeso/esp-agent/issues/84
