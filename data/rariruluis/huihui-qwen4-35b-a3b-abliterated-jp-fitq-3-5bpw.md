# rariruluis/Huihui-Qwen4-35B-A3B-Abliterated-JP-FITQ-3.5bpw

## Resumen

Huihui-Qwen4-35B-A3B-Abliterated-JP-FITQ-3.5bpw es una cuantización en formato FITQ 1.0 a 3,5 bits por peso de un ajuste fino en japonés del checkpoint abliterado de Huihui sobre Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) con 35.000 millones de parámetros totales y 3.000 millones activos. Lo publica el usuario rariruluis, que parte del BF16 original de huihui-ai/Huihui-Qwen4-35B-A3B-abliterated, lo ajusta para japonés y lo cuantiza una sola vez directamente a FITQ, sin pasar por GGUF intermedio.

El modelo conserva la ventana nativa de 1.048.576 tokens (1M) e incorpora una tabla Engram de 4 bits y un bloque de predicción multi-token (MTP). Adicionalmente distribuye un codificador de visión BF16 opcional (333 tensores `model.visual.*`, 893.179.552 bytes) que añade entrada de imagen sin modificar los pesos de texto, por lo que el pipeline declarado es image-text-to-text.

Su relevancia práctica es doble: por un lado, es una de las pocas implementaciones cuantizadas a 3,5 bpw de un MoE de 35B con contexto de 1M ejecutable en una única GPU de 64 GiB; por otro, documenta de forma reproducible el parche CUDA de TensorFold que elimina el límite de 262.144 tokens del runtime de Qwen4 MoE y carga el codificador visual por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) Qwen4, transformer con bloque MTP y tabla Engram de 4 bits |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | 1.048.576 tokens nativos (límite de runtime de 262.144 tokens sin el parche de TensorFold) |
| Tipos de cuantizacion | FITQ 1.0 a 3,5 bits por peso (3.5 bpw) |
| Idiomas soportados | Japonés (ja) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | FITQ (`model.fitq`) + safetensors BF16 para el codificador de visión (`vision/model.safetensors`) |

## Arquitectura y entrenamiento

El modelo base es un MoE Qwen4 de 35B parámetros totales con 3B activos por token. Sobre el checkpoint BF16 abliterado de Huihui se realizó un ajuste fino en japonés siguiendo el método descrito en la model card de Aikimi, pero con particiones de datos, ejemplos originales, lista de vocabulario y ajustes de optimización propios; no se reutilizaron pesos GGUF ni FITQ previos. Los conjuntos de datos declarados son CohereForAI/aya_dataset, OpenAssistant/oasst1, SkelterLabsInc/JaQuAD y kunishou/databricks-dolly-15k-ja. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF o DPO.

Tras el ajuste, los pesos BF16 se cuantizaron una única vez a FITQ 1.0. El archivo FITQ contiene los pesos de texto en japonés, una tabla Engram de 4 bits y un bloque de predicción multi-token (MTP). El codificador de visión se distribuye aparte, repackado sin conversión desde la revisión original de Huihui, y verificado byte a byte contra los tensores fuente. La decodificación especulativa implícita en el bloque MTP y la tabla Engram son las innovaciones técnicas destacadas junto con el parche CUDA de TensorFold, que eleva el límite de runtime de 262.144 a 1.048.576 tokens para Qwen4 MoE y carga el codificador visual de forma independiente.

## Capacidades

- Generación de texto conversacional en japonés e inglés, con soporte de chat multi-turno.
- Razonamiento y matemáticas (capacidad heredada del modelo base Qwen4-35B-A3B; sin benchmarks publicados en esta ficha).
- Generación de código (capacidad heredada del modelo base; sin evaluación específica publicada).
- Entrada de imagen a través del codificador de visión opcional: el pipeline es image-text-to-text y el servidor acepta `image_url` con data URLs base64.
- Contexto largo real de hasta 1.048.576 tokens, validado con una tarea de recuperación de un código de seis dígitos insertado al ~39% de un prompt japonés de 1.048.512 tokens.
- Presupuesto de visión por defecto de cuatro imágenes y 4.096 tokens visuales en total por petición.
- Compatibilidad con la API OpenAI (`/v1/chat/completions`) mediante el servidor TensorFold incluido.
- Concurrencia configurable (`--parallel 4` como techo) con memoria KV compartida por GPU.
- Modo "abliterated": el checkpoint base de Huihui elimina direcciones de rechazo, lo que reduce las negativas del modelo (ver limitaciones).

## Casos de uso

- Atención al cliente en japonés: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a su ventana de 1M tokens, lo que permite arrastrar historiales extensos o documentación de producto sin truncar. La naturaleza abliterada reduce rechazos en consultas sensibles, algo relevante en soporte.
- Procesamiento de documentos legales o técnicos en japonés: con 1.048.576 tokens de contexto se pueden cargar contratos, manuales o expedientes completos y hacer preguntas de recuperación; la prueba de recuperación a 1M tokens demuestra que el modelo localiza información insertada en pasajes repetidos.
- Análisis de imágenes con texto asociado (facturas, capturas, formularios): el codificador de visión BF16 permite extraer dígitos y texto de imágenes; en las pruebas leyó correctamente ocho imágenes individuales y devolvió los dígitos exactos en siete de ocho pares de imágenes distintas.
- Despliegue en una sola GPU de 64 GiB: al ocupar 28,1 GB el repositorio y estar cuantizado a 3,5 bpw, cabe en tarjetas como CMP 170HX o RTX PRO 6000 Blackwell, lo que lo hace viable para equipos con una única GPU de gama profesional.
- Generación de texto en japonés de alto rendimiento: con TensorFold optimizado alcanza 192,86 tok/s a 4.096 tokens de entrada en una RTX PRO 6000 Blackwell, adecuado para servicios de generación interactiva.
- Integración en pipelines con API compatible OpenAI: el servidor expone `/v1/chat/completions` con `model: jp`, lo que permite sustituir un endpoint OpenAI por este modelo local sin reescribir el cliente; se ha probado a través de LiteLLM con streaming.
- Investigación sobre cuantización extrema de MoE: el modelo sirve como referencia reproducible para estudiar el impacto de 3,5 bpw en un MoE de 35B con contexto de 1M, con scripts de verificación y checksums incluidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de rendimiento proporcionados son de velocidad y de tareas de recuperación específicas:

| Prueba | Resultado |
|---|---|
| Recuperación de código de 6 dígitos en prompt japonés de 1.048.512 tokens | 859430 recuperado en 181,4 s y 181,8 s en dos CMP 170HX independientes |
| Lectura de 8 imágenes individuales (PNG, JPEG, WebP) | 8/8 correctas |
| Lectura de dígitos en 8 pares de imágenes distintas | 7/8 exactos; un par leído como 460283381064 en lugar de 460218381064 |
| Chat con imagen en pasaje inglés repetido (1.000.052 tokens de entrada) | 745219 leído; 213,35 s end-to-end con 34,38 s en cola; 175,7 s sin cola |
| Decode a 4.096 tokens de entrada, RTX PRO 6000 Blackwell, FITQ baseline | 153,02 tok/s |
| Decode a 4.096 tokens de entrada, RTX PRO 6000 Blackwell, FITQ optimizado | 192,86 tok/s (+26,0%) |
| Comparación con llama.cpp a 4.096 tokens de entrada | 192,86 tok/s (FITQ optimizado) frente a 166,82 tok/s (llama.cpp); primer token en 185,3 ms frente a 463,2 ms |

## Requisitos de hardware

- VRAM estimada: el repositorio completo ocupa 28,1 GB; los pesos de texto FITQ a 3,5 bpw más el codificador de visión BF16 (893 MB) caben en una GPU de 64 GiB con margen para KV cache de contexto largo.
- GPU recomendadas: NVIDIA CMP 170HX (64 GiB), RTX PRO 6000 Blackwell (usada en los benchmarks de velocidad) y, en general, GPUs Ampere o superiores de 64 GiB. El quick start está probado en Linux x86-64 con una sola GPU Ampere de 64 GiB.
- Contexto de 1M: cuatro ventanas completas de 1M simultáneas no caben en una sola tarjeta de 64 GiB; la memoria KV se comparte por GPU y cada petición reserva espacio para su prompt real y la respuesta solicitada.
- Opciones de despliegue: servidor propio de TensorFold incluido en el repositorio (`runtime/serve.sh`), con API compatible OpenAI en `http://127.0.0.1:17654/v1/chat/completions`. Requiere Zig 0.17.0, CUDA 13.1 con cuBLASLt, Git y `hf`; el paso opcional de JPEG/WebP necesita `curl`, `dpkg-deb`, CMake, compilador de C y Make.
- Latencia y throughput: 192,86 tok/s de decode a 4.096 tokens de entrada en RTX PRO 6000 Blackwell con TensorFold optimizado; primer token en 185,3 ms. Para 1M tokens, la recuperación completa tarda ~181 s en CMP 170HX.
- Presupuesto por defecto del servidor: cuatro imágenes y 4.096 tokens visuales en total por petición; `--max-tokens 32768` como presupuesto de respuesta; `--parallel 4` como techo de concurrencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Huihui-Qwen4-35B-A3B-Abliterated-JP-FITQ-3.5bpw (este) | 35B totales / 3B activos | 1.048.576 tokens | FITQ 3,5 bpw | Apache 2.0 | Hugging Face, 120 descargas |
| huihui-ai/Huihui-Qwen4-35B-A3B-abliterated (base) | 35B totales / 3B activos | no disponible en esta ficha | BF16 | no disponible en esta ficha | Hugging Face |
| Aikimi/Huihui-Qwen4-35B-A3B-Abliterated-JP-GGUF | 35B totales / 3B activos | no disponible en esta ficha | GGUF (variantes ajustadas por separado) | no disponible en esta ficha | Hugging Face |

La diferencia clave frente a Aikimi es el formato: este modelo usa FITQ 1.0 en una sola cuantización desde BF16, mientras que Aikimi ajustó cada variante GGUF por separado. Frente al base de Huihui, añade el ajuste fino en japonés, la tabla Engram de 4 bits, el bloque MTP y el codificador de visión opcional.

## Limitaciones y advertencias

- El checkpoint es "abliterated": se han eliminado direcciones de rechazo del modelo base, lo que reduce las negativas ante solicitudes sensibles. En producción conviene añadir filtros de contenido propios.
- Riesgo de alucinación no evaluado: no hay benchmarks publicados de fidelidad factual; la prueba de recuperación a 1M tokens es una tarea específica y no mide precisión en documentos arbitrarios de un millón de tokens.
- El contexto nativo es de 1.048.576 tokens, pero el runtime de Qwen4 MoE tiene un límite de 262.144 tokens salvo que se aplique el parche CUDA de TensorFold en el commit exacto indicado.
- El modelo está ajustado para japonés e inglés; no se declara soporte para otros idiomas y el rendimiento fuera de esos dos idiomas no está documentado.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base abliterated y los datasets de ajuste pueden tener condiciones propias que deben revisarse antes de un despliegue comercial.
- El codificador de visión debe mantenerse en `vision/`, separado de `model.fitq`; el servidor por defecto solo acepta imágenes locales o data URLs base64, y la descarga de imágenes HTTPS públicas requiere `--vision-urls`.
- El ejemplo de servidor se enlaza a localhost; exponerlo a red requiere configuración adicional de seguridad.
- El despliegue depende de un stack específico (Zig 0.17.0, CUDA 13.1, TensorFold en commits concretos); no se documentan integraciones con vLLM, TGI u Ollama.
- La cuantización a 3,5 bpw puede degradar la calidad respecto al BF16 original; no se proporcionan métricas de perplejidad ni comparativas de calidad en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rariruluis/Huihui-Qwen4-35B-A3B-Abliterated-JP-FITQ-3.5bpw
- README en japonés: https://huggingface.co/rariruluis/Huihui-Qwen4-35B-A3B-Abliterated-JP-FITQ-3.5bpw/blob/main/README_ja.md
- Archivos del repositorio: https://huggingface.co/rariruluis/Huihui-Qwen4-35B-A3B-Abliterated-JP-FITQ-3.5bpw/tree/main
- Evaluación (eval-ja.json): https://huggingface.co/rariruluis/Huihui-Qwen4-35B-A3B-Abliterated-JP-FITQ-3.5bpw/blob/main/eval-ja.json
- Modelo base: https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated
- Revisión concreta del base: https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated/tree/ab982bc91941d8fb1404683ba9e8d3baef3ebe39
- FITQ 1.0: https://github.com/Morrowmake/fitq
- Model card de Aikimi (método): https://huggingface.co/Aikimi/Huihui-Qwen4-35B-A3B-Abliterated-JP-GGUF/tree/c48dedf215777bc705a9db2c41a457d61a1eb940
- Write-up de Aikimi: https://note.com/aikimi/n/n41d67a9760a5
- TensorFold (commit exacto): https://github.com/rluisr/TensorFold/tree/eecf0918bfa46a0442b7ea73fd680d99e9c34d57
- TensorFold (baseline FITQ): https://github.com/rluisr/TensorFold/tree/11cec81922427836e582af5a6f73cbfaed56e8f2
- TensorFold (optimizado): https://github.com/rluisr/TensorFold/tree/8a0dfe22f2cea0f7c2240cbf7b52b
- PR de optimización: https://github.com/aktor-lab/TensorFold/pull/5
- PR upstream: https://github.com/ashhart/TensorFold/pull/7962
- Parche CUDA 1M + visión: https://huggingface.co/rariruluis/Huihui-Qwen4-35B-A3B-Abliterated-JP-FITQ-3.5bpw/blob/main/runtime/qwen4-1m-vision.patch
- Checksums de visión: https://huggingface.co/rariruluis/Huihui-Qwen4-35B-A3B-Abliterated-JP-FITQ-3.5bpw/blob/main/vision/SHA256SUMS
- Checksum de texto: https://huggingface.co/rariruluis/Huihui-Qwen4-35B-A3B-Abliterated-JP-FITQ-3.5bpw/blob/main/model.fitq.sha256
- Resultados de verificación: https://huggingface.co/rariruluis/Huihui-Qwen4-35B-A3B-Abliterated-JP-FITQ-3.5bpw/blob/main/runtime/verification.json
- Procedencia del codificador: https://huggingface.co/rariruluis/Huihui-Qwen4-35B-A3B-Abliterated-JP-FITQ-3.5bpw/blob/main/vision/source.json
- Script de reproducción: https://huggingface.co/rariruluis/Huihui-Qwen4-35B-A3B-Abliterated-JP-FITQ-3.5bpw/blob/main/runtime/check.py
