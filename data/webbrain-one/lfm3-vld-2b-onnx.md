# webbrain-one/lfm3-vld-2b-onnx

## Resumen

LFM3-VLD-2B ONNX es un paquete de inferencia en formato ONNX del modelo multimodal `webbrain-one/lfm3-vld-2b`, publicado por WebBrain, un proyecto de agente de navegador de codigo abierto. El modelo combina el backbone de decision `d1-2B` de LiquidAI (capas hibridas de convolucion y atencion) con la cabeza de lenguaje restaurada del `LFM3-VL-2B`, y anade una salida adicional `decision_hidden` de dimension 2048 que permite ejecutar sondas de decision lineales directamente en el navegador.

El paquete esta pensado para ejecutarse en WebGPU sin dependencias externas: incluye el decodificador cuantizado en Q8/F16 y Q4/F16, el codificador de vision en FP16 y dos sondas de decision en JavaScript (`probe.js` y `probe-cs.js`). La tarea objetivo es la toma de decisiones sobre tareas de navegador (deteccion de finalizacion, reconocimiento de estados desconocidos) a partir de imagenes y texto, no la generacion de texto libre.

Su relevancia radica en que lleva un modelo de 2B parametros con vision a un runtime de navegador con cuantizacion de 4 y 8 bits, y en que expone un vector intermedio de decision que mejora sustancialmente la precision frente a la verificacion zero-shot (91,3 % frente a 67,5 % en el conjunto `final_test` de 126 tareas).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida convolucion/atencion (backbone LiquidAI d1-2B) con codificador de vision y cabeza de lenguaje LFM3-VL-2B |
| Parametros totales | 2B (aproximado, segun nomenclatura del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8/F16 (decodificador, ~1,9 GB), Q4/F16 (decodificador, ~1,3 GB), FP16 (codificador de vision, ~362 MB) |
| Idiomas soportados | no disponible |
| Licencia | LFM1.0 (licencia "other" con `license_name: lfm1.0`) |
| Formato de pesos | ONNX (`.onnx` + `.onnx_data`), sondas en JavaScript |

## Arquitectura y entrenamiento

El modelo parte del backbone `d1-2B` de LiquidAI, que combina capas convolucionales y de atencion en una arquitectura hibrida, y le superpone la cabeza de lenguaje original del `LFM3-VL-2B` (pesos `lm_head.weight` sin corromper). El paquete ONNX expone la salida de la capa `/model/layers.24/final_norm_layernorm/output_0` como tensor `decision_hidden` con forma `[batch, seq, 2048]`, ademas de los `logits` habituales. El codificador de vision se distribuye por separado en FP16.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO. La model card menciona que el backbone esta "entrenado para decision" y que el modelo base es `webbrain-one/lfm3-vl-2b-vldr`, pero no detalla el procedimiento de entrenamiento. La innovacion tecnica destacable es la exposicion del vector `decision_hidden` y las sondas lineales en JavaScript sin dependencias, que permiten clasificar decisiones en el propio navegador con calibracion de margen (la variante cost-sensitive usa un margen calibrado de 1,071).

## Capacidades

- Entrada imagen-texto (pipeline `image-text-to-text`): procesa capturas de pantalla junto con instrucciones textuales.
- Toma de decisiones de navegador: clasificacion de estados (tarea completada, tarea desconocida, en curso) mediante la sonda lineal sobre `decision_hidden`.
- Verificacion zero-shot de decisiones a partir de los `logits` del modelo.
- Ejecucion local en navegador mediante WebGPU, sin dependencias externas en el runtime de las sondas.
- Codificador de vision independiente en FP16, reutilizable para extraccion de caracteristicas visuales.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso ni modo thinking en la informacion disponible.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Agente de navegador autonomo: el modelo evalua capturas de pantalla y el estado de la pagina para decidir si una tarea se ha completado o si el estado es desconocido, usando la sonda `probe.js` con 91,3 % de precision en el conjunto de validacion.
- Automatizacion de tareas web en el cliente: al ejecutarse via WebGPU en el navegador, permite clasificar decisiones sin enviar capturas de pantalla a un servidor, lo que reduce latencia y mejora la privacidad.
- Verificacion de formularios y flujos multi-paso: la sonda cost-sensitive (`probe-cs.js`) con margen calibrado sirve para decidir cuando un formulario se ha rellenado correctamente y cuando conviene pedir intervencion humana.
- Deteccion de bloqueos y errores de pagina: el reconocimiento de estados desconocidos (24/24 en el conjunto de validacion) permite al agente detectar captchas, paginas de error o estados no previstos y escalar al usuario.
- Procesamiento de documentos y PDF en el navegador: el pipeline imagen-texto permite interpretar capturas de documentos renderizados y decidir acciones sobre ellos dentro de la aplicacion WebBrain.
- Prototipado rapido de clasificadores de decision: el vector `decision_hidden` de 2048 dimensiones se puede reutilizar para entrenar sondas lineales propias sobre nuevas tareas de decision sin reentrenar el modelo completo.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto `final_test` (126 tareas de decision de navegador):

| Evaluador | Precision | Finalizaciones encontradas | Falsas finalizaciones | Desconocidos reconocidos |
|---|---:|---:|---:|---:|
| Sonda de decision (`probe.js`) | 115/126 (91,3 %) | 24/24 (100 %) | 0/48 (0 %) | 24/24 (100 %) |
| Verificacion zero-shot (`verify`) | 85/126 (67,5 %) | 22/24 (91,7 %) | 0/48 (0 %) | 0/24 (0 %) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el decodificador Q4/F16 ocupa ~1,3 GB y el Q8/F16 ~1,9 GB; el codificador de vision FP16 ~362 MB. El repo completo pesa 3,7 GB.
- Al ser un paquete ONNX orientado a WebGPU, el destino principal es la GPU del navegador; en escritorio se recomienda una GPU integrada moderna o dedicada con soporte WebGPU (por ejemplo, Apple Silicon, Intel Arc, NVIDIA RTX serie 30 o superior).
- En GPU dedicada de servidor (A100, H100) el modelo es pequeno y cabe holgadamente, pero el paquete no esta optimizado para esos entornos.
- Cabe en GPU de consumo: si, con las cuantizaciones Q4 y Q8; una RTX 4090 o una RTX 3060 de 12 GB son suficientes.
- Opciones de despliegue: ONNX Runtime (con backend WebGPU), y los repositorios companeros ofrecen GGUF (`BF16`, `Q8_0`, `Q4_K_M`, `mmproj-F16`) para `llama.cpp`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-VLD-2B ONNX (este) | ~2B | no disponible | Decision de navegador, ONNX/WebGPU | LFM1.0 | Hugging Face |
| webbrain-one/lfm3-vld-2b | ~2B | no disponible | Checkpoint BF16 PyTorch completo | LFM1.0 | Hugging Face |
| webbrain-one/lfm3-vld-2b-gguf | ~2B | no disponible | Cuantizaciones GGUF para llama.cpp | LFM1.0 | Hugging Face |
| LiquidAI LFM3-VL-2B (base) | ~2B | no disponible | Modelo multimodal generalista | LFM1.0 | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que la comparacion se limita a parametros, formato y licencia.

## Limitaciones y advertencias

- El modelo esta especializado en decisiones de navegador; no es un modelo generalista de generacion de texto ni de razonamiento abierto.
- Los benchmarks publicados son internos (126 tareas de navegador) y no comparables con evaluaciones estandar; el 91,3 % de precision puede no generalizar a otros dominios.
- La licencia LFM1.0 es una licencia "other" con condiciones especificas; es necesario revisar sus terminos antes de un uso comercial.
- No se documentan sesgos conocidos, pero al ser un modelo multimodal entrenado sobre capturas de pantalla puede heredar sesgos de los datos visuales y de la web.
- Riesgo de alucinacion en la verificacion zero-shot: el evaluador `verify` reconocio 0 de 24 estados desconocidos, lo que indica que los `logits` por si solos no son fiables para detectar estados no previstos; se recomienda usar la sonda de decision.
- No hay informacion sobre longitud de contexto, idiomas soportados ni rendimiento multilingue.
- El paquete ONNX depende de WebGPU; navegadores sin soporte o GPU sin backend compatible no podran ejecutarlo.
- La fecha de creacion del repo (2026-10-28) y el numero reducido de descargas (48) sugieren un modelo reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face (este paquete): https://huggingface.co/webbrain-one/lfm3-vld-2b-onnx
- Checkpoint BF16 PyTorch: https://huggingface.co/webbrain-one/lfm3-vld-2b
- Cuantizaciones GGUF: https://huggingface.co/webbrain-one/lfm3-vld-2b-gguf
- Modelo base: https://huggingface.co/webbrain-one/lfm3-vl-2b-vldr
- WebBrain (proyecto): https://webbrain.one/
