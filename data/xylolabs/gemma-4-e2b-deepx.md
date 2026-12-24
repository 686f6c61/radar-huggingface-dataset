# Xylolabs/Gemma-4-E2B-DEEPX

## Resumen

Gemma-4-E2B-DEEPX es un paquete de cuantizacion INT8 en formato DXNN v9 publicado por Xylolabs: una conversion del modelo multimodal google/gemma-4-E2B-it de Google pensada para ejecutarse en las NPU DEEPX DX-M1 mediante dx-open-runtime, una libreria de inferencia abierta. El paquete incluye 334 grafos del decodificador de texto, un codificador de vision (dos variantes de 157 MiB, vision/ y la mas rapida vision-shared/) y 123 grafos del codificador de audio de 286 MiB. Las embeddings, normalizaciones, atencion y muestreo se ejecutan en el host CPU, no en la NPU.

La relevancia de este modelo radica en que demuestra la ejecucion de un VLM de la familia Gemma 4 en hardware de borde con NPU, con un consumo residente de 2,14 GiB en la DX-M1 y un rendimiento de 12,81 tokens/s en decodificacion. La fidelidad frente al modelo FP32 es alta: top-1 del 89,41% en WikiText-2 y del 93,33% en chat, con KL de 0,079 y 0,031 respectivamente.

El repositorio ocupa 9,0 GB, se distribuye bajo licencia Apache 2.0 y se publico en diciembre de 2026. Requiere un flujo de ejecucion manual basado en IDs de tokens y ficheros de embeddings exportados con scripts de NumPy/Pillow.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (decodificador de texto + codificador de vision + codificador de audio) cuantizado a INT8 sobre DXNN v9 para NPU DEEPX DX-M1 |
| Parametros totales | No disponible (modelo base google/gemma-4-E2B-it; no se indica el numero de parametros) |
| Parametros activos | No disponible |
| Longitud de contexto | No especificada en la model card; en los ejemplos de uso se emplean contextos de 320 y 384 tokens |
| Tipos de cuantizacion | INT8 (grafos DXNN v9) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (heredada de google/gemma-4-E2B-it) |
| Formato de pesos | Grafos DXNN v9 (NPU), mas ficheros pack/tokenizer.json, pack/graphs, vision/, vision-shared/, audio/ |

## Arquitectura y entrenamiento

El modelo es una conversion cuantizada del checkpoint instruction-tuned google/gemma-4-E2B-it, un modelo multimodal que acepta texto e imagen (pipeline image-text-to-text) y dispone de un codificador de audio. La implementacion se divide entre NPU y host: la NPU DX-M1 ejecuta los 334 grafos del decodificador de texto, los 66 o 114 grafos del codificador de vision (para entradas de 448x448) y los 123 grafos del codificador de audio; el host ejecuta embeddings, normalizaciones, atencion y muestreo. Los pesos se exportan a grafos DXNN v9 en INT8 con dxrt como libreria de inferencia.

No se publican datos sobre el entrenamiento original del modelo base (tokens, composicion del dataset, RLHF/DPO) en la informacion disponible. Si se documentan las metricas de fidelidad de la cuantizacion frente a PyTorch FP32, con cosenos de 0,997-0,998 en vision y 0,977-0,992 en audio, y una comprobacion greedy de respuestas de 30/33, identica al modelo BF16. La variante vision-shared/ reduce el numero de grafos de 114 a 66 al compartir grafos, y una actualizacion del 24 de diciembre de 2026 mejora su velocidad: 185 ms en NPU y 1,59 s de tiempo total frente a 251 ms y 2,87 s de vision/.

## Capacidades

- Generacion de texto autoregresiva en modo greedy sobre NPU DX-M1 a 12,81 tokens/s.
- Comprension de imagenes (image-text-to-text) mediante el codificador de vision a 448x448, con 256 tokens de imagen intercalados en el prompt.
- Comprension de audio mediante el codificador de audio (123 grafos) y la sustitucion de embeddings con --embeds y --splice-token 258881.
- Soporte de prefill por lotes (--prefill) con 433 ms de TTFT para 128 tokens.
- Generacion con contexto variable configurable (--ctx).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni modo thinking en la informacion disponible.

## Casos de uso

- Vision por computador en el borde: con el codificador vision/ a 251 ms en NPU se puede clasificar imagenes (por ejemplo, control de calidad en linea de produccion) sin depender de la nube, con un coste de 1,59-2,87 s totales por imagen.
- Asistentes de voz en dispositivo: el codificador de audio de 123 grafos (164-474 ms de tiempo total) permite transcribir y responder a comandos de voz en hardware empotrado.
- Descripcion y analisis de documentos escaneados: el modelo acepta imagenes de 448x448 y las combina con preguntas de texto, util para lectura asistida de etiquetas o formularios.
- Chat multimodal offline en kioscos o terminales: con contexto de 320-384 tokens y un consumo residente de 2,14 GiB, puede atender consultas breves con imagen en equipos sin acceso a red.
- Prototipado de pipelines de IA en NPU: el repositorio sirve como referencia reproducible de exportacion DXNN v9 y de integracion con dx-open-runtime para desarrolladores que porten otros modelos de la familia Gemma 4.
- Analisis de imagenes medicas de triaje de baja latencia: el coste de 433 ms de TTFT y el bajo consumo de memoria permiten ejecutar inferencias locales en dispositivos de diagnostico de campo.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---:|
| Memoria residente en DX-M1 | 2,14 GiB en decodificacion / 2,68 GiB con prefill S = 16 |
| TTFT con prefill por lotes (128 tokens, v0.7.0) | 433 ms |
| Velocidad de decodificacion | 12,81 tok/s (78,07 ms/tok) |
| WikiText-2 KL / top-1 frente a FP32 (4.088 filas) | 0,07926 / 89,41% |
| Chat de 8 prompts KL / top-1 frente a FP32 (270 filas) | 0,03073 / 93,33% |
| Comprobacion greedy de 33 respuestas | 30/33 (BF16: 30/33) |
| vision/ (448x448, 114 grafos, v0.5.0) | 251 ms NPU / 2,87 s total (cos 0,997-0,998) |
| vision-shared/ (66 grafos, v0.6.0) | 185 ms NPU / 1,59 s total (cos 0,997-0,998) |
| audio/ (123 grafos) | 42-125 ms NPU / 164-474 ms total (cos 0,977-0,992) |

Las mediciones se realizaron en una tarjeta DX-M1 M.2 (PCIe Gen3 x4) con host Ryzen 5 9600X, firmware 2.8.1 (2.7.6 para audio y KL) y dx-open-runtime v0.5.0 (v0.7.0 para TTFT), con media de 4 ejecuciones. Los detalles estan en BENCHMARKS.md y en los datos cruzados de npu-benchmarks.

## Requisitos de hardware

- NPU: DEEPX DX-M1 como minimo, con 2,14 GiB residentes en decodificacion y 2,68 GiB con prefill S = 16.
- GPU: no aplica; el modelo se ejecuta en NPU DX-M1, no en GPU. No se proporcionan requisitos para GPU.
- CPU host: Ryzen 5 9600X o equivalente; los ejemplos usan --threads 6 para el host (embeddings, atencion, muestreo).
- Almacenamiento: el repositorio ocupa 9,0 GB.
- Despliegue: dx-open-runtime (v0.7.0 para TTFT) con dx_open_vlm y dx_open_vision; se descarga con hf download Xylolabs/Gemma-4-E2B-DEEPX --local-dir e2b.
- Latencia y throughput: 78,07 ms por token, 12,81 tok/s, 433 ms de TTFT; vision 185-251 ms en NPU, vision-shared/ 1,59 s y vision/ 2,87 s de tiempo total; audio 164-474 ms de tiempo total.
- No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

| Modelo | Formato y cuantizacion | Hardware objetivo | Decodificacion | Memoria | Licencia |
|---|---|---|---|---|---|
| Xylolabs/Gemma-4-E2B-DEEPX | DXNN v9 INT8 | NPU DEEPX DX-M1 | 12,81 tok/s | 2,14 GiB residentes | Apache 2.0 |
| google/gemma-4-E2B-it (FP32/BF16) | Checkpoint original | GPU/CPU | no disponible | no disponible | Apache 2.0 |
| Otros packs DXNN para DX-M1 | no disponible | NPU DEEPX DX-M1 | no disponible | no disponible | no disponible |

La unica alternativa comparable documentada es el checkpoint original google/gemma-4-E2B-it; la informacion proporcionada no incluye prestaciones de terceros sobre el mismo hardware. Los datos cruzados de npu-benchmarks pueden contener comparaciones con otras NPU, pero no se detallan aqui.

## Limitaciones y advertencias

- El modelo hereda los sesgos y riesgos de alucinacion del modelo base google/gemma-4-E2B-it; no se documentan analisis de sesgo especificos.
- La cuantizacion INT8 introduce divergencias frente a FP32 (top-1 del 89,41% en WikiText-2), relevantes en tareas sensibles a la precision.
- El uso requiere un flujo manual: exportar IDs de tokens y embeddings con scripts de NumPy/Pillow, y preparar prompts con 256 tokens de imagen; no hay integracion automatica en frameworks de alto nivel.
- La ventana de contexto no esta especificada y los ejemplos usan 320-384 tokens, lo que limita conversaciones largas.
- Los idiomas soportados no estan documentados.
- Requiere hardware DEEPX DX-M1 y dx-open-runtime v0.7.0 en Linux; no hay soporte documentado para GPU, CPU o runtimes estandar.
- Aunque la licencia es Apache 2.0, la model card enlaza la licencia de Gemma 4 (ai.google.dev/gemma/docs/gemma_4_license); conviene revisar NOTICE y la licencia del modelo base antes de uso comercial en produccion.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por DEEPX Co., Ltd.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; se ha publicado muy recientemente (diciembre de 2026) y no cuenta con validacion de terceros mas alla de las mediciones del autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Gemma-4-E2B-DEEPX
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it/tree/4adf15748de9e1a0097b6274cee9c15836c41c37
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Runtime: https://github.com/XylolabsInc/dx-open-runtime
- Benchmarks detallados: BENCHMARKS.md del repositorio
- Datos cruzados de NPU: https://github.com/XylolabsInc/npu-benchmarks
- Activos y repositorio asociado: https://github.com/XylolabsInc/tensix-bfp-gptq
