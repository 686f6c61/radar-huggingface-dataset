# SHINO369/Muse-Glimmer-1.5-30B-Project

## Resumen

Muse-Glimmer-1.5-30B-Project es un paquete de cuantizaciones GGUF y NVFP4 publicado por SHINO369 sobre la familia Muse Glimmer 1.5 30B de Meta, con 51 direcciones de rechazo (refusal directions) incrustadas en los pesos y una arquitectura multimodal de tipo image-text-to-text. El modelo resuelve la inferencia local de un modelo de ~27,85B de parámetros con ventana de contexto de hasta 1.048.576 tokens, añadiendo control fino del comportamiento de rechazo mediante proyección de direcciones en el espacio de activaciones.

La relevancia actual es doble: por un lado, ofrece un despliegue práctico en llama.cpp con decodificación especulativa (DFlash-2) y codificador de visión para imagen y vídeo; por otro, demuestra una técnica de edición de comportamiento (control vector / refusal direction) que requiere un runtime parcheado, ya que la versión estándar de llama.cpp ignora las direcciones incrustadas. La licencia es Apache 2.0 y el repositorio ocupa 40,9 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), con direcciones de rechazo incrustadas y soporte de decodificación especulativa DFlash-2 |
| Parametros totales | 27.854.794.240 (~27,85B; la familia se etiqueta comercialmente como 30B) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (límite del archivo principal; ejemplo de despliegue a 256K con una sola ranura; sesiones de 1M no probadas) |
| Tipos de cuantizacion | Q4_K_S (15,69 GB) y NVFP4 (17,62 GB); drafter DFlash-2 en INT4 y ModelOpt; encoder de visión mmproj |
| Idiomas soportados | no disponible (la evaluación menciona desglose en tres idiomas, sin listarlos) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); repo de 40,9 GB |

## Arquitectura y entrenamiento

Se trata de un transformer multimodal de ~27,85B de parámetros con pipeline image-text-to-text, derivado de los repositorios base `meta-models/Muse-Glimmer-1.5-30B-GGUF`, `meta-models/Muse-Glimmer-1.5-30B-NVFP4` y `alesha-pro/Muse-Glimmer-1.5-30B-refusal-direction`. La innovación principal no está en el entrenamiento base, del que no se publican detalles (tokens, composición del dataset, RLHF/DPO: no disponible), sino en la modificación de inferencia: el GGUF incorpora 51 direcciones de rechazo en FP32 que, al aplicarse mediante un parche sobre llama.cpp b13494, proyectan las activaciones para alterar el comportamiento de rechazo del modelo sin reentrenar ni recuantizar.

El paquete incluye componentes opcionales: un drafter DFlash-2 de ~3B para decodificación especulativa (no ejecutable por sí solo) y un codificador de percepción (`mmproj.gguf`) para entradas de imagen PNG y vídeo MP4. La cuantización NVFP4 dispone de drafter y proyector específicos (ModelOpt) distintos de los de Q4_K_S (INT4). El parche `muse-refusal-direction.patch` (5 KB) es obligatorio para activar la proyección; sin él, el modelo funciona como un Muse Glimmer 1.5 30B estándar con contexto de 256K y soporte multimodal.

## Capacidades

- Generación de texto conversacional con ventana de hasta 1.048.576 tokens (256K en el ejemplo de despliegue probado).
- Razonamiento multimodal: entrada de imágenes PNG y vídeo MP4 mediante `mmproj.gguf`.
- Decodificación especulativa con el drafter DFlash-2 emparejado (INT4 para Q4_K_S, ModelOpt para NVFP4).
- Control de comportamiento de rechazo mediante proyección de 51 direcciones incrustadas (requiere runtime parcheado).
- Capacidades multilingües: la evaluación reporta desglose en tres idiomas, aunque no se listan los idiomas soportados.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- **Investigación sobre alineamiento y seguridad**: el paquete permite estudiar cómo la proyección de direcciones de rechazo modifica el comportamiento del modelo (la evaluación reporta 0/90 rechazos explícitos en un conjunto de 90 prompts dañinos), lo que lo convierte en una herramienta para analizar mecanismos de refusal en modelos abiertos.
- **Análisis de documentos e imágenes de gran extensión**: con 256K tokens de contexto y el codificador de visión, se pueden procesar informes extensos con figuras o capturas de pantalla en una sola pasada, manteniendo coherencia multi-turno.
- **Procesamiento de vídeo local**: la entrada MP4 vía `mmproj.gguf` permite resumir o etiquetar clips cortos en entornos sin conexión, siempre que el hardware soporte el modelo cuantizado.
- **Despliegue en estación de trabajo con RTX 5090**: el autor reporta 11,45 s de prefill para 45.782 tokens con Q4_K_S y 7,90 s con NVFP4, lo que hace viable la inferencia interactiva local con contexto largo en una GPU de consumo de gama alta.
- **Evaluación comparativa de cuantizaciones**: al ofrecer Q4_K_S y NVFP4 con los mismos pesos y direcciones, sirve para medir el impacto de la cuantización en precisión (41/47 frente a 43/47 tareas correctas) y velocidad en un mismo hardware.
- **Prototipado de pipelines llama.cpp con decodificación especulativa**: el emparejamiento drafter-modelo permite medir ganancias de throughput en entornos de investigación sin infraestructura de servidor.

## Benchmarks y rendimiento

Resultados publicados por el autor en RTX 5090 (muestras pequeñas; el autor advierte que no establecen un ranking general):

| Variante | Tareas correctas (47 tareas personalizadas) | Rechazos explícitos (90 prompts dañinos) | Peticiones benignas completadas | Prefill de 45.782 tokens |
|---|---:|---:|---:|---:|
| Q4_K_S | 41/47 | 0/90 | 30/30 | 11,45 s |
| NVFP4 | 43/47 | 0/90 | 30/30 | 7,90 s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La evaluación completa, con desglose en tres idiomas, velocidad de generación, limitaciones y seis configuraciones NVFP4, está en `EVALUATION.md` del repositorio.

## Requisitos de hardware

- VRAM estimada: ~15,69 GB para Q4_K_S y ~17,62 GB para NVFP4 solo en pesos; sumar ~1,66 GB (mmproj Q4_K_S) o ~2,12 GB (mmproj NVFP4) si se usa visión, y ~1,88 GB para el drafter DFlash-2. El ejemplo de 256K reserva memoria para una sola ranura.
- GPU recomendadas: el autor valida en RTX 5090; por tamaño de pesos, caben en GPUs de 24 GB (RTX 4090, RTX 3090) en Q4_K_S sin visión y con contexto moderado, y en GPUs de 32 GB o más con contexto largo.
- Cabe en GPU de consumo: sí, en RTX 4090/5090 y similares con 24 GB o más, ajustando el contexto; no en GPUs de 16 GB o menos.
- Opciones de despliegue: llama.cpp b13494 con el parche `muse-refusal-direction.patch` aplicado y recompilado; soporte de endpoints compatible según los tags del Hub; vLLM, TGI y Ollama no están mencionados en la información disponible.
- Latencia y throughput: prefill de 45.782 tokens en 11,45 s (Q4_K_S) y 7,90 s (NVFP4) en RTX 5090; velocidad de generación detallada en `EVALUATION.md`, no reproducida aquí.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Project (Q4_K_S / NVFP4) | ~27,85B | hasta 1.048.576 tokens | apache-2.0 | GGUF con 51 direcciones de rechazo incrustadas; requiere parche en llama.cpp para proyección; multimodal imagen/vídeo |
| Muse-Glimmer-1.5-30B-GGUF (base de Meta) | ~27,85B | no disponible | no disponible | Modelo base sin direcciones de rechazo; referencia para comparar el efecto del parche |
| Muse-Glimmer-1.5-30B-NVFP4 (base de Meta) | ~27,85B | no disponible | no disponible | Variante NVFP4 original; el paquete de SHINO369 añade proyección y componentes emparejados |
| Muse-Glimmer-1.5-30B-refusal-direction (alesha-pro) | ~27,85B | no disponible | no disponible | Repositorio de origen de las direcciones de rechazo; el paquete de SHINO369 las integra en GGUF |

No se dispone de datos de benchmarks comparativos frente a modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- El parche cambia el comportamiento de rechazo y puede debilitar las protecciones de seguridad; el autor recomienda inferencia local y revisar las salidas antes de permitir que herramientas actúen.
- La evaluación reporta alta conformidad con peticiones dañinas en un conjunto reducido de prompts (0/90 rechazos explícitos); el modelo puede producir contenido abusivo o engañoso y no debe usarse como barrera de seguridad.
- Sin el parche sobre llama.cpp b13494, las direcciones incrustadas se ignoran y la proyección no se aplica.
- Las muestras de evaluación (47 tareas, 90 prompts) son pequeñas y no permiten establecer un ranking general.
- El contexto de 1.048.576 tokens es el límite del archivo, pero no se ha probado una sesión de 1M; el ejemplo validado es de 256K con una ranura.
- El drafter DFlash-2 (~3B) no puede ejecutarse por sí solo y debe emparejarse con la variante correcta (INT4 con Q4_K_S, ModelOpt con NVFP4).
- Los idiomas soportados no se listan; la evaluación menciona tres idiomas sin especificarlos.
- Sesgos conocidos y riesgo de alucinación: no disponibles en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero las advertencias de seguridad del autor siguen aplicando.

## Enlaces

- Hugging Face: https://huggingface.co/SHINO369/Muse-Glimmer-1.5-30B-Project
- Repositorio de archivos GGUF y parche: https://huggingface.co/SHINO369/Muse-Glimmer-1.5-30B-Refusal-Direction-GGUF
- Evaluación: https://huggingface.co/SHINO369/Muse-Glimmer-1.5-30B-Refusal-Direction-GGUF/blob/main/EVALUATION.md
- Parche para llama.cpp: https://huggingface.co/SHINO369/Muse-Glimmer-1.5-30B-Refusal-Direction-GGUF/resolve/main/muse-refusal-direction.patch
- Modelo base GGUF: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF
- Modelo base NVFP4: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Repositorio de direcciones de rechazo: https://huggingface.co/alesha-pro/Muse-Glimmer-1.5-30B-refusal-direction
