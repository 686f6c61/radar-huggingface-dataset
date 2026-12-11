# UlkuTuncerKucuktas/Bilge-gemma3-27b-translate-exl3

## Resumen

Bilge-gemma3-27b-translate-exl3 es una cuantización no oficial en formato EXL3 del modelo Bilge-gemma3-27B-translate, desarrollado por TÜBİTAK BİLGEM (el centro de investigación en informática y ciberseguridad del consejo científico y tecnológico de Turquía). El modelo base es un ajuste fino de Gemma 3 de 27.000 millones de parámetros especializado en traducción entre inglés y turco. Esta versión concreta, publicada por el usuario UlkuTuncerKucuktas, ofrece los pesos reempaquetados para su uso con el motor de inferencia exllamav3 en cinco variantes de precisión (desde 6,0 hasta 3,0 bits por peso), reduciendo el peso en disco de 54,86 GB a entre 23,94 GB y 14,34 GB.

El interés de esta publicación es fundamentalmente práctico: el modelo original en transformers apenas alcanza 15 tokens generados por segundo en una GPU H200, mientras que las variantes EXL3 multiplican esa cifra hasta 69-89 tokens/s, con una calidad de traducción prácticamente idéntica en las variantes de 6,0, 5,0 y 4,0 bits (M-ETA entre 43,35 y 43,85 frente a 43,42 del original). La variante de 3,0 bits degrada ligeramente la calidad (40,95) pero reduce el requisito de memoria a 15,97 GB.

Se trata de un modelo de nicho, orientado a un par de idiomas concreto (turco-inglés), con licencia Gemma y términos adicionales de TÜBİTAK Bilge. No es un modelo de propósito general ni una release oficial de BİLGEM, y su uso comercial está sujeto a las restricciones de la licencia Gemma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Gemma 3), cuantizado con EXL3 |
| Parametros totales | 27 000 millones (aproximado, heredado de Gemma 3 27B) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | EXL3 en 6,0 bpw, 5,0 bpw, 4,0 bpw y 3,0 bpw |
| Idiomas soportados | turco (tr), ingles (en) |
| Licencia | Gemma Terms of Use + Gemma Prohibited Use Policy + TÜBİTAK Bilge Additional Terms |
| Formato de pesos | EXL3 (ramas separadas por bitrate; no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo base, Bilge-gemma3-27B-translate, parte de Gemma 3 de 27.000 millones de parámetros (transformer decoder-only de Google) y se ajusta específicamente para traducción inglés-turco por TÜBİTAK BİLGEM. No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card del repositorio cuantizado no detalla estos aspectos.

La contribución de esta release es la cuantización EXL3, una técnica de compresión de pesos orientada al motor exllamav3 que permite ejecutar el modelo con menor huella de memoria y mayor throughput de generación. Las métricas publicadas por el autor muestran que la cuantización a 4,0 bpw reduce el uso de memoria de 56,32 GB a 19,20 GB en una H200, manteniendo un M-ETA de 43,85 (frente a 43,42 del original). El M-ETA se define como la proporción de 1.375 frases en inglés cuya traducción al turco contiene un nombre de entidad aceptado.

## Capacidades

- Traducción inglés-turco e turco-inglés como tarea principal (pipeline `translation`).
- Generación de texto conversacional mediante plantilla de chat (roles system/user, token de parada `<end_of_turn>`).
- Manejo de entidades nombradas en la traducción, evaluado mediante la métrica M-ETA sobre 1.375 frases.
- Inferencia optimizada con exllamav3, incluyendo decodificación con caché de hasta 4.096 tokens en el ejemplo oficial.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito en la información disponible.
- Soporte multilingüe limitado a turco e inglés.

## Casos de uso

- Traducción de documentación técnica EN→TR: el modelo puede procesar párrafos completos y devolver solo la traducción (el prompt de ejemplo pide "without additional explanation"), adecuado para pipelines de localización de manuales y guías para el mercado turco.
- Localización de interfaces y contenido web: integrado vía exllamav3 en un servicio backend, traduce cadenas y textos de producto con latencia baja gracias a los 77-89 tokens/s de las variantes de 4,0 y 3,0 bpw.
- Traducción de correspondencia y correo profesional: la ventana de chat con rol de sistema permite fijar tono y estilo, útil para comunicación empresarial entre equipos turcos e internacionales.
- Procesamiento por lotes de corpus bilingües: la variante de 3,0 bpw (15,97 GB) permite ejecutar el modelo en GPUs de menor capacidad y traducir grandes volúmenes de frases con un throughput de 89 tokens/s.
- Subtitulado y transcripción traducida: combinado con un sistema ASR, el modelo puede traducir segmentos cortos en tiempo casi real en una GPU H200 o similar.
- Investigación en traducción automática: las cuatro variantes bpw con sus métricas M-ETA publicadas permiten estudiar el compromiso entre compresión, memoria y calidad en un par de idiomas de bajos recursos relativos.
- Evaluación de entidades nombradas: el conjunto de 1.375 frases y la métrica M-ETA sirven como banco de pruebas para medir la fidelidad de nombres propios en traducción automática.

## Benchmarks y rendimiento

El autor publica métricas de calidad (M-ETA) y de eficiencia (memoria y velocidad) medidas en una GPU H200 con 512 tokens de lectura y 128 de escritura:

| Rama | Tamano (GB) | M-ETA | Memoria GPU (GB) | Tokens/s de prompt | Tokens/s generados |
|---|---|---|---|---|---|
| Original (transformers) | 54,86 | 43,42 | 56,32 | 6542 | 15 |
| 6,0 bpw | 23,94 | 43,56 | 25,78 | 5372 | 69 |
| 5,0 bpw | 20,74 | 43,35 | 22,43 | 5906 | 77 |
| 4,0 bpw | 17,54 | 43,85 | 19,20 | 6158 | 83 |
| 3,0 bpw | 14,34 | 40,95 | 15,97 | 5983 | 89 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, BLEU, COMET) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 25,78 GB (6,0 bpw), 22,43 GB (5,0 bpw), 19,20 GB (4,0 bpw) y 15,97 GB (3,0 bpw), según mediciones en H200.
- GPU recomendadas: H200 (mediciones oficiales); A100 80 GB y H100 80 GB son suficientes para todas las variantes. Para la variante de 3,0 bpw, una GPU de 24 GB (RTX 4090, L4 24 GB) podría ser ajustada; se recomienda verificar con la caché y el contexto reales.
- En GPU de consumo: la variante de 3,0 bpw (15,97 GB) es la única que deja margen razonable en tarjetas de 24 GB; las de 4,0 bpw y superiores requieren 19-26 GB y no caben con holgura en GPUs de consumo de 24 GB.
- Opciones de despliegue: exllamav3 (soporte nativo de EXL3, con API `Cache`, `Config`, `Generator`, `Model`, `Tokenizer`); el modelo original puede ejecutarse con transformers. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 69-89 tokens/s de generación y 5.372-6.158 tokens/s de prompt en H200, frente a 15 tokens/s del original con transformers.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bilge-gemma3-27b-translate-exl3 (esta ficha) | ~27B | no disponible | Traduccion EN-TR cuantizada EXL3 | Gemma + terminos Bilge | Hugging Face, 0 descargas |
| Bilge-gemma3-27B-translate (base) | ~27B | no disponible | Traduccion EN-TR | Gemma + terminos Bilge | Hugging Face (BILGEM-AI) |
| Gemma 3 27B (original) | 27B | no disponible | Proposito general multilingue | Gemma | Hugging Face, ampliamente usado |

No se dispone de datos de benchmarks comparativos con otros modelos de traducción (por ejemplo, NLLB, MADLAD-400 o Seamless) en la información proporcionada.

## Limitaciones y advertencias

- Modelo de nicho: solo cubre turco e inglés; no es adecuado para otros pares de idiomas.
- La variante de 3,0 bpw degrada la calidad de forma apreciable (M-ETA 40,95 frente a 43,42 del original); para producción se recomienda 4,0 bpw o superior.
- Riesgo de alucinación inherente a los modelos generativos, especialmente en frases largas o con terminología especializada; no se documentan evaluaciones de fidelidad más allá de M-ETA.
- No es una release oficial de TÜBİTAK BİLGEM; el autor de la cuantización es un tercero (UlkuTuncerKucuktas), lo que implica menor garantía de soporte y mantenimiento.
- Licencia restrictiva: sujeta a los Gemma Terms of Use, la Gemma Prohibited Use Policy y los TÜBİTAK Bilge Additional Terms; el uso comercial requiere revisar dichos términos (incluidos en el repositorio).
- Formato EXL3 no estándar: no es compatible con safetensors, GGUF ni la mayoría de motores de inferencia; obliga a usar exllamav3.
- Sin datos publicados sobre sesgos, contexto máximo efectivo ni comportamiento en dominios especializados (legal, médico, técnico).
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema de validación muy limitado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/UlkuTuncerKucuktas/Bilge-gemma3-27b-translate-exl3
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-gemma3-27b-translate
- Terminos de licencia Bilge: https://bilge.gov.tr/license
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Politica de uso prohibido de Gemma: incluida en el repositorio como `prohibited_use_policy.md`
- Terminos adicionales de TÜBİTAK Bilge: incluidos en el repositorio como `BILGE_ADDITIONAL_TERMS.txt`
