# staccs/Qwen4-35B-A3B-ATX-10GB-3.1bpw-GGUF-Qwencoin

## Resumen

Qwen4-35B-A3B-ATX-10GB-3.1bpw-GGUF-Qwencoin es una cuantización GGUF de 3,1 bits por peso del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario staccs (con el motor TensorFold y el ecosistema llamAmpere de JakeATX). El objetivo es hacer viable un modelo MoE de 35.896.231.808 parámetros totales en tarjetas consumer de 10 GB de VRAM, concretamente la RTX 3080 de 10 GB, manteniendo una ventana de contexto de 262.144 tokens (256K).

La pieza clave es la estrategia de descarga: los expertos enrutados del MoE permanecen en RAM del sistema y se cachean dinámicamente en VRAM mediante el caché automático de expertos de llamAmpere, mientras que la atención, los expertos compartidos y la cabeza de salida se mantienen en el dispositivo. El archivo GGUF pesa 13,95 GB (12,99 GiB) y requiere un runtime específico (llamAmpere v0.8.1 o superior), no siendo compatible con llama.cpp estándar.

Es relevante porque demuestra que un MoE de ~36B con capacidades multimodales (image-text-to-text) y contexto de 256K puede ejecutarse en hardware de gama media-alta de hace varias generaciones, a costa de un formato de cuantización propietario y de una tabla de embeddings N-grama externa que debe descargarse por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), con atención lineal y cabeza MTP integrada; arquitectura base Qwen4-35B-A3B |
| Parametros totales | 35.896.231.808 (35,9B) |
| Parametros activos | no disponible (modelo MoE con expertos enrutados; el número exacto de activos no figura en la información) |
| Longitud de contexto | 262.144 tokens (256K) en configuración de 10 GB; hasta 1M en tarjetas de 24 GB según la model card |
| Tipos de cuantizacion | ATX-3.1bpw (3,1 bits/peso); mezcla interna: AI6.5NL 6,5-bit, AmpInt+ 5-bit, expertos enrutados 2,5-bit y 3-bit, embeddings Q8_0, normas y gates BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (un único archivo de 13.949.677.952 bytes) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) que incorpora atención lineal, expertos compartidos y una cabeza de predicción multi-token (MTP) integrada. La model card menciona además una tabla de embeddings N-grama por capa de 20B parámetros, que el autor del modelo base separa del archivo principal y distribuye como artefacto companion. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

La innovación de esta ficha no está en el entrenamiento sino en la cuantización: el layout ATX distribuye precisión de forma selectiva (atención sensible, expertos compartidos y cabeza de salida en 6,5 y 5 bits; expertos enrutados en una mezcla Hessiana ponderada de 80 tensores a 2,5 bits y 40 a 3 bits; embeddings en Q8_0; normas en BF16). El runtime llamAmpere añade caché automático de expertos en VRAM, caché KV de 4 bits SJ-KVaRN y streaming bajo demanda de la tabla N-grama desde SSD NVMe sin consumir VRAM.

## Capacidades

- Generación de texto y conversación multi-turno.
- Procesamiento image-text-to-text (entrada de imágenes y texto, pipeline declarado en Hugging Face).
- Razonamiento multi-paso y agentes, heredado del modelo base.
- Ventana de contexto de 256K tokens en la configuración de 10 GB, ampliable a 1M en 24 GB.
- Soporte de tool calling / function calling (heredado del base; no detallado en la model card de esta cuantización).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Cabeza MTP integrada para decodificación especulativa.

## Casos de uso

- Asistente de código en estación de trabajo con RTX 3080: el modelo puede mantener contexto de repositorio completo (hasta 256K tokens) en una GPU de 10 GB, útil para revisión de PRs y generación de parches con contexto amplio.
- Análisis de documentos largos con imágenes: al ser image-text-to-text, permite procesar informes escaneados, capturas o diagramas junto con texto extenso en una sola pasada.
- Agente autónomo local con tool calling: el contexto de 256K y la cabeza MTP permiten cadenas de razonamiento largas con llamadas a herramientas, ejecutándose íntegramente en local.
- Investigación en cuantización extrema: sirve como banco de pruebas para estudiar la degradación de un MoE de 36B a 3,1 bits/peso frente a BF16 (la model card reporta desviaciones KLD de la tabla N-grama).
- Procesamiento por lotes de textos largos en hardware consumer: clasificación, resumen y extracción de entidades sobre corpus de decenas de miles de tokens sin necesidad de GPUs de datacenter.
- Chat de atención al cliente con contexto persistente: conversaciones multi-turno con historial largo gracias a la ventana de 256K, siempre que el hardware cumpla los requisitos de RAM del sistema.
- Evaluación comparativa de runtimes: útil para medir latencia y throughput de llamAmpere frente a llama.cpp estándar en el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente aporta métricas de fidelidad de cuantización de la tabla N-grama frente a BF16: la variante 8-bit queda dentro de 0,0003 KLD, la 5-bit dentro de 0,0002 KLD y la 4-bit entre +0,0004 y +0,0008 KLD.

## Requisitos de hardware

- VRAM: 13,15 GiB totales estimados (12,99 GiB de pesos + 0,16 GiB de caché KV fp16 a 8.192 tokens); en la práctica, la configuración de 10 GB reserva unos 9.216 MiB con ~1 GB para el escritorio y ~4,7 GB para el caché de expertos calientes.
- GPU recomendadas: RTX 3080 10 GB (objetivo principal); funciona también en 24 GB y 36 GB; en Strix Halo de 128 GB usa su pool HIP medido de 107,87 GiB.
- Cabe en GPU consumer: sí, en RTX 3080 10 GB y superiores; en 24 GB permite contexto completo hasta 1M.
- RAM del sistema: al menos el tamaño del archivo (13,95 GB) libre, además del sistema operativo, porque los expertos enrutados residen en RAM.
- Almacenamiento: la tabla N-grama se transmite desde SSD NVMe; opciones de 21,76 GB (8-bit), 15,36 GB (5-bit) o 11,52 GB (4-bit).
- Despliegue: llamAmpere v0.8.1+ (Linux y Windows) con builds HIP, Vulkan y Metal; llama.cpp estándar no carga estos archivos. TensorFold (ROCm, MLX, MPS) está en PRs abiertos y aún no ha generado tokens desde ningún checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-ATX-10GB-3.1bpw (esta ficha) | 35,9B totales (MoE) | 256K (10 GB) / 1M (24 GB) | ATX-3.1bpw, solo llamAmpere | Apache 2.0 | 891 descargas, repo de 17 GB |
| Qwen/Qwen4-35B-A3B (base) | 35,9B totales (MoE) | no disponible | safetensors BF16 | Apache 2.0 | modelo oficial |
| Cuantizaciones GGUF estándar del base | 35,9B totales (MoE) | según runtime | Q4_K_M, Q5_K_M, etc. | Apache 2.0 | llama.cpp estándar |

La comparativa con alternativas de otros desarrolladores no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Requiere llamAmpere v0.8.1 o superior; los archivos no cargan en llama.cpp estándar, lo que limita la portabilidad y el soporte de la comunidad.
- La tabla de embeddings N-grama es obligatoria y se descarga aparte (entre 11,52 y 21,76 GB adicionales); sin ella el modelo no funciona correctamente.
- El estado "Circuits mode" figura como `pending bake` y el repo incluye un `model-qwencoin-circuits.safetensors` sin manifiesto que lo cubra, lo que indica un empaquetado incompleto.
- TensorFold (ROCm, MLX, MPS) está en PRs abiertos y no se ha validado la generación de tokens desde ningún checkpoint.
- La cuantización a 2,5-3 bits en expertos enrutados introduce degradación de calidad; solo se documenta la fidelidad de la tabla N-grama, no la del modelo completo.
- El rendimiento depende críticamente de la RAM del sistema y de la velocidad del SSD NVMe, no solo de la GPU.
- Riesgo de alucinación y sesgos del modelo base: no documentados en esta ficha.
- Idiomas soportados no especificados; no se garantiza cobertura multilingüe.
- Licencia Apache 2.0 permite uso comercial, pero el runtime llamAmpere y el ecosistema TensorFold tienen sus propias condiciones que deben revisarse.
- Solo 891 descargas y 0 likes: ecosistema muy incipiente, con riesgo de falta de mantenimiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/Qwen4-35B-A3B-ATX-10GB-3.1bpw-GGUF-Qwencoin
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Tabla N-grama companion: https://huggingface.co/jakeatx/Qwen4-35B-A3B-ATX-Companions-GGUF
- Runtime llamAmpere: https://github.com/JakeATX/llamAmpere
- Releases de llamAmpere: https://github.com/JakeATX/llamAmpere/releases
- Motor TensorFold: https://github.com/staccDOTsol/TensorFold
- PR TensorFold #4: https://github.com/staccDOTsol/TensorFold/pull/4
- PR TensorFold #5: https://github.com/staccDOTsol/TensorFold/pull/5
- PR TensorFold #6: https://github.com/staccDOTsol/TensorFold/pull/6
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
