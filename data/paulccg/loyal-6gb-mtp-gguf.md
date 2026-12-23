# paulccg/Loyal-6GB-MTP-GGUF

## Resumen

Loyal-6GB-MTP-GGUF es una conversión experimental a GGUF que combina en un único archivo el modelo ternario Loyal 6GB (derivado de LoyalAI/loyal-6gb) con una capa de predicción multi-token (MTP) extraída del borrador Qwen3.8-27B de ggml-org. El objetivo es habilitar decodificación especulativa en llama.cpp sobre CPU sin necesidad de cargar un segundo archivo de borrador, reduciendo el espacio en disco de 7,84 GB a 6,40 GB y los buffers planificados de 7,61 GiB a 6,28 GiB en contexto de 2K con caché F16.

El modelo base emplea pesos ternarios (formato TQ1_0) y comparte las matrices de embedding (Q2_K) y de salida (Q3_K) entre el modelo principal y el predictor, de modo que la capa MTP añade solo 15 tensores del bloque 64. No hubo entrenamiento ni cuantización adicional: es un trabajo de fusión y empaquetado de pesos.

La relevancia radica en que permite medir el impacto real de MTP en hardware de consumo con 6-7 GB de RAM, aunque el propio autor lo marca como experimental y advierte de que el predictor puede costar más tiempo del que ahorra. La licencia es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con pesos ternarios (TQ1_0) más capa de predicción multi-token (MTP) de bloque 64 |
| Parámetros totales | No disponible (recuento de parámetros sin verificar en la ficha de HF) |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la model card; los ejemplos usan 2048 tokens |
| Tipos de cuantización | TQ1_0 (ternaria) para el modelo principal; Q2_K en embeddings y Q3_K en la matriz de salida del predictor; cachés F16 |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp, release b13638) |

## Arquitectura y entrenamiento

El modelo principal es un transformer de pesos ternarios en formato TQ1_0, derivado de LoyalAI/loyal-6gb, que a su vez procede de Qwen3.8-27B. La conversión aplicó la idea de plegado de signos de Mogra AI directamente sobre TQ1_0 y mantuvo los 851 tensores resultantes sin cambios. Sobre esa base se añadieron los 15 tensores del bloque 64 provenientes del borrador Qwen3.8-27B-Q4_0 de ggml-org, que constituyen la capa MTP. El predictor reutiliza los embeddings Q2_K y la matriz de salida Q3_K del modelo objetivo, y conserva sus propios pesos de normalización final en el bloque 64.

No se realizó entrenamiento ni cuantización adicional: el proceso es una fusión de pesos verificada byte a byte (866 digests de tensores documentados). El tokenizador, la plantilla de chat y los 20 campos de arquitectura coinciden con el modelo objetivo. La decodificación especulativa se activa con `--spec-type draft-mtp` y un límite de borrador configurable (`--spec-draft-n-max 2` en el ejemplo del autor).

## Capacidades

- Generación de texto conversacional en llama.cpp, con soporte de modo thinking (desactivable mediante `enable_thinking` en la plantilla de chat).
- Decodificación especulativa con predicción multi-token integrada en el mismo archivo GGUF.
- Ejecución en CPU con llama-server, sin necesidad de GPU (`-ngl 0`).
- Compatibilidad con el tokenizador y la plantilla de chat de Qwen3.8-27B.
- No se documentan capacidades de visión, audio, tool calling ni agentes en la información disponible.

## Casos de uso

- Medición de MTP en hardware de consumo: el modelo está pensado para que desarrolladores con 6-7 GB de RAM libre comparen la aceptación de tokens propuestos frente a la versión sin MTP (Loyal-6GB-TQ1_0-GGUF) y decidan si la decodificación especulativa compensa en su máquina.
- Chat local en CPU: con llama-server b13638, contexto de 2K, un slot y thinking desactivado, el modelo ofrece una alternativa de 6,40 GB que cabe en equipos sin GPU dedicada.
- Integración en pipelines de CI para validación de conversiones GGUF: los scripts de conversión (MIT) y los ficheros de verificación (tensors.json, verification.json) permiten reproducir y auditar la fusión de pesos en entornos automatizados.
- Conversión incremental de modelos existentes: el conversor `add-mtp.mjs` (Node.js 22+) permite añadir la capa MTP a una copia local de Loyal 6GB descargando solo 239 MB, útil para usuarios que ya tienen el modelo base.
- Experimentación con decodificación especulativa en llama.cpp: el modelo sirve como banco de pruebas para medir tasas de aceptación de borradores en prompts de suma y conteo, donde el autor reporta 22 de 23 tokens aceptados.
- Despliegue de bajo presupuesto en servidores sin acelerador: el ejemplo oficial arranca en 127.0.0.1:8080 con 4 hilos de CPU y caché F16, adecuado para prototipos y demos internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo reporta una prueba piloto con dos hilos de CPU y decodificación greedy: con el archivo combinado se aceptaron 22 de 23 tokens propuestos, y con el borrador separado 22 de 22. No hay resultados en GPU, móvil ni contexto largo.

## Requisitos de hardware

- VRAM/RAM estimada: 6,28 GiB de buffers planificados en CPU a 2K con caché F16; pico de RAM de 6,61 GiB durante dos prompts cortos (frente a 6,24 GiB en la versión sin MTP y 8,00 GiB con borrador separado).
- GPU recomendadas: no disponible; el autor no ha probado GPU.
- Cabe en GPU de consumo: no disponible (sin pruebas).
- Opciones de despliegue: llama.cpp release b13638 (llama-server), con flags `--fit off --no-repack --no-mmproj -ngl 0 -ngld 0 -fa on`; también conversor Node.js para añadir MTP a copias locales.
- Latencia y throughput: no disponibles; el piloto usó dos hilos de CPU sin warmup y no publica cifras de velocidad.

## Comparativa con modelos similares

| Modelo | Tamaño en disco | Buffers planificados (2K, F16) | Pico RAM (piloto) | Licencia |
|---|---:|---:|---:|---|
| Loyal-6GB-MTP-GGUF (este) | 6,40 GB | 6,28 GiB | 6,61 GiB | Apache 2.0 |
| Loyal-6GB-TQ1_0-GGUF (sin MTP) | 6,16 GB | 6,04 GiB | 6,24 GiB | Apache 2.0 |
| Loyal 6GB + borrador ggml-org separado | 7,84 GB | 7,61 GiB | 8,00 GiB | Apache 2.0 |

La ventaja del archivo combinado es el ahorro de 1,44 GB en disco y de 1,33 GiB de buffers frente a la instalación con borrador separado, a cambio de un coste de 0,24 GB y 0,24 GiB sobre la versión sin MTP. No se dispone de comparativas con otros modelos de la misma categoría.

## Limitaciones y advertencias

- Modelo experimental: el propio autor advierte de que la capa de predicción puede costar más tiempo del que ahorra.
- Sin pruebas en GPU, móvil ni contexto largo; todos los datos de memoria provienen de CPU Linux con contexto de 2K.
- Las pruebas de aceptación se limitaron a prompts triviales de suma y conteo; no hay evidencia de comportamiento en conversaciones reales.
- El borrador integrado tiene sus propios pesos de normalización final, por lo que sus propuestas pueden diferir de las del borrador separado.
- El recuento de parámetros no está verificado en Hugging Face; no debe inferirse tamaño de pesos ni VRAM a partir de él.
- Idiomas soportados no disponibles; el comportamiento multilingüe no está documentado.
- Licencia Apache 2.0 para los pesos; los scripts de conversión usan MIT. Es una release independiente no oficial de Loyal AI ni de ggml-org.
- Requiere la release b13638 de llama.cpp; versiones anteriores pueden no soportar `--spec-type draft-mtp`.
- Riesgo de alucinación no evaluado en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/paulccg/Loyal-6GB-MTP-GGUF
- Descarga directa del GGUF: https://huggingface.co/paulccg/Loyal-6GB-MTP-GGUF/resolve/main/Loyal-6GB-TQ1_0-MTP.gguf?download=true
- Modelo base LoyalAI/loyal-6gb: https://huggingface.co/LoyalAI/loyal-6gb
- Borrador ggml-org/Qwen3.8-27B-GGUF: https://huggingface.co/ggml-org/Qwen3.8-27B-GGUF
- Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Versión sin MTP: https://huggingface.co/paulccg/Loyal-6GB-TQ1_0-GGUF
- Herramienta de conversión en navegador: https://paul-cch.github.io/which-gguf/loyal-6gb/#convert
- Comparativa de memoria: https://paul-cch.github.io/which-gguf/loyal-6gb/#mtp
- Conversor en terminal: https://paul-cch.github.io/which-gguf/loyal-6gb/loyal-converter.zip
- Space Which GGUF?: https://huggingface.co/spaces/paulccg/which-gguf
- Idea de plegado de signos de Mogra AI: https://huggingface.co/mogra-ai/loyal-6gb-iphone
- Release llama.cpp b13638: https://github.com/ggml-org/llama.cpp/releases/tag/b13638
- Código y protocolo MTP: https://github.com/paul-cch/which-gguf/tree/main/tools/loyal/mtp
- Fichero de normalización final en llama.cpp: https://github.com/ggml-org/llama.cpp/blob/5c9cd370bbf6c9fa4aaf4a73fd28c89df47d6098/src/models/qwen35.cpp#L687-L702
