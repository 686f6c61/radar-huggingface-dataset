# superbolt-labs/Muse-Glimmer-1.5-30B-GGUF

## Resumen

Muse-Glimmer-1.5-30B es un modelo multimodal denso de tipo transformer desarrollado por superbolt-labs (derivado del checkpoint BF16 original de Meta, `meta-models/Muse-Glimmer-1.5-30B`). Esta ficha corresponde a la familia de cuantizaciones GGUF publicada por superbolt-labs bajo el nombre "SuperBolt Dynamic", pensada para ejecución en llama.cpp y otros motores compatibles con GGUF. El modelo combina un backbone de texto de 52 bloques con un codificador visual ViT-G/14 de 50 capas y un drafter especulativo DFlash-2 de 5 capas.

Su relevancia actual radica en el enfoque de cuantización: se evaluaron doce niveles de cuantización de texto y once superaron un umbral de fidelidad de 0,20 nats de divergencia KL media respecto al modelo BF16 de referencia. Cada nivel publicado incluye mediciones verificadas de KLD en cinco dominios, coincidencia top-1 y perplejidad media, lo que permite elegir el compromiso tamaño/fidelidad con datos objetivos en lugar de estimaciones. El modelo soporta un contexto configurado de 1.048.576 tokens, con atención deslizante de 2.048 tokens en la mayoría de bloques.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal denso (52 bloques de texto, 13 de atención completa y 39 de atención deslizante; codificador visual ViT-G/14 de 50 capas; drafter DFlash-2 de 5 capas) |
| Parametros totales | ~29,6B (27.854.794.240 según metadatos del Hub) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.048.576 tokens configurados; ventana deslizante de 2.048 tokens |
| Tipos de cuantizacion | GGUF: Q8_0, Q6_K_XL, Q5_K_XL, Q4_K_XL, IQ4_XS, Q3_K_XL, IQ3_XXS, Q2_K_XL, IQ2_M, IQ2_S, IQ2_XS (IQ2_XXS retenido por superar el umbral de KLD) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp); repo de 208,5 GB con todos los niveles |

## Arquitectura y entrenamiento

El backbone de texto es un transformer denso de aproximadamente 29,6B parámetros con ancho oculto de 6.656, 32 cabezas de consulta y 2 cabezas KV (GQA con dimensión de cabeza 128). De los 52 bloques, 13 usan atención completa y 39 usan atención deslizante con ventana de 2.048 tokens, lo que permite escalar el contexto hasta 1.048.576 tokens con coste cuadrático solo en una fracción de las capas. La percepción multimodal se delega a un ViT-G/14 de 50 capas que procesa imágenes y vídeo. El drafter DFlash-2 (5 capas, 15 propuestas) habilita decodificación especulativa.

La model card no detalla el dataset de entrenamiento, el número de tokens ni si hubo RLHF o DPO. Sí documenta el proceso de cuantización: se midieron 722 tensores estáticos y hooks de forward en las 52 capas de texto sobre la revisión BF16 `4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa`. Los bloques de alta sensibilidad (0, 1, 5, 7, 8, 9, 50, 51) reciben precisión elevada, y las proyecciones K/V de atención global mantienen mayor precisión, con protección Q8_0 en los outliers de atención de las capas 1, 43 y 51 en los niveles bajos. La calibración usó 64 rollouts on-policy nativos y 120 fragmentos de matriz de importancia sobre cinco dominios disjuntos, con KV en BF16 y ventanas de 512 tokens.

## Capacidades

- Generación de texto conversacional en formato chat.
- Comprensión de imágenes y vídeo (pipeline `image-text-to-text`).
- Razonamiento y generación de código (capacidades esperables del modelo base; no se documentan benchmarks específicos).
- Decodificación especulativa mediante el drafter DFlash-2 incluido, con 15 propuestas por paso.
- Contexto largo de hasta 1.048.576 tokens configurados, con atención deslizante de 2.048 tokens en 39 de los 52 bloques.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del Hub).
- Soporte multilingüe: no disponible en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Modo de razonamiento extendido: no disponible en la información proporcionada.

## Casos de uso

- Análisis de documentos extensos con imágenes: gracias al contexto configurado de 1.048.576 tokens y al codificador ViT-G/14, el modelo puede procesar informes largos con figuras, tablas escaneadas y texto en una sola pasada, útil para auditoría documental o revisión legal.
- Atención al cliente multimodal: el pipeline `image-text-to-text` permite gestionar conversaciones multi-turno donde el usuario adjunta capturas de pantalla o fotos de productos, con el nivel Q4_K_XL (22,21 GiB con companions) como compromiso razonable de calidad y memoria.
- Generación de código asistida en local: los niveles Q5_K_XL y Q4_K_XL (24,37 y 22,21 GiB con companions) caben en GPUs de 24-32 GB y permiten integrar el modelo en flujos de autocompletado o revisión de código sin salida a la nube.
- Procesamiento de vídeo para resumen o etiquetado: el ViT-G/14 acepta vídeo además de imagen, adecuado para pipelines de moderación de contenido o generación de descripciones automáticas.
- Despliegue en entornos con VRAM limitada: el nivel IQ2_S (15,14 GiB con companions) mantiene 87,42% de coincidencia top-1 y 0,1638 nats de KLD, suficiente para prototipado o tareas de baja criticidad en GPUs de 16 GB.
- Evaluación comparativa de cuantizaciones: la matriz publicada con KLD por dominio, top-1 y perplejidad permite a equipos de investigación seleccionar el nivel óptimo para su carga de trabajo sin reejecutar calibraciones.
- Inferencia con decodificación especulativa: el drafter DFlash-2 incluido acelera la generación en llama.cpp, útil en aplicaciones interactivas donde la latencia percibida es crítica.

## Benchmarks y rendimiento

La model card no publica benchmarks estándar (MMLU, HumanEval, GSM8K). Sí publica métricas de fidelidad de cuantización frente al BF16 de referencia:

| Cuantizacion | Texto (GiB) | Con companions (GiB) | KLD media (nats) | Top-1 match | PPL media | Estado |
|---|---:|---:|---:|---:|---:|---|
| SB-Q8_0 | 28,75 | 32,06 | 0,00056 | 99,42% | 3,619 | Disponible |
| SB-Q6_K_XL | 24,80 | 28,10 | 0,00114 | 99,15% | 3,621 | Disponible |
| SB-Q5_K_XL | 21,06 | 24,37 | 0,00234 | 98,40% | 3,624 | Disponible |
| SB-Q4_K_XL | 18,90 | 22,21 | 0,00791 | 97,20% | 3,639 | Disponible |
| SB-IQ4_XS | 17,45 | 20,75 | 0,01000 | 96,75% | 3,648 | Disponible |
| SB-Q3_K_XL | 15,95 | 19,25 | 0,03566 | 94,54% | 3,817 | Disponible |
| SB-IQ3_XXS | 14,41 | 17,72 | 0,04480 | 93,25% | 3,762 | Disponible |
| SB-Q2_K_XL | 13,25 | 16,55 | 0,08820 | 90,92% | 3,853 | Disponible |
| SB-IQ2_M | 12,65 | 15,95 | 0,10630 | 89,96% | 3,969 | Disponible |
| SB-IQ2_S | 11,84 | 15,14 | 0,16380 | 87,42% | 4,168 | Disponible |
| SB-IQ2_XS | 11,76 | 15,07 | 0,16403 | 87,48% | 4,172 | Disponible |
| SB-IQ2_XXS | 11,27 | 14,58 | 0,23003 | 85,82% | 4,397 | Retenido |

Como referencia, el control INT4 QAD GGUF oficial de Meta mide 0,04507 nats de KLD, 94,07% de coincidencia top-1 y 14,61 GiB. El umbral de publicación es de 0,20 nats de KLD media; IQ2_XXS lo supera y se retiene.

## Requisitos de hardware

- VRAM estimada: entre 14,58 GiB (IQ2_XXS, retenido) y 32,06 GiB (Q8_0) incluyendo pesos de visión y drafter; los niveles publicados van de 15,07 GiB (IQ2_XS) a 32,06 GiB (Q8_0).
- GPUs recomendadas: Q8_0 y Q6_K_XL requieren GPUs de 32-40 GB (A100 40GB, H100, RTX 5090 con 32 GB). Q5_K_XL y Q4_K_XL caben en 24 GB (RTX 4090, RTX 3090, L4). IQ4_XS y Q3_K_XL caben en 20-24 GB. Los niveles IQ2 caben en GPUs de 16 GB (RTX 4080, RTX 4070 Ti Super, A4000).
- Consumer GPU: sí, desde 16 GB con los niveles IQ2; 24 GB con Q4_K_XL o Q5_K_XL.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, y endpoints compatibles según el tag `endpoints_compatible`. No se mencionan vLLM ni TGI en la información disponible.
- Latencia y throughput: no disponibles como cifras concretas; la model card menciona mediciones de velocidad por nivel, pero no se incluyen los valores en el texto extraído.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B (SB GGUF) | ~29,6B denso | 1.048.576 | Sí (imagen y vídeo) | Apache-2.0 | GGUF en Hub (11 niveles publicados) |
| Muse-Glimmer-1.5-30B BF16 (Meta) | ~29,6B denso | 1.048.576 | Sí | Apache-2.0 | Checkpoint BF16 original |
| Control INT4 QAD GGUF oficial de Meta | ~29,6B denso | 1.048.576 | Sí | Apache-2.0 | GGUF oficial, 14,61 GiB, KLD 0,04507 |

La información disponible no identifica modelos comparables de otros autores con la misma combinación de tamaño y multimodalidad; no se dispone de datos de benchmarks de terceros para comparar rendimiento de tarea.

## Limitaciones y advertencias

- La información proporcionada no documenta sesgos conocidos del modelo base ni del proceso de cuantización.
- El riesgo de alucinación no está cuantificado en la model card; como en cualquier modelo generativo, debe validarse en producción.
- Los idiomas soportados no están disponibles en la información; no se puede confirmar cobertura multilingüe.
- Los niveles IQ2_S e IQ2_XS presentan KLD de 0,164 nats y coincidencia top-1 de ~87,4%, con degradación notable respecto a Q4_K_XL (0,00791 nats, 97,20%); no se recomiendan para tareas de alta precisión.
- IQ2_XXS se retiene por superar el umbral de 0,20 nats; no está publicado.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base es de Meta y el usuario debe verificar que la cadena de licencias del checkpoint original es compatible con su caso de uso.
- La cuantización GGUF no reproduce exactamente el comportamiento del BF16; las métricas KLD y top-1 publicadas son mediciones sobre cinco dominios concretos y pueden no generalizar a dominios fuera de esa calibración.
- El tamaño del repo (208,5 GB) implica descargas muy voluminosas si se quiere acceder a todos los niveles; conviene descargar solo el archivo GGUF del nivel elegido.
- No hay información sobre soporte de tool calling ni de modo de razonamiento extendido; no deben asumirse en producción sin verificación.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/superbolt-labs/Muse-Glimmer-1.5-30B-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Imágenes de la model card (overview, fidelidad, Pareto, memoria, X-Ray, KLD por dominio, hardware): disponibles en la carpeta `assets/` del repositorio Hugging Face.
- No se han encontrado en la información proporcionada enlaces a papers, blogs, demos ni repositorios adicionales.
