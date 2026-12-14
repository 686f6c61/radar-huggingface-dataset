# TuanAnhHoangBui/vietnamese-cascade-sft-pilot

## Resumen

`TuanAnhHoangBui/vietnamese-cascade-sft-pilot` es un artefacto de investigación publicado en Hugging Face por el usuario TuanAnhHoangBui. A pesar del sufijo "sft" en el nombre, la model card no describe un modelo entrenado con pesos publicados, sino un pipeline de generación de datos sintéticos de instrucciones en vietnamita (denominado "Vietnamese Cascade generation, stream-11") que orquesta varios modelos docentes para producir trayectorias de entrenamiento. El repositorio contiene scripts de orquestación, filtros de calidad y utilidades de diagnóstico, no un checkpoint listo para inferencia.

El sistema se apoya en una arquitectura de "cascada" con enrutado entre modelos: Gemma se encarga de traducir consultas de usuario de un solo turno, DeepSeek genera el 90 % de las respuestas nuevas y Qwen el 10 % restante, incluyendo la categoría de Ciencia. El pipeline aplica filtros heurísticos de calidad sobre las traducciones (ratio de longitud entre 0,5 y 3 caracteres Unicode NFC no blancos por mensaje) y protege mensajes de sistema, definiciones de herramientas y UUIDs de origen.

Es relevante ahora porque ejemplifica una práctica creciente en el ecosistema open source: usar modelos docentes para destilar datos de instrucciones multilingües con controles de calidad auditables y reanudables. No obstante, el repositorio no publica pesos, licencia, idiomas declarados ni resultados de benchmarks, por lo que su utilidad práctica se limita a la reproducibilidad del pipeline de generación de datos.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio contiene scripts de generación de datos, no un modelo con pesos) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el pipeline genera datos en vietnamita, pero no se declara un modelo multilingüe) |
| Licencia | no disponible |
| Formato de pesos | no disponible (no se publican pesos; el contenido son scripts Python y ficheros de manifiesto JSONL) |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado, sino un sistema de generación de datos de ajuste supervisado (SFT) para vietnamita. La "cascada" consiste en un enrutador (`NATIVE_ROUTING.md`, política `gemma-user-native-90-10`) que distribuye tareas entre modelos docentes: Gemma traduce consultas nativas de un solo turno, DeepSeek produce el 90 % de las respuestas frescas y Qwen el 10 % restante. El pipeline incluye un filtro de calidad offline (`filter_quality.py`) que compara longitudes de traducción por mensaje, cuarentena filas con hashes de origen modificados o estructura inválida, y genera manifiestos de aceptación/rechazo (`pass.jsonl`, `reject.jsonl`).

Las innovaciones técnicas documentadas son de ingeniería de datos más que de modelado: selección reversible de alcance (`--sample-scope native-single-turn`), priorización de muestras cortas inacabadas con techo de 32 KiB por fila fuente (`SHORT_FIRST.md`), reanudación de ejecuciones con migración de checkpoints guardados, y utilidades de diagnóstico en vivo (`diagnose_stream.py`) que no requieren el lock de producción ni abren checkpoints en escritura. No se documenta ningún proceso de RLHF, DPO ni preentrenamiento propio.

## Capacidades

- Generación de datos SFT en vietnamita mediante orquestación de modelos docentes (Gemma, DeepSeek, Qwen).
- Traducción de consultas de usuario de un solo turno (Gemma) con verificación de ratio de longitud por mensaje.
- Enrutado condicional por tarea: respuestas generales (DeepSeek 90 %) y Ciencia (Qwen 10 %).
- Filtrado de calidad offline con cuarentena de filas inconsistentes y manifiestos auditables.
- Soporte de trayectorias con herramientas (tool definitions, calls, arguments, results) protegidas frente a la traducción.
- Adaptación de respuestas de Matemáticas sin herramientas, con medición separada de longitudes regeneradas.
- Reanudación de ejecuciones largas con hasta 1024 workers y migración de checkpoints.
- Diagnóstico en vivo de throughput, errores HTTP y ocupación del escritor sin detener el job.

## Casos de uso

- Construcción de un corpus SFT en vietnamita: el pipeline permite generar y filtrar conversaciones traducidas para entrenar modelos de instrucciones en ese idioma, con manifiestos de aceptación/rechazo que facilitan la auditoría.
- Destilación de modelos docentes hacia un modelo estudiante: el enrutado 90/10 entre DeepSeek y Qwen permite diversificar el estilo de las respuestas y reducir el sesgo de un único profesor.
- Investigación en calidad de traducción automática: el filtro de ratio de longitud por mensaje (0,5–3 caracteres Unicode NFC) sirve como heurística reproducible para detectar pérdidas de turnos en conversaciones multi-turno.
- Auditoría de pipelines de datos a gran escala: las utilidades `diagnose_stream.py` y los manifiestos JSONL permiten monitorizar jobs de generación sin interrumpirlos, útil en entornos de producción con checkpoints compartidos.
- Reproducibilidad de experimentos de datos: la selección reversible de alcance (`native-single-turn`) y los marcadores `filter.finished.json` facilitan repetir ejecuciones y comparar snapshots sin duplicar muestras.
- Formación de equipos de datos: los documentos `ONE_TURN_PASS.md`, `SHORT_FIRST.md` y `FULL_GENERATION_WORKLOAD.md` sirven como material didáctico sobre orquestación de generación sintética con control de errores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se publican pesos del modelo).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el repositorio requiere Python 3 y orquestación de modelos docentes externos (Gemma, DeepSeek, Qwen) mediante servicios de inferencia; no se documenta vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: el pipeline mide throughput en vivo mediante `diagnose_stream.py` (líneas LIVE con muestras exitosas por segundo, errores netos y ocupación del escritor), pero no se publican cifras concretas en la información disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TuanAnhHoangBui/vietnamese-cascade-sft-pilot | Pipeline de generación de datos SFT | no disponible | no disponible | no disponible | Repositorio en HF sin pesos |
| Alternativas de modelos vietnamitas open source (p. ej. PhoGPT, VinaLLaMA) | Modelos de lenguaje | no disponible en esta ficha | no disponible | no disponible | no disponible |

No se dispone de información suficiente para establecer una comparativa rigurosa con modelos de la misma categoría; el artefacto analizado no es un modelo de lenguaje con pesos publicados.

## Limitaciones y advertencias

- No se publican pesos del modelo: el repositorio contiene scripts y documentación de un pipeline, no un checkpoint utilizable para inferencia directa.
- Licencia no declarada: no se puede determinar si el uso comercial está permitido; contactar con el autor antes de cualquier uso en producción.
- Idiomas no declarados formalmente: aunque el pipeline genera datos en vietnamita, no se especifica cobertura multilingüe del modelo resultante.
- El filtro de calidad es heurístico: el propio autor advierte que "el rechazo es una decisión de filtro, no una prueba semántica"; pasar el filtro no certifica fidelidad de traducción, exactitud factual ni seguridad.
- Riesgo de alucinación y sesgos: no evaluados ni documentados; los datos generados por modelos docentes pueden heredar sesgos de Gemma, DeepSeek y Qwen.
- No se debe concatenar dos snapshots filtrados ni un snapshot con sus exportaciones originales, ya que se duplicarían muestras fuente.
- Los resultados de producción escritos después del snapshot no se incluyen en la exportación; hay que inspeccionar los recuentos de filas no emparejadas antes de tratar un export como completo.
- El pipeline depende de servicios de modelos docentes externos; su reproducibilidad depende de la disponibilidad y versiones de esos servicios.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad del corpus generado más allá de las heurísticas de longitud.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/TuanAnhHoangBui/vietnamese-cascade-sft-pilot
- Documentación interna citada en la model card (no enlazada directamente): `ONE_TURN_PASS.md`, `SHORT_FIRST.md`, `FULL_GENERATION_WORKLOAD.md`, `NATIVE_ROUTING.md`
- Scripts citados: `filter_quality.py`, `diagnose_stream.py`, `run_generation_workload.sh`
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información disponible.
