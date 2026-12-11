# WeightLabs/Scaler-Inkling-2-Mini-LoRA

## Resumen

Scaler 0 es un adaptador LoRA sobre el modelo base Inkling-2-Mini, desarrollado por WeightLabs para mejorar la capacidad del modelo en "weight-space programming": leer los pesos de una red neuronal, inferir qué computan y escribir una edición que modifique su comportamiento de forma controlada. El adaptador se entrena a partir de episodios agénticos en los que el modelo opera sobre un espacio de trabajo con ficheros de pesos, escribe Python ejecutado en un sandbox, lee la salida y revisa su trabajo hasta guardar los pesos editados, que luego evalúa un grader automático.

El modelo se publica bajo licencia Apache 2.0 y se distribuye como adaptador PEFT (safetensors) que requiere cargar el base Inkling-2-Mini de Thinking Machines Lab. La relevancia actual reside en que aborda una tarea poco cubierta por los asistentes de código convencionales: manipulación directa de pesos (edición de circuitos, auditoría espectral de LoRA, compresión, saneamiento de troyanos), con evaluación sobre 252 tareas held-out del banco WeightSpaceGym.

El adaptador es pequeño (repo de 0.0 GB, LoRA de rango 16 sobre proyecciones de atención) y está pensado para integrarse en pipelines de interpretabilidad mecánica y edición de modelos, no como modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre modelo base multimodal Inkling-2-Mini; adaptador en proyecciones de atención q, k, v, relative position bias y o |
| Parametros totales | no disponible (adaptador LoRA de rango 16; el base no reporta cifra en la información) |
| Parametros activos | no disponible |
| Longitud de contexto | 8.192 tokens en la configuración de evaluación (contexto del base no especificado) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (adaptador); base bajo Apache 2.0 y Model Acceptable Use Policy de Thinking Machines |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA aplicado sobre las proyecciones de atención del base Inkling-2-Mini (q, k, v, relative position bias, o), con rango 16, alpha 32 y dropout 0.05. El entrenamiento se realizó con learning rate 5e-5, schedule coseno, 3 pasos de warmup, 2 épocas y 28 pasos totales, con batch efectivo de 8 secuencias empaquetadas de hasta 8.192 tokens, split de validación del 5% y semilla 42, sobre una única NVIDIA H200.

La innovación metodológica es el bucle de autoaprendizaje: se ejecutó Inkling-2-Mini sobre tareas de entrenamiento de WeightSpaceGym (semillas 0–25), se recogieron 400 episodios candidatos y se conservaron 204 que superaron el grader con puntuación ≥ 0.85, cubriendo 185 tareas distintas (26 de ellas con recuperación tras un error de código). El ajuste se hizo sobre todos los turnos del asistente de esos episodios, sin usar salidas de ningún otro modelo. El entrenamiento enseña al modelo el protocolo agéntico del sandbox: escribir código, ejecutarlo, leer la salida y revisar.

## Capacidades

- Programación en espacio de pesos: lectura e interpretación de ficheros de pesos de redes neuronales.
- Edición de circuitos y compilación de circuitos (`compile_and_prove`).
- Auditoría espectral y edición de adaptadores LoRA (`transformer_lora_edit`).
- Edición en forma cerrada de pesos (`closed_form_edit`).
- Costura y compresión de modelos (`stitch_and_compress`).
- Saneamiento de troyanos en pesos (`blind_trojan_sanitize`).
- Control de dinámicas (`dynamics_control`) y análisis de gauge (`gauge_forensics`).
- Ejecución de código Python en sandbox con lectura de salida y revisión iterativa (hasta 5 o 10 turnos).
- Comportamiento agéntico multi-turno con planificación implícita y corrección de errores.
- Generación de código Python para manipulación de tensores y pesos.

## Casos de uso

- Interpretabilidad mecánica: el modelo lee los pesos de una red y produce ediciones que aíslan circuitos, útil para investigación en mecanística y auditoría de modelos.
- Auditoría de adaptadores LoRA: analiza el espectro de un LoRA y detecta o corrige modificaciones no deseadas antes de desplegarlo en producción.
- Saneamiento de modelos: elimina comportamientos troyanos insertados en pesos (`blind_trojan_sanitize`), con puntuaciones de 0.801 a 5 turnos y 0.989 a 10 turnos.
- Compresión y fusión de modelos: combina o comprime pesos (`stitch_and_compress`) para reducir tamaño manteniendo comportamiento, con 0.701 a 10 turnos.
- Edición controlada de comportamiento: modifica un modelo para que responda de forma distinta en un dominio concreto sin reentrenar, mediante edición en forma cerrada.
- Automatización de pipelines de edición de modelos: integrado como agente que escribe y ejecuta scripts de manipulación de pesos en un sandbox, reduciendo el trabajo manual en laboratorios de investigación.
- Docencia y formación: entorno reproducible para enseñar manipulación de pesos y análisis de circuitos con grader automático.

## Benchmarks y rendimiento

Evaluación sobre 252 tareas held-out de WeightSpaceGym (semillas 6000–6011, disjuntas de las de entrenamiento), una episodio por tarea, temperatura 0.2, hasta 2.048 tokens por turno, contexto 8.192, reasoning effort `none`, semilla 42.

| Metrica | Inkling-2-Mini | Scaler 0 |
|---|---:|---:|
| Puntuación media en espacio de pesos, 5 turnos | 0.406 | 0.510 |
| Tareas resueltas (≥ 0.85), 5 turnos | 102 / 252 | 129 / 252 |
| Puntuación media en espacio de pesos, 10 turnos | 0.765 | 0.845 |
| Tareas resueltas (≥ 0.85), 10 turnos | 193 / 252 | 214 / 252 |

Ganancia pareada a 5 turnos: +0.103 (IC 95% +0.038 a +0.169); a 10 turnos: +0.081 (IC 95% +0.026 a +0.135).

| Familia de tarea | Base (5) | Scaler 0 (5) | Base (10) | Scaler 0 (10) |
|---|---:|---:|---:|---:|
| `compile_and_prove` | 0.639 | 0.861 | 0.944 | 1.000 |
| `transformer_lora_edit` | 0.361 | 0.556 | 0.556 | 0.833 |
| `closed_form_edit` | 0.490 | 0.577 | 0.896 | 0.932 |
| `stitch_and_compress` | 0.411 | 0.495 | 0.573 | 0.701 |
| `blind_trojan_sanitize` | 0.719 | 0.801 | 0.994 | 0.989 |
| `dynamics_control` | 0.111 | 0.167 | 0.611 | 0.682 |
| `gauge_forensics` | 0.111 | 0.111 | 0.778 | 0.778 |

Cada familia tiene 36 tareas. Las mayores ganancias a 5 turnos se dan en compilación de circuitos y auditoría espectral de LoRA; a 10 turnos, en auditoría espectral de LoRA.

## Requisitos de hardware

- El adaptador LoRA es pequeño (repo de 0.0 GB) y se suma a la VRAM del base Inkling-2-Mini, cuyo tamaño no está especificado en la información.
- Entrenamiento realizado en una NVIDIA H200; inferencia probablemente viable en GPU con suficiente VRAM para el base en bfloat16.
- VRAM estimada para inferencia: no disponible (depende del tamaño del base).
- GPU recomendadas: no disponible; el base se cargó con `device_map="cuda"` y `torch_dtype=torch.bfloat16`.
- Despliegue: transformers + peft (carga mediante `AutoModelForImageTextToText` y `PeftModel`); otras opciones (vLLM, llama.cpp, Ollama, TGI) no están documentadas para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de programación en espacio de pesos en la documentación proporcionada. La comparación relevante es contra el propio base:

| Modelo | Tipo | Contexto | Puntuación media (10 turnos) | Tareas resueltas (10 turnos) | Licencia |
|---|---|---:|---:|---:|---|
| Inkling-2-Mini (base) | Modelo completo | 8.192 (eval) | 0.765 | 193 / 252 | Apache 2.0 |
| Scaler 0 | LoRA sobre Inkling-2-Mini | 8.192 (eval) | 0.845 | 214 / 252 | Apache 2.0 |

## Limitaciones y advertencias

- El adaptador está especializado en una única tarea (weight-space programming) y no mejora capacidades generales del base.
- El entrenamiento usa solo 204 episodios propios del base sobre 185 tareas; el riesgo de sobreajuste al banco WeightSpaceGym es real.
- En `gauge_forensics` no hay mejora alguna (0.111 a 5 turnos, 0.778 a 10 turnos, idéntico al base).
- En `blind_trojan_sanitize` a 10 turnos el adaptador rinde ligeramente peor que el base (0.989 frente a 0.994).
- La evaluación se limita a 252 tareas held-out de un único banco; no hay datos de generalización a otros dominios de pesos.
- Riesgo de alucinación al interpretar pesos: el modelo puede generar ediciones plausibles pero incorrectas; el grader automático mitiga pero no elimina este riesgo.
- Idiomas soportados no documentados; la model card está en inglés y el entrenamiento se centra en código Python.
- Licencia Apache 2.0 para el adaptador, pero el uso del base queda sujeto a la Model Acceptable Use Policy de Thinking Machines Lab.
- Dependencia de una revisión concreta del base (`fcd43a4241eb71e9f56f5f4d4bb125438cc613d9`); cambios en el base pueden romper la compatibilidad del adaptador.
- Requiere sandbox para ejecutar código generado; desplegarlo sin aislamiento adecuado es un riesgo de seguridad.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/WeightLabs/Scaler-Inkling-2-Mini-LoRA
- Modelo base Inkling-2-Mini: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio Scaler 0 (harness de evaluación y protocolo de sandbox): https://github.com/WeightLabs/Scaler
- Dataset de episodios de entrenamiento: https://huggingface.co/datasets/WeightLabs/Scaler-Training-Episodes
- Dataset de tareas held-out: https://huggingface.co/datasets/WeightLabs/WeightSpaceGym-Heldout
- Dataset de evaluaciones: https://huggingface.co/datasets/WeightLabs/Scaler-Evals
- Política de uso aceptable del base: https://thinkingmachines.ai/model-acceptable-use-policy/
