# talaa/fractalwm-confirmatory-checkpoints

## Resumen

FractalWM confirmatory checkpoints es un artefacto de investigacion publicado por el autor talaa (Tamer Alaaeldine Hassan Hamdy) que reune 310 checkpoints PyTorch (`best.ckpt`) correspondientes a los runs confirmatorios de un estudio preregistrado sobre world models multiescala con weight sharing. El paquete cubre 31 identificadores de modelo (12 de navegacion, 12 de automatas celulares —4 por regla: Life, majority y parity— y 7 de quadtree) evaluados con 10 semillas cada uno, con nombres del tipo `conf_<family>_<model id>_s<seed>/best.ckpt` y un manifiesto `checkpoints_manifest.csv` con tamano y SHA-256 de cada fichero.

No es un modelo generativo de proposito general, sino un conjunto de pesos destinado exclusivamente a reproducir y auditar el estudio. Los modelos se entrenaron sobre entornos sinteticos 2D de rejilla de 64x64, y la propia model card declara explicitamente que no deben usarse para navegacion, robotica ni ningun despliegue. El resultado principal es negativo: de 40 comparaciones registradas, 34 resultan Equivalentes, 4 Inconclusos, 2 Inferiores y ninguna Supported; ademas, bajo escalado geometrico del tamano de paso y de la huella, el modelo recursivo compartido conserva 0,371 de su puntuacion a 64x64 cuando se evalua a 128x128 y 0,116 a 256x256, frente a 0,9994 y 0,9942 del control de coarse-graining.

El interes actual del recurso es metodologico: documenta preregistro, resultados negativos y trazabilidad reproducible (commit fuente 301b8c7, archivo Zenodo 10.5281/zenodo.25525260), un formato poco frecuente en el ecosistema de Hugging Face y util para investigadores que estudian generalizacion multiescala, sharing de pesos y validez de controles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Familia experimental de world models multiescala (recursiva con weight sharing, ablation untied, control de coarse-graining, quadtree y automatas celulares); detalles de capas no disponibles |
| Parametros totales | No disponible (el repo ocupa 0,1 GB para 310 checkpoints) |
| Parametros activos | No disponible |
| Longitud de contexto | No aplica; entornos de rejilla 2D sintetica de 64x64 (evaluacion adicional a 128x128 y 256x256) |
| Tipos de cuantizacion | No disponible (checkpoints PyTorch en coma flotante de entrenamiento) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | `best.ckpt` (PyTorch), 310 ficheros + `checkpoints_manifest.csv` |

## Arquitectura y entrenamiento

El paquete agrupa 31 configuraciones de modelo organizadas en tres familias: 12 modelos de navegacion en rejilla, 12 modelos de automatas celulares (4 por cada regla: Life, majority y parity) y 7 modelos de quadtree. La etiqueta `multiscale` y `weight-sharing` indica que la cuestion central del estudio es si un modelo recursivo con pesos compartidos entre escalas generaliza mejor que alternativas con pesos independentes o que un control de coarse-graining. El README menciona una ablation "untied" para comparar contra el modelo compartido.

Cada configuracion se entreno con 10 semillas, generando 310 checkpoints `best.ckpt`, uno por modelo y semilla. Los pesos fueron entrenados en GPU, pero la evaluacion descrita en los informes se realizo en CPU. Los datos de entrenamiento son entornos sinteticos 2D de 64x64 generados proceduralmente; no se indica numero de tokens ni de episodios. No se reporta RLHF ni DPO, ya que no es un modelo de lenguaje. El estudio se declara preregistrado, con resultados registrados en `reports/stage2_2_report.md` y `reports/stage3_substepping_report.md`, y el autor describe el resultado global como negativo.

Un elemento tecnico destacado es la prueba de zero-shot sub-stepping: en el modelo con pesos compartidos no aporta beneficio, mientras que en la ablation untied aporta un beneficio parcial. El codigo de carga se encuentra en `scripts/stage3_substepping.py` y el de entrenamiento en `scripts/stage2_2_run.py`, referidos al commit fuente 301b8c7.

## Capacidades

- Ejecucion de tareas de navegacion en rejilla 2D sintetica de 64x64 (no apropiada para entornos reales).
- Modelado de automatas celulares para tres reglas: Life, majority y parity.
- Aprendizaje de dinamica de sistemas mediante modelos de quadtree.
- Evaluacion de generalizacion bajo escalado geometrico del tamano de paso y de la huella (64x64 frente a 128x128 y 256x256).
- Comparacion de arquitecturas con y sin weight sharing y frente a un control de coarse-graining.
- Reproduccion con 10 semillas por configuracion y verificacion de integridad mediante SHA-256.
- Zero-shot sub-stepping como protocolo de evaluacion.
- No soporta generacion de texto, codigo, matematicas, tool calling, agentes ni idiomas.

## Casos de uso

- Reproduccion del estudio preregistrado: cargar los 310 checkpoints con `scripts/stage3_substepping.py` en el commit 301b8c7 y regenerar las 40 comparaciones registradas y sus veredictos.
- Auditoria de integridad de resultados: validar tamano y SHA-256 de cada `best.ckpt` contra `checkpoints_manifest.csv` antes de citar el estudio en una revision.
- Analisis de generalizacion multiescala: comparar la caida de rendimiento del modelo compartido (0,371 a 128x128; 0,116 a 256x256) frente al control de coarse-graining (0,9994 y 0,9942) para caracterizar como se degrada cada arquitectura.
- Investigacion sobre protocolos con resultados negativos: usar el preregistro, los 40 contrastes y la distincion Equivalent/Inconclusive/Inferior como plantilla metodologica.
- Estudio de weight sharing frente a pesos independientes: evaluar las 12 configuraciones de navegacion y 12 de automatas celulares, con la ablation untied como termino de comparacion.
- Docencia sobre pitfall de controles: analizar por que el control de coarse-graining "deshace" por construccion el escalado en este entorno, un caso didactico de comparacion mal planteada.
- Benchmark estandarizado para modelos de world models en rejilla: emplear los tres conjuntos (navegacion, Life/majority/parity y quadtree) como bateria sintetica reproducible con 10 semillas.

## Benchmarks y rendimiento

| Metrica | Modelo compartido (recursivo principal) | Control de coarse-graining |
|---|---|---|
| Conservacion de puntuacion a 128x128 (base 64x64) | 0,371 | 0,9994 |
| Conservacion de puntuacion a 256x256 (base 64x64) | 0,116 | 0,9942 |

Distribucion de las 40 comparaciones registradas: 34 Equivalent, 4 Inconclusive, 2 Inferior, 0 Supported. La precision media a un paso esta en su techo en la mayoria de las comparaciones, segun el README. No se publican valores absolutos de MMLU, HumanEval, GSM8K ni equivalentes (no aplicables a este tipo de modelo).

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada; el repo completo ocupa 0,1 GB para 310 checkpoints, lo que indica modelos individuales muy pequenos.
- GPU recomendadas: no disponible; los modelos se entrenaron en GPU y se evaluaron en CPU segun la model card.
- Cabe en GPU consumer: por el tamano de repo (0,1 GB para 310 ficheros, del orden de cientos de KB por checkpoint) es altamente probable que cualquier GPU consumer pueda alojar un checkpoint individual, aunque no se publican cifras exactas.
- Opciones de despliegue: carga directa con PyTorch usando `scripts/stage3_substepping.py`; no se menciona soporte de vLLM, llama.cpp, Ollama, TGI ni formatos GGUF o safetensors.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han identificado modelos comparables publicados con la misma combinacion de estudio preregistrado y resultados negativos sobre world models multiescala.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FractalWM confirmatory checkpoints | no disponible | Entornos 64x64 (eval. hasta 256x256) | 0,371 / 0,116 de retencion a 128/256; 0 comparaciones Supported | MIT | Hugging Face (`talaa/fractalwm-confirmatory-checkpoints`), Zenodo 10.5281/zenodo.25525260 |
| Alternativa 1 | no disponible | no disponible | no disponible | no disponible | no disponible |
| Alternativa 2 | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Restriccion de uso explicita: los modelos se entrenaron sobre entornos sinteticos 2D de 64x64 y no deben emplearse para navegacion, robotica ni ningun despliegue real.
- Resultado negativo: de 40 comparaciones registradas, ninguna queda Supported; la precision media a un paso esta saturada en la mayoria de casos, por lo que la bateria puede carecer de sensibilidad para distinguir arquitecturas.
- Sesgo de diseno detectado por el propio autor: el control de coarse-graining aproximadamente deshace el escalado por construccion, lo cual ensucia la interpretacion de la comparacion principal.
- Cobertura limitada: una sola familia de entornos, 10 semillas que comparten los mismos mapas y ausencia de reentrenamiento con sub-stepping o con multiples escalas.
- Evaluacion en CPU de modelos entrenados en GPU: no se reportan mediciones de latencia ni de throughput.
- No se incluyen los runs de tuning ni los de probe, solo los checkpoints confirmatorios.
- No se proporciona explicacion de por que gana el control, segun la seccion de limitaciones del README.
- Licencia MIT: permite uso comercial del codigo y los pesos, pero el uso previsto declarado sigue siendo exclusivamente reproducir y auditar el estudio.
- No es un modelo de lenguaje: carece de capacidades multilingues, tool calling o agentes; no procede evaluarlo con benchmarks de texto.

## Enlaces

- Hugging Face: https://huggingface.co/talaa/fractalwm-confirmatory-checkpoints
- Archivo Zenodo: 10.5281/zenodo.25525260
- Codigo de carga: `scripts/stage3_substepping.py` (repo del autor, commit 301b8c7)
- Codigo de entrenamiento: `scripts/stage2_2_run.py` (repo del autor, commit 301b8c7)
- Informes: `reports/stage2_2_report.md` y `reports/stage3_substepping_report.md`
- Manifiesto de checkpoints: `checkpoints_manifest.csv` (incluido en el repo)
