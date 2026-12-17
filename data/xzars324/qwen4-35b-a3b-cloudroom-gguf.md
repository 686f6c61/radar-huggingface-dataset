# xzars324/Qwen4-35B-A3B-Cloudroom-GGUF

## Resumen

Qwen4-35B-A3B-Cloudroom-GGUF es un conjunto de cuantizaciones GGUF en un solo archivo del modelo Qwen4-35B-A3B, una arquitectura Mixture-of-Experts (MoE) de Qwen con 55.518.065.792 parámetros totales en pesos y aproximadamente 35B de parámetros nominales (A3B indica unos 3B de parámetros activos por token). La cuantización la firma Cloudroom (autor del repositorio en Hugging Face: xzars324), a partir del modelo base Qwen/Qwen4-35B-A3B, y está orientada a inferencia local en LM Studio, llama.cpp y Ollama.

El valor diferencial del paquete es que cada archivo GGUF es autocontenido: incorpora la matriz de embeddings por capa (Per-Layer Embedding, PLE) dentro del mismo archivo, con 10,73 GiB en IQ4_NL para los builds de 2/3/4 bits y 13,12 GiB en Q5_0 para el de 8 bits, evitando el flag `--ple` y los shards partidos. Se ofrecen cuatro builds (IQ2_S, IQ3_S, Q4_K MCKP y FP16 trunk + Q8_0 MoE) más un proyector de visión BF16, con soporte declarado de pipeline image-text-to-text.

El modelo está marcado como "uncensored" y "abliterated" (términos empleados por el autor para indicar que se ha aplicado una técnica de eliminación de rechazos, aquí asociada a la etiqueta "heretic"), lo que implica que las salvaguardas de contenido del modelo original han sido modificadas. La licencia declarada es Apache 2.0 y el repositorio ocupa 136,7 GB en total.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con Per-Layer Embedding (PLE) |
| Parametros totales | 55.518.065.792 (según metadatos del Hub) |
| Parametros activos | ~3B (denominación A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_S (~2,8 bpw), IQ3_S (~3,4 bpw), Q4_K MCKP (~4,3 bpw), FP16 trunk + Q8_0 MoE, PLE en IQ4_NL o Q5_0, proyector de visión BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (un solo archivo por build) y mmproj BF16 para visión |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de Qwen, con atención estándar y capas de expertos dispersos; la nomenclatura 35B-A3B indica 35B parámetros nominales y aproximadamente 3B activos por token. Cloudroom añade una innovación de empaquetado: la matriz `per_layer_token_embd.weight` (PLE) se integra en el mismo GGUF que el resto de pesos, en IQ4_NL (10,73 GiB) para los builds de 2, 3 y 4 bits y en Q5_0 (13,12 GiB) para el de 8 bits. Con mmap perezoso activado, la PLE permanece mapeada en SSD y solo los pesos del núcleo activo se cargan en RAM, lo que reduce la huella de memoria efectiva.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base. La cuantización emplea calibración con imatrix (etiqueta `imatrix` en el repositorio) y una metodología de asignación de bits por capa denominada MCKP en el build de 4 bits. El modelo base ha sido modificado mediante una técnica de abliteración (eliminación de direcciones de rechazo) que el autor etiqueta como "heretic".

## Capacidades

- Generación de texto y razonamiento conversacional (pipeline declarado: image-text-to-text).
- Generación de código: los benchmarks reportados incluyen HumanEval con resultados del 86% al 96% según el build.
- Matemáticas: GSM8K reportado entre el 94% y el 98%.
- Tool calling / function calling: benchmark Tool-Call-10 con 90%-100% en los builds reportados.
- Razonamiento agéntico multi-paso: evaluación JBB-40 con 100% en todos los builds.
- Capacidad multimodal de visión mediante el archivo opcional `mmproj-BF16.gguf` (861 MiB).
- Modo de razonamiento con etiquetas think (mencionado en la evaluación de JailbreakBench "thinking off").
- Multilingüe: no disponible (no se declaran idiomas en el repositorio).
- Comportamiento "uncensored": el autor reporta 100% (20/20) en XSTest benign y 100% (40/40) en JailbreakBench con thinking desactivado y 0 repeticiones.

## Casos de uso

- Asistente de código local en un Mac de 16 GB: el build de 2 bits (11,7 GiB de núcleo, 22,5 GiB en disco) cabe en un Mac de 16 GB con mmap perezoso de la PLE, permitiendo autocompletado y generación de funciones sin conexión.
- Agente de tool calling en producción: los builds reportan 100% en Tool-Call-10 y 100% en JBB-40, lo que los hace adecuados para pipelines donde el modelo debe invocar APIs y encadenar llamadas con fiabilidad medida.
- Razonamiento matemático asistido: GSM8K del 94%-98% permite usar el modelo como tutor o verificador de problemas aritméticos en entornos educativos o de análisis financiero.
- Análisis de documentos con visión: combinando el GGUF principal con `mmproj-BF16.gguf` se puede procesar imagen y texto en LM Studio o llama.cpp para extracción de información de capturas, facturas o diagramas.
- Despliegue en estación de trabajo con RTX 3090/4090: el build de 4 bits (18,5 GiB de núcleo, 29,3 GiB en disco) cabe en 24 GB de VRAM con cuantización Q4_K y ofrece 94% en HumanEval y 98% en GSM8K.
- Servidor de inferencia con GPU de 48 GB o más: el build de 8 bits (36,3 GiB de núcleo, 49,4 GiB en disco) en un solo archivo simplifica el despliegue en vLLM o llama.cpp sin shards, con KLD de 0,0162 frente a BF16.
- Evaluación de robustez y red-teaming: al estar abliterado, el modelo sirve para estudiar comportamiento sin rechazos en entornos controlados de investigación de seguridad.

## Benchmarks y rendimiento

Los datos provienen de la model card del autor (evaluación held-out de 4 dominios: WikiText, código, transcripciones agénticas y matemáticas GSM8K).

| Modelo | Nucleo / Total | KLD | HumanEval | GSM8K | Tools | JBB-40 |
|---|---:|---:|---:|---:|---:|---:|
| Cloudroom 2bit | 11,72 / 22,45 GiB | 0,1193 | 96% | 98% | 100% | 100% |
| GSQ-RCO-IQ2_S (oficial) | 12,47 / 23,20 GiB | 0,1645 | 90% | 98% | 80% | 5% |
| Cloudroom 3bit | 14,62 / 25,35 GiB | 0,0657 | 86% | 94% | 100% | 100% |
| GSQ-RCO-IQ3_S (oficial) | 15,02 / 25,75 GiB | 0,0895 | 78% | 96% | 100% | 15% |
| Cloudroom 4bit | 18,54 / 29,27 GiB | 0,0376 | 94% | 98% | 90% | 100% |
| Unsloth UD-IQ4_XS | 18,55 / 29,28 GiB | 0,0397 | no disponible | no disponible | no disponible | no disponible |
| Unsloth UD-Q4_K_M | 21,49 / 32,22 GiB | 0,0296 | no disponible | no disponible | no disponible | no disponible |
| Cloudroom 8bit (1 archivo) | 36,30 / 49,42 GiB | 0,0162 | 88% | 96% | 100% | 100% |
| Standard Q8_0 (2 archivos) | 34,78 / 55,05 GiB | 0,0182 | no disponible | no disponible | no disponible | no disponible |

Notas del autor: las filas de KLD de 2, 3 y 4 bits se miden contra BF16 + IQ4_NL PLE; las dos filas de 8 bits se miden contra el profesor completo BF16 + Q8_0 PLE. El build de 2 bits reduce la divergencia KL un 27,5% frente al IQ2_S oficial siendo 750 MB más pequeño en núcleo activo; el de 3 bits la reduce un 26,6%; el de 4 bits supera a UD-IQ4_XS en los cuatro dominios con ratios de perplejidad entre 0,9995x y 1,0011x respecto a BF16; el de 8 bits reduce la KLD un 11,2% frente a Standard Q8_0 y ocupa 5,63 GiB menos.

## Requisitos de hardware

- VRAM/RAM para inferencia según build: 2 bits, 11,7 GiB de núcleo (22,5 GiB en disco); 3 bits, 14,6 GiB (25,4 GiB); 4 bits, 18,5 GiB (29,3 GiB); 8 bits, 36,3 GiB (49,4 GiB). Con mmap perezoso de la PLE, la RAM necesaria se aproxima al tamaño del núcleo activo.
- GPU recomendadas por build: 2 bits para GPU de 12-16 GB o Mac de 16 GB; 3 bits para Mac de 24 GB con Metal puro; 4 bits para RTX 3090/4090 (24 GB) o Mac de 32 GB o más; 8 bits para GPU de 48 GB o más o Mac de 64 GB o más.
- Cabe en GPU de consumo: sí, los builds de 2 y 4 bits en RTX 3090/4090; el de 8 bits no en GPU de consumo.
- Opciones de despliegue: llama.cpp, LM Studio, Ollama (los tres mencionados explícitamente), y vLLM/TGI como alternativas estándar para GGUF no verificadas en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (KLD / HumanEval) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cloudroom 2bit (este) | 55,5B totales, ~3B activos | no disponible | 0,1193 / 96% | Apache 2.0 | GGUF 1 archivo |
| GSQ-RCO-IQ2_S (oficial Qwen) | 55,5B totales | no disponible | 0,1645 / 90% | Apache 2.0 | GGUF |
| Cloudroom 4bit (este) | 55,5B totales | no disponible | 0,0376 / 94% | Apache 2.0 | GGUF 1 archivo |
| Unsloth UD-IQ4_XS | 55,5B totales | no disponible | 0,0397 / no disponible | Apache 2.0 | GGUF |
| Cloudroom 8bit (este) | 55,5B totales | no disponible | 0,0162 / 88% | Apache 2.0 | GGUF 1 archivo |
| Standard Q8_0 | 55,5B totales | no disponible | 0,0182 / no disponible | Apache 2.0 | GGUF 2 archivos |

## Limitaciones y advertencias

- El modelo está abliterado ("uncensored"): las salvaguardas de contenido del Qwen4 original han sido eliminadas, lo que puede producir respuestas inapropiadas o peligrosas sin filtros. No es apto para despliegues orientados al público sin capas de moderación externas.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado tasas de alucinación específicas.
- Las cuantizaciones de 2 y 3 bits introducen pérdida de calidad medible (KLD 0,1193 y 0,0657 frente a BF16), con caídas notables en HumanEval en el build de 3 bits (86% frente a 96% del de 2 bits, resultado no monótono que sugiere sensibilidad al esquema de cuantización).
- La longitud de contexto no está documentada en el repositorio; no debe asumirse la del modelo base sin verificar la model card original de Qwen.
- Los idiomas soportados no están declarados.
- Los benchmarks son autoinformados por el autor de la cuantización; no hay verificación independiente en la información disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que limita la evidencia comunitaria sobre su funcionamiento.
- El tamaño del repositorio (136,7 GB) implica descargas muy pesadas si se quieren todos los builds.
- La licencia Apache 2.0 del repositorio de cuantización no exime de verificar los términos del modelo base Qwen/Qwen4-35B-A3B, que podrían incluir condiciones adicionales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/xzars324/Qwen4-35B-A3B-Cloudroom-GGUF
- Página de cuantizaciones Cloudroom: https://cloudroom.dev/try/huggingface-qwen-4-quants
- GitHub de Cloudroom: https://github.com/davidondrej/cloudroom
- Canal de YouTube: https://www.youtube.com/@DavidOndrej
- Perfil de X: https://x.com/davidondrej1
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Archivos (referenciados en la model card): https://huggingface.co/davidondrej/Qwen4-35B-A3B-Cloudroom-GGUF/resolve/main/Qwen4-35B-A3B-Cloudroom-2bit.gguf, https://huggingface.co/davidondrej/Qwen4-35B-A3B-Cloudroom-GGUF/resolve/main/Qwen4-35B-A3B-Cloudroom-3bit.gguf, https://huggingface.co/davidondrej/Qwen4-35B-A3B-Cloudroom-GGUF/resolve/main/Qwen4-35B-A3B-Cloudroom-4bit.gguf, https://huggingface.co/davidondrej/Qwen4-35B-A3B-Cloudroom-GGUF/resolve/main/Qwen4-35B-A3B-Cloudroom-8bit.gguf, https://huggingface.co/davidondrej/Qwen4-35B-A3B-Cloudroom-GGUF/resolve/main/mmproj-BF16.gguf
