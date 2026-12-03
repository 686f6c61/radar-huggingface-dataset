# vanch007/Inkling-2-Mini-Unbound-v3-oQ8e-mtp

## Resumen

Inkling-2-Mini-Unbound-v3-oQ8e-mtp es una cuantizacion mixta en formato MLX del modelo multimodal nokeepai/Inkling-2-Mini-Unbound v3, que a su vez deriva de thinkingmachines/Inkling-2-Mini. El modelo base es un transformer multimodal de 26.400 millones de parametros totales con 3.400 millones de parametros activos, organizado como un Mixture-of-Experts (MoE) con un bucle intermedio de tres pasadas. Esta version anade la capa "Prime" entrenada con RL sobre ablacion direccional, orientada a reducir el exceso de razonamiento y los bucles de razonamiento en tareas de codigo y depuracion, manteniendo vision y tool calling.

La publica el usuario vanch007 mediante oQ (oMLX v0.8.4) con calibracion imatrix oQe sobre 128 muestras de 512 tokens del dataset oqe_code_multilingual. El checkpoint resultante ocupa 18,8 GB y promedia 5,619 bits por peso en el modelo de lenguaje y el codificador visual (5,741 bits incluyendo el borrador DSpark). Es relevante porque permite ejecutar un modelo multimodal de 26B con vision y tool calling en hardware Apple Silicon de gama alta, con decodificacion especulativa integrada.

El modelo conserva la etiqueta "uncensored" y "abliterated" del upstream: los rechazos han sido eliminados y no se aplica filtrado de seguridad adicional, lo que condiciona su uso en produccion. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal con bucle intermedio de 3 pasadas (inkling2_loop) |
| Parametros totales | 26.388.646.400 (modelo de lenguaje) / 27.024B incluyendo vision y borrador |
| Parametros activos | 3.4B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: NVFP4 grupo 16, affine 8-bit grupo 64, MXFP8 grupo 32, BF16, FP32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), cuantizacion mixta oQ8e |

## Arquitectura y entrenamiento

El modelo base es un transformer con capas MoE y un bucle intermedio que se ejecuta tres veces, lo que da 26.400 millones de parametros totales con solo 3.400 millones activos por token. Incorpora un codificador visual de 0.318B parametros y un borrador de decodificacion especulativa DSpark (MTP) de otros 0.318B, empaquetado en `mtp.safetensors`. La variante Unbound v3 anade sobre la ablacion direccional un complemento "Prime" entrenado con RL para contener el sobre-razonamiento y los bucles de razonamiento en codigo y depuracion, sin degradar vision ni tool calling.

La cuantizacion oQ8e conserva los expertos enrutados de las capas 0 a 19 en su formato NVFP4 original y los de las capas 20 a 23 en MXFP8 original, sin perdida por recuantizacion, mientras que las proyecciones de atencion, embeddings y la cabeza de vocabulario pasan a affine 8-bit con calibracion imatrix oQe. El codificador visual y el borrador DSpark se mantienen en BF16, y los enrutadores y controladores del bucle en FP32. El resultado son 5.619 bits por peso efectivos en el modelo de lenguaje y el codificador visual, o 5.741 bits incluyendo el borrador.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo de razonamiento configurable (`reasoning_effort` bajo, medio, alto).
- Generacion y depuracion de codigo, con correccion de bucles de razonamiento gracias al complemento Prime.
- Vision multimodal: entrada image-text-to-text, descripcion de escenas y comprension de imagenes.
- Tool calling / function calling con salida JSON valida.
- Decodificacion especulativa mediante el borrador DSpark (MTP) integrado.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Sin filtrado de seguridad adicional (modelo abliterated/uncensored).

## Casos de uso

- Depuracion de codigo en local: el modelo resuelve bugs de Python de cierta complejidad (por ejemplo, un `TTLCache` con tres bugs) en unos 22 segundos con 807 tokens en un M3 Max, gracias al complemento Prime que evita bucles de razonamiento.
- Asistente de codigo con tool calling: integrable en pipelines que requieran llamadas a funciones con argumentos JSON validos, con latencias de ~1,6 s y 65,2 tok/s en hardware Apple Silicon.
- Analisis de imagenes en local: descripcion de escenas y comprension de imagenes de resolucion media (~1200x760) en unos 6 segundos, adecuado para prototipos de vision por computador sin conexion.
- Automatizacion de tareas de desarrollo en estaciones de trabajo Mac: al ejecutarse en MLX sobre Apple Silicon, permite flujos de agente local sin depender de la nube.
- Prototipado de agentes multi-paso: el modo de razonamiento configurable y el soporte de herramientas permiten construir agentes que planean y ejecutan llamadas encadenadas.
- Investigacion sobre alineacion y abliteration: al ser una variante sin rechazos, sirve para estudiar comportamiento de modelos sin filtrado y comparar con el upstream.
- Evaluacion de cuantizacion mixta: util para medir el impacto de oQ8e frente al modelo en BF16 en tareas de codigo y vision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card solo incluye verificaciones locales:

| Prueba | Resultado |
|---|---|
| Depuracion de `TTLCache` Python con 3 bugs (`reasoning_effort=high`, `max_tokens=2048`) | 22 s, 807 tokens (554 de razonamiento), resuelto limpiamente |
| Tool calling de funcion (`reasoning_effort=medium`) | ~1,6 s, 75 tokens (28 de razonamiento), 65,2 tok/s, JSON valido |
| Vision multimodal (PNG 1200x760 via `/v1/responses`) | ~6 s, 132 tokens (103 de razonamiento), descripcion precisa |

Hardware de las pruebas: Apple M3 Max 128 GB, oMLX 0.8.4 + Splash 1.7.3 + DFlash 2.

## Requisitos de hardware

- VRAM/almacenamiento: el repo ocupa 18,8 GB; el checkpoint completo pesa 19,394 GB (18,062 GiB). Se recomienda al menos 24 GB de memoria unificada o VRAM para cargar el modelo con margen.
- GPU recomendadas: Apple Silicon de gama alta (M3 Max 128 GB verificado); no se documenta soporte para GPU NVIDIA en esta version MLX.
- Cabe en consumer GPU: si, en equipos Apple Silicon con 24 GB o mas de memoria unificada; no esta pensado para GPU discretas NVIDIA por el formato MLX.
- Opciones de despliegue: oMLX 0.8.4+ (MLX nativo) o Splash 1.7.3 con incoai/Inkling-2-Mini-DFlash2; no se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput: 65,2 tok/s en tool calling y ~22 s para una depuracion de 807 tokens en M3 Max 128 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-Unbound-v3-oQ8e-mtp | 26,4B totales / 3,4B activos | no disponible | Apache 2.0 | MLX safetensors | Cuantizacion mixta, vision, MTP, sin filtrado |
| nokeepai/Inkling-2-Mini-Unbound (v3) | 26,4B totales / 3,4B activos | no disponible | Apache 2.0 | safetensors (BF16/NVFP4/MXFP8) | Modelo base sin cuantizar de esta ficha |
| thinkingmachines/Inkling-2-Mini | 26,4B totales / 3,4B activos | no disponible | Apache 2.0 | safetensors | Modelo original con filtrado de seguridad |

No se dispone de datos de benchmarks que permitan comparar el rendimiento numerico con alternativas de la misma categoria.

## Limitaciones y advertencias

- Modelo abliterated/uncensored: los rechazos han sido eliminados y no hay filtrado de seguridad adicional; no es adecuado para aplicaciones orientadas al usuario sin moderacion externa.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan mitigaciones especificas.
- Longitud de contexto e idiomas soportados no disponibles en la informacion proporcionada.
- Dependencia estricta de oMLX 0.8.4+ o Splash 1.7.3 con el borrador DFlash2; no funciona en otros runtimes sin conversion.
- Limitado a hardware Apple Silicon por el formato MLX.
- La cuantizacion mixta puede introducir degradacion frente al modelo en BF16, aunque la model card afirma que las capas de expertos se conservan sin perdida por recuantizacion.
- Uso comercial permitido por Apache 2.0, pero la ausencia de filtrado de seguridad traslada al desplegador toda la responsabilidad legal y etica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vanch007/Inkling-2-Mini-Unbound-v3-oQ8e-mtp
- Modelo base (Unbound v3): https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Borrador DFlash2: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- Repositorio oMLX / oQ: https://github.com/jundot/omlx
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
