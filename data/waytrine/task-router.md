# Waytrine/task-router

## Resumen

Task Router v6 es un clasificador multilingüe de 322 millones de parámetros desarrollado por Waytrine que responde, en un único forward pass, diez preguntas de enrutamiento (más dos cabeceras consultivas opcionales) sobre una petición dirigida a un sistema de agentes de IA: qué tipo de tarea es, qué dificultad tiene, qué herramientas requiere y quién debería atenderla. Está pensado como componente de enrutamiento local y en la nube dentro de PugPort, una aplicación de escritorio multiagente.

El modelo se construye sobre el encoder `jhu-clsp/mmBERT-base` (arquitectura ModernBERT, 22 capas, tamaño oculto de 768, vocabulario de 256.000 tokens) y se afina desde `convaiinnovations/laya-multilingual` mediante el framework Laya. La entrada es un "estado" acotado a 1024 tokens compuesto por el mensaje, el contexto reciente, texto de referencia citado, metadatos de adjuntos (solo tipo, nombre y MIME, nunca contenido) y los ejecutores candidatos.

Su relevancia actual reside en que convierte una decisión de enrutamiento que normalmente requeriría un LLM generativo (con su coste y latencia) en una clasificación multi-cabeza determinista y calibrada, con exportación ONNX FP32 verificada al 100% de paridad con PyTorch. La versión v6 añade cabeceras consultivas de orquestación y programación, y amplía el soporte a chino, francés y cambio de código ZH/EN/FR.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Laya typed-decision model sobre encoder `jhu-clsp/mmBERT-base` (ModernBERT, 22 capas, hidden size 768, vocabulario 256.000) |
| Parametros totales | 321.908.998 (encoder 306.939.648; cabeceras de decisión 14.175.744; scorer 592.897; action head 198.402) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (entrada acotada) |
| Tipos de cuantizacion | FP16 (checkpoint almacenado en FP16, 614 MiB); exportación ONNX FP32 |
| Idiomas soportados | Inglés, chino, francés y cambio de código ZH/EN/FR |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PyTorch) y ONNX FP32 |
| Pipeline | text-classification |
| Modelo base | `convaiinnovations/laya-multilingual` (revision `1720e3e3357cfe1e281542e223f8273b0890ca34`) |
| Tamano del repo | 2,6 GB |
| Calibracion | Temperature scaling post-hoc (T = 3.141) sobre split `data/calibration_v6.jsonl` |

## Arquitectura y entrenamiento

El modelo sigue el paradigma de "typed-decision model" del framework Laya: un encoder transformer (ModernBERT de mmBERT-base) que alimenta múltiples cabeceras de clasificación independientes, una por cada pregunta de enrutamiento. Las diez cabeceras core cubren `task_type` (10 clases), `difficulty` (4 clases), cuatro cabeceras binarias de herramientas (`web_search`, `document_read`, `run_commands`, `browser_use`), `input_modality` (6 clases), `media_output` (9 clases), `project_access` (4 clases) y `executor_intent` (6 clases). Las dos cabeceras consultivas v6 añaden `orchestration` (direct, single_agent, swarm) y `schedule_intent` (none, once, recurring), ambas marcadas explícitamente como solo consejo, sin capacidad de habilitar delegación multiagente ni crear trabajos en segundo plano.

El entrenamiento usó exclusivamente datos sintéticos publicados en el repositorio de GitHub: 720 filas bilingües v4 (`pugport-routing-synthetic-v1`) más 539 filas multilingües ZH/EN/FR y de cambio de código, totalizando 1.259 filas / 13.668 ítems Laya para entrenamiento y 150 filas family-disjoint / 1.680 ítems para calibración. Se verificó ausencia de solapamiento de familia, grupo, mensaje exacto o Jaccard de 4-gramas (>= 0.55) con cualquier split de evaluación, y no se usaron peticiones reales de usuarios. El procedimiento: soft cross-entropy, 4 épocas, batch 8 con acumulación de gradiente 2, LR de encoder 2.5e-5, LR de cabeceras 1e-4, weight decay 0.01, gradient clip 1.0, bfloat16 sobre NVIDIA L4 (1.039,1 s, semilla 20261026). La calibración post-hoc redujo el ECE in-sample de 0.0736 a 0.0249 y el NLL de 0.5774 a 0.2464.

## Capacidades

- Clasificación multi-cabeza de tareas en un único forward pass: tipo de tarea, dificultad, modalidad de entrada, salida de medios, acceso a proyecto e intención de ejecutor.
- Detección de necesidad de herramientas: búsqueda web, lectura de documentos, ejecución de comandos y uso de navegador.
- Enrutamiento de ejecutores: asignación, exclusión, reasignación y mención, con etiquetas de intención.
- Cabeceras consultivas de orquestación (directo, agente único, enjambre) y programación (ninguna, una vez, recurrente), sin efectos automáticos.
- Multilingüe en inglés, chino, francés y cambio de código ZH/EN/FR.
- Calibración de probabilidades mediante temperature scaling, útil para umbrales de decisión.
- Exportación ONNX FP32 con paridad del 100% top-1 respecto a PyTorch (2.200/2.200 decisiones Core-10 y 1.920/1.920 All-12, diferencia máxima de probabilidad 6.08e-6).
- Sin generación de texto libre: es un clasificador, no un modelo generativo.

## Casos de uso

- Enrutamiento de peticiones en sistemas multiagente: el modelo clasifica en una sola pasada el tipo de tarea y el ejecutor adecuado, lo que permite dirigir cada mensaje al agente o herramienta correctos sin invocar un LLM generativo, reduciendo coste y latencia en producción.
- Puerta de herramientas en asistentes de escritorio: las cabeceras `web_search`, `document_read`, `run_commands` y `browser_use` deciden si una petición requiere acceso a herramientas antes de habilitarlas, evitando ejecuciones innecesarias o peligrosas.
- Estimación de dificultad para selección de modelo: la cabecera `difficulty` (simple, standard, complex) permite enrutar consultas simples a modelos pequeños y consultas complejas a modelos grandes, optimizando el presupuesto de cómputo.
- Detección de modalidad y salida de medios: las cabeceras `input_modality` y `media_output` identifican si la petición implica imagen, audio, vídeo o generación de medios, lo que permite activar los pipelines correspondientes en aplicaciones creativas.
- Gestión de acceso a proyectos: la cabecera `project_access` (none, read, write) sirve para decidir si una petición debe recibir permisos de lectura o escritura sobre el espacio de trabajo del usuario, como control de seguridad previo.
- Atención al cliente multilingüe: con soporte para inglés, chino, francés y cambio de código, el modelo clasifica la intención y dificultad de consultas en estos idiomas para derivarlas al agente o cola adecuados.
- Clasificación de intención de programación: la cabecera `schedule_intent` (none, once, recurring) permite detectar peticiones que sugieren tareas programadas, como aviso consultivo para que el sistema decida si crear un trabajo en segundo plano.

## Benchmarks y rendimiento

Evaluación multilingüe de 4 slices sobre conjunto held-out (160 filas, sin solapamiento de familia):

| Modelo | Core-10 media | Core-10 exacto | Everyday | French/CS | Multi-step vs direct | Bot/routine | French Core-10 | Optional 2 heads | All-12 media |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Base sin afinar (`1720e3e`) | 44,0% | 0,0% | 42,5% | 46,8% | 37,0% | 49,8% | 43,8% | 54,7% | 45,8% |
| Task Router v4 (`revision="v4"`) | 90,0% | 40,0% | 91,0% | 88,8% | 91,5% | 88,8% | 87,3% | 60,6% (zero-shot) | 85,1% |
| **Task Router v6 (`main` / `v6`)** | **96,3%** | **66,9%** | **96,0%** | **96,8%** | **97,3%** | **95,3%** | **96,3%** | **97,8%** | **96,6%** |

Conjuntos de regresión sintéticos heredados:

| Evaluación | v4 | v6 |
|---|---:|---:|
| Test sintético held-out (`data/test.jsonl`, 60 filas) | 97,8% media / 78,3% exacto | **99,2% media / 91,7% exacto** |
| Regresión ciega (`data/blind_test_v4.jsonl`, 20 filas) | 99,5% media / 95,0% exacto | **99,5% media / 95,0% exacto** |
| Validación (`data/validation.jsonl`, 60 filas) | — | **99,7% media / 96,7% exacto** |

La model card menciona una nota sobre tráfico real (v4 obtuvo 72,0% sobre un conjunto privado de 30 ítems), pero el texto proporcionado está truncado y no permite reproducir la cifra completa de v6.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint FP16 ocupa 614 MiB; con overhead de runtime, cabe holgadamente en GPUs con 2-4 GB de VRAM. La exportación ONNX FP32 requiere más memoria (aproximadamente el doble del tamaño de pesos en FP32).
- GPU recomendadas: NVIDIA L4 (usada en entrenamiento), A100, H100 para despliegues de alto throughput; cualquier GPU consumer moderna (RTX 3060 en adelante) es suficiente para inferencia.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 2 GB de VRAM; también puede ejecutarse en CPU con ONNX Runtime para cargas moderadas.
- Opciones de despliegue: PyTorch con safetensors, ONNX Runtime (exportación FP32 verificada), y servidores de inferencia compatibles con modelos de clasificación tipo Hugging Face (por ejemplo, pipelines de `text-classification`). No se documentan integraciones específicas con vLLM, llama.cpp ni Ollama, que están orientados a modelos generativos.
- Latencia y throughput: no se publican cifras de latencia ni throughput en la información disponible; el tiempo de entrenamiento (1.039,1 s en L4) no es extrapolable a inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Task Router v6 | 321,9 M | 1024 tokens | Clasificación multi-cabeza de enrutamiento | Apache 2.0 | Hugging Face + ONNX |
| `convaiinnovations/laya-multilingual` (base) | No disponible en la información | No disponible | Modelo Laya multilingüe base | No disponible en la información | Hugging Face |
| `jhu-clsp/mmBERT-base` (encoder) | No disponible en la información | No disponible | Encoder ModernBERT multilingüe | No disponible en la información | Hugging Face |

No se dispone en la información proporcionada de otros clasificadores de enrutamiento directamente comparables en parámetros, contexto y licencia.

## Limitaciones y advertencias

- Entrenado exclusivamente con datos sintéticos: aunque se verificó la ausencia de solapamiento con los splits de evaluación, el rendimiento en tráfico real puede diferir; la model card menciona una caída a 72,0% en un conjunto privado de 30 ítems para v4.
- Cobertura lingüística limitada a inglés, chino, francés y cambio de código ZH/EN/FR; otros idiomas no están soportados.
- Ventana de contexto de 1024 tokens: peticiones o contextos más largos deben truncarse, lo que puede perder información relevante para el enrutamiento.
- Es un clasificador, no un generador: no produce texto, razonamiento libre ni respuestas; su utilidad depende de un sistema externo que actúe sobre sus etiquetas.
- Las cabeceras `orchestration` y `schedule_intent` son solo consultivas y nunca deben usarse para habilitar delegación multiagente ni crear trabajos en segundo plano de forma automática.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de clasificación errónea en peticiones ambiguas o fuera de distribución; la calibración (ECE 0.0249 in-sample) ayuda a fijar umbrales, aunque la calibración es in-sample.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el encoder tienen sus propias licencias que deben verificarse por separado.
- El uso de metadatos de adjuntos se limita a tipo, nombre y MIME; el modelo no procesa el contenido de los archivos.

## Enlaces

- Hugging Face: https://huggingface.co/Waytrine/task-router
- Repositorio GitHub (código, datos y evaluación): https://github.com/Waytrine/task-router
- Caso de estudio: https://wyt.si/task-router/
- Referencia de API: https://wyt.si/task-router/api/
- Modelo base: https://huggingface.co/convaiinnovations/laya-multilingual
- Encoder: https://huggingface.co/jhu-clsp/mmBERT-base
- Framework Laya: https://github.com/NandhaKishorM/laya
- Aplicación PugPort: https://pugport.com
