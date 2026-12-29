# vcruz305/Qwen4-35B-A3B-SAGE-REXL3-4.65bpw

## Resumen

Qwen4-35B-A3B-SAGE-REXL3-4.65bpw es una cuantización de precisión mixta en formato EXL3/REXL3, a 4,65 bits por peso, del modelo multimodal `Qwen/Qwen4-35B-A3B`, publicada por el usuario `vcruz305`. El modelo base es un MoE híbrido de 40 capas que combina Gated DeltaNet y atención completa dispersa QSA, con 256 expertos enrutados top-8 más un experto compartido, codificador visual ViT y cabeza especulativa MTP integrada.

El paquete ocupa 23,42 GB en dispositivo (3 shards de tronco más un parche de mezclador MTP) y añade un sidecar de 40,96 GB en BF16 sin cuantizar con la tabla de n-gramas hasheada, que por defecto se transmite desde NVMe y no consume VRAM dedicada. Está dimensionado para GPUs de 32 GB (RTX 5090) y 1x DGX Spark con la ventana nativa completa de 262.144 tokens.

Su relevancia radica en que permite ejecutar un MoE multimodal de contexto largo en hardware de consumo, con una pérdida de calidad medida frente al checkpoint BF16 original de 93,70 % de acuerdo top-1 y una KLD media de 0,0290. La receta de servicio y los scripts están publicados en el repositorio del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen4MoeForConditionalGeneration`: híbrido Gated DeltaNet + QSA (atención completa dispersa), MoE de 40 capas, codificador visual ViT, cabeza MTP |
| Parametros totales | 35B (denominación del modelo base; recuento de parámetros sin verificar según la plataforma) |
| Parametros activos | A3B (3B, según la denominación del modelo base; no disponible como dato verificado) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | EXL3/REXL3, 4,65 bits por peso; la tabla de n-gramas permanece en BF16 |
| Idiomas soportados | Inglés y multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (3 shards de tronco, parche de mezclador MTP y `ngram_embedding.safetensors`) |

Datos adicionales del empaquetado:

| Parametro | Valor |
|---|---|
| Modelo base | `Qwen/Qwen4-35B-A3B` @ `c06f0c19d9411aba77f8d5948f69ae825c7161cb` |
| Cabeza MTP | `Qwen/Qwen4-35B-A3B` @ `e45bb9529f2e` (actualización MTP 1207) |
| Huella en dispositivo | 23.420.371.996 bytes (21,81 GiB / 23,42 GB) |
| Sidecar en host | 40.960.917.784 bytes (38,15 GiB / 40,96 GB), BF16 |
| Tamaño total en disco | 64.398.242.804 bytes (64,4 GB) |
| Librería | exllamav3 |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base es un transformer híbrido con dos mecánicas de atención alternadas en 40 capas: Gated DeltaNet (estado recurrente lineal) y QSA, una atención completa dispersa que se aplica en 10 capas más una capa MTP. La capa MoE cuenta con 256 expertos enrutados con selección top-8 y un experto compartido, lo que reduce el cómputo activo por token. El codificador visual ViT habilita la entrada de imagen junto con texto, y la cabeza MTP (Multi-Token Prediction) actúa como borrador integrado para decodificación especulativa.

El repack preserva todos los pesos, el tokenizador, la plantilla de chat y las definiciones de arquitectura del modelo original. La única modificación es la precisión numérica de los tensores lineales residentes en dispositivo, cuantizados con SAGE, un método de precisión mixta propietario del autor para EXL3 que no está publicado. La tabla de n-gramas hasheada (`ngram_embedding.safetensors`) se mantiene en BF16 sin cuantizar y funciona como tabla de embeddings PLE. Los tensores usan distintos valores de `K` de EXL3 y los kernels leen ese parámetro directamente del tensor de trellis en carga.

No se dispone de información sobre la composición del dataset de entrenamiento, el número de tokens o si el modelo base empleó RLHF o DPO.

## Capacidades

- Generación de texto conversacional multilingüe (el modelo declara inglés y multilingüe).
- Razonamiento multimodal: entrada de imagen y texto con salida de texto (pipeline image-text-to-text).
- Atención de contexto largo de hasta 262.144 tokens nativos.
- Decodificación especulativa mediante la cabeza MTP integrada.
- MoE con 256 expertos enrutados top-8 y un experto compartido.
- Modo thinking heredado del modelo base: la información disponible no detalla su funcionamiento ni menciona etiquetas think.
- Soporte de tool calling y capacidades de agente: no disponible en la información proporcionada.

## Casos de uso

- **Atención al cliente sobre documentación extensa**: el modelo puede gestionar conversaciones multi-turno con hasta 262.144 tokens de contexto, suficiente para incorporar manuales completos o historiales largos sin truncamiento.
- **Análisis de documentos visuales**: gracias al codificador ViT y al pipeline image-text-to-text, permite extraer información de capturas, diagramas o formularios y responder preguntas sobre ellos.
- **Despliegue local en estación de trabajo de 32 GB**: con 21,81 GiB de pesos en dispositivo encaja en una RTX 5090 a contexto completo, ideal para prototipos y desarrollo privado sin servicio externo.
- **Asistente en 1x DGX Spark**: la receta del autor está medida en GB10 a 25 W, con decodificación especulativa DFlash2 que alcanza 184,9 tok/s en código y 145,8 tok/s sostenido en una aplicación web, lo que permite servir el modelo en un equipo compacto.
- **Procesamiento de corpus largos en lote**: la ventana de 262K tokens con caché KV cuantizada en Q4 (unos 6.195 B/token en las capas QSA) hace viable resumir o clasificar documentos extensos en memoria limitada.
- **Serving con EXL3/ExLlamaV3**: el formato permite cargar el modelo en frameworks basados en exllamav3, integrable en pipelines donde se requiera inferencia local con decodificación especulativa.
- **Investigación en cuantización**: el pack documenta el método SAGE con métricas de acuerdo top-1 y KLD frente a BF16, útil como referencia para comparar técnicas de cuantización mixta.

## Benchmarks y rendimiento

Calidad medida frente al checkpoint BF16 `Qwen/Qwen4-35B-A3B` (logits en float64, vocabulario completo):

| Métrica | Valor |
|---|---:|
| Acuerdo top-1 (greedy) | 93,70 % |
| KLD media | 0,0290 |

Rendimiento medido en 1x NVIDIA DGX Spark (GB10, KV BF16 a 262.144 tokens, 25 W, n-gram BF16 residente en memoria):

| Modo | Código (t=0) | Prosa (t=0) | App web sostenida | Sin borrador (t=0) |
|---|---:|---:|---:|---:|
| DFlash2 | 184,9 tok/s (mediana 182,7) | 100,0 tok/s (90,9 DNS) | 145,8 tok/s (16,9K tok) | 59,9 tok/s |
| MTP integrado | 104,1 tok/s | 92,1 tok/s | no disponible | 59,9 tok/s |

No se han publicado resultados de benchmarks de tareas estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- **VRAM de los pesos**: 21,81 GiB residentes en GPU, independientemente del contexto; el sidecar de n-gramas no ocupa VRAM por defecto (streaming desde NVMe).
- **Caché KV**: aproximadamente 6.195 B/token en Q4, 11.827 B/token en Q8 y 22.528 B/token en FP16, más unos 0,25 GiB de estado fijo GDN/conv y 1,5 GiB de scratch de ejecución.
- **Cabe en 24 GB** (RTX 4090, RTX 3090) hasta 64K de contexto con KV en Q4.
- **Cabe en 32 GB** (RTX 5090) con la ventana completa de 262K: unos 25,1 GiB en Q4, 26,4 GiB en Q8 y 29,1 GiB en FP16.
- **48 GB o más / 1x DGX Spark**: 262K completo con KV en FP16 y n-grama en RAM.
- **RAM del host**: 64 GB o más permiten mantener el sidecar en memoria con `EXL3_NGRAM_STREAM=0`.
- **Despliegue**: librería exllamav3; la receta del autor incluye scripts para DGX Spark y RTX 4090. No se mencionan vLLM, llama.cpp ni Ollama para este pack.

## Comparativa con modelos similares

| Modelo | Pesos en dispositivo | Contexto | Cuantización | Licencia |
|---|---|---|---|---|
| Qwen4-35B-A3B-SAGE-REXL3-4.65bpw | 21,81 GiB | 262.144 | EXL3 4,65 bpw | Apache 2.0 |
| Qwen/Qwen4-35B-A3B (BF16) | no disponible | 262.144 | BF16 | Apache 2.0 |

No se dispone de datos de otros modelos de cuantización del mismo base ni de modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El método de cuantización SAGE no está publicado, por lo que su reproducibilidad y comportamiento fuera de los casos medidos no son verificables.
- La calidad se evalúa mediante acuerdo top-1 y KLD frente a BF16; no hay benchmarks de tareas que midan degradación en razonamiento, código o matemáticas.
- El recuento de parámetros de la plataforma no está verificado; no debe inferirse el tamaño de los pesos ni la VRAM a partir de él.
- El sidecar de n-gramas (40,96 GB) requiere almacenamiento NVMe rápido o 64 GB de RAM para evitar streaming lento.
- El soporte de tool calling, agentes y modo thinking no está confirmado en la información disponible.
- Los sesgos del modelo base no están documentados en la ficha.
- Uso comercial permitido por licencia Apache 2.0, siempre que se cumplan los términos del modelo base.

## Enlaces

- Pack cuantizado: <https://huggingface.co/vcruz305/Qwen4-35B-A3B-SAGE-REXL3-4.65bpw>
- Modelo base: <https://huggingface.co/Qwen/Qwen4-35B-A3B>
- Receta de serving: <https://github.com/vcruz305/Qwen4-35B-A3B-SAGE-REXL3-recipe>
- Qwen Cloud (servicio oficial del modelo base): <https://www.qwencloud.com>
