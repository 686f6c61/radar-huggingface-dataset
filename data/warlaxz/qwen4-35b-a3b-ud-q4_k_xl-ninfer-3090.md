# WarlaxZ/Qwen4-35B-A3B-UD-Q4_K_XL-NInfer-3090

## Resumen

Qwen4-35B-A3B-UD-Q4_K_XL-NInfer-3090 es una conversión del modelo MoE Qwen4-35B-A3B de Qwen (40 capas, 256 expertos enrutados con 8 activos) realizada por el usuario WarlaxZ a partir de la cuantización dinámica UD-Q4_K_XL de Unsloth, reempaquetada en el contenedor propietario `.ninfer` del motor NInfer, en su fork para RTX 3090 (`ashalliants/ninfer-3090`). El artefacto pesa unos 25 GB (aproximadamente 5,3 bits por peso enrutado) y va acompañado de un volumen n-gram separado de 11,7 GB, de modo que el modelo completo cabe en una GPU de 24 GB con la mayor parte de los expertos residentes y 32 GB de RAM del sistema.

No es un checkpoint de Transformers, ni un GGUF ni un Safetensors estándar: requiere los ejecutables del fork de NInfer para funcionar. Incluye el drafter MTP (bloque NextN, capa 40) actualizado el 7 de diciembre de 2026, lo que permite decodificación especulativa y alcanza cifras medias de 223,6 tok/s con DFlash2 junto a MTP en una única RTX 3090 según el autor. Es relevante porque demuestra que un MoE de 35B totales puede servirse en hardware de consumo con decodificación especulativa y cuantización agresiva, aunque a costa de un formato y un runtime no estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (40 capas, 256 expertos enrutados, 8 activos) con drafter MTP (NextN) |
| Parametros totales | 35B (según nombre del modelo base) |
| Parametros activos | 3B (según nombre del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | UD-Q4_K_XL (aprox. 5,3 bits por peso enrutado): expertos Q4_K/Q5_K/Q6_K por capa, proyecciones densas y expertos compartidos Q8_0, output head Q6_K, embedding Q8_0, drafter en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` (contenedor propietario de NInfer, derivado de GGUF) + volumen `.ngram` separado |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 40 capas, 256 expertos enrutados por capa y 8 activos por token (ratio de activación 3B/35B, aproximadamente 8,6 %). La conversión de WarlaxZ preserva los bloques GGML de los pesos de texto byte a byte: los expertos enrutados usan Q4_K o Q5_K en gate y up, y Q5_K o Q6_K en down, elegidos por capa por Unsloth (16 capas Q4_K+Q5_K, 16 Q5_K+Q6_K, 8 Q4_K+Q6_K). Cada capa agrupa sus 256 expertos en un banco `ggml_expert_record_v1` para que cada experto se mueva entre RAM y GPU como un rango de bytes contiguo.

Las innovaciones técnicas de esta conversión son tres. Primero, Q4_K y Q5_K se calculan con aritmética entera exacta tanto en GPU como en CPU (escala y mínimo de cada subbloque de 32 valores aplicados como suma entera y una FMA fusionada), de modo que un experto servido desde CPU coincide bit a bit con uno servido desde GPU; el test `ninfer_offloaded_moe_qwen4_test` lo verifica para cada par de registros. Segundo, se incluye el drafter MTP (bloque NextN de la capa 40, con sus expertos en Q5_K) actualizado el 2026-12-07 a partir de la revisión `400b9113d44de8dfb8541a690aebbeaf8f597d3b` de Unsloth, lo que habilita decodificación especulativa. Tercero, se añade un volumen n-gram de 160.003.584 filas IQ4_NL (tabla de "engram" por capa) que se lee en cada prompt y al que el servidor vincula el artefacto mediante su id.

Las dos únicas excepciones a la preservación exacta son: el token embedding, almacenado como IQ4_NL en el GGUF y convertido a Q8_0 con valores idénticos (el archivo crece 0,25 GB); y los tensores que el modelo lee como BF16 (matrices densas del drafter entre ellos), redondeados una sola vez a BF16 (333.515.091 valores en 302 tensores de texto y 50.111.709 en el drafter, con error relativo máximo de 2^-8). No se incluye torre de visión: la conversión se hizo sin `mmproj`, por lo que el artefacto es solo texto. No hay información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional en inglés y otros idiomas (los idiomas no están listados en la ficha, pero el modelo base Qwen es multilingüe).
- Razonamiento y matemáticas propias de un MoE de 35B con 3B activos.
- Generación de código, aunque no hay benchmarks publicados en la información disponible que lo confirmen.
- Decodificación especulativa mediante drafter MTP y DFlash2, que acelera la generación en el fork de NInfer.
- Tabla n-gram por capa ("engram") que se consulta en cada prompt.
- Solo texto: sin visión, audio ni otras modalidades.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en una RTX 3090: el artefacto de 25 GB cabe en 24 GB de VRAM con la mayoría de expertos residentes y 32 GB de RAM del sistema, lo que permite servir un MoE de 35B en una sola GPU de consumo.
- Servicio de chat conversacional de baja latencia: con decodificación especulativa (MTP + DFlash2) el autor reporta 223,6 tok/s de media en una RTX 3090, adecuado para asistentes interactivos con varios usuarios concurrentes.
- Prototipado de pipelines de razonamiento y código en estación de trabajo: el modelo base está orientado a generación de texto y código, y el formato `.ninfer` evita la sobrecarga de un runtime genérico.
- Evaluación comparativa de motores de inferencia: el repositorio del fork publica una comparativa frente a llama.cpp, FreeToken, inference.rs y Strata en la misma GPU, por lo que el artefacto sirve para reproducir esas mediciones.
- Despliegue en entornos con RAM limitada: la offload de expertos entre host y GPU es exacta bit a bit (Q4_K/Q5_K con aritmética entera), de modo que se puede servir con memoria de sistema ajustada sin degradar la calidad numérica.
- Investigación sobre decodificación especulativa: el drafter MTP incluido y la variante IQ4_XS publicada aparte permiten estudiar el impacto de la cuantización en la tasa de aceptación del drafter.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica cifras de rendimiento de inferencia en una RTX 3090:

| Configuración | Tokens/s (media) | Notas |
|---|---:|---|
| UD-Q4_K_XL + DFlash2 + MTP | 223,6 | Build del fork, una RTX 3090 |
| UD-Q4_K_XL + MTP solo | 206,2 | Build del fork, una RTX 3090 |
| UD-IQ4_XS + DFlash2 + MTP | 269,3 | Variante publicada aparte, build posterior a v0.24.0 |
| UD-IQ4_XS + MTP2 | 248,6 | Variante publicada aparte |
| UD-IQ4_XS sin drafts | 171,4 | Variante publicada aparte |
| Referencia: FreeToken (código) | 198 | Cifra reportada por terceros, no reproducida aquí |
| Referencia: llama.cpp | 147,6–158,6 | Cifra reportada por terceros |
| Referencia: inference.rs sin drafts | 141 | Cifra reportada por terceros |
| Referencia: Strata DFlash2 | 259 (276,6 en seis prompts) | Cifra reportada por terceros |
| Referencia: inference.rs DFlash2 (código) | 265 (244,8, 0,92x) | Cifra reportada por terceros |

Las cifras de terceros provienen de otras máquinas y otros prompts y no se han re-ejecutado en este artefacto; el autor remite a su documento de comparativa para fuentes y condiciones.

## Requisitos de hardware

- VRAM: el archivo del modelo ocupa 25.322.546.944 bytes (unos 25 GB), por lo que cabe en una GPU de 24 GB con la mayor parte de los expertos residentes y offload parcial a RAM.
- RAM del sistema: 32 GB recomendados; el volumen n-gram añade 11,7 GB que se leen en cada prompt.
- GPU objetivo: RTX 3090 (24 GB). El fork está específicamente orientado a esa tarjeta; no hay datos para A100, H100 u otras GPUs.
- Despliegue: exclusivamente mediante los ejecutables del fork `ashalliants/ninfer-3090`; no es compatible con vLLM, llama.cpp, Ollama ni TGI en su forma actual, aunque el autor publica una variante IQ4_XS convertida con la misma receta.
- Throughput: 223,6 tok/s con DFlash2 + MTP y 206,2 tok/s con MTP solo en una RTX 3090 según el autor.
- Latencia: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en RTX 3090 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B UD-Q4_K_XL (NInfer) | 35B totales / 3B activos | no disponible | 223,6 tok/s (DFlash2 + MTP) | Apache 2.0 | Este artefacto, solo con el fork de NInfer |
| Qwen4-35B-A3B UD-IQ4_XS (NInfer) | 35B totales / 3B activos | no disponible | 269,3 tok/s (DFlash2 + MTP) | Apache 2.0 | Publicado aparte por el mismo autor |
| Qwen4-35B-A3B GGUF (Unsloth) | 35B totales / 3B activos | no disponible | 147,6–158,6 tok/s (llama.cpp, reportado por terceros) | Apache 2.0 | Hugging Face, formato GGUF estándar |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | no disponible | Apache 2.0 | Hugging Face, pesos originales |

La comparativa se limita al mismo modelo base en distintos formatos y motores, porque la información disponible no incluye otros modelos de la misma categoría. El compromiso principal es claro: el formato `.ninfer` ofrece mayor throughput en RTX 3090 que llama.cpp, pero solo funciona con el fork de NInfer y no con el ecosistema estándar de GGUF.

## Limitaciones y advertencias

- Formato propietario: no es un checkpoint de Transformers, ni Safetensors, ni GGUF; requiere los ejecutables de `ashalliants/ninfer-3090` y no es portable a vLLM, llama.cpp, Ollama o TGI.
- Sin torre de visión: la conversión se hizo sin `mmproj`, por lo que el modelo solo acepta texto.
- Vinculación al volumen n-gram: el servidor rechaza cualquier volumen distinto al asociado al id del artefacto; el archivo `.ngram` de 11,7 GB debe descargarse y mantenerse junto al modelo.
- Redondeo a BF16 en 383.626.800 valores de tensores que el modelo lee como BF16 (error relativo máximo 2^-8); el resto de pesos se preserva exacto.
- Actualización del drafter el 2026-12-07: si se descargó antes de esa fecha, el archivo del modelo ya no coincide y hay que volver a descargarlo.
- Idiomas soportados no documentados en la ficha; el contexto máximo no está especificado.
- Riesgo de alucinación y sesgos: no hay información específica en la documentación disponible; son los habituales de un modelo de lenguaje sin datos de evaluación publicados.
- Licencia Apache 2.0: permite uso comercial, pero la licencia del modelo base Qwen4-35B-A3B debe verificarse por separado.
- Cifras de rendimiento: las comparativas con otros motores provienen de terceros, con máquinas y prompts distintos, y no se han reproducido en este artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/WarlaxZ/Qwen4-35B-A3B-UD-Q4_K_XL-NInfer-3090
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Variante IQ4_XS del mismo autor: https://huggingface.co/WarlaxZ/Qwen4-35B-A3B-UD-IQ4_XS-NInfer-3090
- Motor NInfer para RTX 3090: https://github.com/ashalliants/ninfer-3090
- Comparativa de rendimiento: https://github.com/ashalliants/ninfer-3090/blob/master/docs/performance.md#qwen4-35b-a3b-against-other-engines-reported-rtx-3090-figures-2026-12-06
