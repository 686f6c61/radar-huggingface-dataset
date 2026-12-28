# SWE-at-Scale/SWE-at-Scale-SFT

## Resumen

SWE-at-Scale-SFT es un ajuste fino supervisado (full SFT) de Qwen3.5-9B orientado a reparacion automatica de errores en repositorios de software, es decir, a comportamiento de agente de programacion evaluado en SWE-bench Verified. Lo publica el proyecto SWE-at-Scale y se entrena sobre 2.723 trayectorias de reparacion exitosas procedentes de 69 repositorios, con un conjunto de validacion de 295 trayectorias de ocho repositorios disjuntos.

El modelo parte de la arquitectura Qwen3.5 de 9.409.813.744 parametros en pesos completos, con soporte image-text-to-text heredado de la familia base, y se distribuye en formato safetensors para transformers. Su relevancia actual radica en que demuestra una mejora sustancial sobre el modelo base en SWE-bench Verified: pasa de 216/500 (43,2%) de resolucion a 285/500 (57,0%) en el checkpoint por defecto, con una media de tres ejecuciones independientes de 61,93% ± 5,34 pp.

El repositorio ocupa 55,9 GB e incluye varios checkpoints (epoca 1 en la rama `checkpoint-43`, epoca 2 en la etiqueta `checkpoint-86` y epoca 3 como `main`, que es el checkpoint 129). Es un caso de estudio util sobre como un ajuste fino con datos de trayectorias de agente puede transformar el rendimiento de un modelo de 9B en tareas de ingenieria de software real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen3.5, multimodal image-text-to-text (encoder de vision congelado durante el ajuste) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos en BF16/safetensors) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers) |

Datos adicionales del repositorio: pipeline `image-text-to-text`, tamano del repositorio 55,9 GB, 307 descargas y 7 likes en el Hub, creado el 2026-12-07 y actualizado el 2026-12-28. Etiquetas relevantes: `swe-bench`, `coding-agent`, `full-sft`, `qwen3_5`, `endpoints_compatible`.

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen3.5-9B. Segun la model card, el ajuste se realizo con ms-swift 4.4.2 sobre FSDP2, precision BF16, atencion SDPA y kernels Liger, manteniendo congelados el encoder de vision y el aligner. La plantilla `qwen3_5` preserva el bloque de razonamiento (etiquetas think) y aplica una funcion de perdida de tipo `default+ignore_empty_think`, de modo que los turnos de pensamiento vacios no penalizan el entrenamiento.

El entrenamiento emplea ocho GPU con ocho pasos de acumulacion y una trayectoria por GPU, lo que produce un batch global de 64. El optimizador es AdamW con LR pico de 1e-5, 5% de warmup, decaimiento coseno, betas (0.9, 0.95), weight decay 0.1 y clipping de gradiente en 1. Tres epocas completan 129 actualizaciones. Las perdidas de validacion al final de cada epoca son 0,8059572 (checkpoint 43), 0,79119843 (checkpoint 86) y 0,7963717 (checkpoint 129); el checkpoint 86 es el de menor perdida en validacion, mientras que el checkpoint 129 es el que se publica como `main` por su mejor rendimiento en SWE-bench.

Los datos proceden del dataset SWE-at-Scale-Trajectories (revision 33e05543), con 2.723 trayectorias de entrenamiento de 69 repositorios y 295 de validacion de ocho repositorios disjuntos. La distribucion por dominio de repositorio esta muy sesgada hacia infraestructura y backend: `devops_infra` 17,02%, `devtools_test` 15,44%, `database_storage` 14,74%, `security_auth` 12,43%, `web_backend` 10,99%, `lang_runtime` 7,61%, `pkg_manager_cli` 5,81% y `data_engineering` 5,66%, con colas pequenas en `web_frontend` (2,35%), `desktop_gui` (1,65%), `media_graphics` (1,36%), `cms_ecommerce` (1,03%) y `docs_knowledge` (0,88%). Por tipo de tarea, 2.486 trayectorias (91,40%) son `bug-fix` y 234 (8,60%) no tienen etiqueta. Entre los fallos etiquetados dominan `logic_error` (1.859 trayectorias, 74,78% de los bug fixes), `type_mismatch` (452, 18,18%), `exception_handling` (181), `improper_validation` (149) y `lifecycle_serialization` (110); los errores de concurrencia y seguridad son residuales (`race_condition` 4, `resource_leak` 3, `injection_xss` 2). El muestreador de ms-swift reparte las filas entre 8 rangos y descarta las 3 ultimas filas de cada epoca antes del shuffle, lo que explica las 2.720 trayectorias unicas efectivas del checkpoint 129.

## Capacidades

- Reparacion de errores en bases de codigo reales: el modelo esta entrenado especificamente para generar parches que resuelven incidencias en repositorios, con un ciclo de exploracion, edicion y verificacion.
- Comportamiento de agente de programacion multi-paso: genera trayectorias largas con llamadas a herramientas y acciones sobre el sistema de ficheros.
- Razonamiento explicito mediante etiquetas think, preservado por la plantilla de chat y usado durante el entrenamiento.
- Entrada multimodal image-text-to-text: el pipeline declarado en el Hub es image-text-to-text y el modelo conserva el encoder de vision de la familia base, aunque este permanecio congelado durante el ajuste.
- Soporte de tool calling / function calling: heredado del formato de plantilla Qwen y necesario para las trayectorias de agente, aunque la model card no detalla el esquema concreto.
- Generacion de texto y codigo en formato conversacional (`conversational` en las etiquetas), con compatibilidad con endpoints del Hub.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Resolucion automatica de incidencias en CI: el modelo puede recibir un fallo de test o un stack trace y producir un parche; su tasa de resolucion de 57,0% en SWE-bench Verified lo hace util como primer nivel de triaje para fallos de baja y media dificultad (73,71% de resolucion en incidencias de menos de 15 minutos de arreglo).
- Mantenimiento de repositorios en produccion: para tareas de correccion sobre dominios similares a los del entrenamiento (devops, backend web, gestion de bases de datos, autenticacion y seguridad) el modelo tiene cobertura directa de datos, con 17,02% de trayectorias de infraestructura y 14,74% de almacenamiento.
- Generacion asistida de parches para revisores humanos: integrar el modelo en un flujo donde un agente proponga un parche y un ingeniero lo revise; el 82,20% de Pass@3 indica que, con tres muestreos, se resuelve la mayoria de las incidencias.
- Correccion de errores de tipado y validacion: con 18,18% de los bug fixes etiquetados como `type_mismatch` y 5,99% como `improper_validation`, es adecuado para tareas de endurecimiento de tipos y validacion de entradas en servicios backend.
- Agentes de programacion con razonamiento explicito: el uso de etiquetas think y de un template especifico permite inspeccionar el razonamiento del modelo antes del parche, lo que resulta practico para depuracion y auditoria de decisiones.
- Automatizacion de migraciones y refactors de bajo alcance en repositorios de test y herramientas de desarrollo, donde el conjunto de entrenamiento concentra 15,44% de trayectorias.
- Evaluacion comparativa de tecnicas de SFT para agentes: al publicar checkpoints por epoca (43, 86 y 129) y metricas detalladas por dificultad, sirve como referencia experimental para estudios de sobreajuste en SFT de agentes.

## Benchmarks y rendimiento

SWE-bench Verified (500 instancias), tres ejecuciones completas independientes:

| Metrica | Resultado |
|---|---:|
| Media de 3 ejecuciones ± desviacion (`ddof=1`) | 309,67 ± 26,69 / 500 (61,93% ± 5,34 pp) |
| Maj@3 (>= 2 de 3 aciertos) | 311 / 500 (62,20%) |
| Pass@3 (>= 1 de 3 aciertos) | 411 / 500 (82,20%) |
| Pass 1 / Pass 2 / Pass 3 | 285 (57,00%) / 306 (61,20%) / 338 (67,60%) |
| Estabilidad por instancia (3/3 · 2/3 · 1/3 · 0/3) | 207 / 104 / 100 / 89 |

Desglose por dificultad (checkpoint 129):

| Dificultad | N | Pass 1 | Pass 2 | Pass 3 | Mean | Maj@3 | Pass@3 |
|---|---:|---:|---:|---:|---:|---:|---:|
| `<15 min fix` | 194 | 143 | 135 | 151 | 143,0 (73,71%) | 144 (74,23%) | 175 (90,21%) |
| `15 min - 1 hour` | 261 | 138 | 162 | 175 | 158,3 (60,66%) | 163 (62,45%) | 215 (82,38%) |
| `1-4 hours` | 42 | 3 | 9 | 12 | 8,0 (19,05%) | 4 (9,52%) | 20 (47,62%) |
| `>4 hours` | 3 | 1 | 0 | 0 | 0,3 (11,11%) | 0 (0,00%) | 1 (33,33%) |

Evolucion base frente a checkpoints (Pass 1):

| Modelo | Resueltas / total | Pass@1 | Netas frente a base |
|---|---:|---:|---:|
| Qwen3.5-9B Base | 216 / 500 | 43,2% | — |
| SWE-at-Scale SFT (epoca 2, `checkpoint-86`) | 270 / 500 | 54,0% | +54 |
| SWE-at-Scale SFT (epoca 3, `checkpoint-129`, por defecto) | 285 / 500 | 57,0% | +69 (valor parcialmente truncado en la model card) |

No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Con 9,41B parametros en BF16, el peso ocupa aproximadamente 18,8 GB, por lo que se requiere al menos una GPU de esa capacidad para inferencia sin cuantizar; con cuantizacion a 8 bits se situaria en torno a 9-10 GB y a 4 bits en torno a 5-6 GB (estimaciones basadas en el tamano de parametros, no proporcionadas por el autor).
- GPU recomendadas: no especificadas por el autor. Por tamano, el modelo encaja en A100 80 GB, H100 80 GB, L40S 48 GB y, con margen ajustado en BF16, en RTX 4090 24 GB.
- Cabe en GPU de consumo: previsiblemente si en RTX 4090 con cuantizacion, aunque el autor no publica recetas de cuantizacion ni pesos GGUF.
- Opciones de despliegue: `transformers` (libreria declarada), endpoints compatibles del Hub (`endpoints_compatible`) y, por la etiqueta de arquitectura `qwen3_5`, vLLM o llama.cpp deberian poder servir el modelo si se generan los formatos adecuados, aunque no se verifica en la informacion proporcionada.
- Latencia y throughput: no disponibles.
- Para entrenar: se usaron ocho GPU con FSDP2, batch global de 64 y una trayectoria por GPU, lo que da una referencia sobre el coste minimo de reentrenamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SWE-bench Verified | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SWE-at-Scale-SFT (este) | 9,41B | no disponible | 57,0% Pass@1; 61,93% media de 3 ejecuciones | no disponible | Hugging Face, transformers |
| Qwen3.5-9B Base | no disponible (mismo backbone) | no disponible | 43,2% Pass@1 | no disponible | Hugging Face |
| SWE-at-Scale SFT checkpoint 86 (epoca 2) | 9,41B | no disponible | 54,0% Pass@1 | no disponible | rama/tag `checkpoint-86` |
| Otros agentes de programacion de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada no incluye otros modelos comparables fuera de la propia familia base y los checkpoints intermedios, por lo que la comparativa con alternativas externas queda como no disponible.

## Limitaciones y advertencias

- La licencia no esta indicada en el Hub ni en la model card: no se puede asumir uso comercial libre sin consultar al autor y al propietario de la licencia del modelo base Qwen/Qwen3.5-9B.
- Desempeno muy dependiente de la dificultad: la resolucion cae a 19,05% en incidencias de 1 a 4 horas y a 11,11% en las de mas de 4 horas, con solo 3 instancias en esta ultima categoria; el modelo esta calibrado para fallos de baja complejidad.
- Sesgo de dominio: el 65% de las trayectorias se concentran en cuatro dominios (infraestructura, herramientas y tests, almacenamiento y seguridad), mientras que areas como GUI de escritorio, graficos, ecommerce y documentacion representan menos del 4% cada una.
- Datos limitados a reparacion de errores: el 91,40% de las trayectorias son `bug-fix`; no hay cobertura significativa de desarrollo de funcionalidades, refactors grandes ni concurrencia real (`race_condition` solo 4 trayectorias, `resource_leak` 3).
- Varianza no trivial entre ejecuciones: la media de 3 ejecuciones tiene una desviacion de ±5,34 pp y 89 instancias fallan en las tres corridas, lo que implica resultados inestables en una fraccion importante del conjunto.
- Riesgo de alucinacion y de parches que rompen comportamiento no cubierto por los tests: el modelo no reporta metricas de falsos positivos ni de parches parcialmente correctos.
- El checkpoint seleccionado como `main` (129) no es el de menor perdida de validacion (86); si el criterio de evaluacion difiere de SWE-bench Verified, el checkpoint 86 puede ser preferible.
- El repositorio de 55,9 GB contiene varios checkpoints; al cargar una revision concreta (rama `checkpoint-43` o tag `checkpoint-86`) hay que asegurarse de fijar el identificador correcto.
- No se documentan limitaciones de contexto mas alla de la arquitectura base ni idiomas soportados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SWE-at-Scale/SWE-at-Scale-SFT
- Dataset de evaluacion SWE-at-Scale: https://huggingface.co/datasets/SWE-at-Scale/SWE-at-Scale
- Dataset de trayectorias de entrenamiento (revision 33e05543): https://huggingface.co/datasets/SWE-at-Scale/SWE-at-Scale-Trajectories/tree/33e05543a6956794adb8761f01364913d924cdd9
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Logo del proyecto: https://huggingface.co/SWE-at-Scale/SWE-at-Scale-SFT/resolve/main/assets/SWE-at-Scale_logo.png
