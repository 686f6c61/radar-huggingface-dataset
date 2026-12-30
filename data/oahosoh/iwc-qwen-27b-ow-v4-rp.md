# oahosoh/IWC-Qwen-27B-OW-V4-RP

## Resumen

IWC-Qwen-27B-OW-V4-RP es una variante experimental del modelo Qwen de 27B publicada por el autor oahosoh (Y.Y.N. Li) como investigación abierta sobre "programación en el espacio de pesos" (weight-space programming) y "computación en los pesos" (in-weight computing). El objetivo declarado es comprobar si unos pesos congelados pueden seleccionar una fila de una tabla cuando el prompt oculta la dirección lógica (la clave que identifica la fila), es decir, si el modelo puede realizar un direccionamiento lógico dentro de sus propios pesos en lugar de leer la dirección del texto de entrada.

El repositorio no contiene un modelo generativo nuevo, sino un conjunto de estados de pesos congelados y evidencias reproducibles (auditorías, registros JSON, scripts de verificación) obtenidos a partir de Qwen-27B. La model card documenta una auditoría ciega H2 en la que el estado congelado V4 leyó la fila objetivo en 23 de 24 familias con instrucciones familiares, pero solo en 9 de 48 cuando la formulación era nueva; el total fue de 77/144 frente a 125/144 de un control de edición rango-uno y 124/144 de un control con dirección explícita en texto.

Es relevante por su carácter metodológico: propone un protocolo de evaluación reproducible con verificación en CPU, publicado con código, semillas y registros, para estudiar si el conocimiento direccionable puede residir en los pesos y no solo en el prompt. El tamaño del repositorio es de 0,3 GB, consistente con artefactos de auditoría y no con pesos completos de un modelo de 27B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (estados de pesos congelados derivados de Qwen-27B; la arquitectura base del modelo Qwen no se detalla en la información disponible) |
| Parametros totales | No disponible (el identificador sugiere 27B, pero no se confirma en la model card) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | No disponible |
| Formato de pesos | No disponible (el repositorio de 0,3 GB contiene ZIP de auditorías, JSON y scripts; no se especifica formato de pesos) |

## Arquitectura y entrenamiento

No se describe una arquitectura propia. El proyecto parte de Qwen-27B como modelo base y trabaja sobre estados de pesos congelados ("frozen weight states") que el host selecciona e instala antes de cada llamada. La hipótesis de trabajo, etiquetada como H2, es que el estado de pesos puede determinar qué fila de una tabla se lee cuando la dirección se sustituye por un selector `?`. El autor indica explícitamente que esta observación exploratoria no establece un mecanismo interno de vinculación, composición sistemática ni actualizaciones protegidas.

El "entrenamiento" documentado no es un entrenamiento clásico: se comparan tres condiciones experimentales sobre 432 prompts y 3.888 llamadas, incluyendo controles. La condición V4 (los estados congelados), una edición de rango uno (rank-one) y una condición de dirección escrita en texto. La auditoría fue diseñada y puntuada por Claude, según la model card, con ejecución de inferencia por parte de Y.Y.N. Li y una segunda implementación de puntuación que coincidió con el informe. No se declara replicación independiente en GPU por terceros. La evaluación se restringe a inglés, identificadores 1 y 4, tablas de seis u ocho filas y búsqueda de un solo paso.

## Capacidades

- Selección de fila en tablas de 6 u 8 filas mediante estados de pesos congelados cuando el prompt oculta la dirección con un selector `?`.
- Lectura de la fila correcta con instrucciones familiares en 23 de 24 familias, manteniendo el acierto al cambiar valores y posiciones de fila.
- Comportamiento documentado en cuatro condiciones: redacción familiar, redacción nueva, diseño nuevo (filas movidas o valores intercambiados) y cambio conjunto de redacción y diseño.
- Resultados: 23/24 en redacción familiar, 9/48 en redacción nueva, 40/48 en diseño nuevo y 5/24 cuando cambian ambas, con un total de 77/144.
- Comparación con controles: edición rango-uno obtiene 125/144 y dirección escrita en texto 124/144.
- Interfaz pública de repetición (replay) de salidas archivadas sin necesidad de GPU.
- Verificación reproducible en CPU mediante scripts de Python 3.10+.
- Capacidades multilingües limitadas a inglés y chino en la documentación del proyecto.
- No se documentan capacidades de generación libre, razonamiento general, código, matemáticas, visión, tool calling ni agentes.

## Casos de uso

- Investigación en interpretabilidad de pesos: usar los estados congelados y las auditorías publicadas para estudiar si el direccionamiento lógico puede residir en los pesos y no en el prompt, partiendo de los scripts y registros incluidos.
- Reproducción de resultados: descargar el ZIP de auditoría y el verificador `verify_h2.py` para comprobar en CPU los recuentos 77, 125 y 124 y validar la integridad del SHA-256 publicado.
- Diseño de protocolos de evaluación ciega: reutilizar el esquema de familias, variantes (original, filas movidas, valores intercambiados) y criterios de paso (los seis lecturas de una familia deben ser correctas) como plantilla para auditar otros modelos.
- Línea base para experimentos de edición de pesos: utilizar la condición de edición rango-uno (125/144) y la dirección escrita en texto (124/144) como controles frente a nuevos métodos de programación en el espacio de pesos.
- Análisis de fallos de direccionamiento: inspeccionar los casos registrados donde la salida devuelve la propia dirección (111 de 225 errores con redacción nueva) para caracterizar modos de error.
- Exploración interactiva de familias: emplear el Space con el explorador de familias y la comparación de 24 pares registrados para revisar los ejemplos sin ejecutar inferencia.
- Docencia y formación metodológica: ilustrar la diferencia entre transferencia de diseño y transferencia de redacción, y por qué un resultado agregado de 40/48 no implica generalización, con el caso de las direcciones colocadas al final (2/8).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible en el sentido clásico (MMLU, HumanEval, GSM8K u otros). Los únicos datos cuantitativos son los de la auditoría H2 del propio proyecto:

| Condición | V4 (estados congelados) | Edición rango-uno | Dirección en texto |
|---|---:|---:|---:|
| Redacción familiar | 23/24 | 24/24 | 24/24 |
| Redacción nueva | 9/48 | 32/48 | 31/48 |
| Diseño nuevo | 40/48 | 48/48 | 48/48 |
| Ambos cambios | 5/24 | 21/24 | 21/24 |
| Total | 77/144 | 125/144 | 124/144 |

Una familia se considera superada solo si ambas direcciones se leen correctamente en las tres variantes (original, filas movidas y valores intercambiados). La ejecución cubrió 432 prompts y 3.888 llamadas incluyendo controles. Estos recuentos son independientes de las 83/96 rutas de estudios anteriores. En lectura individual, V4 queda 20,7 puntos porcentuales por debajo de rango-uno y 20,4 puntos por debajo de texto. En el subconjunto de direcciones colocadas al final, V4 obtiene 2/8 frente a un umbral mínimo de 5/8. En 111 de 225 errores con redacción nueva, la salida fue la propia dirección.

## Requisitos de hardware

- Inferencia con el modelo base: no disponible en la información proporcionada; no se detallan VRAM, GPU ni cuantizaciones.
- Repositorio y auditorías: 0,3 GB de artefactos; la verificación de recuentos se ejecuta en CPU con Python 3.10+, sin GPU.
- Interfaz pública: repite salidas archivadas sin GPU. La inferencia personalizada permanece privada y el acceso público a GPU requeriría presupuesto, límites de velocidad y una decisión explícita de lanzamiento, según la model card.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponibles.
- Latencia y throughput: no disponibles. La model card menciona 3.888 llamadas en la auditoría H2, pero no publica tiempos ni tasa de tokens.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Resultado en la auditoría | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IWC-Qwen-27B-OW-V4-RP | No disponible | No disponible | 77/144 (estados congelados) | No disponible | Pública en Hugging Face, 0 descargas, 0 likes |
| Edición rango-uno (control) | No disponible | No disponible | 125/144 | No disponible | Control interno del estudio |
| Dirección escrita en texto (control) | No disponible | No disponible | 124/144 | No disponible | Control interno del estudio |
| Modelos Qwen de referencia | No disponible | No disponible | No disponible | No disponible | No disponible |

La información disponible no permite comparar con otros modelos de la misma categoría más allá de los dos controles internos del propio estudio.

## Limitaciones y advertencias

- Ámbito muy restringido: inglés, identificadores 1 y 4, tablas de 6 u 8 filas y búsqueda de un solo paso.
- El resultado H2 solo está parcialmente respaldado y H5 queda contradicho en esta tarea; la afirmación preregistrada de fiabilidad no se cumplió en los conjuntos de redacción nueva y cambios conjuntos.
- El 40/48 en diseño nuevo no demuestra transferencia de diseño: con redacción familiar, el subconjunto con dirección al final solo obtiene 2/8 y la distribución de redacción estaba desequilibrada.
- Rendi­miento inferior a los controles: 77/144 frente a 125/144 y 124/144, con diferencias de unos 20 puntos en lecturas individuales.
- En 111 de 225 errores con redacción nueva la salida reproduce la dirección en lugar de la fila.
- No establece un mecanismo interno de vinculación, composición sistemática ni actualizaciones protegidas.
- La auditoría fue diseñada y puntuada por un modelo (Claude) y ejecutada por el autor; no hay replicación independiente en GPU de terceros.
- El desafío está retirado: el ZIP incluye respuestas, semilla, claves, generador, predicciones y código de puntuación, por lo que no debe reutilizarse como prueba ciega.
- No se publica licencia, lo que impide determinar si el uso comercial está permitido.
- El repositorio registra 0 descargas y 0 likes, y su pipeline no está definido; no hay validación de la comunidad.
- El verificador en CPU comprueba coherencia de registros y hashes de prompt, pero no reejecuta el modelo ni verifica de forma independiente los reinicios de estado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/oahosoh/IWC-Qwen-27B-OW-V4-RP
- Space interactivo (explorador de familias y comparación de 24 pares): https://huggingface.co/spaces/oahosoh/iwc-qwen-27b-ow-v4-rp
- Compromiso congelado de la auditoría: https://huggingface.co/oahosoh/IWC-Qwen-27B-OW-V4-RP/resolve/428583056a79cb560e7f945704fe96605fa3a161/audits/owv4-h2r1-f3c384f382598ec8/COMMITMENT.json
- ZIP completo de la auditoría H2: https://huggingface.co/oahosoh/IWC-Qwen-27B-OW-V4-RP/resolve/main/audits/owv4-h2r1-f3c384f382598ec8/OWV4_H2_AUDIT_REVEAL.zip
- Informe oficial: https://huggingface.co/oahosoh/IWC-Qwen-27B-OW-V4-RP/resolve/main/audits/owv4-h2r1-f3c384f382598ec8/official_report.json
- Verificador en CPU: https://huggingface.co/oahosoh/IWC-Qwen-27B-OW-V4-RP/resolve/main/audits/owv4-h2r1-f3c384f382598ec8/verify_h2.py
- ZIP de evidencias en vivo R6: https://huggingface.co/oahosoh/IWC-Qwen-27B-OW-V4-RP/resolve/main/live-r6/OWV4_R6_EVIDENCE.zip
