# Renesas/InternVL3-1B-GGUF

## Resumen

InternVL3-1B-GGUF es la distribucion cuantizada en formato GGUF del modelo de vision y lenguaje InternVL3-1B, publicado por OpenGVLab y adaptada por Renesas para ejecutarse en la NPU NPX6 del SoC R-Car X5H. El repositorio incluye un fichero W8A8 (Q8_0 con escalado por fila) construido a partir del GGUF FP16 original, junto con la referencia al codificador visual (mmproj) necesario para tareas de imagen a texto.

El modelo base es un VLM de 1.000 millones de parametros con pipeline `image-text-to-text` y licencia Apache-2.0, lo que lo convierte en una opcion compacta para inferencia en el borde. Renesas lo distribuye como material de referencia para su SDK NPX_Toolkit (basado en llama.cpp con backend NPU) sobre el R-Car X5H, con un rendimiento medido de 50,8 tok/s en decodificacion (W8A8) y 2.620 tok/s en prefill de 512 tokens con una instancia de la NPU.

Es relevante ahora porque demuestra que un VLM de 1B puede ejecutarse en hardware automotriz o embebido con una fidelidad numerica razonable (divergencia KL de 0,013 frente a CPU F32 en W8A8), ofreciendo a desarrolladores una alternativa reproducible y con hashes verificables para integrar comprension de imagenes en sistemas con restricciones de memoria y potencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (VLM del linaje InternVL3; transformers/vision-language) |
| Parametros totales | 629.697.920 segun metadatos del Hub (modelo base InternVL3-1B) |
| Parametros activos | no disponible |
| Longitud de contexto | 4096 tokens en los ejemplos de uso (hasta 2048 en cache en los benchmarks) |
| Tipos de cuantizacion | FP16 (`f16.gguf`), W8A8 con Q8_0 row-scale (`-q8-0-row-scale --tensor-type ffn_down=f16`) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (y mmproj F16 para el codificador visual) |

## Arquitectura y entrenamiento

El modelo es la version GGUF de OpenGVLab/InternVL3-1B, un modelo de vision-lenguaje de aproximadamente 630 millones de parametros. Renesas no publica en esta ficha detalles sobre la arquitectura interna ni sobre el proceso de entrenamiento del modelo base; la informacion disponible se centra en la conversion a GGUF, la cuantizacion W8A8 y las mediciones en la NPU NPX6 del R-Car X5H.

La innovacion tecnica destacable esta en el despliegue: NPX_Toolkit proporciona un backend NPU para llama.cpp y herramientas `llama-cli`, `llama-server` (con API compatible con OpenAI), `llama-mtmd-cli` (multimodal) y `llama-bench`. La cuantizacion W8A8 se genera con `--q8-0-row-scale --tensor-type ffn_down=f16`, y las mediciones de fidelidad se realizan con `llama-perplexity --kl-divergence` contra CPU F32 (6 x 256 tokens). El repositorio incluye SHA-256 de cada fichero para verificar la procedencia.

## Capacidades

- Generacion de texto y comprension de imagenes (pipeline `image-text-to-text`).
- Descripcion de imagenes a partir de un prompt textual mediante `llama-mtmd-cli` con el mmproj.
- Conversacion multimodal basica (la ficha incluye ejemplo de descripcion de imagen en una frase).
- Ejecucion en hardware embebido mediante la NPU NPX6 del R-Car X5H.
- Compatibilidad con el ecosistema llama.cpp (CLI, servidor HTTP con API OpenAI, bench).
- No se documentan en la informacion disponible capacidades de tool calling, agentes, razonamiento multi-paso ni modo de pensamiento.

## Casos de uso

- Asistencia en vehiculo o sistemas automotrices: el modelo se ejecuta en la NPU del R-Car X5H con 50,8 tok/s (W8A8), suficiente para describir escenas de camara o responder consultas sobre imagenes en tiempo real con bajo consumo.
- Descripcion de imagenes para accesibilidad: mediante `llama-mtmd-cli` con el mmproj, un desarrollador puede generar descripciones verbales de fotos en una pasarela de bajo coste con 1B de parametros.
- Prototipado de aplicaciones VLM en el borde: el SDK NPX_Toolkit ofrece `llama-server` con API compatible con OpenAI, lo que permite integrar el modelo en aplicaciones existentes sin reescribir clientes HTTP.
- Evaluacion de rendimiento en hardware Renesas: el repositorio incluye scripts de `llama-bench` y cifras de referencia (prefill y decode) que sirven para validar placas R-Car X5H en laboratorio.
- Demostraciones educativas de cuantizacion: el proceso reproducible (`f16.gguf` -> W8A8 con `llama-quantize` y verificacion SHA-256) permite ensenar tecnicas de cuantizacion y control de calidad en modelos VLM pequenos.
- Catalogos de modelos para la NPU: la ficha enlaza con el Renesas AI Dashboard, util para equipos que comparan variantes cuantizadas y eligen la precision segun memoria disponible (18.432 MB reservados para NPU en los ejemplos).

## Benchmarks y rendimiento

Los benchmarks publicados corresponden al despliegue en NPU NPX6 del R-Car X5H (una instancia, 12 nucleos, 1066 MHz, batch 1), no a MMLU/HumanEval/GSM8K. Los datos son de `llama-bench` y `llama-perplexity` con NPX_Toolkit 1.0-rc5:

| SDK | Precision | Decode (tok/s) | Prefill, 512 tokens (tok/s) | KL vs CPU F32 | Mismo token top-1 |
|---|---|---:|---:|---:|---:|
| NPX_Toolkit 1.0-rc5 | FP16 | 37,5 | 2620 | 0,0001 | 99,6% |
| NPX_Toolkit 1.0-rc5 | W8A8 | 50,8 | 2337 | 0,013 | 95,8% |

Con 2048 tokens ya en cache: FP16 obtiene prefill de 1454 tok/s y decode de 26,8 tok/s; W8A8 obtiene prefill de 1383 tok/s y decode de 33,1 tok/s. El fichero W8A8 generado se valido contra esta ejecucion con una perplejidad dentro del 2% o inferior y respuestas de chat correctas. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, MMMU) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM del sistema: los ejemplos usan `NPX_MEMORY_MB=18432` reservado a la NPU para la ejecucion con contexto de 4096.
- Hardware de referencia: Renesas R-Car X5H con NPU NPX6 (12 nucleos, 1066 MHz) y xOS v4.32; el driver de la NPU debe estar cargado.
- GPU convencionales (A100, H100, RTX 4090): no disponibles en esta ficha; el modelo esta empaquetado para el flujo de NPU de Renesas con NPX_Toolkit.
- Despliegue: NPX_Toolkit 1.0-rc5 (basado en llama.cpp con backend NPU), con `start-llama-cli.sh`, `start-llama-server.sh`, `start-llama-mtmd-cli.sh` y `start-llama-bench.sh`.
- Latencia y rendimiento: ver tabla de benchmarks (decode 37,5 tok/s en FP16 y 50,8 tok/s en W8A8; prefill 2620 y 2337 tok/s respectivamente a 512 tokens).
- Acceso: el SDK se descarga del portal seguro de Renesas (myRenesas), no es un paquete publico abierto; los pesos GGUF si estan en Hugging Face.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de comparaciones con modelos de la misma categoria. El propio autor enlaza con el Renesas AI Dashboard para comparar con otros modelos soportados, pero no se incluyen tablas comparativas en esta ficha.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: propio de modelos de 1B de parametros; la ficha no documenta evaluaciones de fidelidad factual mas alla de la divergencia KL frente a CPU F32.
- Idiomas: no se enumeran los idiomas soportados; no se garantiza cobertura multilingue especifica.
- Licencia: Apache-2.0 en el modelo; el SDK NPX_Toolkit se obtiene bajo portal seguro de Renesas y puede tener condiciones propias distintas de Apache-2.0.
- Dependencia de hardware: el rendimiento medido corresponde exclusivamente a la NPU NPX6 del R-Car X5H; no hay datos de latencia en GPU convencionales.
- Contexto: los ejemplos usan 4096 tokens; no se documenta la longitud de contexto nativa maxima del modelo base.
- Produccion: se recomienda verificar los SHA-256 publicados y usar el commit `1e8e6fd` para los ficheros FP16 y mmproj, y `e762ebf8` para el W8A8, ya que las mediciones se tomaron en esas revisiones exactas.
- El repositorio tiene 190 descargas y 0 likes en el momento de la consulta, lo que indica baja adopcion y poca validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Renesas/InternVL3-1B-GGUF
- Modelo base: https://huggingface.co/OpenGVLab/InternVL3-1B
- Ficheros FP16 y mmproj (mradermacher): https://huggingface.co/mradermacher/InternVL3-1B-GGUF
- NPX_Toolkit (Space): https://huggingface.co/spaces/Renesas/NPX_Toolkit
- Renesas AI Dashboard: https://huggingface.co/spaces/Renesas/AI-Dashboard
- Documentacion de inicio (getting-started): https://renesas-npx-toolkit.static.hf.space/getting-started.html
- Portal seguro de Renesas (SDK): https://www.renesas.com/en/myrenesas/secure-portals/gen5-r-car-x5x-sw-ai
