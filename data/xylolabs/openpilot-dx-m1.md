# Xylolabs/openpilot-DX-M1

## Resumen

openpilot-DX-M1 (publicado en el repositorio como `Xylolabs/openpilot-DEEPX`) es una colección de builds INT8 en formato DXNN v9 de los modelos de conducción y monitorización del conductor de [commaai/openpilot](https://github.com/commaai/openpilot), exportados para las NPU DEEPX DX-M1 por Xylolabs. No es un modelo de lenguaje ni un modelo fundacional: es un paquete de artefactos de inferencia (71 ficheros en 63 carpetas con nombre en clave) que cubre desde la versión `v0.8.0` de openpilot hasta Scarab y Super Leicht 2, pensado para el runtime [dx-openpilot](https://github.com/XylolabsInc/dx-openpilot).

El interés actual del paquete está en que permite ejecutar la pila de percepción y monitorización de openpilot sobre aceleradores de borde de bajo consumo (tarjeta M.2 DX-M1) en lugar de GPU, con tasas de 105-134 FPS en los modelos de conducción y 76-98 FPS en el modelo de monitorización del conductor, según las mediciones del autor sobre un AMD Ryzen 5 9600X. Los pesos están cuantizados a INT8 y empaquetados como DXNN, por lo que el tamaño del repositorio es de 1,9 GB y la licencia es MIT, heredada de los modelos originales de Comma.ai.

Es relevante ahora, además, por el aviso explícito del autor (24 de diciembre de 2026): las builds de conducción tienen un error en la salida de velocidad de hasta 8,4 m/s en v0.11.2, 7,2 m/s en Springbock y Smoked Cheddar, 4,6 m/s en Cheddar y hasta 15 m/s en los ficheros MinMax-300, y el cosine EV6 no refleja el problema. Cualquier evaluación de este repositorio debe partir de esa advertencia.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes neuronales de percepción para conducción y monitorización del conductor (arquitectura interna no detallada en la información disponible); exportadas a formato DXNN v9 para NPU DEEPX DX-M1 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo de contexto textual; procesa flujos de imagen/vídeo de conducción) |
| Tipos de cuantizacion | INT8 (builds DXNN v9); también se mencionan ficheros EMA-300 y MinMax-300 en la monitorización y en avisos de calidad |
| Idiomas soportados | no disponible |
| Licencia | MIT (upstream: Comma.ai, Inc.; scripts de exportación y empaquetado: Jiyong Youn y Xylolabs Inc.) |
| Formato de pesos | DXNN v9 (runtime `dxrt` / dx-open-runtime); no hay safetensors ni GGUF |
| Tamano del repositorio | 1,9 GB (71 ficheros, 63 carpetas) |
| Libreria | dxrt |
| Descargas / likes | 185 descargas, 0 likes |
| Fecha de creacion / actualizacion | 2026-12-13 / 2026-12-26 (con reemplazo de ficheros el 2026-12-26) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna de los modelos (número de capas, atención, cabezales de salida ni presupuesto de entrenamiento). Lo que sí se documenta es la procedencia y el proceso de conversión: los modelos originales son los de `commaai/openpilot` (tareas de *driving* y *driver monitoring*) y Xylolabs publica su exportación a DXNN v9 en INT8 para las NPU DEEPX DX-M1. El paquete cubre versiones desde `v0.8.0` hasta Scarab y Super Leicht 2, e incluye variantes con nombre en clave (Crumbly Cheddar, Springbock, Scarab, Smoked Cheddar, Cheddar, Fairy Tale, Light-speed 2, Flip Flop, MD v3, Mountain Dew, Cinque v3, Super Leicht 2).

Detalles técnicos destacables del empaquetado: varios modelos comparten fichero (Scarab, Crumbly Cheddar y Springbock comparten un único DXNN INT8 en dos partes; Cheddar y Fairy Tale comparten otro) y las builds de conducción son de tipo "two-part" (`int8x2`), mientras que la monitorización del conductor de Super Leicht 2 usa `ema300`. El autor distingue entre ficheros `iqr300`, `ema300` y `minmax300`, advirtiendo explícitamente de no usar los MinMax-300 para conducción. No se reporta información sobre datasets, número de tokens, RLHF/DPO ni técnicas como decodificación especulativa, porque no aplican a este tipo de modelo.

## Capacidades

- Inferencia de percepción para conducción autónoma (tarea *driving* de openpilot), incluyendo salida de velocidad y trayectoria/acciones (el autor reporta error de acción y error de velocidad).
- Monitorización del conductor (tarea *driver monitoring*, build Super Leicht 2), orientada a estado de atención/conducta al volante.
- Ejecución en NPU de borde DEEPX DX-M1 mediante el runtime `dxrt` y el paquete `dx-openpilot`; también referenciado el runtime `dx-open-runtime`.
- Cuantización INT8 con empaquetado DXNN v9, orientada a despliegue embebido de baja latencia.
- Ejecución por lotes/servidor de bajo coste: los benchmarks del autor miden 105-134 FPS en conducción y 76-98 FPS en monitorización.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes, multilingüismo, modo *thinking*, audio ni visión multimodal de propósito general: el modelo está especializado en las dos tareas de openpilot.
- Capacidad de verificación por simulación: el autor publica un error de velocidad máximo en metros por segundo por cada build, lo que permite descartar variantes no fiables.

## Casos de uso

- Evaluación de despliegue de openpilot sobre NPU: usar los DXNN INT8 en una tarjeta M.2 DX-M1 para medir FPS reales de la pila de percepción sin depender de GPU; adecuado porque el autor publica FPS (105-134 en conducción) y latencias NPU (5,685-7,693 ms) en hardware concreto.
- Prototipado de sistemas de asistencia a la conducción en vehículo de pruebas: integrar la build Super Leicht 2 de monitorización del conductor (76,76 FPS en DX-RT, 98,46 FPS en dx-open-runtime, 1,31 ms en NPU) para detectar distracción o fatiga, gracias a su baja latencia.
- Investigación en cuantización y portabilidad de modelos de conducción: comparar los distintos nombres en clave (v0.11.2, Springbock, Cheddar, Scarab) y sus métricas de error de velocidad y cosine EV6 para estudiar el impacto de la cuantización INT8 en la salida de control.
- Validación en banco de pruebas con AMD Ryzen 5 9600X: reproducir las condiciones publicadas en `BENCHMARKS.md` para verificar el rendimiento antes de pasar a un vehículo real; útil porque las condiciones de medición están documentadas.
- Selección de variante en pipelines de CI de un proyecto derivado de openpilot: descargar un único `.dxnn` con `hf download` y ejecutar pruebas de humo de precisión (cosine EV6) y de error de velocidad, descartando los ficheros MinMax-300 por su error de hasta 15 m/s.
- Integración en sistemas embebidos de captura de vídeo con restricciones de potencia: los modelos INT8 de 1,9 GB en total y con inferencias de ~1-8 ms en NPU permiten procesar vídeo de cámara a más de 100 FPS en un acelerador M.2 sin refrigeración activa intensiva.
- Auditoría de riesgos de un sistema de conducción existente: la tabla de errores de velocidad por build (8,4 m/s en v0.11.2, 7,2 m/s en Springbock, 4,6 m/s en Cheddar) sirve como base para documentar por qué no deben usarse ciertos artefactos en producción.

## Benchmarks y rendimiento

Datos publicados por el autor sobre tarjeta DX-M1 M.2 y AMD Ryzen 5 9600X (condiciones detalladas en `BENCHMARKS.md`):

| Modelo | Tarea | DXNN | DX-RT FPS | dx-open-runtime FPS | NPU (ms) | EV6 Cosine | Error de velocidad máximo |
|---|---|---|---:|---:|---:|---:|---:|
| Crumbly Cheddar (= Springbock, Scarab) | Conducción | INT8, dos partes | - | 105,54 | 7,662 | 0,999410 | 7,2 m/s |
| Smoked Cheddar | Conducción | INT8, dos partes | - | 105,66 | 7,665 | 0,999417 | 7,2 m/s |
| Cheddar (= Fairy Tale) | Conducción | INT8, dos partes | - | 105,46 | 7,693 | 0,999450 | 4,6 m/s |
| v0.11.2 (= Light-speed 2, Flip Flop, MD v3, Mountain Dew, Cinque v3) | Conducción | INT8, dos partes | - | 134,07 | 5,685 | 0,996608 | 8,4 m/s |
| Super Leicht 2 (último DM) | Monitorización del conductor | EMA-300 | 76,76 | 98,46 | 1,31 | 0,991424 | no aplica |

No hay resultados de benchmarks de tipo MMLU, HumanEval o GSM8K, porque el modelo no es un LLM. No hay tampoco datos de comparación con otras implementaciones (GPU/CPU) en la información proporcionada.

## Requisitos de hardware

- Acelerador objetivo: NPU DEEPX DX-M1 en tarjeta M.2; el runtime de referencia es `dxrt` (DXNN v9) y `dx-open-runtime`.
- VRAM no aplica directamente: el despliegue es sobre memoria de NPU (LPDDR/DDR de la tarjeta M.2), no sobre VRAM de GPU. No se especifica el consumo de memoria por build en la información disponible.
- CPU/host de las mediciones publicadas: AMD Ryzen 5 9600X.
- Latencias medidas: 1,31 ms en monitorización del conductor; 5,685 ms (v0.11.2) y 7,662-7,693 ms (Springbock, Smoked Cheddar, Cheddar) en conducción.
- Throughput medido: 76,76-134,07 FPS según modelo y runtime (DX-RT / dx-open-runtime).
- No cabe en GPU convencional por formato: los pesos son DXNN, no safetensors ni GGUF, de modo que no se puede ejecutar con vLLM, llama.cpp, Ollama ni TGI; requiere el runtime de DEEPX.
- No se publican requisitos de VRAM, consumo eléctrico ni opciones de despliegue alternativas en la información disponible.

## Comparativa con modelos similares

| Modelo | Tarea | Cuantización / formato | Hardware objetivo | FPS / latencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| openpilot-DX-M1 (este repo) | Conducción + monitorización | INT8 / DXNN v9 | NPU DEEPX DX-M1 | 76,76-134,07 FPS; 1,31-7,693 ms NPU | MIT | Hugging Face (185 descargas) |
| Modelos upstream de commaai/openpilot | Conducción + monitorización | Formatos propios de openpilot | Móvil / dispositivo de conducción | no disponible en esta información | MIT | GitHub (commaai/openpilot) |
| Builds MinMax-300 del mismo repo | Conducción | INT8 / DXNN | NPU DX-M1 | no disponible; error de velocidad hasta 15 m/s | MIT | Hugging Face |
| dx-openpilot (runtime) | Infraestructura de despliegue | no aplica | NPU DX-M1 | no disponible | no disponible en esta información | GitHub (XylolabsInc/dx-openpilot) |

Comparativa de rendimiento frente a otras alternativas de conducción en NPU: no disponible; solo se dispone de los datos del propio autor.

## Limitaciones y advertencias

- Error conocido en la salida de velocidad de las builds de conducción (aviso del 2026-12-24): hasta 8,4 m/s en v0.11.2, 7,2 m/s en Springbock y Smoked Cheddar, 4,6 m/s en Cheddar y hasta 15 m/s en los ficheros MinMax-300. La métrica EV6 cosine no detecta este error ("la esconde"), por lo que no sirve como criterio único de validación.
- El autor recomienda explícitamente no usar los ficheros MinMax-300 y decantarse por los INT8 en dos partes.
- Los ficheros de Cheddar y Fairy Tale fueron reemplazados el 2026-12-26: el error de velocidad en cuatro pruebas finales bajó de 1,01 a 0,46 m/s, pero el error de acción empeoró un 17 % en una prueba; hay que volver a descargar si la copia es anterior.
- Algunos modelos comparten fichero (Scarab, Crumbly Cheddar y Springbock; Cheddar y Fairy Tale), lo que puede inducir a error si se asume una correspondencia 1:1 entre versión de openpilot y artefacto.
- Licencia MIT con atribución a Comma.ai, Inc. y a los autores de la exportación; proyecto comunitario independiente, sin afiliación ni respaldo de DEEPX Co., Ltd. El uso de las marcas DEEPX y DX-M1 está sujeto a sus titulares.
- No hay información sobre sesgos, idiomas, restricciones del modelo base ni dominios de conducción no cubiertos por las pruebas.
- Al ser artefactos de percepción para conducción, cualquier uso en vehículo real exige validación propia: los datos publicados son de simulación y banco de pruebas, no de carretera.
- No se documentan las condiciones de recogida de datos ni el alcance de las pruebas por versión de openpilot.

## Enlaces

- [Repositorio en Hugging Face](https://huggingface.co/Xylolabs/openpilot-DX-M1) (la model card redirige a `https://huggingface.co/Xylolabs/openpilot-DEEPX`)
- [Guía del Model Zoo](https://modelzoo.xylolabs.com/m/openpilot-deepx/)
- [commaai/openpilot (upstream)](https://github.com/commaai/openpilot)
- [dx-openpilot (runtime de Xylolabs)](https://github.com/XylolabsInc/dx-openpilot)
- [BENCHMARKS.md](https://huggingface.co/Xylolabs/openpilot-DEEPX/blob/main/BENCHMARKS.md) (condiciones de medición y ficheros reemplazados)
- [LICENSE](https://huggingface.co/Xylolabs/openpilot-DEEPX/blob/main/LICENSE)
- Repositorio de assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Descarga de ejemplo: `hf download Xylolabs/openpilot-DEEPX driving/scarab/driving_scarab_iqr300.dxnn --local-dir openpilot-deepx`
