# scronkfinkle/Qwen4-35B-A3B-sparrow-GGUF

## Resumen

Qwen4-35B-A3B-sparrow-GGUF es un conjunto de cuantizaciones GGUF para llama.cpp del modelo Qwen4-35B-A3B, un transformer multimodal de arquitectura MoE (mixture of experts) desarrollado por Qwen. La versión "sparrow" es una edición derivada obtenida mediante abliteración con Heretic, que elimina los mecanismos de rechazo del modelo original. El repositorio lo publica el usuario scronkfinkle e incluye cuantizaciones desde BF16 hasta IQ4_XS, cada una evaluada con KLD frente al modelo BF16 de referencia.

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 35B parámetros totales y aproximadamente 3B activos por token, lo que permite un rendimiento computacional propio de un modelo mucho más pequeño. Incorpora capacidades multimodales (image-text-to-text), decodificación especulativa mediante MTP (multi-token prediction) y una tabla de embeddings n-grama por capas (PLE). El repositorio proporciona un proyector de visión separado en BF16 y una importance matrix para cuantización de alta calidad.

La relevancia de esta ficha radica en que combina un modelo MoE multimodal eficiente con cuantizaciones cuidadosamente evaluadas (con métricas KLD y top-1 frente al BF16), lo que facilita su despliegue en hardware consumer y profesional mediante llama.cpp. Sin embargo, al tratarse de una versión abliterada, presenta implicaciones éticas y de seguridad que el usuario debe considerar antes de su uso en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con MTP y PLE, multimodal (image-text-to-text) |
| Parámetros totales | 56.376.690.560 (según metadatos del Hub; el nombre del modelo indica 35B-A3B) |
| Parámetros activos | Aproximadamente 3B (según nomenclatura A3B) |
| Longitud de contexto | No disponible (probado con -c 32768 en llama-server) |
| Tipos de cuantización | BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS |
| Idiomas soportados | No disponibles (el imatrix incluye datos en alemán, chino, japonés, francés e inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con proyector de visión separado en GGUF BF16 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de arquitectura MoE con 256 expertos enrutados, del cual se activan aproximadamente 3B parámetros por token. Incorpora mecanismos adicionales como MTP (multi-token prediction) para decodificación especulativa, PLE (per-layer token embedding) con una convolución `ple_conv1d` de 4 taps y dimensión [4, 8192], y proyecciones QSA indexer. La versión sparrow es una edición realizada con Heretic mediante abliteración, un proceso que modifica los pesos para eliminar los comportamientos de rechazo del modelo original.

Las cuantizaciones se generaron con llama.cpp (commit 62e9a6c56) usando `convert_hf_to_gguf.py` para BF16 y `llama-quantize` para el resto. Para Q6_K y cuantizaciones inferiores se construyó una importance matrix con `llama-imatrix` sobre 307.396 tokens (620 chunks de 512) de conversaciones de chat renderizadas con la plantilla del propio modelo, extraídas de los conjuntos de post-entrenamiento abiertos de NVIDIA Nemotron: programación competitiva (Python, C++), matemáticas, ciencia, SWE y STEM/código/matemáticas multilingüe (alemán, chino, japonés, francés). El texto es disjunto del conjunto de evaluación wikitext-2. Se mantuvo la convolución `ple_conv1d` en BF16 durante la cuantización porque los tipos de imatrix no pueden cuantizarla.

## Capacidades

- Generación de texto conversacional multi-turno con modo de razonamiento (thinking) activado por defecto, desactivable por petición mediante `enable_thinking: false`.
- Capacidades multimodales de imagen a texto (image-text-to-text): lectura de formas y texto impreso en imágenes, según las pruebas del autor.
- Razonamiento y resolución de problemas matemáticos y científicos (el imatrix se construyó con datos de math, science y STEM).
- Generación de código en Python y C++, incluyendo programación competitiva y tareas de SWE (software engineering).
- Capacidades multilingües en al menos alemán, chino, japonés, francés e inglés (según la composición del imatrix).
- Soporte de decodificación especulativa mediante MTP (no probado en llama-server según el autor).
- Compatibilidad con endpoints (tag `endpoints_compatible`) y plantilla de chat Jinja (`--jinja`).
- Tool calling: no probado según la model card.

## Casos de uso

- Asistente de programación en local: el modelo puede generar y revisar código en Python y C++ gracias a su entrenamiento en programación competitiva y SWE, y su naturaleza MoE (3B activos) permite ejecutarlo en GPUs consumer con cuantizaciones Q4_K_M o IQ4_XS.
- Análisis de imágenes con texto: el proyector de visión BF16 permite extraer texto impreso y describir formas en imágenes, útil para digitalización de documentos o accesibilidad, aunque el autor solo verificó lectura de formas y texto impreso.
- Razonamiento matemático y científico asistido: el modo thinking activado por defecto y el entrenamiento en math y science lo hacen adecuado para resolver problemas paso a paso en entornos de investigación o educación.
- Chat conversacional multilingüe: con datos de entrenamiento en alemán, chino, japonés, francés e inglés, puede atender conversaciones en varios idiomas, aunque no hay evaluación formal de calidad multilingüe.
- Despliegue en servidor con llama.cpp: la integración con `llama-server` y la compatibilidad con endpoints permiten servir el modelo como API local con cuantizaciones desde Q8_0 (55,9 GiB) hasta IQ4_XS (28,8 GiB), ajustando calidad y recursos.
- Experimentación en investigación sobre abliteración: al ser una edición derivada con métricas KLD publicadas frente al BF16, sirve para estudiar el impacto de la abliteración en la cuantización y en el comportamiento del modelo (el autor reporta KLD 0,0291 entre sparrow BF16 y el original BF16).
- Evaluación de cuantizaciones: el repositorio incluye tablas de KLD, top-1 y PPL por cuantización, útil como referencia para decidir qué cuantización usar según la VRAM disponible.

## Benchmarks y rendimiento

El autor publica métricas de calidad de cuantización (KLD frente al BF16 en wikitext-2 test, 100 chunks de 512 tokens, segunda mitad de cada chunk puntuada, vocabulario completo, con llama.cpp 62e9a6c56 en una RTX PRO 6000). PPL del BF16 en esos chunks: 7,5049.

| Cuantización | KLD mean | KLD median | KLD p99 | Top-1 | PPL |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 0,0270 ± 0,0005 | 0,0092 | 0,276 | 93,37 ± 0,16% | 7,4869 |
| Q6_K | 0,0371 ± 0,0007 | 0,0137 | 0,383 | 92,18 ± 0,17% | 7,5028 |
| Q5_K_M | 0,0521 ± 0,0010 | 0,0194 | 0,525 | 90,70 ± 0,18% | 7,4525 |
| Q4_K_M | 0,0963 ± 0,0014 | 0,0391 | 0,975 | 87,56 ± 0,21% | 7,5935 |
| IQ4_XS | 0,1136 ± 0,0016 | 0,0466 | 1,127 | 86,30 ± 0,22% | 7,6693 |

El autor señala un "suelo" de ruido: el BF16 evaluado contra sí mismo con distinto batch size y expertos en CPU da KLD 0,0149 y top-1 95,20%, por lo que las cifras deben leerse frente a ese suelo y no frente a 0. También indica que la edición no es más difícil de cuantizar: un Q8_0 del Qwen4-35B-A3B original frente a su BF16 obtiene KLD 0,0285 y top-1 93,16%, equivalente dentro del error.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según el tamaño de los archivos GGUF: BF16 105,1 GiB; Q8_0 55,9 GiB; Q6_K 47,8 GiB; Q5_K_M 38,2 GiB; Q4_K_M 33,6 GiB; IQ4_XS 28,8 GiB. Añadir 0,84 GiB para el proyector de visión BF16 y el espacio de contexto KV.
- GPU recomendadas: el autor probó con una RTX PRO 6000 Blackwell de 96 GB. Para BF16 se necesita hardware de 96 GB o superior (H100, A100 80 GB no alcanza para BF16 completo). Q8_0 y Q6_K caben en GPUs de 48-80 GB (A100 80 GB, H100, RTX PRO 6000). Q5_K_M y Q4_K_M caben en GPUs de 40-48 GB (A6000, L40S, RTX 6000 Ada). IQ4_XS (28,8 GiB) puede caber en GPUs de 32-48 GB.
- En GPU consumer: IQ4_XS (28,8 GiB) y Q4_K_M (33,6 GiB) no caben en una RTX 4090 de 24 GB sin offload a CPU; sería necesario usar offload parcial con llama.cpp (`-ngl`) o GPUs con más VRAM.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-cli`), con soporte de `--mmproj` para visión y `--jinja` para plantilla de chat. El autor probó llama.cpp 62e9a6c56 con CUDA.
- Latencia y throughput: el autor reporta 185-242 tokens/s con IQ4_XS y proyector de visión en una RTX PRO 6000 Blackwell 96 GB, con `-ngl 999 -c 32768`.
- No probado por el autor: otras cuantizaciones en llama-server, decodificación especulativa MTP, contexto largo y tool calling.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-sparrow-GGUF | 56,4B totales (metadatos Hub); ~3B activos según nombre | No disponible (probado a 32K) | Apache 2.0 | GGUF en HF | Edición abliterada con Heretic; cuantizaciones evaluadas con KLD |
| Qwen/Qwen4-35B-A3B (original) | 35B-A3B según nombre | No disponible | Apache 2.0 | HF (modelo base) | Modelo original sin abliterar; referencia de calidad |
| scronkfinkle/Qwen4-35B-A3B-sparrow-NVFP4 | No disponible | No disponible | Apache 2.0 | HF (checkpoint NVFP4, ModelOpt, Blackwell) | Misma edición sparrow en formato NVFP4 |
| scronkfinkle/Qwen4-35B-A3B-sparrow-Basalt | No disponible | No disponible | Apache 2.0 | HF (packs NVFP4 y MXFP8) | Misma edición sparrow en formatos Basalt |

## Limitaciones y advertencias

- Modelo abliterado: los pesos fueron editados con Heretic para eliminar los rechazos del modelo original. Responderá a peticiones que el original declina; el usuario es responsable del uso y de lo que construya sobre él.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual ni de tasas de alucinación; la abliteración puede afectar a la calibración y al comportamiento en dominios sensibles.
- Sesgos conocidos: no disponibles; el modelo base y el proceso de abliteración pueden introducir sesgos no documentados.
- Limitaciones de contexto e idioma: la longitud de contexto no está documentada; el autor solo probó 32K tokens y no probó contexto largo. Los idiomas soportados no están listados oficialmente, aunque el imatrix incluye cinco idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero al ser un derivado modificado conviene revisar las obligaciones de atribución y las implicaciones de la abliteración en el contexto de uso.
- Caveats de producción: no se probaron tool calling, decodificación especulativa MTP ni el resto de cuantizaciones en llama-server; solo se validó IQ4_XS con visión. El ruido de cuantización tiene un suelo de KLD 0,0149 por el enrutamiento de los 256 expertos, por lo que las métricas deben interpretarse con cautela.
- La convolución `ple_conv1d` debe mantenerse en BF16 al generar nuevas cuantizaciones con imatrix (Q6_K y inferiores), o `llama-quantize` falla en ese tensor.
- El tamaño del repo es de 333,5 GB, lo que requiere espacio en disco considerable para descargar todas las cuantizaciones.

## Enlaces

- Repositorio GGUF: https://huggingface.co/scronkfinkle/Qwen4-35B-A3B-sparrow-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint NVFP4: https://huggingface.co/scronkfinkle/Qwen4-35B-A3B-sparrow-NVFP4
- Packs Basalt: https://huggingface.co/scronkfinkle/Qwen4-35B-A3B-sparrow-Basalt
- Licencia: https://huggingface.co/scronkfinkle/Qwen4-35B-A3B-sparrow-GGUF/blob/main/LICENSE
