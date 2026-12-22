# pocis/Qwen4-10.8B-A2.7B-Edge-VL-GGUF

## Resumen

Qwen4-10.8B-A2.7B-Edge-VL-GGUF es un paquete GGUF experimental derivado de Qwen/Qwen4-35B-A3B, publicado por el usuario pocis en Hugging Face. Se trata de una variante de arquitectura Mixture of Experts (MoE) multimodal podada de forma agresiva: conserva 64 de los 256 expertos enrutados originales (un 25 %) y reduce el `top_k` a 6, lo que deja 10.862.687.360 parametros totales y unos 2.7B parametros activos por token (A2.7B). Mantiene la torre de vision nativa mediante un proyector `mmproj` separado y una tabla externa de embeddings por capa (PLE / Engram) de 20,27 GiB que se carga por `mmap` perezoso desde SSD.

El objetivo declarado es la inferencia en dispositivos edge Linux con unos 16 GB de memoria, especialmente SoCs ARM64 (RK3588 y similares), usando `llama.cpp` y cuantizacion mixta alineada con `Q4_0` para ARMv8.2-A `dotprod`. El propio autor advierte de que esta variante cruza el "precipicio" de retencion de conocimiento del MoE: la poda del 75 % de expertos degrada de forma notable el razonamiento general y la generacion de codigo, y recomienda Qwen4-18.9B-A3B-Edge-VL-GGUF o Qwen4-14.8B-A3B-Edge-VL-GGUF para calidad de produccion.

Es relevante ahora porque combina tres tecnicas poco habituales en un solo artefacto: poda estructurada de expertos MoE con recuperacion por destilacion KL, cuantizacion mixta sensible a capas y una memoria PLE externa mapeada en disco, ademas de un encoder de vision precompilado para la NPU de tres nucleos del RK3588.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (base Qwen/Qwen4-35B-A3B) con expertos enrutados podados y tabla PLE / Engram externa |
| Parametros totales | 10.862.687.360 (~10.8B en el backbone GGUF; la tabla PLE externa anade 20,27 GiB en Q4_0) |
| Parametros activos | ~2.7B (A2.7B, con `top_k=6`) |
| Longitud de contexto | 16.384 tokens en la configuracion de ejemplo del autor (`-c 16384`) |
| Tipos de cuantizacion | Mixta: `Q4_0` en capas intermedias (alineada con QAT), `Q4_K` en capas frontera, `Q6_K` y `Q8_0` en el backbone; `F16` para el `mmproj`; `Q4_0` para la tabla PLE; `FP16` para el encoder de vision RKNN |
| Idiomas soportados | no disponible (la model card no declara lista de idiomas; el modelo base es multilingue segun Qwen) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`Qwen4-10.8B-A2.7B-Edge-VL-Q40Mix.gguf`), `mmproj` GGUF, tabla PLE en `.gguf_file`, RKNN para NPU |

## Arquitectura y entrenamiento

La arquitectura es un transformer Mixture of Experts con atencion y capas de vision nativas heredadas de Qwen/Qwen4-35B-A3B. El proceso de compresion aplicado por el autor consta de poda estructurada de expertos enrutados (de 256 a 64, es decir, retencion del 25 %) con recuperacion mediante destilacion por divergencia KL, seguida de cuantizacion mixta: `Q4_0` en las capas intermedias para aprovechar la alineacion con QAT y las instrucciones `dotprod` de ARMv8.2-A, `Q4_K` en las capas frontera y `Q6_K`/`Q8_0` en el backbone. El resultado es un backbone de 6,67 GiB con 10,8B parametros totales y 2,7B activos.

Una innovacion destacable es la separacion de la tabla Per-Layer Embedding (PLE / Engram) en un fichero externo de 20,27 GiB en `Q4_0`, cargado con `--ple --load-mode mmap --lazy-mode on`, de modo que el sistema operativo pagina solo las entradas necesarias en lugar de residentes en RAM. La torre de vision se conserva como proyector independiente (`mmproj-Qwen4-Edge-VL-F16.gguf`, 0,84 GiB) y se ofrece ademas un encoder ViT precompilado para la NPU de tres nucleos del RK3588 (`qwen4_vit_512_fp16.rknn`, 0,88 GiB, entrada 512x512 a 256 tokens visuales, similitud coseno 0,998974 frente a FP32), junto con scripts de exportacion ONNX/RKNN y un parche minimo para `llama.cpp/tools/mtmd`. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional multimodal (pipeline `image-text-to-text`) con plantilla de chat oficial de Qwen4 (`chat_template.jinja`).
- Comprension de imagenes y OCR mediante el proyector `mmproj`; el autor reporta un 62,5 % de acierto en OCR de consolas y paneles de dashboard con `--image-min-tokens 1024`.
- Razonamiento general y generacion de codigo, aunque degradados de forma explicita por la poda del 75 % de expertos.
- Soporte de contexto de 16.384 tokens con atencion flash (`-fa on`) y cache KV cuantizada en `q8_0` para claves y valores.
- Despliegue como servidor HTTP compatible con la API de `llama-server` (`endpoints_compatible` en los tags del Hub).
- Aceleracion opcional del encoder de vision en NPU RK3588, con omision automatica del buffer CPU de 858 MiB del `mmproj` cuando `MTMD_RKNN_MODEL` esta activo.
- Capacidades de tool calling y agentes multi-paso: no disponibles de forma explicita en la informacion proporcionada; el repositorio GitHub asociado menciona ejemplos de agente LLM con YOLO11n en NPU, pero la model card no documenta soporte de function calling.

## Casos de uso

- OCR y lectura de paneles en dispositivos edge: el modelo procesa capturas de consolas, dashboards o etiquetas con `--image-min-tokens 1024` y devuelve texto estructurado; encaja en cajas ARM64 con 16 GB de RAM donde no cabe un VLM de mayor tamano.
- Asistente local de vision en placas RK3588: combinando el backbone GGUF con el encoder `qwen4_vit_512_fp16.rknn`, la codificacion ViT baja de 38-210 s en CPU Cortex-A76 a 3,51 s en NPU (aceleracion de 11x a 60x en ViT y 9,05x extremo a extremo), lo que hace viable la interaccion casi en tiempo real.
- Servidor multimodal autoalojado en Linux: `run_edge_server.sh` levanta `llama-server` en `0.0.0.0:8080` con la plantilla de chat oficial, util para integrar el modelo en una red local de una fabrica o laboratorio sin salida a Internet.
- Prototipado de agentes con percepcion visual: el repositorio companion en GitHub incluye ejemplos de agente LLM con deteccion YOLO11n en NPU, adecuado para demos de inspeccion visual donde la latencia importa mas que la precision del razonamiento.
- Clasificacion y resumen de imagenes en pipelines offline: al cargar la tabla PLE por `mmap` perezoso, el consumo residente se mantiene en torno a 7,5 GiB con vision, lo que permite ejecutar el modelo junto a otros servicios en el mismo dispositivo.
- Evaluacion comparativa de tecnicas de compresion MoE: el paquete sirve como referencia reproducible para medir el efecto de la poda de expertos y la cuantizacion mixta frente a las variantes de 14,8B y 18,9B de la misma familia.
- Generacion de texto sin vision en entornos muy restringidos: omitiendo `--mmproj` se ahorran 0,84 GiB de RAM, util para despliegues solo texto en placas con memoria limitada.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| WikiText-2 PPL (menor es mejor) | 17,86 |
| OCR de consolas y dashboards (con `--image-min-tokens 1024`) | 62,5 % |
| Latencia de codificacion ViT en NPU RK3588 (3 nucleos) | 3,51 s |
| Latencia de codificacion ViT en CPU (4x Cortex-A76) | 38-210 s |
| Aceleracion ViT con NPU | 11x-60x |
| Aceleracion multimodal extremo a extremo con NPU | 9,05x |
| Similitud coseno del ViT RKNN frente a FP32 | 0,998974 |

Comparativa interna de la familia, segun la propia model card:

| Variante | Expertos / `top_k` | Tamano GGUF | WikiText-2 PPL |
|---|---|---|---|
| Qwen4-18.9B-A3B-Edge-VL-GGUF | 128 / 8 | 10,60 GiB | 9,88 |
| Qwen4-14.8B-A3B-Edge-VL-GGUF | 96 / 8 | 8,48 GiB | 11,37 |
| Qwen4-10.8B-A2.7B-Edge-VL-GGUF | 64 / 6 | 6,67 GiB | 17,86 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: unos 7,5 GiB residentes con vision activada, segun el autor; el backbone GGUF ocupa 6,67 GiB, el `mmproj` 0,84 GiB y la tabla PLE de 20,27 GiB se mapea de forma perezosa desde SSD en lugar de residir en memoria.
- Almacenamiento: el repositorio completo ocupa 30,8 GB; se recomienda SSD NVMe para el `mmap` de la tabla PLE, ya que la latencia de acceso aleatorio afecta directamente al rendimiento.
- GPU: el script de arranque usa `-ngl 0` para ejecucion en CPU; el autor indica usar `-ngl 99` en CUDA, Metal o Vulkan. No se especifican modelos de GPU concretos (A100, H100, RTX 4090) en la informacion disponible.
- Consumer GPU: no disponible; el diseno apunta a CPU ARM64 y NPU RK3588, no a GPU de consumo.
- Aceleradores edge: NPU de tres nucleos del RK3588 (6 TOPS) con el encoder `qwen4_vit_512_fp16.rknn`; en ARM64 big.LITTLE se recomienda fijar `-t <N>` y opcionalmente `taskset` a los nucleos de mayor rendimiento.
- Opciones de despliegue: `llama.cpp` (compilacion reciente con soporte de PLE y multimodal de Qwen4) mediante `llama-server`; el repositorio incluye `run_edge_server.sh` y un parche `mtmd-rknn.h` para la ruta NPU. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no se publican tokens por segundo del backbone; solo se documentan las latencias del encoder de vision (3,51 s en NPU frente a 38-210 s en CPU).

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | WikiText-2 PPL | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-10.8B-A2.7B-Edge-VL-GGUF (este) | 10,8B / ~2,7B | 16.384 (config. de ejemplo) | 17,86 | Apache 2.0 | GGUF en Hugging Face, 30,8 GB de repo |
| Qwen4-14.8B-A3B-Edge-VL-GGUF | 14,8B / ~3B | no disponible | 11,37 | Apache 2.0 | GGUF en Hugging Face |
| Qwen4-18.9B-A3B-Edge-VL-GGUF | 18,9B / ~3B | no disponible | 9,88 | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 35B / ~3B | no disponible | no disponible | Apache 2.0 | Pesos originales en Hugging Face |

La comparativa se limita a la propia familia porque la informacion proporcionada no incluye datos de modelos de terceros con los que contrastar parametros, contexto y rendimiento.

## Limitaciones y advertencias

- Degradacion de calidad reconocida por el autor: la poda del 75 % de expertos enrutados (256 a 64) y la reduccion de `top_k` a 6 cruzan el umbral de retencion de conocimiento del MoE, con perdida apreciable en razonamiento general y codigo. La PPL de 17,86 frente a 9,88 de la variante de 18,9B cuantifica esa brecha.
- El propio autor recomienda no usar esta variante en produccion y optar por Qwen4-18.9B-A3B-Edge-VL-GGUF o Qwen4-14.8B-A3B-Edge-VL-GGUF.
- Es un artefacto experimental: no hay garantia de estabilidad de la API ni de compatibilidad con versiones futuras de `llama.cpp`.
- Requiere pasar `--chat-template-file chat_template.jinja` al servir el modelo; sin la plantilla oficial el formato de conversacion puede degradarse.
- Dependencia de la tabla PLE externa: sin el fichero `engram-Qwen4-Edge-VL-Q4_0.gguf_file` y las opciones `--ple --load-mode mmap --lazy-mode on`, el modelo no funciona correctamente; el rendimiento depende de la velocidad del SSD.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual ni de tasas de alucinacion; en un modelo con conocimiento comprimido por poda este riesgo es previsiblemente mayor que en el base.
- Idiomas: la model card no declara la lista de idiomas soportados; no hay datos sobre calidad en castellano.
- Sesgos: no disponible; no se documentan evaluaciones de sesgo ni de seguridad.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y los pesos derivados deben conservar los avisos de licencia y atribucion correspondientes.
- El OCR reportado es del 62,5 %, lo que implica un margen de error considerable en tareas de lectura de texto en imagenes; conviene validar en el dominio concreto antes de desplegar.
- No se documenta soporte explicito de tool calling, agentes multi-paso ni modo de razonamiento extendido; no deben asumirse en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pocis/Qwen4-10.8B-A2.7B-Edge-VL-GGUF
- Variante recomendada (flagship): https://huggingface.co/pocis/Qwen4-18.9B-A3B-Edge-VL-GGUF
- Variante equilibrada: https://huggingface.co/pocis/Qwen4-14.8B-A3B-Edge-VL-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio GitHub companion (WebUI offline, ejemplos de agente con YOLO11n en NPU, scripts): https://github.com/Wither033/Qwen4-10.8B-A2.7B-Edge-VL-GGUF
- Instrucciones del parche NPU RK3588: `npu_rk3588/README.md` dentro del repositorio de Hugging Face
