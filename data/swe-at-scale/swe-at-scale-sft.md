# SWE-at-Scale/SWE-at-Scale-SFT

## Resumen

SWE-at-Scale-SFT es un ajuste fino supervisado (full SFT) del modelo Qwen3.5-9B de Alibaba, desarrollado por el equipo SWE-at-Scale. El modelo está especializado en reparación automática de software: se ha entrenado sobre 2.723 trayectorias exitosas de resolución de incidencias en 69 repositorios, extraídas del dataset SWE-at-Scale. El objetivo es mejorar la capacidad de un modelo de 9.400 millones de parámetros para actuar como agente de código dentro de un bucle de tipo SWE-bench, donde debe explorar un repositorio, localizar el fallo, aplicar un parche y validarlo.

La relevancia del modelo radica en su ganancia medible sobre el modelo base: en SWE-bench Verified pasa de 216 a 270 instancias resueltas sobre 500 (43,2% a 54,0% de Pass@1), una mejora de 54 instancias. El ajuste conserva la arquitectura multimodal image-text-to-text del Qwen3.5-9B original, con el codificador visual y el alineador congelados durante el entrenamiento, de modo que la capacidad de razonamiento sobre imágenes se mantiene intacta mientras se especializa la parte lingüística.

El modelo se distribuye en formato safetensors con la librería transformers y plantilla qwen3_5, y está pensado para servirse en BF16 con razonamiento activado (etiquetas think) y parseo de herramientas qwen3_coder. Su licencia no está declarada en la información disponible, lo que condiciona su uso comercial hasta que se aclare.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (qwen3_5) con codificador visual y alineador congelados |
| Parámetros totales | 9.409.813.744 |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en BF16; el repo ocupa 55,1 GB) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B, un transformer multimodal de tipo image-text-to-text con plantilla de conversación qwen3_5 que preserva el modo de razonamiento (etiquetas think). El ajuste se realizó con ms-swift 4.4.2 sobre FSDP2 en BF16 con atención SDPA y kernels Liger, manteniendo congelados el codificador visual y el alineador. La función de pérdida usa la plantilla qwen3_5 con pérdida default más ignore_empty_think, es decir, se ignoran los bloques de razonamiento vacíos.

El entrenamiento empleó ocho GPUs con ocho pasos de acumulación y una trayectoria por GPU, lo que da un batch global de 64. El optimizador fue AdamW con LR pico de 1e-5, warmup del 5%, decaimiento coseno, betas (0,9, 0,95), weight decay 0,1 y clipping de gradiente en 1. Se completaron tres épocas (129 actualizaciones) y se seleccionó el checkpoint del paso 86 (época 2) por tener la menor pérdida de validación retenida: 0,79119843 frente a 0,8059572 en el paso 43 y 0,7963717 en el paso 129. El conjunto de datos son 2.723 trayectorias de entrenamiento de 69 repositorios y 295 de validación de ocho repositorios disjuntos.

## Capacidades

- Reparación automática de software: localización de fallos, edición de código y generación de parches dentro de un repositorio real.
- Razonamiento multi-paso con modo thinking activado, necesario para tareas de agente de larga duración (hasta 250 pasos en la evaluación).
- Uso de herramientas (tool calling) mediante el parser qwen3_coder, integrable con agentes como mini-swe-agent.
- Comprensión de imágenes y texto (pipeline image-text-to-text), heredada del modelo base con codificador visual congelado.
- Generación de código en Python y otros lenguajes presentes en los repositorios de entrenamiento (web backend, ciencia de datos, herramientas de desarrollo).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Ejecución de tareas de validación y pruebas dentro del bucle del agente (interpretación de salidas de test, iteración sobre errores).

## Casos de uso

- Reparación de incidencias en producción: el modelo recibe el enunciado del bug y el repositorio, explora los ficheros relevantes y propone un parche; su entrenamiento sobre 2.723 trayectorias reales lo hace adecuado para triaje automático de issues en proyectos Python de tamaño medio.
- Agente de CI/CD para parcheo de dependencias: integrado en un pipeline, puede detectar fallos de test tras una actualización y generar el parche correctivo, con el modo thinking para razonar sobre trazas de error largas.
- Asistencia a equipos de ciencia de datos: es el dominio con mayor ganancia medida (+37 instancias resueltas en SWE-bench Verified), por lo que encaja en tareas de corrección de código numérico con SymPy, Matplotlib y librerías similares.
- Automatización de mantenimiento de repositorios open source: puede procesar issues etiquetadas como bug y generar pull requests candidatas, reduciendo el trabajo manual de triaje en proyectos con backlog elevado.
- Evaluación comparativa de agentes de código: sirve como modelo de referencia SFT para medir el efecto del ajuste supervisado frente al base en SWE-bench Verified y SWE-bench Pro, con protocolo de servicio BF16 y temperatura 0,6.
- Generación de parches con contexto visual: al conservar la entrada de imagen, puede usarse en escenarios donde el fallo se documenta con capturas de pantalla o diagramas de arquitectura además del texto del issue.
- Formación de agentes de resolución de incidencias: las trayectorias y checkpoints publicados permiten reproducir el entrenamiento y estudiar qué tipos de error (logic error, state corruption, improper validation) mejoran con SFT.

## Benchmarks y rendimiento

SWE-bench Verified (500 instancias, mini-swe-agent con límite de 250 pasos, BF16, temperatura 0,6, top_p 0,95, top_k 20, thinking activado):

| Modelo | Resueltas / total | Pass@1 | Neto vs base |
|---|---:|---:|---:|
| Qwen3.5-9B Base | 216 / 500 | 43,2% | — |
| SWE-at-Scale SFT (checkpoint-86) | 270 / 500 | 54,0% | +54 |

Desglose por dominio en SWE-bench Verified:

| Categoría | Instancias | Base resueltas (Pass@1) | SFT resueltas (Pass@1) | Neto |
|---|---:|---:|---:|---:|
| Web backend | 232 | 103 (44,4%) | 115 (49,6%) | +12 |
| Data science / scientific computing | 187 | 83 (44,4%) | 120 (64,2%) | +37 |
| Documentation / knowledge | 44 | 15 (34,1%) | 19 (43,2%) | +4 |
| Developer tools / testing | 29 | 10 (34,5%) | 15 (51,7%) | +5 |
| Language / runtime | 8 | 5 (62,5%) | 1 (12,5%) | -4 |

Desglose por tipo de error (las filas no suman porque 10 tareas tienen dos etiquetas):

| Categoría | Instancias | Base resueltas (Pass@1) | SFT resueltas (Pass@1) | Neto |
|---|---:|---:|---:|---:|
| Logic error | 368 | 154 (41,8%) | 204 (55,4%) | +50 |
| Type mismatch | 43 | 23 (53,5%) | 23 (53,5%) | 0 |
| State corruption | 34 | 13 (38,2%) | 17 (50,0%) | +4 |
| Lifecycle / serialization | 26 | 12 (46,2%) | 12 (46,2%) | 0 |
| Exception handling | 15 | 7 (46,7%) | 4 (26,7%) | -3 |
| Improper validation | 12 | 4 (33,3%) | 8 (66,7%) | +4 |
| Null reference | 4 | 3 (75,0%) | 4 (100,0%) | +1 |
| XSS injection | 3 | 2 (66,7%) | 2 (66,7%) | 0 |
| Off-by-one | 3 | 1 (33,3%) | 0 (0,0%) | -1 |
| Race condition | 1 | 0 (0,0%) | 0 (0,0%) | 0 |
| Resource leak | 1 | 0 (0,0%) | 0 (0,0%) | 0 |

SWE-bench Pro V2 — Python (237 instancias de ansible/ansible, internetarchive/openlibrary y qutebrowser/qutebrowser, resultados congelados el 2026-12-08):

| Modelo | Resueltas / total | Pass@1 | Neto vs base |
|---|---:|---:|---:|
| Qwen3.5-9B Base | 121 / 237 | 51,05% | — |
| SWE-at-Scale SFT (checkpoint-86) | no disponible (la model card se corta en este punto) | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 19-20 GB solo para pesos (9.409.813.744 parámetros × 2 bytes), más el coste de activaciones y caché KV; el repo completo ocupa 55,1 GB porque incluye múltiples checkpoints y artefactos.
- En cuantización de 8 bits: aproximadamente 9-10 GB de pesos; en 4 bits: aproximadamente 5-6 GB, aunque el autor no publica versiones cuantizadas.
- GPU recomendadas para BF16: A100 40/80 GB, H100 80 GB o L40S 48 GB; una RTX 4090 de 24 GB puede quedar justa en BF16 para contexto largo.
- GPU de consumo: cabe en RTX 3090/4090 (24 GB) en BF16 con contexto moderado, y en GPUs de 12-16 GB solo con cuantización de 8 o 4 bits.
- Despliegue: transformers con la plantilla qwen3_5 y parser qwen3_coder; el autor evaluó con mini-swe-agent y servicio BF16. No se documentan recetas para vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles. La evaluación usó límite de 250 pasos por instancia, lo que da una idea del coste por tarea en un bucle de agente.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | SWE-bench Verified (Pass@1) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| SWE-at-Scale-SFT (este modelo) | 9,41 B | no disponible | 54,0% (270/500) | no disponible | Hugging Face, safetensors |
| Qwen3.5-9B Base | 9,41 B (según este repo) | no disponible | 43,2% (216/500) | no disponible | Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card solo proporciona comparación directa contra el modelo base Qwen3.5-9B; no se han publicado comparativas con otros modelos de la misma categoría en la información disponible.

## Limitaciones y advertencias

- Licencia no declarada: no se puede confirmar el uso comercial ni las condiciones de redistribución; conviene contactar con el autor antes de desplegarlo en producción.
- Sesgo de dominio: el ajuste se concentra en 69 repositorios de entrenamiento y el rendimiento cae en la categoría language/runtime (de 5 a 1 instancias resueltas) y en exception handling (de 7 a 4), lo que sugiere sobreajuste a ciertos patrones.
- Riesgo de alucinación en parches: como todo modelo generativo, puede producir diffs sintácticamente válidos pero semánticamente incorrectos; la evaluación con tests es imprescindible antes de aplicar cualquier parche.
- Dependencia del andamiaje: los resultados se obtuvieron con mini-swe-agent, límite de 250 pasos y parseo qwen3_coder; otros agentes o plantillas pueden degradar el Pass@1.
- Protocolo de evaluación no idéntico: el propio autor advierte que las evaluaciones de base y SFT son separadas y no se ha establecido un protocolo de servicio idéntico, por lo que la comparación debe tomarse con cautela.
- Idiomas y contexto no documentados: no hay información sobre cobertura multilingüe ni longitud máxima de contexto, lo que limita la planificación de despliegues con repositorios grandes.
- Tamaño del repo (55,1 GB) y presencia de varias ramas (checkpoint-43, checkpoint-86, checkpoint-129): hay que seleccionar explícitamente la revisión correcta para evitar cargar pesos no deseados.
- Sin datos de benchmarks en SWE-bench Pro V2 para el modelo ajustado: la model card se interrumpe antes de dar el resultado, así que no se puede confirmar la mejora en ese conjunto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SWE-at-Scale/SWE-at-Scale-SFT
- Dataset de trayectorias: https://huggingface.co/datasets/SWE-at-Scale/SWE-at-Scale
- Dataset de entrenamiento citado: SWE-at-Scale/SWE-at-Scale-Trajectories
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Resultados del base en SWE-bench Verified: https://huggingface.co/datasets/SWE-Radar/Qwen3.5-9b-Verified-Eval
- Informe de comparación Verified: evaluation_artifacts/verified500_analysis.md (dentro del repo)
- JSON de comparación: evaluation_artifacts/verified500_comparison.json (dentro del repo)
- Informe oficial de grading: evaluation_artifacts/verified500_evaluation.json (dentro del repo)
- Resultados emparejados y datos agrupados: evaluation_artifacts/verified500-base-analysis-20261209/comparison.json (dentro del repo)
- CSV por instancia: evaluation_artifacts/verified500-base-analysis-20261209/matched_instances.csv (dentro del repo)
- Figuras (PNG, SVG, PDF): evaluation_artifacts/verified500-base-analysis-20261209/figures (dentro del repo)
- Curva de pérdida de entrenamiento: training_artifacts/training_loss.png (dentro del repo)
