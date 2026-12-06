# webbrain-one/webbrain-vl-2-450M

## Resumen

WebBrain VL 2 450M es un modelo de vision-lenguaje especializado en la comprension de interfaces de navegador, desarrollado por webbrain-one como parte de su agente de navegacion de codigo abierto WebBrain. Se trata de un ajuste fino supervisado (LoRA, posteriormente fusionado) sobre LiquidAI/LFM2.5-VL-450M, un modelo de 448,7 millones de parametros con arquitectura lfm2_vl. Su funcion concreta es convertir una captura de pantalla de un viewport de navegador en un formato de observacion estructurado en seis secciones que consume el planificador del agente.

El modelo aborda un problema muy especifico: la mayoria de los VLM de proposito general no describen con suficiente precision los elementos interactivos de una pagina web (estados de formulario, dialogos, indicadores de carga, CAPTCHAs, superposiciones). WebBrain VL 2 se entrena sobre 50.000 capturas unicas de navegador con etiquetas generadas por un modelo docente de mayor tamano, priorizando capacidades como OCR multilingue, formularios, autenticacion, tablas y calendarios.

Es relevante por su relacion rendimiento/tamano: con solo 450M de parametros alcanza 44/100 aprobaciones estrictas y un 76,24% de puntuacion media de rubrica en el benchmark interno de WebBrain (despliegue ONNX Q4/FP16), por encima de modelos de 0,8B, 1,6B y E4B en la misma prueba. Esta pensado como alternativa local y ligera cuando no hay disponible un VLM mayor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | lfm2_vl (vision-lenguaje, derivada de LiquidAI/LFM2.5-VL-450M) |
| Parametros totales | 448.718.848 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4 para el decodificador y FP16 para la vision en el paquete ONNX publicado; el checkpoint PyTorch se distribuye en BF16 |
| Idiomas soportados | no disponible (el dataset incluye OCR multilingue, sin listado de idiomas) |
| Licencia | lfm1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors (checkpoint Transformers fusionado) y adaptador LoRA en `adapter/`; existe un paquete ONNX/WebGPU separado |

## Arquitectura y entrenamiento

El modelo parte de LFM2.5-VL-450M, un VLM compacto de la familia lfm2_vl de LiquidAI que combina un codificador visual con un decodificador de lenguaje. El ajuste se realizo mediante LoRA supervisado (rango 16, alpha 32, dropout 0,05) sobre 46.879 filas de entrenamiento y 3.121 de validacion, con un unico epoch, batch efectivo de 16, learning rate 1e-4 con schedule coseno y 3% de warmup, en precision BF16 con gradient checkpointing sobre una unica RTX 4090 de 24 GB (pico de 23.272 MiB). El checkpoint seleccionado es el paso 2.929, con perdida de validacion de 0,324976 (frente a 0,326301 en el paso 2.500). El limite de tokens de imagen es de 256.

El corpus de entrenamiento son 50.000 capturas unicas de navegador, balanceadas entre 16.646 filas heredadas y capacidades especificas: OCR multilingue (8.000), formularios (4.500), autenticacion (2.500), modales y consentimiento (3.500), estados de carga (2.500), tablas (3.500), dashboards (2.500), calendarios (2.500), oclusion y contraste (1.500) y paginas generales (2.354). Las fuentes incluyen datos sinteticos propios (33.354 filas, CC-BY-4.0), HuggingFaceM4/WebSight (9.561), Farama-Foundation/miniwob-plusplus (4.592) y docling-project/screenparse (2.493). Las etiquetas provienen en su mayoria de qwen/qwen3.6-35b-a3b (49.634 respuestas aceptadas) y 366 de Qwen/Qwen3.6-35B-A3B-Q4_K_M; el autor advierte que las salidas del docente pueden contener errores de OCR o alucinaciones. Se verifico ausencia de solapamiento exacto o perceptual con el conjunto de evaluacion de 100 casos y ausencia de fuga entre train y validacion.

## Capacidades

- Descripcion estructurada de capturas de pantalla de navegador en un formato de observacion de seis secciones disenado para un planificador de automatizacion.
- Lectura de texto visible en la UI (OCR) con cobertura multilingue en el conjunto de entrenamiento.
- Deteccion de estado de formularios: campos, valores, validaciones y errores.
- Reconocimiento de dialogos, superficies de consentimiento, superposiciones y bloqueadores.
- Identificacion de indicadores de carga y estados transitorios de la pagina.
- Comprension de tablas, dashboards y calendarios.
- Deteccion de CAPTCHAs y elementos de autenticacion.
- Manejo de condiciones de oclusion y bajo contraste.
- Capacidad conversacional segun la etiqueta `conversational` del repositorio.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes multi-paso: no es un agente en si; actua como modulo de observacion dentro de un agente externo.
- Modo thinking, vision adicional o audio: no disponible.

## Casos de uso

- Automatizacion de navegador con agente planificador: el modelo recibe la captura del viewport y devuelve la observacion en seis secciones que el planificador de WebBrain usa para decidir la siguiente accion; su tamano permite ejecutarlo en local junto al agente.
- Rellenado y validacion de formularios web: detecta campos, valores actuales y mensajes de error, lo que permite a un pipeline comprobar si un formulario se envio correctamente antes de continuar.
- Monitorizacion de flujos de autenticacion: identifica pantallas de login, CAPTCHAs y avisos de sesion, adecuado para orquestadores que necesitan derivar a intervencion humana cuando aparece un bloqueo.
- Extraccion de datos de tablas y dashboards: al describir la estructura visible de tablas y paneles, sirve como paso previo a un OCR o parser especializado en pipelines de scraping controlado.
- Gestion de dialogos de consentimiento y modales: reconoce superficies de consentimiento y overlays que suelen romper automatizaciones, permitiendo al agente cerrarlos o aceptarlos de forma explicita.
- Fallback local en entornos sin GPU de gran capacidad: con cuantizacion Q4 y vision FP16 cabe en equipos modestos y puede sustituir a un VLM mayor cuando este no esta disponible o la latencia importa.
- Pruebas de regresion de UI: comparar la observacion generada antes y despues de un despliegue para detectar cambios inesperados en textos, estados de carga o elementos bloqueantes.

## Benchmarks y rendimiento

El autor publica un benchmark interno de 100 capturas con el mismo prompt de produccion de seis secciones. La fila de WebBrain corresponde al despliegue ONNX Q4/FP16, no al checkpoint PyTorch fusionado (que obtuvo 36/100 segun la model card).

| Modelo y runtime | Clase de parametros | Aprobaciones estrictas | Rubrica media |
|---|---:|---:|---:|
| Qwen 3.5 4B, MLX | 4B | 55/100 | 83,4% |
| WebBrain VL 2, ONNX Q4/FP16 | 450M | 44/100 | 76,2% |
| Gemma 4 E4B IT, MLX | E4B | 41/100 | 81,3% |
| Qwen 3.5 2B, MLX | 2B | 39/100 | 79,1% |
| Qwen 3.5 0.8B | 0,8B | 20/100 | 41,6% |
| LFM2.5-VL-1.6B, MLX | 1,6B | 12/100 | 44,4% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor omite la latencia porque las filas se midieron en maquinas, cuantizaciones y stacks de inferencia distintos.

## Requisitos de hardware

- VRAM estimada: el entrenamiento completo cupo en 24 GB (pico de 23.272 MiB) en BF16 con gradient checkpointing; la inferencia en BF16 de un modelo de 450M ronda 1 GB de pesos mas overhead de activaciones y del codificador visual.
- Cuantizacion Q4 para el decodificador y FP16 para la vision: el paquete ONNX/WebGPU esta pensado para ejecucion en navegador, sin VRAM dedicada.
- GPU recomendadas: RTX 4090 (usada para el ajuste), A100/H100 para lotes grandes; cualquier GPU consumer con 4-8 GB es suficiente para inferencia en BF16 o cuantizada.
- Cabe en GPU consumer: si, incluidas tarjetas de gama media y baja; el repo completo ocupa 0,9 GB.
- Opciones de despliegue: Transformers (libreria declarada), ONNX Runtime Web/WebGPU mediante el paquete `webbrain-vl-2-450M-onnx`, y stacks compatibles con el formato del modelo base (no se confirma soporte especifico de vLLM, llama.cpp, Ollama o TGI).
- Latencia y throughput: no disponibles (el autor no publica mediciones comparables).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmark WebBrain (estricto / rubrica) | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| WebBrain VL 2 450M | 448,7M | no disponible | 44/100 · 76,2% | lfm1.0 | Hugging Face (Transformers y ONNX) |
| LiquidAI LFM2.5-VL-450M | 450M | no disponible | no disponible | lfm1.0 | Hugging Face |
| LiquidAI LFM2.5-VL-1.6B | 1,6B | no disponible | 12/100 · 44,4% (MLX) | lfm1.0 | Hugging Face |
| Qwen 3.5 0.8B | 0,8B | no disponible | 20/100 · 41,6% | no disponible | Hugging Face |
| Qwen 3.5 2B | 2B | no disponible | 39/100 · 79,1% (MLX) | no disponible | Hugging Face |

La comparativa se limita al benchmark propio del autor; no hay datos publicos que permitan comparar en tareas generales de vision-lenguaje.

## Limitaciones y advertencias

- No es un sustituto general de un VLM de frontera: esta especializado en capturas de navegador y su formato de salida de seis secciones.
- Las etiquetas de entrenamiento proceden de un modelo docente y pueden contener errores de OCR y alucinaciones, que el modelo puede reproducir.
- Una observacion del modelo no autoriza a ejecutar acciones; no debe usarse para decisiones sobre contrasenas, pagos, identidad u otros ambitos de alto impacto.
- El rendimiento publicado corresponde al despliegue ONNX Q4/FP16; el checkpoint PyTorch fusionado obtuvo 36/100 en la misma suite, una diferencia notable que conviene tener en cuenta al elegir runtime.
- No se documentan sesgos conocidos, lista de idiomas soportados ni longitud de contexto.
- Licencia lfm1.0: es necesario revisar sus terminos antes de uso comercial, ya que se etiqueta como "other" en Hugging Face.
- El modelo depende de la calidad de la captura: oclusion, bajo contraste y resolucion afectan al reconocimiento.
- El conjunto de evaluacion es interno (100 casos) y el autor no publica latencia ni throughput comparables entre stacks.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/webbrain-one/webbrain-vl-2-450M
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-VL-450M
- Paquete ONNX/WebGPU: https://huggingface.co/webbrain-one/webbrain-vl-2-450M-onnx
- Dataset: https://huggingface.co/datasets/webbrain-one/webbrain-vl-2-450M-dataset
- Benchmark (imagenes, rubricas, runner y resultados): https://github.com/esokullu/webbrain/tree/main/test/vision
- Blog, comparativa de modelos de vision pequenos: https://webbrain.one/blog/tiny-vision-models-compared-ii/
- Blog, proceso de ajuste con capturas de navegador: https://webbrain.one/blog/fine-tuning-lfm25-vl-450m-for-browser-tasks/
- Sitio del proyecto: https://webbrain.one/
