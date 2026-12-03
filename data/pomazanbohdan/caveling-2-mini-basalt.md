# pomazanbohdan/caveling-2-mini-Basalt

## Resumen

Caveling-2-Mini-Basalt es una conversión al formato propietario Basalt del modelo Caveling-2-Mini, un fine-tune de razonamiento conciso desarrollado por caveman-so sobre Inkling-2-Mini de Thinking Machines. El modelo original es un transformer con arquitectura MoE (mixture of experts) de 26.400 millones de parametros totales y 3.400 millones de parametros activos, con una ventana de contexto de hasta 1.048.576 tokens y capacidad multimodal texto-imagen.

El artefacto publicado por pomazanbohdan no es un modelo nuevo ni un reentrenamiento, sino un empaquetado autocontenido (pesos, encoder de vision, tokenizer, plantilla de chat y drafter DSpark) optimizado para el motor de inferencia local Basalt, que corre sobre GPUs NVIDIA Blackwell (sm_120) con API compatible con OpenAI y Anthropic. El archivo único ocupa 19,6 GB en el repositorio y emplea cuantizaciones NVFP4 y MXFP8 heredadas del checkpoint original, junto con Q8_0, BF16 y F32 para distintas partes de la red.

Su relevancia es practica: permite ejecutar un MoE de 26B con contexto de hasta 1M tokens en una sola GPU Blackwell de consumo (el autor reporta pruebas en una RTX 5090 Laptop de 24 GB), con decodificacion especulativa activada por defecto y soporte de vision dinamica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con encoder de vision y drafter especulativo DSpark |
| Parametros totales | 26.400 millones (26.4B) |
| Parametros activos | 3.400 millones (3.4B) |
| Longitud de contexto | Hasta 1.048.576 tokens (configurable via `--max-context`) |
| Tipos de cuantizacion | NVFP4 (expertos capas 0-19), MXFP8 (expertos capas 20-23), Q8_0 (attention, gate, output, convoluciones k/v), BF16 (output head, embeddings, vision encoder, drafter), F32 (norms, router, biases, taps de convolucion) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` (formato propietario del motor Basalt); no se publican safetensors ni GGUF en este repositorio |

## Arquitectura y entrenamiento

El modelo subyacente, Inkling-2-Mini, es un transformer MoE de 26.4B parametros totales con 3.4B activos por token. La capa de expertos enrutados se organiza en 128 expertos por capa con top-8 enrutamiento en las capas 0-19, mientras que las capas 20-23 usan un esquema de cuantizacion distinto (MXFP8). El modelo incorpora ademas un encoder de vision que procesa imagenes a su tamano nativo con un token por celda de 40x40 pixeles, y un drafter especulativo llamado DSpark que propone tokens que luego se verifican contra el modelo principal.

Caveling-2-Mini es un fine-tune de razonamiento conciso sobre Inkling-2-Mini, orientado a reducir la verbosidad del razonamiento. La model card de esta conversion no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO; esa informacion corresponderia a la model card del checkpoint base, no incluida aqui. La innovacion tecnica mas destacable del empaquetado es el offloading selectivo de expertos: cuando el contexto solicitado no cabe junto a todos los expertos en VRAM, los expertos menos enrutados se mueven a RAM del sistema y vuelven a la GPU segun se libera cache.

## Capacidades

- Generacion de texto y razonamiento con niveles de esfuerzo configurables a traves de la plantilla de chat.
- Razonamiento conciso (fine-tune especifico para reducir cadenas de pensamiento largas).
- Vision: procesamiento de imagenes con `--vision dynamic`, codificadas dentro del motor, a resolucion nativa.
- Tool calling / function calling expuesto a traves del servidor compatible con OpenAI y Anthropic.
- Modo thinking con niveles de esfuerzo de razonamiento definidos en la plantilla de chat.
- Decodificacion especulativa con DSpark activada por defecto (desactivable con `--spec 1`), con verificacion de tokens para preservar la salida del modelo.
- Contexto largo de hasta 1.048.576 tokens, con cache KV en FP8 opcional (`--kv fp8`) o INT8.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos: con hasta 1M tokens de contexto, el modelo puede ingerir libros tecnicos, expedientes o bases de codigo completas en una sola pasada sin fragmentacion, lo que resulta adecuado para resumen y extraccion de informacion sobre corpus largos.
- Asistente de codigo en local: el soporte de tool calling y la API compatible con OpenAI permiten integrarlo en entornos de desarrollo sin enviar codigo a servicios externos, con un MoE de solo 3.4B activos que mantiene el coste computacional por token bajo.
- Procesamiento de documentos escaneados: la vision dinamica lee imagenes a su tamano nativo (un token por celda de 40x40 px), lo que sirve para extraer texto y estructura de facturas, formularios o capturas de pantalla.
- Despliegue en estacion de trabajo con GPU Blackwell: al caber en una RTX 5090 Laptop de 24 GB con todos los expertos en la tarjeta (17.0 GiB de pesos, 16.0 GiB en GPU y 1.0 GiB en RAM), es viable como asistente personal permanente en un portatil de gama alta.
- Razonamiento conciso en produccion: el fine-tune reduce la verbosidad del razonamiento, lo que abarata la generacion en escenarios donde la latencia y el coste por respuesta importan, como clasificacion o extraccion estructurada.
- Sustitucion de API en pipelines existentes: al exponer endpoints `/v1/chat/completions` y `/v1/messages`, se puede apuntar codigo escrito para OpenAI o Anthropic contra el servidor local sin reescribir la capa de integracion.
- Contextos largos con memoria limitada: el offloading selectivo de expertos a RAM permite atender peticiones de contexto muy largo en GPUs con VRAM ajustada, aceptando el coste de transferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otros). La model card unicamente aporta mediciones de inferencia del autor:

| Metrica | Valor | Condiciones |
|---|---|---|
| Decodificacion | ~100-190 tok/s | RTX 5090 Laptop 24 GB, 100 W, todos los expertos en GPU, max-context 131072, kv int8, DSpark activo |
| Procesamiento de prompt visual | ~7.7K tokens sin pausa apreciable | Mismas condiciones |
| Carga del paquete | ~34 s | Mismas condiciones |
| Peso en VRAM | 17.0 GiB (16.0 GiB GPU + 1.0 GiB RAM) | Mismas condiciones |

## Requisitos de hardware

- GPU: exclusivamente NVIDIA Blackwell (sm_120), segun la model card del motor Basalt. No hay soporte declarado para arquitecturas anteriores (Ampere, Hopper) ni para AMD.
- VRAM estimada: 16.0 GiB en GPU con todos los expertos en la tarjeta y contexto de 131K; el total de pesos es 17.0 GiB, con 1.0 GiB en RAM. Con contextos mayores, parte de los expertos se descargan a RAM del sistema.
- Cabe en GPU de consumo: si, el autor lo prueba en una RTX 5090 Laptop de 24 GB a 100 W. Se requiere una GPU Blackwell con al menos 16 GiB de VRAM para el escenario medido.
- Opciones de despliegue: unicamente el motor Basalt (version 0.6.0), que expone API compatible con OpenAI y Anthropic. No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI, dado el formato propietario `.basalt`.
- Latencia y throughput: ~100-190 tok/s en decodificacion de un solo stream en las condiciones medidas; el procesamiento de prompts visuales de ~7.7K tokens no mostro pausas apreciables.
- Conversion: el repositorio incluye instrucciones para reconstruir el archivo desde el checkpoint Hugging Face con `tools/convert/convert.py` de Basalt v0.6.0.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato / motor |
|---|---|---|---|---|---|
| Caveling-2-Mini-Basalt | 26.4B (MoE) | 3.4B | 1.048.576 | Apache-2.0 | `.basalt` / Basalt (solo Blackwell) |
| caveling-2-mini (checkpoint base) | 26.4B (MoE) | 3.4B | 1.048.576 | Apache-2.0 | Pesos Hugging Face (formato no detallado aqui) |
| Inkling-2-Mini (modelo origen) | 26.4B (MoE) | 3.4B | 1.048.576 | No disponible en la informacion | Pesos Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada, por lo que la comparativa se limita a parametros, contexto, licencia y disponibilidad. No se han identificado en la informacion otras alternativas de la misma categoria con las que contrastar.

## Limitaciones y advertencias

- Dependencia de hardware: el motor Basalt solo soporta GPUs NVIDIA Blackwell (sm_120); el modelo no es ejecutable en Ampere, Hopper, AMD ni CPU con las herramientas publicadas.
- Formato cerrado: los pesos estan en formato `.basalt`, no en safetensors ni GGUF, lo que impide usarlos con vLLM, llama.cpp, Ollama o TGI y limita la portabilidad.
- Idiomas: no se especifica la cobertura linguistica del modelo; no hay garantias declaradas sobre calidad en castellano u otros idiomas distintos del ingles.
- Riesgo de alucinacion: no se documenta ningun mecanismo de mitigacion especifico; como todo LLM generativo, puede producir contenido factualmente incorrecto, especialmente en contextos muy largos donde la recuperacion de informacion es mas fragil.
- Sesgos: no se documentan evaluaciones de sesgo ni de seguridad en la informacion disponible.
- Razonamiento conciso: el fine-tune reduce la verbosidad, lo que puede traducirse en menor profundidad de razonamiento en tareas que requieren cadenas de pensamiento largas; conviene validar en tareas complejas antes de desplegarlo.
- Offloading a RAM: cuando el contexto excede la VRAM disponible, los expertos menos usados se mueven a RAM, lo que introduce latencia adicional dependiente del ancho de banda del sistema.
- Vision: el esquema de un token por celda de 40x40 px puede perder detalle en imagenes con texto pequeno o diagramas densos.
- Licencia: Apache-2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; la responsabilidad de validacion en produccion recae en el integrador.
- Madurez: el repositorio tiene 1 like y 1775 descargas en la fecha de consulta, lo que sugiere una adopcion todavia limitada y poca validacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pomazanbohdan/caveling-2-mini-Basalt
- Checkpoint base Caveling-2-Mini: https://huggingface.co/caveman-so/caveling-2-mini
- Modelo origen Inkling-2-Mini: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio del motor Basalt: https://github.com/jesdga95/basalt
- Sitio web de Basalt: https://basalt.jgulfo.com
