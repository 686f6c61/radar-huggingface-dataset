# Xylolabs/openpilot-v0.11.2-DX-M1

## Resumen

`Xylolabs/openpilot-v0.11.2-DX-M1` es un paquete de builds compilados en formato DXNN v9 e INT8 de los modelos de conducción autónoma y monitorización del conductor de [commaai/openpilot](https://github.com/commaai/openpilot), adaptados para ejecutarse sobre NPUs DEEPX DX-M1. Lo publica Xylolabs, proyecto comunitario independiente sin afiliación con DEEPX Co., Ltd., y está pensado para el runtime `dx-openpilot`.

El repositorio (1,9 GB) reúne 71 ficheros organizados en 63 carpetas con nombre en clave, cubriendo versiones de openpilot desde `v0.8.0` hasta Scarab y Super Leicht 2. Los ficheros son artefactos de inferencia cuantizados a INT8, no pesos de un modelo generativo: no hay tokenizador, plantilla de chat ni ventana de contexto en el sentido habitual de un LLM, sino redes de percepción y planificación que consumen imagen y estado del vehículo y producen trayectorias, velocidad y métricas de atención del conductor.

Su relevancia actual radica en que permite llevar la pila de openpilot a hardware NPU de bajo consumo (tarjeta M.2 DX-M1) con rendimientos medidos de hasta 134 FPS en la tarea de conducción y 98,46 FPS en monitorización del conductor. No obstante, el autor advierte de un problema conocido: la salida de velocidad de los builds de conducción puede desviarse hasta 8,4 m/s en v0.11.2 y hasta 15 m/s en los ficheros MinMax-300, por lo que no deben usarse como referencia de velocidad en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de percepción/planificación de openpilot exportada a DXNN v9 (formato de compilación para NPU DEEPX DX-M1); no se detalla la topología interna |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible (no aplica: modelo de visión y control, no de lenguaje) |
| Tipos de cuantizacion | INT8 (builds de conducción en dos partes `int8x2` y variantes `iqr300`/`ema300`) |
| Idiomas soportados | no disponible (modelos de percepción y conducción, sin interfaz de lenguaje) |
| Licencia | MIT |
| Formato de pesos | DXNN v9 (`.dxnn`), compilado para DEEPX DX-M1 |
| Libreria | dxrt |
| Tamano del repositorio | 1,9 GB |
| Numero de ficheros | 71 ficheros en 63 carpetas con nombre en clave |
| Versiones cubiertas | Desde v0.8.0 hasta Scarab y Super Leicht 2 |
| Descargas / likes | 192 descargas, 0 likes |
| Fecha de creacion / actualizacion | 2026-12-13 / 2026-12-26 |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado desde cero por Xylolabs, sino exportaciones y empaquetado de los modelos de openpilot de Comma.ai (MIT) a DXNN v9 con cuantización INT8 para la NPU DEEPX DX-M1. Se distinguen dos familias de tareas: modelos de conducción (predicción de trayectoria y velocidad a partir de las cámaras del vehículo) y modelos de monitorización del conductor (detección de atención y estado del conductor). En algunos builds de conducción el artefacto se divide en dos partes (`int8x2`, `iqr300`), lo que explica las etiquetas de "two-part" en la tabla de benchmarks.

La model card no documenta el número de tokens, la composición del dataset ni el procedimiento de entrenamiento o ajuste (RLHF/DPO no aplican a este tipo de modelos). Los scripts de exportación a DX-M1 y el empaquetado son obra de Jiyong Youn (hletrd) y Xylolabs Inc. (2026). El autor indica además que Cheddar y Fairy Tale fueron reemplazados el 2026-12-26: el error de velocidad en cuatro conducciones finales bajó de 1,01 a 0,46 m/s, pero el error de acción aumentó un 17 % en una de ellas, por lo que recomienda descargar de nuevo si la copia local es anterior.

## Capacidades

- Predicción de trayectoria y velocidad para conducción asistida a partir de señales de cámara (modelos de conducción de openpilot).
- Monitorización del conductor: atención, estado del conductor y señales asociadas (modelo Super Leicht 2, la última versión de DM).
- Inferencia acelerada en NPU DEEPX DX-M1 mediante DXNN v9 y cuantización INT8, con tiempos de NPU de 5,685 ms (v0.11.2) y 1,31 ms (Super Leicht 2).
- Ejecución a través de los runtimes DX-RT y `dx-open-runtime`, con integración en el proyecto `dx-openpilot`.
- Compatibilidad con múltiples versiones de openpilot desde v0.8.0 hasta Scarab y Super Leicht 2, seleccionables por carpeta.
- No es un modelo de lenguaje: no incluye generación de texto, razonamiento lingüístico, tool calling ni capacidades multilingües.
- Sin modo de razonamiento explícito ni capacidades de visión generalista más allá de la tarea de conducción para la que fue entrenado.

## Casos de uso

- **Investigación en percepción para conducción asistida**: cargar los `.dxnn` en una tarjeta DX-M1 y comparar el comportamiento de builds de distintas versiones (v0.8.0 frente a Scarab o v0.11.2) sobre grabaciones propias, aprovechando que el repositorio cubre 63 codenames para aislar cambios entre releases.
- **Prototipos de hardware con NPU DEEPX**: validar la latencia y el throughput reales de dx-openpilot antes de integrar la placa en un vehículo o banco de pruebas, con cifras medidas de 5,685 ms por inferencia en v0.11.2 (134,07 FPS).
- **Monitorización de conductor en cabina**: usar Super Leicht 2 (EMA-300) a 98,46 FPS en `dx-open-runtime` para sistemas de aviso de distracción y fatiga en flotas o simuladores, dado que es la versión más reciente de DM y la de menor coste por inferencia (1,31 ms en NPU).
- **Reproducción de experimentos de conducción de extremo a extremo**: ejecutar los mismos modelos de openpilot sobre hardware de bajo consumo para contrastar resultados frente a la ejecución en GPU o CPU de referencia, usando la métrica EV6 Cosine (0,9966–0,9994 en los builds probados) como indicador de fidelidad.
- **Simulación y evaluación en banco**: alimentar los builds con datos de conducción grabados (`card simulation`) para medir error de velocidad y error de acción de cada versión y decidir qué build se despliega, teniendo en cuenta el aviso de 2026-12-24 sobre el error de velocidad.
- **Desarrollo de herramientas de despliegue comunitario**: contribuir a `dx-openpilot` con empaquetados y scripts que seleccionen automáticamente el DXNN adecuado según versión de openpilot y tarea (conducción o DM).

## Benchmarks y rendimiento

Medidos sobre tarjeta DX-M1 M.2 con CPU AMD Ryzen 5 9600X (condiciones detalladas en `BENCHMARKS.md` del repositorio):

| Modelo | Tarea | DXNN | DX-RT FPS | dx-open-runtime FPS | NPU (ms) | EV6 Cosine |
|---|---|---|---:|---:|---:|---:|
| Crumbly Cheddar (= Springbock, Scarab), error de velocidad de hasta 7,2 m/s | Conducción | INT8, dos partes | - | 105,54 | 7,662 | 0,999410 |
| Smoked Cheddar, error de velocidad de hasta 7,2 m/s | Conducción | INT8, dos partes | - | 105,66 | 7,665 | 0,999417 |
| Cheddar (= Fairy Tale), error de velocidad de hasta 4,6 m/s | Conducción | INT8, dos partes | - | 105,46 | 7,693 | 0,999450 |
| v0.11.2 (= Light-speed 2, Flip Flop, MD v3, Mountain Dew, Cinque v3), error de velocidad de hasta 8,4 m/s | Conducción | INT8, dos partes (`int8x2`) | - | 134,07 | 5,685 | 0,996608 |
| Super Leicht 2 (última versión de DM) | Monitorización del conductor | EMA-300 | 76,76 | 98,46 | 1,31 | 0,991424 |

No se han publicado resultados de benchmarks de precisión estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible; las métricas anteriores son de latencia, throughput y similitud de embeddings (EV6 Cosine).

## Requisitos de hardware

- **Hardware objetivo**: tarjeta NPU DEEPX DX-M1 en formato M.2. Los `.dxnn` están compilados específicamente para esa NPU; no se indica que funcionen en GPU o CPU sin recompilación.
- **VRAM estimada**: no disponible. No se indica memoria necesaria por artefacto; el repositorio completo ocupa 1,9 GB y cada `.dxnn` es un fichero INT8.
- **GPU recomendadas**: no aplica; el despliegue previsto es sobre NPU DX-M1. Cualquier ejecución en GPU exigiría exportar los modelos originales de openpilot a otro formato.
- **¿Cabe en GPU de consumo?**: no disponible como dato de este repositorio; no se documenta ejecución en RTX 4090, 3090 ni similares.
- **Opciones de despliegue**: runtime DX-RT y `dx-open-runtime` (a través de `dx-openpilot`), con la librería `dxrt`. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- **Latencia y throughput medidos**: entre 5,685 ms por inferencia (134,07 FPS en `dx-open-runtime`) y 7,693 ms (105,46 FPS) en conducción; 1,31 ms en NPU y 98,46 FPS en `dx-open-runtime` (76,76 FPS en DX-RT) en Super Leicht 2. La CPU de la prueba fue un Ryzen 5 9600X.

## Comparativa con modelos similares

| Modelo | Tarea | Formato / cuantizacion | Rendimiento | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs openpilot-v0.11.2-DX-M1 | Conducción y monitorización del conductor | DXNN v9, INT8, NPU DX-M1 | 134,07 FPS (v0.11.2), 98,46 FPS (DM Super Leicht 2) en dx-open-runtime | MIT | Error de velocidad de hasta 8,4 m/s en v0.11.2; artefactos comunitarios, no oficiales |
| Modelos originales commaai/openpilot | Conducción y monitorización del conductor | Pesos originales de openpilot (no DXNN) | no disponible en esta informacion | MIT | Referencia upstream; el repositorio no indica cifras comparativas directas |
| Ficheros MinMax-300 del mismo repositorio | Conducción | DXNN, cuantizacion MinMax-300 | no disponible salvo el error de velocidad citado (hasta 15 m/s) | MIT | El autor recomienda no usar estos y emplear en su lugar los INT8 de dos partes |
| Otras exportaciones de openpilot para otras NPUs | Conducción | no disponible | no disponible | no disponible | No se aportan datos en la informacion disponible |

## Limitaciones y advertencias

- **Problema conocido de velocidad (2026-12-24)**: el autor advierte explícitamente de que no se confíe en la salida de velocidad de los builds de conducción. En su simulación de tarjeta, la desviación llega a 8,4 m/s en v0.11.2, 15 m/s en los ficheros MinMax-300, 7,2 m/s en Springbock y Smoked Cheddar y 4,6 m/s en Cheddar. La métrica EV6 Cosine no refleja este error.
- **Artefactos reemplazados**: Cheddar y Fairy Tale se sustituyeron el 2026-12-26; si se descargó antes de esa fecha, hay que volver a descargar. La corrección bajó el error de velocidad de 1,01 a 0,46 m/s en cuatro conducciones finales, pero el error de acción subió un 17 % en una.
- **Avisos vigentes para la selección de ficheros**: usar los INT8 de dos partes compartidos (Scarab, Crumbly Cheddar y Springbock comparten fichero; Cheddar y Fairy Tale comparten otro) y no los MinMax-300.
- **Sin benchmarks de precisión**: no se publican métricas estándar de evaluación; solo latencia, FPS y EV6 Cosine, por lo que no es posible comparar fiabilidad de forma independiente.
- **Alcance limitado a hardware DEEPX**: los ficheros están compilados para DX-M1; no hay opciones de despliegue en GPU/CPU documentadas, lo que limita la portabilidad y ata el proyecto a una familia concreta de NPUs.
- **Sin capacidades de lenguaje**: no debe usarse para generación de texto, agentes, tool calling ni tareas multilingües; la ausencia de datos de idioma y de parámetros del modelo impide evaluaciones de sesgo lingüístico.
- **Licencia MIT**: permite uso comercial y modificación, pero mantiene la obligación de conservar el aviso de copyright (Comma.ai, Inc. y Jiyong Youn/Xylolabs Inc.).
- **Naturaleza comunitaria del proyecto**: no está afiliado, respaldado ni patrocinado por DEEPX Co., Ltd.; DEEPX y DX-M1 son marcas de DEEPX Co., Ltd. La adopción en producción de conducción debería tratarse con cautela dado el error de velocidad citado.
- **Madurez y adopción**: 192 descargas y 0 likes; proyecto muy reciente (creado el 2026-12-13) sin validación externa ni comunidad consolidada.
- **Riesgo de alucinación**: no aplica como tal en un modelo de percepción, pero existe riesgo de errores de predicción de trayectoria y velocidad que pueden tener consecuencias críticas en conducción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/openpilot-v0.11.2-DX-M1
- Modelo gemelo/principal referenciado: https://huggingface.co/Xylolabs/openpilot-DEEPX
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/openpilot-deepx/
- Repositorio upstream de openpilot: https://github.com/commaai/openpilot
- Proyecto de integración: https://github.com/XylolabsInc/dx-openpilot
- Repositorio de herramientas relacionadas: https://github.com/XylolabsInc/tensix-bfp-gptq
- Condiciones de benchmark: BENCHMARKS.md dentro del repositorio del modelo
- Detalles de ficheros reemplazados: BENCHMARKS.md (sección `#replaced-files`) dentro del repositorio del modelo
