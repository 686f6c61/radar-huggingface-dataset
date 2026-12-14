# UlkuTuncerKucuktas/Bilge-gemma3-27b-translate-exl3

## Resumen

Bilge-gemma3-27b-translate-exl3 es una cuantización no oficial en formato EXL3 del modelo Bilge-gemma3-27B-translate, desarrollado por TÜBİTAK BİLGEM. Se trata de un modelo especializado en traducción entre inglés y turco, construido sobre la arquitectura Gemma 3 de 27.000 millones de parámetros. Esta versión ha sido cuantizada por UlkuTuncerKucuktas en cuatro niveles de precisión (6,0, 5,0, 4,0 y 3,0 bits por peso) mediante exllamav3, con el objetivo de reducir el consumo de memoria y aumentar la velocidad de generación respecto al modelo original.

El modelo resuelve un problema concreto: la traducción de alta calidad entre inglés y turco, evaluada específicamente en la preservación de nombres propios de entidades (métrica M-ETA sobre 1.375 frases en inglés). La cuantización permite ejecutar un modelo de 27B en GPUs con menos de 26 GB de VRAM, manteniendo una calidad muy cercana al original (M-ETA de 43,85 en 4,0 bpw frente a 43,42 del original) y multiplicando por más de cinco la velocidad de generación (83 tokens/s frente a 15 tokens/s).

Es relevante ahora porque demuestra que la cuantización EXL3 de un modelo especializado en traducción puede hacer viable su despliegue en infraestructura de gama alta pero no extrema, con pérdidas mínimas de calidad. El repo ocupa 76,6 GB e incluye las cuatro ramas de cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Gemma 3), cuantizado con EXL3 (exllamav3) |
| Parametros totales | 27.000 millones (modelo base Gemma 3 27B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | EXL3 a 6,0 bpw, 5,0 bpw, 4,0 bpw y 3,0 bpw |
| Idiomas soportados | Turco (tr) e ingles (en) |
| Licencia | Gemma Terms of Use + Gemma Prohibited Use Policy + TÜBİTAK Bilge Additional Terms |
| Formato de pesos | EXL3 (exllamav3) |

## Arquitectura y entrenamiento

El modelo base es Bilge-gemma3-27B-translate, un modelo de traducción desarrollado por TÜBİTAK BİLGEM sobre la arquitectura Gemma 3 de Google, con 27.000 millones de parámetros. La model card no detalla la composición del dataset de entrenamiento, el número de tokens utilizados ni si hubo fases de RLHF o DPO; esa información no está disponible en la documentación proporcionada.

La innovación técnica de esta versión concreta es la cuantización EXL3 realizada con exllamav3, que produce cuatro ramas con distintos niveles de bits por peso. La evaluación se realizó sobre 1.375 frases en inglés, midiendo la métrica M-ETA (proporción de traducciones al turco que conservan un nombre aceptado de la entidad mencionada). Los resultados muestran que la cuantización a 4,0 bpw mejora ligeramente la M-ETA respecto al original (43,85 frente a 43,42), mientras que 3,0 bpw la reduce a 40,95. Las mediciones de memoria y velocidad se obtuvieron en una única GPU H200 con 512 tokens de lectura y 128 de escritura.

## Capacidades

- Traducción inglés-turco y turco-inglés, con énfasis en la preservación de nombres propios de entidades.
- Generación de texto en el contexto de tareas de traducción.
- Conversación multi-turno mediante plantilla de chat (chat template) compatible con el formato Gemma.
- Ejecución eficiente con exllamav3, con decodificación rápida (hasta 89 tokens/s en 3,0 bpw).
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Traducción de documentación técnica inglés-turco: el modelo puede procesar segmentos de texto con instrucciones explícitas de traducción sin explicaciones adicionales, adecuado para pipelines de localización donde se requiere consistencia terminológica.
- Localización de contenidos corporativos: con 4,0 bpw y 19,20 GB de VRAM en H200, se puede desplegar en servidores con GPUs de 24 GB para traducir volúmenes moderados de texto con una velocidad de 83 tokens/s.
- Traducción de artículos periodísticos o textos con entidades nombradas: la métrica M-ETA indica que el modelo está optimizado para conservar nombres propios, útil en dominios donde la precisión onomástica es crítica.
- Servicio de traducción por lotes en infraestructura HPC: las versiones cuantizadas permiten aprovechar recursos de TRUBA (infraestructura HPC de TÜBİTAK ULAKBİM) para procesar grandes corpus inglés-turco.
- Evaluación comparativa de cuantizaciones: el repo ofrece cuatro ramas con métricas de calidad, memoria y velocidad, útil para investigadores que necesiten seleccionar el compromiso óptimo entre precisión y recursos.
- Integración en aplicaciones de chat bilingües: mediante la plantilla de chat y exllamav3, se puede incorporar como componente de traducción en asistentes conversacionales que operen entre inglés y turco.
- Investigación en traducción automática de bajo recurso computacional: la rama de 3,0 bpw (15,97 GB de VRAM, 89 tokens/s) permite experimentar en GPUs de gama alta consumer o profesional con pérdida moderada de calidad (M-ETA 40,95).

## Benchmarks y rendimiento

| Rama | Tamano (GB) | M-ETA | VRAM (GB) | Prompt tokens/s | Generated tokens/s |
|---|---|---|---|---|---|
| Original (transformers) | 54,86 | 43,42 | 56,32 | 6542 | 15 |
| 6,0 bpw | 23,94 | 43,56 | 25,78 | 5372 | 69 |
| 5,0 bpw | 20,74 | 43,35 | 22,43 | 5906 | 77 |
| 4,0 bpw | 17,54 | 43,85 | 19,20 | 6158 | 83 |
| 3,0 bpw | 14,34 | 40,95 | 15,97 | 5983 | 89 |

Mediciones realizadas en una GPU H200 con 512 tokens de lectura y 128 de escritura. M-ETA es la proporción de 1.375 frases en inglés cuya traducción al turco conserva un nombre aceptado de la entidad. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 15,97 GB (3,0 bpw), 19,20 GB (4,0 bpw), 22,43 GB (5,0 bpw), 25,78 GB (6,0 bpw) y 56,32 GB (original con transformers), según mediciones en H200.
- GPU recomendadas: H200 (mediciones oficiales del repo); por VRAM, las ramas cuantizadas caben en GPUs de 24 GB (RTX 4090, A10G, L4) para 3,0 y 4,0 bpw, y en GPUs de 32-48 GB (A6000, L40S, A100 40GB) para 5,0 y 6,0 bpw.
- Cabe en consumer GPU: sí, las ramas de 3,0 y 4,0 bpw caben en RTX 4090 (24 GB) y GPUs equivalentes; la rama de 5,0 bpw requiere algo más de 22 GB y puede ajustarse en 24 GB con margen reducido.
- Opciones de despliegue: exllamav3 (formato nativo EXL3, con API de Python mostrada en la model card); no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI para este formato.
- Latencia y throughput: 89 tokens/s en 3,0 bpw, 83 en 4,0 bpw, 77 en 5,0 bpw, 69 en 6,0 bpw y 15 en el original con transformers (mediciones en H200, 512 tokens de prompt y 128 generados).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bilge-gemma3-27b-translate-exl3 (este) | 27B | No disponible | EXL3 (4 ramas) | Gemma + TÜBİTAK Bilge | Hugging Face (7 descargas) |
| Bilge-gemma3-27B-translate (original) | 27B | No disponible | Safetensors/transformers | Gemma + TÜBİTAK Bilge | Hugging Face (BILGEM-AI) |
| Gemma 3 27B (base) | 27B | No disponible | Safetensors, GGUF | Gemma Terms of Use | Hugging Face (Google) |

No se dispone de datos de benchmarks comparativos con otros modelos de traducción en la información proporcionada. La comparativa se limita a parámetros, formato y licencia; el contexto y el rendimiento de los modelos alternativos no están disponibles.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información proporcionada; al derivar de Gemma 3, hereda los sesgos del modelo base.
- Riesgo de alucinación: no evaluado en la documentación; en tareas de traducción el riesgo principal es la alteración de nombres propios, cuantificado parcialmente por la métrica M-ETA (que cae a 40,95 en 3,0 bpw).
- Limitaciones de contexto o idioma: solo se documentan turco e inglés; la longitud de contexto no está disponible.
- Restricciones de licencia: sujeta a Gemma Terms of Use, Gemma Prohibited Use Policy y TÜBİTAK Bilge Additional Terms; el uso comercial está condicionado por estas tres capas de términos. No es una release oficial de Bilge.
- Caveats para producción: es una cuantización no oficial (no verificada por TÜBİTAK BİLGEM); el formato EXL3 requiere exllamav3 y no es compatible con otros runners; el repo ocupa 76,6 GB por incluir las cuatro ramas; las métricas de rendimiento se midieron en una H200 y pueden variar en otras GPUs.

## Enlaces

- Hugging Face: https://huggingface.co/UlkuTuncerKucuktas/Bilge-gemma3-27b-translate-exl3
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-gemma3-27b-translate
- Licencia Bilge: https://bilge.gov.tr/license
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- TRUBA (infraestructura HPC): https://portal.truba.gov.tr
- Convocatoria MareNostrum 5: https://indico.truba.gov.tr/e/marenostrum5
- BSC AI Factory: https://bsc-aifactory.eu
