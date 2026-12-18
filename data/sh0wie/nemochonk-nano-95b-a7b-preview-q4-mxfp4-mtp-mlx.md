# sh0wie/NemoChonk-Nano-95B-A7B-Preview-Q4-MXFP4-MTP-MLX

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Q4-MXFP4-MTP-MLX es una build pre-cuantizada en formato MLX del modelo mistralai/NemoChonk-Nano-95B-A7B-Preview, un transformer MoE de 95.2B parámetros totales con 6.7B activos, 512 expertos enrutados y 10 activos por token. La ha publicado el usuario sh0wie para ejecución en Apple Silicon mediante mlx-lm u oMLX, y combina una cuantización selectiva: mantiene intactos los expertos MoE nativos en MXFP4 (28 capas tronco más la capa MTP) y los routers en precisión completa, mientras cuantiza solo el tronco denso a 4 bits afines con group_size=64.

La motivación técnica es que, aunque los 512 expertos enrutados representan el 90% del tamaño en disco (47.92 GB), solo aportan 0.94 GB/token de ancho de banda activo durante la decodificación, mientras el tronco denso (10% del archivo) consume el 80% de los bytes leídos por token. Al reducir únicamente el tronco se logra un recorte de hasta el 63% en ancho de banda activo sin doble cuantización en los expertos.

El resultado son 48.96 GiB de pesos en disco repartidos en 10 shards safetensors, con un pico de memoria MLX medido de 52.0 a 52.9 GiB y una decodificación de 81.44 tok/s de mediana (96.23 tok/s pico) con mtp=3 en un M4 Max de 128 GB. Esto permite ejecutar el modelo en Macs de 64 GB con aproximadamente 12 GB de margen para el sistema operativo y contexto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido: 31 capas recurrentes GDP, 9 capas de atención DSA, expertos compartidos, 4 capas FFN densas, 28 capas MoE en el tronco, capa MTP nativa, lm_head de 262k |
| Parámetros totales | 95.2B |
| Parámetros activos | 6.7B |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Tronco denso en 4-bit afín (group_size=64, mode=affine); expertos MoE enrutados en MXFP4 nativo (group_size=32, bits=4); routers y norms sin cuantizar |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh |
| Licencia | mistral-5-ecosystem-open-weight-license (hereda de mistralai/NemoChonk-Nano-95B-A7B-Preview) |
| Formato de pesos | safetensors (10 shards, 48.96 GiB) para MLX; tokenizer tekken.json incluido |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 95.2B parámetros totales y 6.7B activos, con 512 expertos enrutados y 10 activos por token. La arquitectura combina 31 capas recurrentes GDP, 9 capas de atención DSA, expertos compartidos y 4 capas FFN densas, además de una capa MTP (Multi-Token Prediction) nativa. Los expertos MoE ya vienen en MXFP4 en el modelo original, de modo que esta build no los recuantiza.

La cuantización aplicada por sh0wie se limita al tronco denso, que incluye las capas recurrentes GDP, las capas de atención, los expertos compartidos, las FFN densas y el lm_head de 262k (que se consulta en cada paso de borrador MTP). El tronco se cuantiza a 4 bits afines con group_size=64, mientras que los routers y las normas permanecen sin cuantizar. La metadata de cuantización mixta por capa está declarada en config.json y se carga directamente con mlx_lm.utils.load_model. Los pesos MTP de profundidad 3 (mtp.*) están incluidos en los shards safetensors. No se dispone de información sobre el dataset de entrenamiento, el número de tokens ni si hubo RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto en 10 idiomas (en, fr, de, es, pt, it, ja, ko, ru, zh).
- Razonamiento con modo de esfuerzo configurable (reasoning_effort=low citado en las mediciones).
- Tool calling y function calling: la model card indica que los pesos son de texto y tool-calling.
- Decodificación especulativa mediante Multi-Token Prediction (MTP) nativa de profundidad 3, con pesos mtp.* incluidos.
- Capacidades de programación: las mediciones se realizan sobre sondas deterministas de codificación y un canary de coding que pasa 4 de 5 pruebas.
- Capacidades de agente y razonamiento multi-paso: no disponibles de forma explícita en la información proporcionada.
- Visión: no soportada; los pesos del encoder de visión se han omitido.

## Casos de uso

- Desarrollo local en Apple Silicon: ejecutar un modelo de 95B en Macs de 64 GB (con ~12 GB de margen) o de 96/128 GB usando mlx-lm u oMLX, aprovechando el recorte del 63% en ancho de banda activo por token (3.59 GB/tok frente a 9.61 GB/tok en BF16).
- Generación de código asistida en local: el modelo pasa 4 de 5 sondas deterministas de codificación y admite tool calling, por lo que puede integrarse en flujos de autocompletado o revisión de código en el propio portátil sin GPU dedicada.
- Inferencia de un solo flujo de baja latencia: con mtp=3 alcanza 81.44 tok/s de mediana y 96.23 tok/s pico en M4 Max, adecuado para asistentes interactivos de un solo usuario.
- Prototipado de agentes con tool calling: los pesos de tool calling permiten conectar el modelo a herramientas locales (shell, editores, APIs) en entornos de desarrollo sobre macOS.
- Evaluación de cuantización y decodificación especulativa: la build sirve como referencia para comparar Q8, Q6 y Q4 con MTP sobre el mismo modelo base, con métricas de memoria y velocidad documentadas.
- Aplicaciones multilingües en local: cubre los 10 idiomas declarados (incluido español) para tareas de generación y resumen sin salida a la nube.
- Servicio con múltiples carriles concurrentes: la model card remite a las builds GGUF complementarias para llama.cpp, CUDA y serving paralelo de 4 a 8 carriles (hasta 100.4 tok/s).

## Benchmarks y rendimiento

Las mediciones disponibles son de velocidad y memoria en Apple M4 Max (128 GB, 546 GB/s) con mtp=3 sobre sondas deterministas de codificación (temperature=0, reasoning_effort=low):

| Métrica | Esta build (Q4 MLX) | BF16 safetensors (MLX) |
|---|---:|---:|
| Pesos en disco (10 shards) | 48.96 GiB | 59.0 GiB |
| Pesos activos en RAM | 48.96 GiB | 55.68 GiB |
| Pico de memoria MLX medido | 52.0 a 52.9 GiB | 58.79 GiB |
| Bytes activos leídos por token | 3.59 GB/tok (-63% vs BF16) | 9.61 GB/tok |
| Decodificación mediana (mtp=3) | 81.44 tok/s | 49.27 tok/s |
| Decodificación pico (mtp=3) | 96.23 tok/s | 56.07 tok/s |
| Coding canary | 4/5 (pasa utf8) | 4/5 |

Comparativa de cuantizaciones del tronco (mismo M4 Max, mtp=3, mismas sondas):

| Cuantización del tronco | RAM activa | Mediana | Pico | Coding canary |
|---|---:|---:|---:|---|
| bf16 (stock) | 55.68 GiB | 49.27 tok/s | 56.07 tok/s | 4/5 |
| Q8 MLX | 51.25 GiB | 68.27 tok/s | 77.14 tok/s | 3/4 (set de 4 sondas) |
| Q6 MLX | 50.13 GiB | 76.8 a 79.0 tok/s (warm) | 85.44 tok/s | 4/5 (pasa utf8) |
| Q4 MLX (esta build) | 48.96 GiB | 81.44 tok/s | 96.23 tok/s | 4/5 (pasa utf8) |
| Mixta Q4/Q6 (rechazada) | 49.67 GiB | 63.47 tok/s | 68.78 tok/s | 3/5 (falla utf8) |

No se han publicado resultados de benchmarks de calidad estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 48.96 GiB de pesos activos en disco y 52.0 a 52.9 GiB de pico de memoria MLX medido con mtp=3.
- GPU recomendadas: Apple Silicon; cabe con comodidad en Macs de 64 GB (unos 12 GB de margen para sistema operativo y contexto) y con holgura en Macs de 96 GB o 128 GB. Las mediciones se han hecho en un M4 Max de 128 GB con 546 GB/s de ancho de banda.
- GPU de consumo: no aplica a esta build, que es exclusiva de MLX/Apple Silicon. Para CUDA o llama.cpp la model card remite a las builds GGUF complementarias de la misma colección.
- Opciones de despliegue: mlx-lm (requiere soporte nemochonk) u oMLX con los parches nemochonk y mtp nativos. Carga mediante mlx_lm.utils.load_model con strict=True.
- Latencia y throughput: 81.44 tok/s de mediana y 96.23 tok/s pico en decodificación de un solo flujo con mtp=3 en M4 Max; la variante GGUF complementaria alcanza hasta 100.4 tok/s en serving paralelo de 4 a 8 carriles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Esta build (Q4 MLX) | 95.2B totales / 6.7B activos | no disponible | 81.44 tok/s mediana, 52.0-52.9 GiB pico (M4 Max, mtp=3) | mistral-5-ecosystem-open-weight-license | Hugging Face, MLX |
| NemoChonk-Nano-95B-A7B-Preview Q8 MLX | 95.2B / 6.7B | no disponible | 68.27 tok/s mediana, 51.25 GiB RAM activa | mistral-5-ecosystem-open-weight-license | Hugging Face, MLX |
| NemoChonk-Nano-95B-A7B-Preview Q6 MLX | 95.2B / 6.7B | no disponible | 76.8-79.0 tok/s mediana (warm), 50.13 GiB RAM activa | mistral-5-ecosystem-open-weight-license | Hugging Face, MLX |
| NemoChonk-Nano-95B-A7B-Preview BF16 (stock) | 95.2B / 6.7B | no disponible | 49.27 tok/s mediana, 55.68 GiB RAM activa | mistral-5-ecosystem-open-weight-license | Hugging Face, MLX |

No se dispone de datos de modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Las mediciones de velocidad se han tomado en una sola máquina (Apple M4 Max de 128 GB, 546 GB/s) sobre sondas deterministas de codificación con temperature=0 y reasoning_effort=low; no son extrapolables a otro hardware.
- Los pesos son solo de texto y tool calling; el encoder de visión se ha omitido, por lo que no hay capacidades multimodales.
- En turnos de codificación acotados (max_tokens=1536 o 2048), el modelo puede consumir todo el presupuesto dentro del bloque de razonamiento (etiquetas think) a menos que se reserve aproximadamente la mitad de max_tokens para la implementación.
- La licencia mistral-5-ecosystem-open-weight-license es de tipo "other" y hereda las restricciones del modelo base; deben revisarse los términos de LICENSE.md antes de cualquier uso comercial.
- La build depende de soporte nemochonk en mlx-lm u oMLX con parches mtp nativos; sin ellos no carga.
- El recuento de parámetros no está verificado y no debe usarse para inferir el tamaño de los pesos ni la VRAM.
- El modelo puede alucinar; no se han documentado sesgos específicos en la información disponible.
- La longitud de contexto no está disponible en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/sh0wie/NemoChonk-Nano-95B-A7B-Preview-Q4-MXFP4-MTP-MLX
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Build Q8 MLX: https://huggingface.co/sh0wie/NemoChonk-Nano-95B-A7B-Preview-Q8-MXFP4-MTP-MLX
- Build Q6 MLX: https://huggingface.co/sh0wie/NemoChonk-Nano-95B-A7B-Preview-Q6-MXFP4-MTP-MLX
- Licencia: LICENSE.md (en el repositorio de Hugging Face)
