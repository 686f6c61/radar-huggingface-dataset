# noahoksuz/tuk-cua-4B

## Resumen

tuk-cua-4B es un modelo de computer-use (agente GUI) de 4B parámetros desarrollado por el usuario de Hugging Face noahoksuz, obtenido mediante un fine-tuning LoRA (r64) sobre el modelo base Hcompany/Holo-3.1-4B y publicado como pesos fusionados en BF16. Su pipeline es image-text-to-text: recibe capturas de pantalla y una tarea en lenguaje natural, y devuelve acciones de ratón y teclado para operar un escritorio Ubuntu (Chrome, LibreOffice, GIMP, VS Code, Thunderbird, entre otras aplicaciones) sin terminal, sin árbol de accesibilidad y sin APIs.

El modelo destaca por su tamaño reducido (4B parámetros, pesos fusionados de ~9,1 GB) y por su rendimiento declarado en OSWorld-Verified: 59,1 ± 1,25 de media en tres ejecuciones completas (pico de 60,09), frente a los 50,1 del modelo base, y un 57,2% en las 334 tareas factibles del benchmark, igualando a su hermano de 9B. Además, aprende a rechazar tareas imposibles (83,3% de acierto, frente al 35,9% del base).

Su relevancia actual radica en que demuestra que un agente GUI competitivo puede ejecutarse en hardware modesto, con pesos abiertos bajo licencia Apache 2.0 y una receta de entrenamiento y evaluación completamente reproducible (generador de tareas, pipeline de datos, harness de OSWorld y scorer publicados en un repositorio de código).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (clase `Qwen3_5ForConditionalGeneration`, tag `qwen3_5`), derivada de Holo-3.1-4B; pesos fusionados en capa a capa desde un adaptador LoRA r64 en FP32 |
| Parametros totales | 4B (según el autor; recuento de parámetros sin verificar en el Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 32768 tokens en la configuración de servicio recomendada (`--max-model-len 32768`) |
| Tipos de cuantizacion | No disponible (se publican pesos BF16 fusionados; el adaptador LoRA ocupa ~244 MB) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint fusionado BF16, ~9,1 GB; repo de 9,6 GB); adaptador LoRA en `adapter/` |

## Arquitectura y entrenamiento

El modelo parte de Hcompany/Holo-3.1-4B, un modelo multimodal de la familia Qwen3.5 orientado a agentes GUI, y se obtiene mediante un adaptador LoRA de rango 64 que posteriormente se fusiona en FP32 capa a capa para producir un checkpoint BF16 autónomo. La entrada es una captura de pantalla más una instrucción; la salida son llamadas a herramientas GUI (`click_desktop`, `write_desktop`, `scroll_desktop`, `hotkey_desktop`, `drag_to_desktop`, `zoom_desktop`, `update_plan` y una herramienta `answer` que cierra el episodio) con coordenadas enteras sobre una rejilla [0, 1000] relativa a la captura.

El entrenamiento no utilizó ningún dato de OSWorld (ni tareas, ni estados, ni trayectorias): el autor publica el generador de tareas y el pipeline de datos en el repositorio de código. Según la model card, el ajuste mejora el porcentaje de tareas factibles resueltas (+6,0 puntos sobre el base), reduce las llamadas a herramienta inválidas al 0,11% en tres ejecuciones de OSWorld (frente al 3,44% del base en dev) y multiplica la capacidad de rechazar tareas imposibles (83,3% frente a 35,9%). El bucle de agente esperado es el de Holo: prompt de sistema y tarea, una observación (captura) por paso, conservando solo las últimas tres capturas en el historial (con expulsión por histéresis opcional `--max_images 3 --max_images_high 5`), `tool_choice="required"`, temperatura 0,8, top_p 0,95, top_k 20 y modo de razonamiento activado.

## Capacidades

- Automatización de escritorio GUI pura: clic, escritura, desplazamiento, arrastre y atajos de teclado sobre aplicaciones de Ubuntu (Chrome, LibreOffice, GIMP, VS Code, Thunderbird, etc.).
- Percepción visual de capturas de pantalla a resolución 1920x1080 (hasta 5 imágenes por prompt en la configuración de vLLM indicada).
- Tool calling / function calling en el formato de Holo, con herramientas específicas de GUI y coordenadas normalizadas en [0, 1000].
- Razonamiento multi-paso con modo de pensamiento (etiquetas think) y herramienta `update_plan` para planificación explícita.
- Detección de tareas imposibles: la herramienta `answer` con el texto `[TASK=INFEASIBLE]` declara la tarea irresoluble.
- Capacidad de zoom sobre la captura (`zoom_desktop`) para inspeccionar regiones pequeñas de la pantalla.
- Multilingüe: solo inglés declarado.
- Sin soporte de vídeo en la configuración recomendada (`"video": 0`).

## Casos de uso

- Automatización de tareas de ofimática en escritorio: el modelo puede abrir un documento en LibreOffice, aplicar formato (por ejemplo, poner en negrita un título) y guardarlo, operando únicamente con capturas y eventos de ratón/teclado, lo que permite automatizar flujos sin APIs de las aplicaciones.
- Agentes de QA end-to-end sobre aplicaciones de escritorio: integrado en un bucle de agente Holo, puede ejecutar guiones de prueba sobre Chrome, VS Code o GIMP y detectar regresiones visuales, con la ventaja de que solo requiere un entorno Ubuntu virtualizado y GPU de gama media.
- Asistente de accesibilidad y soporte remoto: dado que el modelo rechaza el 83,3% de tareas imposibles en lugar de agotar los 50 pasos, es adecuado para asistentes que deben reconocer cuándo una petición no es realizable en el escritorio actual.
- Automatización de flujos administrativos en máquinas sin terminal: al no depender de árbol de accesibilidad ni de APIs, encaja en entornos donde solo se dispone de píxeles (aplicaciones legacy, clientes de correo como Thunderbird, herramientas de escritorio sin integración programática).
- Investigación en agentes GUI con presupuesto reducido: sus 4B parámetros y pesos BF16 de ~9,1 GB permiten reproducir experimentos de OSWorld-Verified en una sola GPU, y el repositorio de código publica harness y scorer para comparaciones controladas.
- Servicio de agente vía API compatible con OpenAI: desplegado con vLLM (`--enable-auto-tool-choice --tool-call-parser qwen3_coder --reasoning-parser qwen3`), puede exponerse a aplicaciones cliente que envíen capturas y reciban acciones, con caché de prefijo habilitada para reducir latencia entre pasos.
- Generación de datos de trayectorias GUI: el modelo puede utilizarse para producir demostraciones sintéticas de interacción sobre aplicaciones, aprovechando su formato de herramientas y su capacidad de planificación con `update_plan`.

## Benchmarks y rendimiento

| Benchmark | tuk-cua-4B | Holo-3.1-4B (base) | tuk-cua-9B | GUI-Owl-1.5-4B |
|---|---|---|---|---|
| OSWorld-Verified (media de 3 ejecuciones) | 59,05 ± 1,25 (pico 60,09) | 50,1 | no disponible | no disponible |
| OSWorld-Verified, tareas factibles (334) | 57,2% | 51,2% | 57,2% | no disponible |
| Rechazo de tareas imposibles | 83,3% | 35,9% | no disponible | no disponible |
| Llamadas a herramienta inválidas | 0,11% (3 ejecuciones OSWorld) | 3,44% (dev) | no disponible | no disponible |
| OSWorld-Verified (GUI-only, ≤5B) | 59,1 | no disponible | no aplica | 48,2 |

Notas del autor: los comparadores no se re-ejecutaron en su harness y las ejecuciones aún no están verificadas por los mantenedores. Los resultados propios se midieron bajo el protocolo P con barras de error de desviación estándar sobre 3 ejecuciones; los de terceros son cifras reportadas por sus autores y no directamente comparables.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos BF16 fusionados ocupan ~9,1 GB, por lo que la inferencia en BF16 requiere aproximadamente 10-12 GB de VRAM considerando caché KV y el codificador multimodal; no se han publicado cifras oficiales de VRAM para cuantizaciones de este checkpoint.
- GPU recomendadas: el autor menciona explícitamente drivers R580-R590 y GPUs Blackwell/Hopper (por la nota sobre CUDA 13.2 y FlashAttention-2), lo que sugiere uso en A100, H100 o GPUs Blackwell; no se especifican modelos concretos de consumo.
- GPU de consumo: no hay datos publicados; por tamaño de pesos (~9,1 GB en BF16) encajaría en GPUs con 12-16 GB o más, pero no se confirma en la información disponible.
- Opciones de despliegue: vLLM (servidor compatible con OpenAI, con `--max-model-len 32768`, `--enable-prefix-caching`, `--enable-auto-tool-choice`, `--tool-call-parser qwen3_coder`, `--reasoning-parser qwen3` y límite multimodal `{"image": {"count": 5, "width": 1920, "height": 1080}, "video": 0}`). También se distribuye el adaptador LoRA (`adapter/`, ~244 MB) para cargarlo sobre el modelo base. No se mencionan llama.cpp, Ollama ni TGI.
- Nota de compatibilidad: con `vllm >= 0.35` y drivers NVIDIA `< 595.45.04` puede fallar el arranque con `cudaErrorUnsupportedPtxVersion`; el autor propone `--mm-encoder-attn-backend TORCH_SDPA --attention-backend FLASHINFER` (o `TRITON_ATTN`), fijar `vllm==0.34.0` (`cu130`) o actualizar el driver a `>= 595.45.04`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | OSWorld-Verified (GUI-only) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tuk-cua-4B | 4B | hasta 32768 tokens | 59,1 (media de 3 ejecuciones, protocolo P) | Apache 2.0 | Hugging Face (noahoksuz/tuk-cua-4B) |
| Holo-3.1-4B | 4B | no disponible | 50,1 | no disponible | Hugging Face (Hcompany/Holo-3.1-4B) |
| tuk-cua-9B | 9B | no disponible | 57,2% en tareas factibles | no disponible | Hugging Face (noahoksuz/tuk-cua-9B) |
| GUI-Owl-1.5-4B | 4B | no disponible | 48,2 (cifra reportada por sus autores) | no disponible | no disponible |

La comparación debe tomarse con cautela: según la model card, los comparadores no se re-ejecutaron en el harness del autor y los resultados propios no están verificados por los mantenedores.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no se han publicado evaluaciones específicas; el modelo opera sobre capturas, por lo que errores de percepción visual pueden traducirse en clics en coordenadas incorrectas.
- Limitaciones de idioma: solo inglés declarado; las instrucciones y el prompt de sistema están en inglés.
- Limitaciones de contexto: el bucle de agente conserva solo las últimas tres capturas en el historial (las anteriores se sustituyen por un marcador de texto), por lo que la memoria visual de pasos lejanos es limitada; la ventana de 32768 tokens es la configuración de servicio recomendada, no un límite verificado del modelo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Holo-3.1-4B tiene su propia licencia no especificada en la información disponible; conviene verificarla antes de uso comercial.
- Caveats de producción: los resultados de OSWorld no están verificados por los mantenedores; el recuento de parámetros no está verificado; el rendimiento se midió con un harness y protocolo propios del autor; la compatibilidad de vLLM depende de la versión y del driver NVIDIA; no se publican datos de latencia, throughput ni requisitos de VRAM por cuantización.
- Entrenamiento sin datos de OSWorld: el autor lo presenta como ventaja, pero implica que el modelo no ha visto trayectorias reales del benchmark y su generalización a otros entornos de escritorio no está evaluada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/noahoksuz/tuk-cua-4B
- Repositorio de código (generador de tareas, pipeline, entrenamiento, harness y scorer): https://github.com/NoahOksuz/tuk-cua
- Bucle de agente Holo para OSWorld: https://github.com/NoahOksuz/tuk-cua/tree/main/eval/osworld/holo
- Modelo base: https://huggingface.co/Hcompany/Holo-3.1-4B
- Hermano de 9B: https://huggingface.co/noahoksuz/tuk-cua-9B
