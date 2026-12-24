# VeryBoringDataCo/Qwen4-35B-A3B-oQ4e-mtp-seed-study

## Resumen

Este repositorio contiene un experimento de cuantizacion reproducible sobre el modelo Qwen4-35B-A3B (35.000 millones de parametros totales, aproximadamente 3.000 millones activos segun la nomenclatura A3B del modelo base), publicado por VeryBoringDataCo. Incluye cinco variantes cuantizadas en formato MLX con el esquema oQ4e (enhanced, grupo de 64) que solo difieren en la semilla aleatoria empleada para seleccionar las muestras de calibracion. El objetivo es medir si esa semilla introduce variabilidad estadisticamente significativa en el rendimiento de benchmarks como GPQA Diamond, LiveCodeBench v6 y SimpleQA.

No es una publicacion de proposito general: el propio autor advierte de que quien necesite una version cuantizada estable de Qwen4-35B-A3B debe acudir a una release regular. La relevancia actual reside en que documenta de forma transparente un factor poco estudiado en el ecosistema de cuantizacion (la seleccion de datos de calibracion) y lo hace con un plan pre-registrado, scripts de reproduccion y resultados pendientes de completar. El repositorio ocupa 35,2 GB y se distribuye bajo licencia Apache-2.0, la misma del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la informacion proporcionada (modelo base Qwen/Qwen4-35B-A3B; la nomenclatura A3B sugiere arquitectura MoE) |
| Parametros totales | 35B (segun el identificador del modelo base) |
| Parametros activos | no disponible en la informacion proporcionada (la nomenclatura A3B sugiere ~3B activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ4e (enhanced), group size 64, con cabeza MTP preservada |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX (safetensors), con codigo personalizado que requiere `trust_remote_code` |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura del modelo base Qwen4-35B-A3B ni sus datos de entrenamiento; solo se conoce el identificador del modelo base (`Qwen/Qwen4-35B-A3B`, revision `c93e56b88723`) y la nomenclatura, que sugiere un transformer de tipo Mixture of Experts con aproximadamente 3.000 millones de parametros activos. La cabeza MTP (multi-token prediction) se preserva durante la cuantizacion, lo que permite mantener la decodificacion especulativa del modelo original.

El proceso de cuantizacion se realizo con oMLX en el commit `a41aff67bc`, mediante la funcion `quantize_oq_streaming`, con nivel oQ4e y grupo de 64. La calibracion emplea el conjunto integrado `oqe_code_multilingual`, con 128 muestras de 512 tokens cada una. La unica variable que cambia entre las cinco builds es `omlx.oq._CALIB_SAMPLE_SEED`, fijado a 4001, 4002, 4003, 4004 y 4005 respectivamente. El estudio incluye un plan pre-registrado en `study/PLAN.md`, scripts de ejecucion y un manifiesto, con la hipotesis de que la semilla de calibracion produce diferencias de precision superiores al ruido entre ejecuciones.

## Capacidades

- Generacion de texto en el modelo base, heredada de Qwen4-35B-A3B; la model card no detalla capacidades especificas.
- Razonamiento con modo thinking activado durante la evaluacion (limite de salida de 65.536 tokens, temperatura 0).
- Generacion de codigo, evaluada con LiveCodeBench v6 (175 problemas con tests publicos y ocultos).
- Conocimiento factual, evaluado con SimpleQA sobre una muestra fija de 300 preguntas.
- Razonamiento cientifico de nivel avanzado, evaluado con GPQA Diamond (198 preguntas).
- Soporte de decodificacion especulativa mediante la cabeza MTP preservada.
- Soporte de tool calling, agentes o capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre cuantizacion: el repositorio permite reproducir el experimento completo con `study/run_experiment.sh` y analizar si la semilla de calibracion afecta a la precision, un factor relevante para quien disena pipelines de cuantizacion en produccion.
- Auditoria de metodologia de evaluacion: los scripts, el plan pre-registrado y los resultados por pregunta sirven como plantilla para disenar estudios controlados de cuantizacion con multiples pasadas y analisis estadistico.
- Evaluacion de decodificacion especulativa con MTP: al preservar la cabeza MTP, las builds permiten medir el impacto de la cuantizacion oQ4e en el rendimiento de la prediccion multi-token frente a los pesos completos.
- Referencia para despliegues en Apple Silicon: las builds MLX pueden cargarse con mlx-lm u oMLX en Macs con memoria suficiente, lo que permite comparar latencia y uso de memoria entre semillas sobre el mismo hardware.
- Estudio de robustez de calibracion en dominios de codigo: el conjunto de calibracion `oqe_code_multilingual` y la evaluacion con LiveCodeBench v6 permiten analizar si la seleccion de muestras de codigo afecta a tareas de programacion.
- Docencia y formacion tecnica: el repositorio ilustra de forma concreta como disenar un experimento reproducible con hipotesis fijada de antemano, control de variables y reporte de todos los resultados, incluidos los pendientes.
- No se recomienda su uso como modelo de produccion general; para ello el autor remite a una release regular de Qwen4-35B-A3B cuantizado.

## Benchmarks y rendimiento

La model card declara los benchmarks previstos, pero todos los resultados figuran como "pending" (0 pasadas completadas en el momento de la publicacion):

| Build | Semilla de calibracion | Pasadas | GPQA Diamond | LiveCodeBench v6 | SimpleQA |
|---|---|---|---|---|---|
| seed4001 | 4001 | 0 | pending | pending | pending |
| seed4002 | 4002 | 0 | pending | pending | pending |
| seed4003 | 4003 | 0 | pending | pending | pending |
| seed4004 | 4004 | 0 | pending | pending | pending |
| seed4005 | 4005 | 0 | pending | pending | pending |
| full-weights | ninguna (sin cuantizar) | 0 | pending | pending | pending |

Protocolo de evaluacion: 5 pasadas por build, limite de salida de 65.536 tokens, thinking activado, temperatura 0 y 4 peticiones en paralelo. SimpleQA se corrige con claude-sonnet-5-5. El analisis estadistico se publicara en `study/analysis/report.md` cuando haya suficientes pasadas.

## Requisitos de hardware

- El experimento completo requiere un Mac con Apple Silicon y memoria suficiente para cargar el modelo a pesos completos (35B parametros), ademas de unos 250 GB de disco libre.
- Las builds cuantizadas oQ4e ocupan parte de los 35,2 GB del repositorio; la VRAM o memoria unificada necesaria para inferencia con una sola build no esta cuantificada en la informacion disponible, aunque por el nivel oQ4e se situa previsiblemente en el rango de 18-22 GB.
- No se especifican GPU recomendadas (A100, H100, RTX 4090) porque el formato es MLX, orientado a Apple Silicon; no hay soporte documentado para CUDA en esta publicacion.
- Opciones de despliegue: oMLX (commit `a41aff67bc`) y mlx-lm, con `trust_remote_code` obligatorio por el codigo personalizado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ4e-mtp-seed-study (este) | 35B totales (~3B activos segun nomenclatura) | no disponible | MLX safetensors, oQ4e | Apache-2.0 | Experimento de 5 semillas de calibracion; resultados pendientes |
| Qwen/Qwen4-35B-A3B (base) | 35B totales (~3B activos) | no disponible | safetensors | Apache-2.0 | Modelo original sin cuantizar; referencia del estudio |
| Release regular cuantizada de Qwen4-35B-A3B | 35B totales | no disponible | no disponible | Apache-2.0 | Recomendada por el autor para uso general en lugar de este repositorio |

No se dispone de datos de rendimiento para establecer comparaciones numericas con alternativas de la misma categoria.

## Limitaciones y advertencias

- El autor advierte explicitamente de que este repositorio es un experimento y no una release de proposito general; no debe usarse como sustituto de una version cuantizada estable.
- Todos los resultados de benchmarks estan pendientes; no hay evidencia publicada de la calidad de las builds.
- La evaluacion se limita a GPQA Diamond, LiveCodeBench v6 y SimpleQA; no cubre tareas generales, multilingues ni de agentes.
- El formato MLX restringe el despliegue a Apple Silicon; no hay soporte documentado para GPU NVIDIA ni para vLLM, TGI o llama.cpp.
- Requiere ejecutar codigo personalizado (`trust_remote_code`), lo que implica revisar el codigo antes de cargarlo en entornos de produccion.
- La cuantizacion oQ4e con group size 64 introduce perdida de precision frente a los pesos completos; la magnitud real no esta medida todavia.
- No se documentan sesgos, idiomas soportados ni comportamiento frente a alucinaciones.
- La licencia Apache-2.0 permite uso comercial, pero el caracter experimental y la ausencia de evaluacion desaconsejan su uso en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/VeryBoringDataCo/Qwen4-35B-A3B-oQ4e-mtp-seed-study
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Plan del estudio: `study/PLAN.md` dentro del repositorio
- Analisis (pendiente): `study/analysis/report.md` dentro del repositorio
- Herramienta de cuantizacion: oMLX, commit `a41aff67bc` (sin enlace directo en la informacion proporcionada)
