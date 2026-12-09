# sparklabuofu/MiniWebAgent

## Resumen

MiniWebAgent es un adaptador LoRA denominado "executor" dentro del sistema MiniWebAgent, desarrollado por el equipo de sparklabuofu (sparklabutah). Se construye sobre el modelo multimodal Qwen3.5-4B y se entrena para ejecutar habilidades web primitivas (rellenar un formulario, mover un slider, dibujar una firma, subir un fichero) en un navegador real. En la arquitectura del sistema, el Qwen3.5-4B sin entrenar actúa como planificador que descompone una tarea en instrucciones a nivel de primitiva y las delega a este ejecutor; los pasos de razonamiento que solo leen la página permanecen en el modelo base.

El adaptador resuelve el problema de que los modelos generalistas de 4B fallan en interacciones GUI específicas y de grano fino. Con el entrenamiento, el éxito en tareas de una sola primitiva sobre sitios no vistos pasa del 55,3 % al 80,3 %, y el sistema completo (planificador sin entrenar más este ejecutor) alcanza un 58,1 % en las 62 tareas humanas de los 13 sitios reservados del benchmark MiniWeb.

Es relevante porque demuestra que un adaptador de rango 64 sobre un modelo de 4B, entrenado con unas 27.646 muestras sintéticas y en unas 5,5 horas en 4 GPU, puede superar a agentes únicos sin entrenar en WebArena-Lite, WebVoyager y Online-Mind2Web. La licencia Apache 2.0 facilita su reutilización comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 64, alpha 128, dropout 0,05) sobre transformer multimodal Qwen3.5-4B; se adaptan proyecciones de atención (capas de atención completa) y proyecciones MLP (todas las capas); sin tocar el vision tower |
| Parametros totales | 4B (modelo base); adaptador LoRA de rango 64, tamaño del repo 2,7 GB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3.5-4B) |
| Tipos de cuantizacion | no disponible (el adaptador se sirve en safetensors; el base admite las cuantizaciones habituales de vLLM) |
| Idiomas soportados | inglés en las instrucciones de entrenamiento; multilingüe heredado del base (no verificado) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); despliegue vía PEFT o vLLM con soporte LoRA |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.5-4B, un transformer multimodal que recibe el prompt de agente de browser-use (system prompt, tarea, memoria del agente, elementos interactivos indexados y captura de pantalla) y responde con su memoria actualizada y una única acción. El modo thinking está desactivado: la plantilla de chat renderiza un bloque de etiquetas think vacío.

El entrenamiento usa 27.646 pasos de MiniWebGen de la tabla `training_steps` (filas con `is_target` y sin `validation`): 3.128 trayectorias verificadas de una sola primitiva sobre 52 sitios de entrenamiento, 857 cadenas de dos trayectorias y 629 trayectorias con un error inyectado y corregido, reproducidas a través del arnés del agente con el modelo base escribiendo la memoria de cada paso. La receta es LoRA de rango 64 (alpha 128, dropout 0,05) sobre proyecciones de atención y MLP, una época, AdamW, learning rate 1e-4 con 3 % de warmup y decaimiento coseno, 8 pasos por actualización del optimizador, entropía cruzada sobre todo el objetivo (memoria y acción), 4 GPU y unas 5,5 horas. Los ficheros `training_meta.json` y `train_log.jsonl` recogen la configuración y la curva de pérdida.

## Capacidades

- Ejecución de primitivas web: rellenar formularios, ajustar sliders, dibujar firmas, subir ficheros, arrastrar elementos, seleccionar opciones y otras interacciones GUI.
- Comprensión de capturas de pantalla junto con el DOM indexado (pipeline image-text-to-text).
- Generación de memoria del agente y de una acción por paso, en el formato exacto del prompt de browser-use.
- Encadenamiento de dos trayectorias (cadenas de dos pasos) y recuperación de errores inyectados.
- Integración como ejecutor subordinado a un planificador (Qwen3.5-4B sin entrenar) que descompone tareas complejas.
- Soporte de tool calling: no disponible de forma explícita; la interfaz es la del arnés browser-use.
- Capacidades multilingües: no verificadas; entrenado con instrucciones en inglés.
- Modo thinking: desactivado por diseño.

## Casos de uso

- Automatización de formularios web: el ejecutor rellena campos, selecciona desplegables y envía formularios en portales internos o de terceros, aprovechando su entrenamiento específico en la primitiva de entrada de datos.
- Pruebas de regresión de UI: integrado en pipelines de CI/CD, recorre flujos de la aplicación (rellenar, arrastrar, subir) y verifica que las interacciones funcionan tras cada despliegue.
- Rellenado de trámites administrativos: combinado con el planificador, descompone una solicitud en pasos (subir documento, firmar, confirmar) y ejecuta cada primitiva en el navegador.
- Asistentes de accesibilidad: traduce instrucciones en lenguaje natural a acciones concretas sobre la página (mover un slider, marcar una casilla) para usuarios con dificultades motoras.
- Extracción de datos tras autenticación: navega, rellena credenciales y consultas, y deja la lectura y el razonamiento al modelo base, que conserva la capacidad de interpretar la página.
- Automatización de tareas repetitivas en back-office: carga masiva de ficheros, ajuste de parámetros en paneles de administración y firma de documentos, con bajo coste de inferencia al ser un modelo de 4B.
- Evaluación de agentes web: sirve como ejecutor de referencia en experimentos de investigación sobre planificación y ejecución desacopladas.

## Benchmarks y rendimiento

Éxito de tarea (%) según la Tabla 3 del paper, con el planificador sin entrenar salvo donde se indica:

| Configuracion | MiniWeb held-out | WebArena-Lite | WebVoyager | Online-Mind2Web |
|---|---|---|---|---|
| Agente único sin entrenar | 38,7 | 27,1 | 45,5 | 17,9 |
| Planificador sin entrenar + ejecutor sin entrenar | 45,2 | 30,7 | 59,9 | 21,8 |
| MiniWebAgent (planificador sin entrenar + este ejecutor) | 58,1 | 36,4 | 65,5 | 33,9 |

En las 103 tareas generadas de una sola primitiva sobre sitios reservados, el modelo entrenado como agente único pasa del 55,3 % al 80,3 %, con mejoras en todas las familias de habilidades. Como agente único en tareas completas rinde un 39,2 % (frente al 38,7 % sin entrenar), por lo que necesita al planificador.

Resultados de los checkpoints de ablación (con planificador sin entrenar, salvo `no_done`):

| Checkpoint | Éxito en tareas reservadas |
|---|---|
| Executor principal (raíz) | 58,1 |
| `ablations/task_centric` | 47,8 |
| `ablations/specialists/*` | 52,7 |
| `ablations/no_done` (agente único) | 34,4 |

## Requisitos de hardware

- VRAM estimada: el adaptador se sirve junto al base Qwen3.5-4B; en precisión bf16 el base ocupa en torno a 8 GB, más el overhead del adaptador LoRA y del servidor vLLM (no se publica cifra exacta).
- GPU recomendadas: el entrenamiento se realizó en 4 GPU (modelo no especificado); para inferencia, una GPU con 16-24 GB es suficiente en bf16, y una RTX 4090 (24 GB) o A100/H100 son adecuadas para servir con vLLM.
- Cabe en GPU de consumo: sí, en tarjetas de 16 GB o más con cuantización, o en 24 GB en bf16.
- Despliegue: vLLM con soporte LoRA (`MAX_LORA_RANK=64`, `LORA_MODULES=pooled_v4=...`), o PEFT directamente con `PeftModel.from_pretrained`. El script `serve.sh` del repositorio automatiza el despliegue.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniWebAgent (este) | 4B + LoRA r64 | no disponible | Ejecutor de primitivas web sobre browser-use | Apache 2.0 | Hugging Face, 41 descargas |
| Qwen3.5-4B base | 4B | no disponible | Modelo multimodal generalista | Apache 2.0 | Hugging Face |
| `ablations/task_centric` (mismo repo) | 4B + LoRA r64 | no disponible | Entrenado con trayectorias centradas en tarea (pipeline InSTA) | Apache 2.0 | Hugging Face |
| `ablations/specialists/*` (mismo repo) | 4B + LoRA r64 | no disponible | Especialistas por familia de habilidades | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de otros adaptadores comparables de terceros en la información proporcionada.

## Limitaciones y advertencias

- Entrenado solo con sitios sintéticos de MiniWeb e instrucciones en inglés; el rendimiento fuera de ese dominio no está verificado más allá de los tres benchmarks citados.
- Entrenado mayoritariamente con primitivas únicas: en tareas completas depende del planificador para la estructura y tiende a detenerse antes de alcanzar las habilidades aprendidas (39,2 % como agente único).
- El modo thinking está desactivado; no se aprovechan las capacidades de razonamiento extendido del base.
- Riesgo de alucinación en la generación de memoria y acciones cuando la página difiere del formato de entrenamiento.
- Sesgos: no documentados en la información disponible; hereda los del modelo base Qwen3.5-4B.
- Licencia Apache 2.0, permisiva para uso comercial, pero sujeta a las condiciones del modelo base.
- Requiere el prompt exacto de browser-use (system prompt, tarea, memoria, elementos indexados y captura) para funcionar como se espera; un prompt distinto degrada el rendimiento.
- El repositorio incluye checkpoints de ablación que no deben confundirse con el ejecutor principal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sparklabuofu/MiniWebAgent
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset MiniWeb: https://huggingface.co/datasets/sparklabuofu/MiniWeb
- Código, benchmark y setup: https://github.com/sparklabutah/MiniWeb
- Arnés browser-use: https://github.com/browser-use/browser-use
