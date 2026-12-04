# nyren/nyren-1

## Resumen

Nyren-1 (v0) es un modelo de deteccion de intrusiones para Linux desarrollado por nyren, orientado exclusivamente a defensa. Se trata de un ajuste fino de pesos completos sobre Qwen/Qwen3.5-0.8B, con 752.393.024 parametros, que recibe ventanas estructuradas de telemetria del kernel de Linux (eventos eBPF de proceso, fichero y red, junto con un perfil de servicios del host y un prior determinista de prefilter) y clasifica cada ventana como `malicious` o `benign`, acompanando el veredicto de una breve justificacion fundamentada.

El modelo se entrena mediante destilacion de razonamiento y veredicto desde un profesor mayor (glm-5-4) sobre trazas reales de maquinas virtuales atacadas y sanas, complementadas con escenarios sinteticos auditados. El resultado es un modelo pequeno pensado para actuar como etapa de scoring local de baja latencia dentro de una pipeline de defensa en runtime (`nyren-detect`), siempre por detras de prefiltros deterministas del kernel y listas de permitidos del host.

La relevancia actual radica en su enfoque: en lugar de un clasificador opaco, destila la capacidad de razonamiento de un modelo grande en 0.8B parametros, lo que permite despliegue local en entornos con recursos limitados y latencia ajustada. El repositorio se actualiza conforme llegan mejores checkpoints; la etapa 2 de aprendizaje por refuerzo (que premia la deteccion de ataques y penaliza las falsas alarmas) sigue en entrenamiento en el momento de la publicacion de esta version v0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-0.8B, con atencion y componentes tipo SSM segun el layout de llama.cpp: `ssm_beta`, `ssm_alpha`, `attn_gate`) |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (checkpoint completo), Q8_0, Q4_K_M (GGUF) |
| Idiomas soportados | en (ingles) |
| Licencia | Nyren Community Licence v1.0 (base Qwen3.5-0.8B bajo Apache 2.0) |
| Formato de pesos | safetensors (BF16), GGUF (Q8_0, Q4_K_M) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B y se ajusta con actualizacion de pesos completos (sin LoRA ni adaptadores), lo que implica que los 752.393.024 parametros se actualizan durante la destilacion. La etapa 1 combina destilacion de razonamiento y veredicto desde el profesor glm-5-4: el profesor lee trazas reales de kernel de maquinas virtuales atacadas y sanas, junto con escenarios generados en codigo, seguridad e infraestructura, y produce un veredicto y una justificacion para cada ventana; ambos se destilan en el modelo pequeno.

La funcion de perdida combina BCE de veredicto con balanceo de clases y suavizado de etiquetas (`label_smoothing=0.03`), una perdida de ranking por pares dentro del lote (`w_rank=0.40`, margen `1.2`), entropia cruzada sobre el token de veredicto (`w_verdict_ce=0.20`) y entropia cruzada sobre la justificacion del profesor (`w_rationale_ce=0.50`, hasta 96 tokens). Se entrena con tasa de aprendizaje coseno `2e-5` (10% de calentamiento lineal), weight decay `0.02`, tamano de lote efectivo `8`, `4` epocas y `2` semillas independientes (`0, 1`), con el modo de razonamiento desactivado (`enable_thinking=False`).

Los datos de entrenamiento son `1.282` ventanas de telemetria curadas y acordadas con el profesor (`392` maliciosas / `890` benignas, sin discrepancias de etiqueta), que combinan `700` ventanas reales de sandbox y `582` ventanas sinteticas de seguridad y trazas de kernel contrastivas, auditadas contra atajos (Gate-2) en 4 dominios. La separacion de conjuntos es estricta: los splits de evaluacion (`dev`, `benign-dev`, `test`, `benign-test` y grabaciones controladas retenidas) quedan excluidos del entrenamiento. El proceso de entrenamiento se ejecuto con una flota de agentes sobre diez maquinas GPU en paralelo, con un modelo lider disenando experimentos y subagentes ejecutando sus propios bucles de entrenamiento, puntuando cada ejecucion sobre ataques no vistos.

## Capacidades

- Clasificacion binaria de ventanas de telemetria del kernel de Linux en `malicious` o `benign`.
- Generacion de una justificacion breve y fundamentada (rationale) que acompana al veredicto.
- Razonamiento sobre trazas estructuradas que combinan eventos eBPF de proceso, fichero y red, perfil de servicios del host y prior de prefilter.
- Deteccion de intrusiones en runtime con baja latencia, pensada como etapa de scoring local.
- Capacidad de operar con el modo de razonamiento desactivado (`enable_thinking=False`) para reducir coste de inferencia.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad del modelo; el uso de agentes aparece en el proceso de entrenamiento, no en la inferencia.
- Capacidades multilingues: limitadas al ingles (`en`).
- Capacidades especiales: destilacion de razonamiento desde un profesor mayor; integracion con el daemon `nyren-detect` mediante GGUF.

## Casos de uso

- Deteccion de intrusiones en servidores Linux en produccion: el modelo se situa detras de prefiltros deterministas del kernel y listas de permitidos del host, y puntua cada ventana de telemetria como `malicious` o `benign` con una justificacion que el analista puede revisar. Es adecuado por su tamano reducido (752M) y su latencia baja en local.
- Triaje de alertas de seguridad: al recibir ventanas ya filtradas, el modelo reduce el volumen de alertas que llegan a un analista humano, priorizando las ventanas con mayor probabilidad de ataque y aportando el motivo.
- Analisis forense asistido: dado un conjunto de trazas de kernel capturadas durante un incidente, el modelo puede clasificar ventanas y generar justificaciones que ayuden a reconstruir la secuencia de un ataque.
- Despliegue en entornos con recursos limitados: las cuantizaciones GGUF Q8_0 (~834 MB) y Q4_K_M (~547 MB) permiten ejecutar el modelo en maquinas sin GPU dedicada mediante llama.cpp, lo que encaja en estaciones de trabajo de analistas o en el propio host monitorizado.
- Integracion en pipelines de defensa por capas: el modelo actua como etapa de scoring dentro de `nyren-detect`, combinando su veredicto con reglas deterministas y perfiles de host (`boat` o `strict`) para ajustar la sensibilidad.
- Investigacion en destilacion de modelos de seguridad: el modelo sirve como caso de estudio de destilacion de razonamiento y veredicto desde un profesor grande a un modelo pequeno, con separacion estricta de conjuntos y auditoria de atajos.
- Evaluacion comparativa de detectores: sus metricas publicadas (ROC-AUC, recall a FPR fijo, Brier, ECE) sobre poblaciones retenidas permiten compararlo con otros detectores en condiciones reproducibles.

## Benchmarks y rendimiento

Resultados medidos sobre grabaciones reales de Linux retenidas (`dev` + `benign-dev`, sin solapamiento con entrenamiento) con 2 semillas independientes (`{0, 1}`). Poblacion `judged` (primaria): `n = 707` (`94` maliciosas en 13 grupos de escenarios, `613` benignas). Poblacion `all`: `n = 751` (`103` maliciosas, `648` benignas). Perfil por defecto `boat`.

| Modelo / variante | Semillas | ROC-AUC (media / rango) | R@1%FPR (media / rango) | R@5%FPR (media / rango) | R@10%FPR (media / rango) | Brier | ECE-10 | `frozen@0.5` FPR / Recall |
|---|---:|---|---|---|---|---|---|---|
| Nyren-1 v0 (`full-f4hi`, 100% pesos completos) | 2 | 0.923 (0.922–0.924) | 0.351 (0.319–0.383) | 0.532 (0.521–0.543) | 0.750 (0.723–0.777) | 0.089 (0.080–0.098) | 0.077 (0.065–0.088) | 2.9%–4.7% / 48.9%–50.0% |
| Artefacto publicado (`ckpt-s0`, semilla 0 predeclarada) | s0 | 0.922 [0.835, 0.973] | 0.383 [0.090, 0.633] | 0.543 [0.337, 0.880] | no disponible en el extracto | no disponible | no disponible | no disponible |

No se han publicado en la informacion disponible resultados de benchmarks estandar de lenguaje (MMLU, HumanEval, GSM8K) ni comparaciones con otros detectores de intrusiones. Los datos anteriores son las unicas metricas publicadas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1.5 GB en BF16 (checkpoint completo); aproximadamente 0.83 GB en Q8_0; aproximadamente 0.55 GB en Q4_K_M. El consumo real depende del contexto y del backend.
- GPU recomendadas: no disponible de forma explicita; por tamano, cualquier GPU consumer con al menos 2 GB de VRAM libre puede alojar el modelo en BF16, y las cuantizaciones GGUF permiten ejecucion en CPU.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares; tambien en CPU mediante llama.cpp.
- Opciones de despliegue: llama.cpp (commit fijado `d8123504`), daemon `nyren-detect` version `0.1.1` (con `llama-cpp-2 0.1.161`) y rama `main` actual (`#570`). Otros backends como vLLM, TGI u Ollama no se mencionan en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han publicado en la informacion disponible comparaciones con otros detectores de intrusiones ni con modelos de seguridad de tamano similar. Como referencia estructural, el modelo se basa en Qwen/Qwen3.5-0.8B, pero no se dispone de datos comparativos de rendimiento frente a el ni frente a alternativas de la misma categoria.

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nyren-1 v0 | 752.393.024 | no disponible | Deteccion de intrusiones en Linux | Nyren Community Licence v1.0 | Hugging Face (safetensors, GGUF) |
| Qwen/Qwen3.5-0.8B | no disponible | no disponible | Generacion de texto general | Apache 2.0 | Hugging Face |
| Otros detectores de intrusiones | no disponible | no disponible | Deteccion de intrusiones | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo en estado v0: la etapa 2 de aprendizaje por refuerzo y las ejecuciones de pesos completos mas largas siguen en curso, por lo que el rendimiento puede cambiar entre checkpoints.
- Uso exclusivamente defensivo: el modelo esta construido para servir como etapa de scoring local dentro de una pipeline de defensa, no como clasificador autonomo sin prefiltros ni listas de permitidos.
- Idiomas: solo ingles (`en`); no se garantiza comportamiento en otros idiomas.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: el modelo genera justificaciones (rationale); estas pueden no reflejar fielmente la evidencia de la traza, por lo que deben tratarse como ayuda al analista y no como prueba definitiva.
- Datos de entrenamiento limitados: `1.282` ventanas curadas, con `392` maliciosas; el rendimiento sobre ataques muy distintos a los del conjunto de entrenamiento puede degradarse.
- Separacion de conjuntos: los splits de evaluacion estan excluidos del entrenamiento, pero no se detalla el solapamiento de dominios entre entrenamiento y despliegue real.
- Licencia: Nyren Community Licence v1.0 permite uso, modificacion, reproduccion y distribucion, incluido uso comercial, excepto para personas u organizaciones que, junto con sus afiliadas, hayan recaudado mas de 10.000.000 USD en financiacion total o tengan ingresos superiores a 12.000.000 USD en cualquier periodo de doce meses consecutivos; en esos casos se requiere licencia comercial de Nyren. La base Qwen3.5-0.8B conserva sus derechos bajo Apache 2.0.
- Despliegue: la compatibilidad con el daemon `nyren-detect` esta fijada a versiones y commits concretos de llama.cpp; otras versiones pueden no cargar los GGUF correctamente.
- No se incluyen datos brutos de telemetria, registros de evaluacion ni payloads de ataque en la release.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nyren/nyren-1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Licencia del modelo: LICENSE (en el repositorio de Hugging Face)
- Licencia de la base Apache 2.0: LICENSE-BASE-APACHE-2.0 (en el repositorio de Hugging Face)
- Aviso de la base: NOTICE (en el repositorio de Hugging Face)
- Contacto de licencia comercial: support@nyren.ai
- Contacto enterprise: https://nyren.ai/enterprise?topic=contact
- Commit de llama.cpp fijado: `d81235049384534c167caea52b85a694f6103d14`
- Referencia del daemon: `nyren-detect` 0.1.1, `llama-cpp-2 0.1.161`, rama `main` (`#570`)
