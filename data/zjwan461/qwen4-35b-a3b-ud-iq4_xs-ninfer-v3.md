# zjwan461/Qwen4-35B-A3B-UD-IQ4_XS-NInfer-v3

## Resumen

Qwen4-35B-A3B-UD-IQ4_XS-NInfer-v3 es un artefacto de inferencia en formato `.ninfer` (contenedor propio del motor ninfer) derivado del modelo Qwen4-35B-A3B de Qwen, en su cuantización Unsloth UD-IQ4_XS. Lo publica el usuario zjwan461 y no es un modelo entrenado desde cero, sino una conversión de formato que preserva los bloques GGUF originales sin recuantizar. El contenedor es autocontenido e incluye el backbone de texto, la cabeza MTP, la cabeza proposal, la tabla n-gram/PLE y una torre de visión de 27 capas.

El modelo base pertenece a la familia Flash-Next de Qwen, con arquitectura MoE de 35.000 millones de parámetros totales y 3.000 millones activos, atención híbrida (Gated DeltaNet, QSA), hyper-connections y capacidad declarada de contexto de hasta 1 millón de tokens. La conversión está optimizada para el motor ninfer sobre GPU NVIDIA con arquitectura sm_89 (RTX 4080 SUPER), usando decodificación especulativa con MTP y cabeza proposal.

Su relevancia práctica es acotada pero concreta: permite ejecutar un MoE multimodal de 35B en una GPU de consumo de 32 GB con decodificación especulativa integrada, a costa de depender de un motor de inferencia concreto y de un formato propietario. La ficha se centra en los datos verificables del artefacto y del modelo base tal como aparecen en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4ExpForCausalLM (model_type: qwen4_exp_text), familia Flash-Next; MoE con atención híbrida (Gated DeltaNet, QSA), hyper-connections y MTP |
| Parametros totales | 35B (nombre del modelo; 32.934 objetos de parámetro en el contenedor) |
| Parametros activos | 3B (según la nomenclatura A3B) |
| Longitud de contexto | Hasta 1M declarado como capacidad; en la configuración de ejemplo se usa `--max-context 16384` |
| Tipos de cuantizacion | IQ4_XS (gate/up de expertos), Q4_K (down de expertos), Q5_K, Q6_K, Q8_0, IQ4_NL (tabla n-gram/PLE), BF16 (norm, router, embeddings, cabezas, torre de visión) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.ninfer` (contenedor propio del motor ninfer); el origen es GGUF UD-IQ4_XS de Unsloth más `mmproj-BF16.gguf` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE de la familia Flash-Next. La información disponible indica atención híbrida con Gated DeltaNet (GDN) y QSA, además de hyper-connections, MTP (multi-token prediction) con cabeza de borrador y una cabeza proposal para decodificación especulativa. El artefacto incluye también una tabla n-gram/PLE embebida de 160.003.584 filas por 128 dimensiones en formato IQ4_NL (72 bytes por fila, 11,52 GB) y una torre de visión de 27 capas en BF16.

No se dispone de datos sobre el entrenamiento del modelo base: número de tokens, composición del dataset, uso de RLHF o DPO, ni detalles del procedimiento de alineación. Tampoco hay información sobre el proceso de cuantización de Unsloth más allá de que es UD-IQ4_XS. La conversión a `.ninfer` fue realizada por el autor del repositorio en 78 segundos, con copia directa de bloques sin recuantización, y produce 1.191 objetos y 1.171 tensores.

## Capacidades

- Generación de texto y razonamiento en el modelo base (capacidades específicas no detalladas en la información disponible).
- Procesamiento multimodal de imagen y texto: el pipeline declarado es `image-text-to-text` y el contenedor incluye torre de visión de 27 capas.
- Decodificación especulativa con MTP (7 borradores por ronda en la configuración de ejemplo) y cabeza proposal para generar candidatos.
- Tabla n-gram/PLE embebida para residencia en RAM como apoyo a la inferencia.
- Contexto largo: capacidad declarada de hasta 1M tokens, limitada en la práctica por `--max-context` y la capacidad de KV.
- Soporte de concurrencia múltiple en el servidor ninfer (ejemplo con `--max-concurrency 2` y caché de prefijos compartidos).
- No se detalla en la información disponible si el modelo base soporta tool calling, function calling o modo de razonamiento explícito.

## Casos de uso

- Inferencia multimodal de imagen y texto en GPU de consumo: el contenedor incluye la torre de visión y se ha probado con una imagen PNG renderizada con texto ("QWEN 42"), respondiendo correctamente con 265,4 tok/s de decode y 113 ms de TTFT en RTX 4080 SUPER. Es adecuado para prototipos de OCR, descripción de imágenes y preguntas sobre capturas.
- Servicio local de chat con contexto largo: con `--max-context 16384` y KV en int8, el modelo cabe en 32 GB de VRAM y permite conversaciones multi-turno con caché de prefijos (87,6% y 96,0% de acierto en el ejemplo de concurrencia). Útil para asistentes locales con privacidad de datos.
- Evaluación de decodificación especulativa: el artefacto está diseñado para medir y aprovechar MTP más cabeza proposal (aceptación del 42,5% al 52,5% en las pruebas). Adecuado para investigación sobre latencia de inferencia en MoE.
- Prototipado de pipelines RAG con documentos largos: la ventana de contexto configurable y el prefill de 6,4k tok/s permiten procesar prompts de varios miles de tokens con TTFT inferior a 1 segundo en prompts de 6.129 tokens.
- Benchmarking de cuantizaciones: el repositorio compara explícitamente con una versión `q4v` (43,94 GB) y ofrece un `conversion.json` con el origen de cada tensor, lo que sirve para estudios de precisión frente a tamaño.
- Despliegue en entornos Windows con CUDA: los tags incluyen `windows`, `cuda` y `sm89`, y el motor se compila con `-DCMAKE_CUDA_ARCHITECTURES=89`, orientado a estaciones de trabajo con RTX 40.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card indica explícitamente que "la calidad no ha sido evaluada de forma independiente" y que la comparación de precisión con la versión `q4v` requiere medir con `ninfer-perplexity`.

Los únicos datos de rendimiento disponibles son de velocidad y memoria en RTX 4080 SUPER (32 GB, sm_89, CUDA 13.4), con KV int8, expertos en VRAM, tabla en RAM y MTP con 7 borradores adaptativos:

| Escenario | Resultado |
|---|---|
| Carga | 14 s; pesos en dispositivo 20,15 GiB |
| Prompt corto (29 tokens / 128 salida) | decode 262,0 tok/s; aceptación 48,0% (71/148) |
| Prompt de 3.273 tokens / 128 salida | prefill 6,33k tok/s; decode 244,7 tok/s; aceptación 52,5% |
| Prompt de 6.129 tokens / 192 salida | prefill 6,41k tok/s; decode 239,7 tok/s; aceptación 42,5%; TTFT 958 ms |
| Imagen PNG ("QWEN 42") | respuesta correcta; decode 265,4 tok/s; TTFT 113 ms |
| Concurrencia con prefijo compartido | acierto 87,6% / 96,0%; TTFT 202 / 144 ms; decode 232–237 tok/s |
| Memoria | KV 32.768 tokens int8; runtime 3,40 GiB; 5,84 GiB libres |

Frente a la versión `q4v` en la misma tarjeta: decode de 192–198 a 240–265 tok/s y prefill de 3,3–4,0k a 6,4k tok/s.

## Requisitos de hardware

- VRAM en dispositivo: 20,15 GiB de pesos residentes; el resto del contenedor (11,52 GB de tabla n-gram/PLE) se mantiene en RAM con `--ngram-residency ram`.
- Memoria del sistema: se recomienda al menos 48 GB de RAM para alojar la tabla de 11,52 GiB junto con los pesos.
- GPU probada: RTX 4080 SUPER de 32 GB (sm_89). El motor se compila con `-DCMAKE_CUDA_ARCHITECTURES=89`; no se documentan pruebas en A100, H100 ni otras arquitecturas.
- Cabe en GPU de consumo de 32 GB; no se indica si cabe en tarjetas de 24 GB (los pesos residentes son 20,15 GiB más KV y runtime, por lo que 24 GB queda muy justo o inviable con la configuración documentada).
- Despliegue: motor ninfer (`ninfer-serve`), compilado desde `iamwavecut/ninfer-all` o desde la rama `feat/qwen4-upstream-engine` del fork. No se menciona compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: TTFT de 113 ms a 958 ms según longitud de prompt; decode de 232 a 265 tok/s; prefill de 6,33k a 6,41k tok/s en la configuración probada.
- Restricciones operativas: `--ngram-residency ram` es obligatorio para evitar caídas a ~23 tok/s; `--expert-residency host` exige `--max-concurrency 1`; `--kv-capacity auto` llena la VRAM hasta dejar `--kv-headroom-mib`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-UD-IQ4_XS-NInfer-v3 (este) | 35B totales / 3B activos | Hasta 1M declarado | `.ninfer` (33,16 GB) | Apache-2.0 | HF; motor ninfer |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | Hasta 1M declarado | Safetensors/BF16 (no detallado) | Apache-2.0 | HF |
| Qwen4-35B-A3B-GGUF UD-IQ4_XS (Unsloth) | 35B totales / 3B activos | Hasta 1M declarado | GGUF en dos shards | Apache-2.0 | HF |
| Versión `q4v` del mismo autor | 35B totales / 3B activos | Hasta 1M declarado | `.ninfer` (43,94 GB) | Apache-2.0 | No disponible en la información |

La diferencia clave entre este artefacto y el GGUF de origen es el formato de contenedor y la integración de MTP, proposal y tabla n-gram en un único archivo. Frente a la versión `q4v`, reduce 10,8 GB de tamaño total y 1,35 GiB de VRAM, y añade la cabeza proposal. No hay datos de rendimiento de calidad para comparar con otros modelos de la misma categoría.

## Limitaciones y advertencias

- Calidad no evaluada: no hay benchmarks de precisión ni perplejidad publicados; la model card lo reconoce explícitamente.
- La decodificación especulativa no garantiza salida idéntica bit a bit: la verificación preserva la distribución, pero los empates en ULP de BF16 pueden invertir algún token.
- No incluye componente DFlash2; `--spec dflash2` requiere un drafter externo de RadixArk/incoai.
- La ventana de 1M tokens es una capacidad del modelo, no una garantía: el contexto efectivo depende de `--max-context` y de la capacidad de KV configurada.
- Dependencia de un motor concreto (ninfer) y de una arquitectura CUDA específica (sm_89); no hay soporte documentado en otros motores ni en otras arquitecturas de GPU.
- La tabla n-gram/PLE ocupa 11,52 GiB de RAM; sin suficiente memoria del sistema el rendimiento cae drásticamente o el arranque falla.
- Restricciones de concurrencia: los expertos en host exigen concurrencia 1; la gestión automática de KV puede agotar la VRAM.
- Licencia Apache-2.0 heredada del modelo base de Qwen; el repositorio es una conversión de formato, no un modelo propio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; no hay evidencia de uso en producción.
- No se especifican los idiomas soportados ni sesgos conocidos del modelo base en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/zjwan461/Qwen4-35B-A3B-UD-IQ4_XS-NInfer-v3
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF de origen (Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Motor ninfer: https://github.com/iamwavecut/ninfer-all
