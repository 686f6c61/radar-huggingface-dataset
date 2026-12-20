# rusty20080/OpenSeeker-Qwen4-35B-A3B-LoRA

## Resumen

OpenSeeker-Qwen4-35B-A3B-LoRA es un adaptador LoRA de ajuste fino supervisado (SFT) sobre el modelo base Qwen4-35B-A3B, publicado por el usuario rusty20080. El adaptador se entrena sobre trayectorias de agente de búsqueda del dataset OpenSeeker-v1-Data, con el objetivo de especializar al modelo en el uso de herramientas (tool calling) mediante el formato XML nativo de Qwen4 y con el modo de razonamiento desactivado. No es un fine-tune completo ni un agente de búsqueda validado en benchmarks, sino un adaptador ligero de comportamiento y estilo de llamada a herramientas.

El adaptador LoRA tiene rango 32 y alpha 32, con 28.508.160 parámetros entrenables (0,157 % del modelo cargado). Se aplica únicamente a las proyecciones de atención y a las proyecciones híbridas recurrentes (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `in_proj_qkv`, `in_proj_z`, `out_proj`), dejando congelados los expertos MoE, el router, los embeddings y la cabeza de salida. El entrenamiento se realizó con Unsloth sobre GGUF empaquetado `UD-Q4_K_XL`, en 2 épocas y 500 pasos de optimizador, con una ventana de contexto de 4.096 tokens.

El modelo es relevante como ejemplo de adaptación ligera de un modelo MoE grande para una tarea concreta de agentes de búsqueda, con un coste de entrenamiento reducido (unas 39 horas en una GPU de consumo AMD RX 9070 XT de 16 GB) y una huella de adaptador muy pequeña (76,9 MB en formato GGUF LoRA). Su licencia Apache-2.0 y su compatibilidad con llama.cpp lo hacen fácilmente desplegable, aunque su alcance funcional está limitado a la tarea de tool calling en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido (Qwen4-35B-A3B) con adaptador LoRA PEFT |
| Parametros totales | 35B (modelo base, según nomenclatura); adaptador: 28.508.160 entrenables (0,157 %) |
| Parametros activos | 3B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | 4.096 tokens (ventana de entrenamiento); contexto del modelo base: no disponible |
| Tipos de cuantizacion | GGUF `UD-Q4_K_XL` (base y merge), LoRA GGUF F16, safetensors PEFT |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT), GGUF (adaptador LoRA y modelo fusionado) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con arquitectura híbrida que combina atención con proyecciones recurrentes híbridas (`in_proj_qkv`, `in_proj_z`, `out_proj`). El adaptador LoRA se aplica solo a las proyecciones de atención y a las proyecciones híbridas recurrentes, con rango 32, alpha 32, dropout 0 y sin DoRA ni rsLoRA. Los expertos MoE, el router, los embeddings y la cabeza de salida permanecen congelados.

El entrenamiento se realizó con Unsloth sobre el shard empaquetado `UD-Q4_K_XL` del modelo base, con adaptadores en bf16. Los datos provienen de `PolarSeeker/OpenSeeker-v1-Data` (11.677 filas, 11.605 trayectorias utilizables), convertidos en 23.098 muestras segmentadas con turnos híbridos de asistente (primero/medio/último), hasta 16 mensajes de contexto, máximo 20 llamadas a herramientas, máximo 6.144 tokens estimados y respuestas de herramienta truncadas a 2.500 caracteres. Tras tokenizar a 4.096 tokens, se seleccionaron 2.000 muestras (1.600 correctas y 400 incorrectas) con semilla 3407. La pérdida se calcula solo sobre las respuestas del asistente (`train_on_responses_only`). Se entrenaron 2 épocas × 250 pasos = 500 pasos, con LR 2e-4 coseno, warmup del 5 %, batch 1 × grad-accum 8, bf16 y `adamw_8bit`. La pérdida final fue 0,4964 (media época 1: 0,6640; época 2: 0,5861). El delta de pesos fusionado es de aproximadamente 2,4e-4 RMS (~1,0 % del RMS del peso base), lo que confirma que es un adaptador ligero que ajusta hábitos de llamada a herramientas y estilo de respuesta, no el razonamiento general ni el conocimiento factual.

## Capacidades

- Generación de texto en inglés con formato conversacional.
- Llamada a herramientas (tool calling) en el formato XML nativo de Qwen4: `<tool_call><function=name><parameter=key>value</parameter></function></tool_call>`.
- Comportamiento de agente de búsqueda: las herramientas se pasan en el primer bloque de sistema de la plantilla de chat.
- Razonamiento con modo de pensamiento desactivado (thinking off) durante el entrenamiento.
- Soporte de trayectorias multi-turno con hasta 16 mensajes de contexto y hasta 20 llamadas a herramientas por muestra.
- Capacidades multilingües: solo inglés declarado.
- No se declaran capacidades de visión, audio ni matemáticas avanzadas en la información disponible.

## Casos de uso

- Agentes de búsqueda web automatizada: el adaptador ajusta al modelo para emitir llamadas a herramientas de búsqueda en formato XML nativo de Qwen4, con hasta 20 llamadas por trayectoria, lo que permite integrarlo en pipelines de recuperación de información multi-paso.
- Asistentes de atención al cliente con acceso a herramientas: el modelo puede gestionar conversaciones multi-turno (hasta 16 mensajes de contexto) y decidir cuándo invocar funciones externas como consultas a bases de datos o APIs de pedidos.
- Automatización de tareas de investigación: dado un conjunto de herramientas de búsqueda y extracción, el adaptador guía al modelo a encadenar llamadas y sintetizar respuestas, útil para generación de informes breves a partir de fuentes externas.
- Integración en pipelines de CI/CD para pruebas de agentes: el adaptador sirve como checkpoint de referencia para evaluar el comportamiento de tool calling de Qwen4 en entornos controlados, con scripts de evaluación incluidos en el repositorio.
- Despliegue en entornos con recursos limitados: al ser un adaptador LoRA de 76,9 MB en GGUF, puede cargarse sobre el modelo base cuantizado `UD-Q4_K_XL` en llama.cpp sin necesidad de reentrenar ni fusionar pesos.
- Experimentación académica con SFT ligero: el repositorio incluye curvas de pérdida, configuraciones de entrenamiento y scripts de conversión, lo que facilita reproducir el ajuste sobre otros datasets de trayectorias de agente.
- Evaluación comparativa de adaptadores: los ficheros de evaluación (`eval-200-ck500.json`, `eval-200-ck250.json`) permiten comparar el comportamiento del adaptador frente al modelo base en la primera llamada a herramienta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio incluye predicciones y comparativas para Bamboogle (base + ck500) y GAIA text-only, pero no se proporcionan cifras concretas en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base en `UD-Q4_K_XL` ocupa aproximadamente 33,2 GiB (según el tamaño del fichero GGUF fusionado), por lo que se requiere al menos 34-36 GB de VRAM para cargarlo completo en GPU.
- GPU recomendadas: A100 40GB/80GB, H100, o configuraciones multi-GPU; en consumer GPU no cabe el modelo completo en una sola tarjeta de 16 GB.
- Cabe en consumer GPU: no en una sola GPU de 16 GB; sería necesario repartir capas entre GPU y RAM del sistema (offloading) o usar cuantizaciones más agresivas no disponibles en la información.
- Opciones de despliegue: llama.cpp (adaptador LoRA GGUF y modelo fusionado GGUF), PEFT con Transformers (adaptador safetensors), vLLM y TGI no están confirmados en la información disponible.
- Latencia y throughput estimados: no disponible.
- Hardware de entrenamiento reportado: AMD Radeon RX 9070 XT 16 GB, Ryzen 9 5900X, 64 GB RAM, Windows, PyTorch 2.14.0+ROCm 10.2, ROCm 7.17, Unsloth 2026.12.9, Transformers 5.18.0; ~20,1 h época 1 y ~19,0 h época 2.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSeeker-Qwen4-35B-A3B-LoRA | 35B (3B activos) + LoRA 28,5M | 4.096 (entrenamiento) | Sin benchmarks publicados | Apache-2.0 | Hugging Face (13 descargas) |
| Qwen4-35B-A3B (base) | 35B (3B activos) | No disponible | No disponible en la información | No disponible en la información | Hugging Face (unsloth/Qwen4-35B-A3B-GGUF) |
| Alternativas de agentes de búsqueda open source | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con modelos similares de la misma categoría.

## Limitaciones y advertencias

- El adaptador es un ajuste ligero de comportamiento y tool calling, no un fine-tune completo; no mejora el razonamiento general ni el conocimiento factual del modelo base.
- No es un agente de búsqueda validado en benchmarks; el autor lo describe explícitamente como un adaptador de comportamiento/tool use.
- Solo soporta inglés; no se declaran capacidades multilingües.
- La ventana de entrenamiento es de 4.096 tokens, lo que limita el contexto efectivo en tareas de agente con muchos turnos.
- El modo de pensamiento (thinking) se desactivó durante el entrenamiento; el comportamiento con thinking activado no está documentado.
- El entrenamiento incluyó 400 trayectorias incorrectas de 2.000 (20 %), lo que puede introducir ruido en el estilo de llamada a herramientas.
- Los logs de `grad_norm` muestran `nan` en algunos pasos por un artefacto conocido de ROCm/bf16; se verificó que los adaptadores no contienen tensores NaN/Inf.
- Licencia Apache-2.0: permite uso comercial, pero el modelo base y el dataset tienen sus propias licencias (dataset MIT) que deben respetarse.
- Repositorio con solo 13 descargas y 0 likes; no hay evidencia de validación por la comunidad.
- El tamaño del repositorio es de 73,3 GB, lo que implica requisitos de almacenamiento considerables para descargar todos los artefactos.

## Enlaces

- Hugging Face: https://huggingface.co/rusty20080/OpenSeeker-Qwen4-35B-A3B-LoRA
- Modelo base: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Dataset: https://huggingface.co/datasets/PolarSeeker/OpenSeeker-v1-Data
- Paper (arXiv): 2603.15594
