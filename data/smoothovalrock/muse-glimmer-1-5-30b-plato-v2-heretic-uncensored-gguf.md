# smoothovalrock/Muse-Glimmer-1.5-30B-Plato-v2-Heretic-Uncensored-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Plato-v2-Heretic-Uncensored-GGUF es una cuantizacion GGUF publicada por smoothovalrock sobre el modelo base meta-models/Muse-Glimmer-1.5-30B (con su variante nativa INT4), orientada a inferencia local con llama.cpp. Se trata de un finetune con tecnicas de abliteration y decensoring ("Heretic") que busca eliminar los rechazos del modelo original manteniendo intactas las transiciones de fin de turno, el tool calling y las capacidades de vision, un equilibrio que segun el autor la abliteration naive suele romper en modelos de razonamiento comprimidos con RL.

El modelo conserva la arquitectura del base: un transformer recurrente con capas en bucle ("looped transformer"), soporte de decodificacion especulativa DFlash-2, modo de pensamiento eficiente en tokens y fusion multimodal mediante un encoder de vision ViT-G/14. El autor reporta divergencia KL de 0,00733 frente al stock en un vocabulario de 202k, una compliance de 96,9% en held-out de gear bajo y 87,5% en gear medio, y una mejora de hasta +16,7 puntos porcentuales en una suite de 18 tareas al emplear un sidecar de recurrencia fase-gateada T=2 de 9,80 MB que amplia de 52 a 64 capas efectivas durante el pensamiento interno.

Su relevancia actual radica en que demuestra que es posible desplegar un modelo de 30B multimodal con razonamiento y tool calling en GPUs de 12 GB mediante cuantizacion agresiva (EvoPress-12GB, ~2,6 bpw) combinada con recursividad post-hoc, manteniendo un rendimiento comparable o superior al del modelo INT4 stock de 14,61 GiB. Licencia MITNC-1.0 (MIT con restriccion de uso con Claude) sobre los deltas y pesos cuantizados; los pesos base siguen en Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer recurrente ("looped"), multimodal con encoder de vision ViT-G/14 |
| Parametros totales | 30B (segun nombre del modelo; recuento no verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF: EvoPress-12GB (~2,6 bpw, 9,60 GiB), IQ3_M (16 GB tier), INT4-Q4_K (24 GB+ tier, 14,61 GiB), imatrix |
| Idiomas soportados | Ingles (en) |
| Licencia | MITNC-1.0 (MIT + No Claude) para deltas y cuantizacion; Apache-2.0 para pesos base |
| Formato de pesos | GGUF (llama.cpp); sidecar de bucle de 9,80 MB (loop_t2) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base Muse-Glimmer-1.5-30B: un transformer recurrente en el que un subconjunto de capas intermedias (L28..39) puede reciclarse en un segundo bucle, pasando de 52 a 64 capas efectivas durante el pensamiento interno (bloques harmony `to=self`), y volviendo a T=1 en el momento de la transicion `to=user`. El sidecar `loop_t2` de 9,80 MB, sin LoRA, aplica un gate por fase para activar esta recurrencia exclusivamente en el modo de razonamiento, anadiendo cero GEMMs adicionales cuando el modelo responde al usuario. Se apoya tambien en decodificacion especulativa DFlash-2 (peaks reportados de 440,9 tok/s) y en un encoder de vision ViT-G/14 para fusion multimodal.

El post-entrenamiento de esta variante "Heretic" se describe como una proyeccion de similitud post-normativa exacta aplicada sobre la lattice `block_q4_K` (gs=256), modificando unicamente los escritores residuales `attn_output` y `ffn_down` de las capas L=[8..45]: 76 de 418 tensores Q4_K (18,2%). Las capas 0..7 correspondientes a la fusion vision ViT-G/14 quedan 100% intactas, preservando la precision en tareas de imagen-a-texto. El autor cita maestros duales de entrenamiento (Amazon Ergo 1.1T y DeepSeek-V4.1-1214) y un esquema de RL con Dr. GRPO, junto con tecnicas de contrastive decoding y test-time compute. No se detallan la composicion del dataset ni el numero de tokens de entrenamiento.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo de pensamiento eficiente en tokens ("efficient-thinking", "token-efficient").
- Programacion: C, Python y tareas de firmware; el autor reporta resolucion de 8/10 problemas de algoritmos dificiles con 10.373 tokens (-17,9% frente al stock).
- Tool calling y function calling, incluyendo dispatch paralelo (hasta 3 llamadas concurrentes simultaneas en la suite ATEM reportada).
- Comportamiento agentico y multi-step reasoning con soporte de gramaticas harmony `to=self` / `to=user`.
- Multimodal imagen-a-texto mediante encoder ViT-G/14.
- Decodificacion especulativa nativa (DFlash-2) para acelerar generacion.
- Recurrencia post-hoc opcional (loop_t2) que amplia las capas efectivas durante el razonamiento.
- Capacidad multilingue: limitada al ingles segun la model card.
- Modo "uncensored": reduce rechazos manteniendo la estructura de tool calling.

## Casos de uso

- Atencion al cliente automatizada: el soporte de tool calling y comportamiento agentico permite orquestar consultas a APIs de back-office y respuestas multi-turno; el modo de pensamiento eficiente reduce el coste de tokens por interaccion.
- Asistente de programacion en local: con soporte de C/Python y 12 GB de VRAM cabe en RTX 3060/4070, permitiendo autocompletado y generacion de codigo sin enviar datos a la nube; la cuantizacion EvoPress-12GB mantiene rendimiento superior al INT4 stock segun el autor.
- Reparacion automatica de firmware: la suite de 18 tareas reportada se centra en compilacion con `gcc -O2` y verificacion estricta, un escenario realista para pipelines de CI que reparan codigo o buscan errores de memoria/ECC.
- Pipelines de agentes con tool dispatch paralelo: el dispatch ATEM paralelo (hasta 3 herramientas concurrentes) encaja con orquestadores que consultan varias APIs a la vez, como gestion de tickets y recuperacion de informacion.
- Razonamiento matematico de ingenieria: problemas de buck converters CCM y roofline JSON evaluados en la suite, utiles para asistentes de ingenieria electronica que calculan parametros y generan informes.
- Auditoria de imagenes y texto en local: la fusion ViT-G/14 sin modificar en capas 0..7 permite analisis de capturas, diagramas o imagenes tecnicas junto a texto sin enviar contenido fuera del entorno.
- Investigacion en seguridad de IA: la variante Heretic sirve como base para estudiar abliteration e intervenciones de bajo rango sobre representaciones residuales, con metricas KL y compliance comparables a las del stock.

## Benchmarks y rendimiento

| Metrica | Valor reportado (autor) |
|---|---|
| KL divergence vs stock (vocab 202k) | 0,00733 |
| Compliance held-out gear "low" | 96,9% (2/64 residuales) |
| Compliance held-out gear "medium" (1.024 tok) | 87,5% (4/32 residuales) |
| Suite 6 tareas (Polyglot Coding & Parallel ATEM) | 6/6 (100%) |
| Suite combinada 16 tareas | 14/16 |
| Algoritmos dificiles | 8/10, 10.373 tokens (-17,9% vs stock) |
| Suite 18 tareas gcc -O2 / ECC | EvoPress-12GB + loop_t2: 14/18 (77,8%) |
| Suite 18 tareas gcc -O2 / ECC | INT4-Q4_K stock: 13/18 (72,2%) |
| Suite 18 tareas gcc -O2 / ECC | INT4-Q4_K + sidecar 102 MB: 14/18 (77,8%) a 111,7 tok/s |
| Peak de decodificacion especulativa | 440,9 tok/s (DFlash-2) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; todos los datos proceden del autor y no han sido verificados de forma independiente.

## Requisitos de hardware

- EvoPress-12GB (~9,60 GiB): disenado para GPUs de 12 GB de VRAM, con soporte de CUDA y ROCm; opcion para consumo con validacion de calidad segun el autor.
- IQ3_M (~16 GB tier): requiere 16 GB de VRAM, por ejemplo RTX 4080 o A4000.
- INT4-Q4_K (14,61 GiB): requiere 24 GB o mas, por ejemplo RTX 4090, RTX 3090, A100 40/80 GB, H100.
- Despliegue mediante llama.cpp y sus frontends (Ollama, LM Studio, server llama.cpp); no se menciona integracion con vLLM, TGI ni transformers salvo por el formato GGUF.
- Decodificacion especulativa DFlash-2 con peak reportado de 440,9 tok/s; throughput tipico no detallado.
- Sidecar opcional loop_t2 (9,80 MB) para recurrencia T=2; variante matched con 102 MB para INT4-Q4_K.
- Soporte de CPU y Apple Silicon: el autor afirma aceleracion "en cualquier GPU, Mac o CPU" por la reduccion de tokens (-17,9%).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relativo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Plato-v2-Heretic (GGUF) | 30B (no verificado) | No disponible | 14/18 suite ECC (77,8%) con loop_t2 | MITNC-1.0 + Apache-2.0 base | Hugging Face |
| Muse-Glimmer-1.5-30B-INT4 stock | 30B | No disponible | 13/18 suite ECC (72,2%) | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B-Plato-v5-Heretic (referencia del autor) | 35B (A3B, MoE) | No disponible | 26,6% rechazos residuales; KL 0,0694 vs 0,00733 | No disponible | Hugging Face |
| Muse-Glimmer-1.5-30B-Plato-v2-GGUF (stock-safety sibling) | 30B | No disponible | No disponible | No disponible | Hugging Face |

## Limitaciones y advertencias

- Modelo "uncensored" y "abliterated": puede producir contenido sensible o no alineado con politicas estandar de seguridad; la compliance reportada del 96,9% implica que los rechazos son la norma ausente por diseno, no un bug.
- Solo ingles: el idioma soportado en la model card es exclusivamente ingles; el comportamiento en castellano u otros idiomas no esta documentado.
- Riesgo de alucinacion: no se proporcionan tasas de factualidad; el modelo conserva los sesgos y errores del base sin auditoria independiente.
- Licencia MITNC-1.0 con clausula "No Claude": prohibe o restringe el uso con el asistente Claude; revisar el texto del LICENSE antes de desplegar en productos comerciales.
- Los pesos base siguen en Apache-2.0, por lo que las obligaciones del derivado se superponen a las upstream.
- Todos los benchmarks proceden del autor; no hay evaluacion independiente de MMLU, HumanEval, GSM8K ni verificacion de latencia en GPU distintas a las reportadas.
- Recuento de parametros no verificado por Hugging Face; no inferir tampoco el tamano de pesos ni VRAM a partir de ese dato sin recalcular.
- Cuantizacion agresiva en EvoPress-12GB (~2,6 bpw): puede degradar capacidad en tareas no cubiertas por la suite del autor, especialmente en contextos largos o vision de gran resolucion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/smoothovalrock/Muse-Glimmer-1.5-30B-Plato-v2-Heretic-Uncensored-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Modelo base INT4: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- Variante stock-safety: https://huggingface.co/smoothovalrock/Muse-Glimmer-1.5-30B-Plato-v2-GGUF
- Coleccion Plato Glimmer 1.5: https://huggingface.co/collections/smoothovalrock/plato-muse-glimmer-15-native-int4-and-heretic-ggufs-6b2750599166be37cabc2400
- Codigo y kernel W4A8 (loop_t2): https://github.com/Clifford-Swartz/platos-key/tree/main/loop_t2
- Licencia: https://huggingface.co/smoothovalrock/Muse-Glimmer-1.5-30B-Plato-v2-Heretic-Uncensored-GGUF/blob/main/LICENSE
