# TheSlavvv/Qwen3.5-0.8B-MandarinAgent

## Resumen

Qwen3.5-0.8B-MandarinAgent es un ajuste fino mediante LoRA del modelo abliterado Huihui-Qwen3.5-0.8B-abliterated, publicado por el usuario TheSlavvv. El modelo parte de la arquitectura Qwen3.5 de 0,8B parámetros, un transformer decoder-only multimodal (pipeline image-text-to-text), y se ha especializado en uso agéntico de herramientas: generación de esquemas JSON para function calling, planificación multi-paso con verificación y rollback, recuperación de errores de herramientas y automatización de Windows 10/11 (PowerShell, servicios, registro, reglas de cortafuegos, winget, tareas programadas).

El proyecto se entrenó con 600 ejemplos sintéticos agénticos (150 de cada tipo: tool_call, plan, windows_tool_call y windows_plan), generados offline a partir de plantillas y filtrados por esquemas y compuertas de privacidad. Aunque el nombre incluye "MandarinAgent", el autor aclara explícitamente que se trata del nombre del proyecto y no de una capacidad en chino: el modelo es anglocéntrico y no se entrenó ni evaluó con datos en mandarín.

Su relevancia radica en que demuestra que un modelo de menos de mil millones de parámetros puede recibir un ajuste fino muy específico para tareas agénticas de sistema operativo, con resultados medibles (aunque modestos) en pruebas locales de HumanEval y tool calling, y con distribución en safetensors y GGUF bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only Qwen3.5 (base multimodal) |
| Parametros totales | 0,8B (según model card; recuento sin verificar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Según el modelo base (no especificada) |
| Tipos de cuantizacion | Q4_K_M (GGUF incluido en el repo); otras cuantizaciones GGUF derivables |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF (model-Q4_K_M.gguf) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen3.5 decoder-only transformer de 0,8B parámetros, con base multimodal (pipeline image-text-to-text). El ajuste fino se realizó con LoRA sobre todas las capas lineales con r=16, alpha=32, dropout 0,05, entrenando solo sobre tokens del asistente, con longitud máxima de 768 tokens, batch efectivo de 8, 2 épocas y tasa de aprendizaje 5e-5, en una única GPU de consumo. El adaptador se fusionó posteriormente en el checkpoint abliterado huihui-ai/Huihui-Qwen3.5-0.8B-abliterated, de modo que los pesos base originales no se modificaron directamente.

Los datos de entrenamiento consisten en 600 ejemplos sintéticos agénticos (150 por archivo: tool_call, plan, windows_tool_call, windows_plan), generados offline desde plantillas y verificados contra esquemas y compuertas de privacidad, sin datos personales, credenciales, rutas privadas ni dominios privados. El autor indica que el dataset no se ha publicado. La cabeza MTP no está incluida (mtp_num_hidden_layers=0), por lo que solo hay generación estándar, sin decodificación especulativa multi-token. El GGUF incluido es solo de texto (sin tensores de visión); para entradas de imagen hay que usar el checkpoint safetensors.

## Capacidades

- Generación de texto y razonamiento en inglés, con estilo de respuesta heredado del modelo abliterado (sin rechazos añadidos ni advertencias moralizantes).
- Tool calling y function calling con esquemas JSON válidos.
- Planificación multi-paso con verificación y rollback.
- Recuperación de errores de herramientas: permiso denegado, ruta inexistente, código de salida distinto de cero.
- Automatización de Windows 10/11: PowerShell, servicios, lecturas de registro, reglas de cortafuegos, winget, tareas programadas, solución de problemas de disco y actualizaciones.
- Capacidad multimodal (image-text-to-text) heredada del modelo base, pero solo en el checkpoint safetensors; el GGUF Q4_K_M es exclusivamente de texto.
- Capacidades multilingües limitadas al inglés; no entrenado ni evaluado en chino.
- No está ajustado para programación en Java, Rust o Luau; existe una variante separada de 2B (`Qwen3.5-2B-MandarinAgent`) orientada a código.

## Casos de uso

- Automatización de tareas administrativas en Windows: el modelo puede generar scripts de PowerShell y esquemas JSON para invocar cmdlets de servicios, registro o tareas programadas, con planes de verificación y rollback, lo que encaja con su entrenamiento específico en windows_tool_call y windows_plan.
- Agentes de diagnóstico y solución de problemas: dada una incidencia (disco lleno, actualización fallida, regla de cortafuegos), el modelo produce un plan multi-paso y llamadas a herramientas con manejo de errores (permiso denegado, ruta inexistente), aprovechando su entrenamiento en recuperación de fallos.
- Integración en pipelines de CI/CD para herramientas internas: al emitir esquemas JSON válidos, puede actuar como capa de selección de herramientas en un orquestador que valide el esquema antes de ejecutar la llamada.
- Asistente de operaciones con presupuesto de hardware muy reducido: con 0,8B parámetros y cuantización Q4_K_M, puede desplegarse en CPU o en GPU de consumo para agentes ligeros de automatización, donde un modelo mayor no sería viable.
- Prototipado rápido de agentes agénticos: útil como banco de pruebas para validar prompts, plantillas de chat y esquemas de herramientas antes de migrar a modelos mayores de la familia Qwen3.5.
- Generación de documentación operativa a partir de planes: el modelo puede redactar procedimientos paso a paso (por ejemplo, secuencias de winget o tareas programadas) en inglés, con el formato estructurado que aprendió durante el ajuste.
- Evaluación de técnicas de abliteración y ajuste LoRA: como derivado público de un modelo abliterado con LoRA fusionado, sirve para estudiar el efecto del ajuste agéntico sobre un modelo sin rechazos.

## Benchmarks y rendimiento

El autor publica comparativas locales ejecutadas con el mismo runtime llama.cpp y cuantización Q4_K_M. No son resultados de leaderboard, sino comprobaciones de cordura.

| Benchmark | Qwen3.5-0.8B | Huihui abliterated | MandarinAgent |
|---|---:|---:|---:|
| HumanEval pass@1 (40 tareas) | 10/40 | 10/40 | 13/40 |
| Tool-call válido / correcto (20) | 0/20 / 0/20 | 0/20 / 0/20 | 1/20 / 0/20 |
| Java compile pass (20) | 2/20 | 1/20 | 0/20 |
| Rust compile pass (20) | 2/20 | 0/20 | 1/20 |

HumanEval es un subconjunto de 40 tareas con ejecución de tests unitarios. Tool-call exige esquema válido e invocación coincidente. Java y Rust solo cuentan compilación, no corrección funcional. El autor advierte que las tasas de compilación en Java y Rust están por debajo del modelo base, porque el checkpoint está optimizado para formato agéntico y no para generación general en esos lenguajes. No se ejecutaron benchmarks estandarizados ni de leaderboard más allá de estas comprobaciones locales.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 0,8B parámetros y cuantización Q4_K_M el peso ronda el rango de menos de 1 GB, aunque el autor no publica cifras de VRAM.
- GPU recomendadas: no especificadas; el entrenamiento se realizó en una única GPU de consumo. Para inferencia, cualquier GPU de consumo moderna es suficiente en términos de tamaño, pero no hay datos publicados de rendimiento por modelo.
- Cabe en GPU de consumo: sí, por tamaño (0,8B parámetros); el autor no detalla modelos concretos.
- Opciones de despliegue: transformers (`AutoModelForImageTextToText`, con `use_kernels=False` obligatorio en Windows porque los kernels CUDA opcionales `fla` requieren Triton) y llama.cpp (`llama-cli` / `llama-server`, con `-ngl 99` para descargar capas a GPU o sin esa opción para CPU). El repo incluye `model-Q4_K_M.gguf` con tokenizador y plantilla de chat embebidos.
- Latencia y throughput estimados: no disponibles; el autor omite deliberadamente valores exactos de pasos, pérdida y tiempo de ejecución.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-MandarinAgent | 0,8B | Según base | Agéntico + Windows | Apache 2.0 | Hugging Face (safetensors + GGUF) |
| Qwen3.5-0.8B (base) | 0,8B | Según base | Generalista multimodal | Apache 2.0 | Hugging Face |
| Huihui-Qwen3.5-0.8B-abliterated | 0,8B | Según base | Base sin rechazos | Apache 2.0 (derivada) | Hugging Face |
| Qwen3.5-2B-MandarinAgent | 2B | Según base | Agéntico + código | Apache 2.0 | Hugging Face (variante del mismo autor) |

La comparativa se limita a la propia familia Qwen3.5 y sus derivados, ya que no se dispone de datos de benchmarks frente a modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos; el modelo hereda el comportamiento del checkpoint abliterado, que elimina rechazos y advertencias, lo que puede aumentar la probabilidad de respuestas inapropiadas o peligrosas en contextos no supervisados.
- Riesgo de alucinación: presente, como en cualquier modelo de 0,8B; los benchmarks locales muestran un rendimiento bajo en tool calling (1/20 válido, 0/20 correcto), por lo que no debe confiarse en la corrección de las llamadas sin validación externa.
- Limitaciones de contexto o idioma: solo inglés; el nombre "MandarinAgent" no implica capacidad en chino y el autor lo desmiente explícitamente. La longitud de contexto no está especificada y depende del modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero es un derivado modificado de Qwen y de un checkpoint abliterado; deben conservarse LICENSE y NOTICE.
- Caveats para producción: el dataset y el código de entrenamiento no son públicos; el GGUF incluido es solo de texto (sin visión); en Windows es obligatorio `use_kernels=False` con transformers; el modelo no está ajustado para Java, Rust ni Luau, y su rendimiento en compilación de esos lenguajes es inferior al base; los artefactos locales de entrenamiento y evaluación no forman parte de la release y no deben redistribuirse.

## Enlaces

- Hugging Face: https://huggingface.co/TheSlavvv/Qwen3.5-0.8B-MandarinAgent
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Checkpoint intermedio abliterado: https://huggingface.co/huihui-ai/Huihui-Qwen3.5-0.8B-abliterated
- Autor: https://huggingface.co/TheSlavvv
