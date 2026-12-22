# sh0wie/NemoChonk-Nano-95B-A7B-Preview-Q8_0-MXFP4-MTP-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por Mistral AI, con 95.2 mil millones de parametros totales y 6.7 mil millones activos por token. La version aqui descrita es una conversion a GGUF realizada por el usuario sh0wie, que preserva los expertos MXFP4 nativos y los pesos de Multi-Token Prediction (MTP) del checkpoint original, cuantizando unicamente el tronco denso de BF16 a Q8_0. El resultado es un archivo unico de 51.39 GiB disenado para ejecutarse en llama.cpp sobre Metal, CUDA, Vulkan y CPU.

La relevancia de esta build radica en que reduce el ancho de banda activo por token de decodificacion de 9.61 GB a 5.53 GB (un 42.5% menos) sin perder precision en los expertos, que ya estaban en MXFP4 en el checkpoint oficial. Esto permite ejecutar un modelo de 95B en Macs de 64 GB de RAM unificada o en una unica GPU de 80 GB, con soporte nativo de decodificacion especulativa MTP y un rendimiento medido de hasta 57.49 tok/s en decodificacion de un solo carril en un M4 Max.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) con tronco denso, atencion y capas recurrentes GDP; incluye capa MTP nativa |
| Parametros totales | 95.2B |
| Parametros activos | 6.7B (512 expertos enrutados, 10 activos por token) |
| Longitud de contexto | No disponible en la informacion proporcionada (los benchmarks usan slots de 32K y 16K) |
| Tipos de cuantizacion | Tronco denso en Q8_0; expertos MoE en MXFP4 nativo; normas, routers, biases y proyecciones de estado SSM en F32 |
| Idiomas soportados | 50 idiomas: en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | GGUF (archivo unico, 51.39 GiB) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 95.2B de parametros totales y 6.7B activos, organizado en 28 capas MoE en el tronco mas una capa MTP adicional (`blk.40`) con `nemochonk.nextn_predict_layers = 1`. Cada token activa 10 de los 512 expertos enrutados. La arquitectura incluye componentes recurrentes GDP (probablemente una variante de state space model) y proyecciones de estado SSM, ademas de atencion y un tronco denso. El checkpoint oficial de Mistral AI almacena el tronco denso en FP8 y los expertos MoE y la capa MTP en MXFP4 nativo.

La conversion GGUF de sh0wie preserva byte a byte los 58 tensores de expertos MoE enrutados (46.22 GiB) y los 27 tensores de la capa MTP, mientras que los 405 tensores del tronco denso, atencion, GDP recurrente, expertos compartidos, embeddings y `lm_head` se almacenan en Q8_0 (4.98 GiB). Los 612 tensores pequenos (normas, routers, biases y proyecciones de estado SSM, 0.18 GiB) se mantienen en F32. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional y no conversacional en 50 idiomas.
- Razonamiento y resolucion de problemas, con soporte de `reasoning_effort` configurable (los benchmarks usan `reasoning_effort=low`).
- Generacion y edicion de codigo, con rendimiento medido en tareas de edicion agentica de codigo (hasta 91.40 tok/s en turnos completos de edicion).
- Decodificacion especulativa nativa mediante Multi-Token Prediction (MTP), con parametros configurables (`mtp=0`, `mtp=1`, `mtp=3`, `p`, `b`).
- Soporte de `llama.cpp` en Metal (Apple Silicon), CUDA, Vulkan y CPU.
- Capacidad de ejecucion multi-carril (hasta 8 slots paralelos con 16K de contexto cada uno).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se menciona soporte explicito de tool calling, function calling, vision, audio ni modo thinking en la informacion disponible.

## Casos de uso

- Edicion de codigo agentica en local: el modelo alcanza 69.76 tok/s en turnos completos de edicion de codigo con ~5.5K de contexto en llama.cpp, lo que lo hace adecuado para asistentes de programacion que operan sobre repositorios en un Mac de 128 GB sin depender de la nube.
- Servicio multi-usuario en Apple Silicon: con 8 slots de 16K y el parche `adaptive-mtp.patch`, el modelo sostiene 100.35 tok/s agregados en decodificacion pura, suficiente para un equipo pequeno de desarrolladores compartiendo un M4 Max como backend de generacion de texto.
- Despliegue en una unica GPU de 80 GB: el archivo de 51.39 GiB cabe en una A100 80GB o H100 80GB con margen para KV cache y slots multiples, permitiendo servir el modelo en infraestructura CUDA con llama.cpp.
- Generacion de codigo en pipelines de CI/CD: la preservacion de los pesos MTP nativos permite activar decodificacion especulativa para reducir la latencia en tareas de generacion de parches o tests automatizados.
- Traduccion y atencion multilingue: con 50 idiomas soportados (incluyendo es, fr, de, pt, it, ja, ko, zh, ar, hi, etc.), el modelo puede gestionar conversaciones multi-turno y traduccion en entornos donde no se quiere enviar datos a APIs externas.
- Prototipado de agentes con contexto largo: los slots de 32K permiten mantener conversaciones largas con historial extenso, util para agentes que acumulan contexto de herramientas y resultados intermedios.
- Evaluacion de modelos MoE en investigacion: al mantener los expertos MXFP4 intactos, sirve como referencia para estudiar el impacto de la cuantizacion del tronco denso en el rendimiento de un MoE de 95B.

## Benchmarks y rendimiento

Los benchmarks disponibles se midieron en un Apple M4 Max (128 GB, 546 GB/s) con prompts deterministicos de codigo (`temperature=0`, `reasoning_effort=low`, `max_tokens=1536`, 4 sondas emparejadas, 4 slots de 32K salvo indicacion).

| Runtime y configuracion | 1 carril mediana (media AL) | 1 carril pico | 4 carriles agregado (por carril) | 4 carriles decodificacion pura (por carril) | 8 carriles decodificacion pura (por carril) | RAM pico |
|---|---:|---:|---:|---:|---:|---:|
| llama.cpp BF16 trunk + MXFP4 (`mtp=1, p=0.75, b=512`) | 38.14 tok/s (1.66) | 41.68 tok/s | 26.67 tok/s (10.18) | Serializado | N/A | 58.23 GiB |
| llama.cpp BF16 trunk + MXFP4 (`mtp=3, p=0.50, b=2048`) | 40.40 tok/s (2.54) | 43.22 tok/s | 39.46 tok/s (16.49) | N/A | N/A | 59.34 GiB |
| llama.cpp esta GGUF Q8_0 (`mtp=0`) | 41.09 tok/s (1.00) | 43.72 tok/s | 50.89 tok/s (23.98) | 87.72 tok/s (21.93) | N/A | 54.76 GiB |
| llama.cpp esta GGUF Q8_0 (`mtp=1, p=0.0`) | 46.39 tok/s (1.77) | 48.40 tok/s | 57.84 tok/s (26.53) | 85.85 tok/s (21.46) | N/A | 55.24 GiB |
| llama.cpp esta GGUF Q8_0 (`mtp=3, p=0.0`) | 57.49 tok/s (2.60) | 58.98 tok/s | 52.66 tok/s (25.09) | 58.43 tok/s (14.61) | N/A | 56.55 GiB |
| llama.cpp esta GGUF Q8_0 + `adaptive-mtp.patch` (4x 32K) | 57.39 tok/s (2.60) | 64.86 tok/s | 63.16 tok/s (27.28) | 87.75 tok/s (21.94) | N/A | 56.48 GiB |
| llama.cpp esta GGUF Q8_0 + `adaptive-mtp.patch` (8x 16K) | 51.66 tok/s (2.60) | 55.46 tok/s | 50.35 tok/s (22.46) | 76.76 tok/s (19.19) | 100.35 tok/s (12.54) | 56.36 GiB |
| Referencia: MLX + oMLX BF16 safetensors (`mtp=3`, 1 slot) | 49.27 tok/s (2.56) | 56.07 tok/s | N/A | N/A | N/A | 58.79 GiB |
| Referencia: MLX + oMLX Q8-trunk safetensors (`mtp=3`, 1 slot) | 68.27 tok/s (2.63) | 77.14 tok/s | N/A | N/A | N/A | 54.41 GiB |

Turnos agenticos de edicion de codigo en vivo con esta GGUF (~5.5K de contexto de prompt) alcanzaron 69.76 tok/s de decodificacion de turno completo (71.30 tok/s de pico en 3 s, AL 3.82) en 1 carril, y 91.40 tok/s en configuracion multi-carril (el dato se corta en la informacion proporcionada).

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 51.39 GiB de archivo; RAM pico medida de 54.8 a 56.5 GiB en M4 Max con 4 slots de 32K u 8 slots de 16K sin swap.
- GPU recomendadas: 1x GPU de 80 GB (A100 80GB, H100 80GB) o Mac con 96 GB / 128 GB de memoria unificada para 4 a 8 slots paralelos.
- Mac de 64 GB: cabe en un solo slot con margen ajustado; la build BF16 equivalente (59.8 GiB) hace swap en Macs de 64 GB una vez asignados el sistema operativo y la KV cache.
- GPU consumer: no se indica compatibilidad con GPUs consumer de 24 GB o menos; el modelo no cabe en una RTX 4090 (24 GB) en esta cuantizacion.
- Opciones de despliegue: llama.cpp (Metal, CUDA, Vulkan, CPU) con soporte de `--spec-type draft-mtp`; MLX + oMLX sobre los safetensors originales; `chonkmetal` (motor open source en Rust + Metal 3.2 + ANE) para Apple Silicon.
- Latencia y throughput: 57.49 tok/s de mediana en 1 carril con `mtp=3` en M4 Max; 100.35 tok/s agregados en 8 carriles con `adaptive-mtp.patch`; 1,087 tok/s de prefill ANE+Metal segun la model card.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Rendimiento medido (M4 Max, 1 carril) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview Q8_0 GGUF (esta build) | 95.2B / 6.7B | No disponible (slots de 32K en benchmarks) | 57.49 tok/s mediana (`mtp=3`) | mistral-5-ecosystem-open-weight-license | GGUF en Hugging Face (5,031 descargas) |
| NemoChonk-Nano-95B-A7B-Preview BF16-trunk GGUF | 95.2B / 6.7B | No disponible | 40.40 tok/s mediana (`mtp=3`) | mistral-5-ecosystem-open-weight-license | GGUF derivado, 59.8 GiB |
| NemoChonk-Nano-95B-A7B-Preview MLX Q8-trunk safetensors | 95.2B / 6.7B | No disponible | 68.27 tok/s mediana (`mtp=3`, 1 slot) | mistral-5-ecosystem-open-weight-license | Safetensors en MLX + oMLX |
| Mistral 5 Nano REAP-384-Flex (mencionado en la model card) | No disponible | No disponible | Hasta 2.1x mas rapido en decodificacion solo (122.6 tok/s mediana) | No disponible | Coleccion de sh0wie en Hugging Face |

No se dispone de datos de benchmarks academicos ni de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia `mistral-5-ecosystem-open-weight-license` es de tipo "other"; es necesario revisar el archivo LICENSE.md del repositorio para conocer las restricciones exactas de uso comercial.
- El modelo base es un preview, por lo que su comportamiento y calidad pueden cambiar en versiones posteriores.
- No hay datos publicados de benchmarks academicos (MMLU, HumanEval, GSM8K), lo que dificulta comparar su calidad con otros modelos de forma objetiva.
- La longitud de contexto no se especifica en la informacion disponible; los benchmarks usan slots de 32K y 16K, pero no se confirma el maximo soportado.
- La cuantizacion Q8_0 del tronco denso introduce una perdida de precision respecto al FP8 original del checkpoint, aunque los expertos MXFP4 se preservan intactos.
- En Macs de 64 GB el modelo cabe en un solo slot con margen ajustado; no se recomienda para cargas multi-usuario en esa configuracion.
- No se menciona soporte de tool calling, function calling, vision ni audio, por lo que no debe asumirse su disponibilidad en produccion.
- El riesgo de alucinacion y los sesgos conocidos no se detallan en la informacion proporcionada.
- La build depende de `llama.cpp` y de parches externos (`adaptive-mtp.patch`, `chonkmetal`) para alcanzar el rendimiento maximo reportado; sin ellos el throughput es menor.

## Enlaces

- Hugging Face: https://huggingface.co/sh0wie/NemoChonk-Nano-95B-A7B-Preview-Q8_0-MXFP4-MTP-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Coleccion Mistral 5 Nano: https://huggingface.co/collections/sh0wie/mistral-5-nano-nemochonk-95b-native-mxfp4-mtp-6b24ddad89bc211c33749056
- Motor chonkmetal: https://github.com/eyaltoledano/chonkmetal
