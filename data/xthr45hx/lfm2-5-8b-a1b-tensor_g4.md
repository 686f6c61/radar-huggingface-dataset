# xThr45hx/LFM2.5-8B-A1B-Tensor_G4

## Resumen

LFM2.5-8B-A1B-Tensor_G4 es un empaquetado en formato GGUF del modelo LFM2.5-8B-A1B de LiquidAI, preparado por el usuario xThr45hx para ejecutarse en la NPU "Google Tensor G4" (Pixel 9) mediante el backend `ggml-g4npu` de llama.cpp. El modelo base es un transformer de tipo Mixture-of-Experts (MoE) con 8.467.856.832 parametros totales y aproximadamente 1B de parametros activos (segun el sufijo "A1B" de la nomenclatura de LiquidAI). Esta ficha cubre exclusivamente el artefacto cuantizado del repositorio, no el modelo base original.

La relevancia de este paquete radica en que demuestra inferencia LLM completamente en el NPU del Pixel 9 (`/dev/edgetpu`, sin librerias del fabricante), con todos los matmuls ejecutandose en hardware de bajo consumo: capas densas en int4 + Hadamard, expertos MoE fusionados como programas individuales y la cabeza de 128k vocabulario en 16 slices. El repositorio incluye tres variantes de cuantizacion (`g4npu-thinkswitch3`, `g4npu-stock`, `g4npu-q8`) y datos medidos de rendimiento y temperatura en Pixel 9 Pro XL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), base LiquidAI/LFM2.5-8B-A1B |
| Parametros totales | 8.467.856.832 |
| Parametros activos | no disponible (sufijo "A1B" sugiere ~1B activos, no confirmado en la info) |
| Longitud de contexto | 128.000 tokens (configurado con `-c 128000` en el ejemplo de ejecucion) |
| Tipos de cuantizacion | Q4_0 rotado por canal (GPTQ) en expertos; densas en BF16 (empaquetado a int4 + Hadamard en NPU) o Q4_0/Q8_0 en variantes; Q6_K en embedding/head; KV cache q8_0 |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (`lfm1.0`), obra derivada modificada de LiquidAI/LFM2.5-8B-A1B |
| Formato de pesos | GGUF (shards multiples, llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un derivado cuantizado y modificado del LFM2.5-8B-A1B de LiquidAI, un transformer MoE. Las modificaciones del autor incluyen: expertos cuantizados a Q4_0 con rotacion por canal (GPTQ), pesos densos empaquetados a int4 con transformada de Hadamard en tiempo de carga en NPU, embedding y head atados en Q6_K, y ediciones de pesos para el modo "no-think" de LFM2.5. En la ruta NPU, cada experto MoE se ejecuta como un programa fusionado, la cabeza de 128k vocabulario se divide en 16 slices y la atencion usa copia de KV en fp16 con programas por chunks. La CPU solo ejecuta normalizaciones, convolucion corta, el router y el "pegamento", en un unico hilo fijado.

No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens, composicion ni si hubo RLHF/DPO; esos datos corresponden al modelo base de LiquidAI y no se documentan en este repositorio. La innovacion tecnica destacable es el runtime C crudo `ggml-g4npu` sobre `libnpu_g4` que habla directamente con los ioctls de `/dev/edgetpu` y comandos VII, sin librerias del fabricante.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Ejecucion de inferencia en NPU on-device del Pixel 9 (Tensor G4) con llama.cpp.
- Soporte de contexto largo: hasta 128.000 tokens configurados.
- Modo "no-think" mediante ediciones de pesos (variante `g4npu-thinkswitch3`).
- Atencion acelerada en NPU con KV cache q8_0.
- Compatible con endpoints (`endpoints_compatible`).
- Capacidades de tool calling, agentes, vision, audio o multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Inferencia LLM local en Pixel 9 sin conexion: el modelo se ejecuta integramente en el NPU del dispositivo con llama-server, permitiendo asistentes conversacionales privados que no envian datos a la nube.
- Ejecucion sostenida en movil con control termico: segun las mediciones, mantiene 11,2 tok/s planos durante 4.000 tokens con temperatura BIG <= 40 °C, adecuado para sesiones largas de chat en dispositivo.
- Prototipado de aplicaciones Android con NPU: desarrolladores que quieran integrar un LLM MoE de ~8B en apps del Pixel 9 usando el runtime `pixel-tensor-npu` como referencia.
- Investigacion sobre cuantizacion int4 + Hadamard y ejecucion de MoE en aceleradores de bajo consumo, comparando las variantes `thinkswitch3`, `stock` y `q8` para estudios de KLD.
- Servidor local de generacion de texto con contexto de 128k en un telefono, util para resumen de documentos largos o analisis de conversaciones extensas sin infraestructura cloud.
- Benchmarking de latencia NPU vs CPU en hardware movil: el repositorio proporciona cifras comparativas (12,9 tok/s decode NPU vs 22,7 tok/s burst CPU; 2,5x mas rapido en sostenido) para validar decisiones de despliegue.

## Benchmarks y rendimiento

Datos medidos en Pixel 9 Pro XL (2026-11-20/21):

| Metrica | NPU (este build + g4npu_kernels16) | CPU solo (Q4_0 stock, 4 hilos) |
|---|---|---|
| Decode | 12,9 tok/s (77 ms/token) | 22,7 tok/s burst |
| Prompt | 97,5 tok/s | 80 tok/s |
| Stream sostenido 4.000 tokens | 360 s, 11,2 tok/s planos, BIG <= 40 °C | 899 s, throttling a ~11 min, BIG 91 °C |
| Similitud coseno vs CPU | >= 0,998 | referencia |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM: el repo ocupa 15,5 GB en total; los shards de ejecucion son 5,5 GB (`g4npu-thinkswitch3`), 4,8 GB (`g4npu-stock`) y 5,1 GB (`g4npu-q8`).
- Hardware objetivo: NPU Google Tensor G4 (Pixel 9 / Pixel 9 Pro XL), con acceso root a `/dev/edgetpu`.
- GPU dedicadas (A100, H100, RTX 4090): no aplica; el paquete esta orientado a NPU movil, aunque los GGUF podrian cargarse en llama.cpp generico no verificado.
- Despliegue: llama.cpp compilado con backend `ggml-g4npu` (armv8.6-a+dotprod+i8mm+fp16, sin SME), con `llama-server`, `--no-repack`, KV cache q8_0 y `-t 1 -tb 4`.
- Latencia/throughput: ver tabla de benchmarks (12,9 tok/s decode, 97,5 tok/s prompt en NPU).
- Kernels NPU: no incluidos en el repo; pendientes de publicacion como `xThr45hx/Tensor_G4-NPU-kernels`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-8B-A1B-Tensor_G4 (este) | 8,47B totales (MoE) | 128k | 12,9 tok/s decode NPU; 11,2 tok/s sostenido | LFM Open License v1.0 | GGUF en HF, runtime en GitHub |
| LiquidAI/LFM2.5-8B-A1B (base) | 8,47B totales (MoE) | no disponible en esta info | no disponible | LFM Open License v1.0 | HF oficial |
| LFM2.5-8B-A1B-Tensor_G6 | no disponible | no disponible | no disponible | LFM Open License v1.0 | HF (variante Pixel 11) |

No se dispone de datos de benchmarks comparativos con otros modelos MoE de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- Los archivos se subieron desde el espacio de trabajo del Pixel 11; el Pixel 11 no puede ejecutar programas G4, por lo que la verificacion en Pixel 9 solo consta para `g4npu-thinkswitch3` (2026-11-21) y no se ha re-comprobado la identidad byte a byte con la copia del G4.
- Las variantes `g4npu-stock` y `g4npu-q8` estan sin probar en Pixel 9 (sin ejecucion registrada).
- Los kernels NPU (`g4npu_kernels16`) no estan en este repositorio; sin ellos el modelo no funciona en NPU.
- Requiere root en el dispositivo y llama.cpp compilado con el backend `ggml-g4npu`; `--no-repack` es obligatorio y la atencion NPU exige KV cache q8_0 sin rotar.
- Licencia LFM Open License v1.0: revisar restricciones de uso comercial en el archivo `LICENSE` antes de produccion.
- Es una obra derivada modificada (expertos rotados/cuantizados, ediciones "no-think"); el comportamiento puede diferir del modelo base de LiquidAI.
- No hay datos de sesgos, alucinacion, idiomas soportados ni evaluaciones de calidad en la informacion disponible.
- El rendimiento en CPU del dispositivo es superior en burst (22,7 tok/s) pero con throttling termico severo; la NPU solo gana en ejecucion sostenida.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/xThr45hx/LFM2.5-8B-A1B-Tensor_G4
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-8B-A1B
- Variante Tensor G6: https://huggingface.co/xThr45hx/LFM2.5-8B-A1B-Tensor_G6
- Runtime fuente (pixel-tensor-npu, carpeta `g4/`): https://github.com/xThr45hx-npu/pixel-tensor-npu
- Kernels NPU (pendiente de publicacion): xThr45hx/Tensor_G4-NPU-kernels
