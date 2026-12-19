# ukisai/Swift-1.5-Qwen3.8-27B-GSQ-RCO-GGUF

## Resumen

Swift 1.5 Qwen3.8-27B GSQ-RCO GGUF es una colección de cuantizaciones GGUF de precisión mixta del modelo Swift 1.5 Qwen3.8-27B, publicada por ukisai. El modelo base es un Qwen3.8-27B ajustado mediante post-entrenamiento orientado a tareas agénticas, de programación y de horizonte largo, con el objetivo de reducir el consumo de tokens de razonamiento manteniendo la calidad. Según la model card, Swift 1.5 utiliza un 58,5 % menos de tokens de razonamiento con una puntuación un 0,35 % superior al modelo base, lo que se traduce en una aceleración de 9,18× en varias tareas.

Esta release concreta aplica una refinación específica de Swift sobre las asignaciones por tensor de la publicación GSQ-RCO de ISTA-DASLab, ofreciendo cuatro perfiles de precisión mixta (IQ2_XS, IQ2_S, IQ3_XXS e IQ3_S) en archivos GGUF individuales de entre 8,42 GB y 11,77 GB, además de variantes opcionales con cabeza MTP. El repositorio completo ocupa 80,5 GB y acumula más de 2 millones de descargas, lo que indica una adopción amplia en el ecosistema llama.cpp.

La relevancia actual reside en que permite ejecutar un modelo de 27B parámetros en hardware de consumo con pérdidas de divergencia (KLD) medidas y documentadas frente al BF16 de referencia, algo poco habitual en cuantizaciones publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.8), no disponible el detalle interno |
| Parametros totales | 26.895.998.464 (≈26,9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens en el ejemplo de uso con llama-server (`-c 262144`); la evaluación KLD se realizó a 512 tokens |
| Tipos de cuantizacion | GGUF de precisión mixta: IQ2_XS, IQ2_S, IQ3_XXS, IQ3_S (con y sin cabeza MTP) |
| Idiomas soportados | no disponible (la evaluación KLD cubre alemán, francés, español y chino, además de inglés) |
| Licencia | swift-open-license-1.0 (etiquetada como "other") |
| Formato de pesos | GGUF (llama.cpp); el modelo base está en BF16 |

## Arquitectura y entrenamiento

El modelo base es un Qwen3.8 de aproximadamente 26,9B parámetros. La model card no detalla la arquitectura interna ni el número de tokens de entrenamiento, la composición del dataset o si se emplearon técnicas de RLHF o DPO. Sí se indica que Swift 1.5 se construye sobre Swift 1.0 mediante post-entrenamiento centrado en tareas de horizonte largo, agénticas y de código, con énfasis en eficiencia de tokens de razonamiento (etiquetas think).

La innovación destacable de esta release es la cuantización: se parte de las asignaciones por tensor de GSQ-RCO de ISTA-DASLab y se aplica una refinación específica para Swift. Los archivos `-mtp` añaden una cabeza MTP (multi-token prediction) que requiere un runtime con soporte para esa implementación concreta; la velocidad y calidad de la decodificación MTP no se han evaluado por separado. La evaluación de cuantización se hizo con 100 fragmentos de `wiki.test.raw` a contexto de 512 tokens para desarrollo, y con C4, CodeParrot, GSM8K y mC4 multilingüe como conjuntos retenidos.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento con modo de pensamiento eficiente en tokens (etiquetas think), con un 58,5 % menos de tokens de razonamiento que el base.
- Programación y tareas de código, reforzadas mediante post-entrenamiento.
- Tareas agénticas y de horizonte largo, con razonamiento multi-paso.
- Matemáticas: el conjunto de evaluación incluye texto matemático de GSM8K, aunque no se publican puntuaciones de precisión.
- Multilingüe: la evaluación KLD cubre alemán, francés, español y chino; el conjunto exacto de idiomas soportados no está disponible.
- Decodificación especulativa mediante cabeza MTP opcional (archivos `-mtp`).
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del Hub).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.

## Casos de uso

- Asistentes de programación en local: el modelo puede ejecutarse con llama.cpp en una estación de trabajo con GPU de consumo usando IQ3_S (11,77 GB), integrándose en editores o CLIs para autocompletado y refactorización con contexto largo de hasta 262.144 tokens.
- Agentes autónomos de múltiples pasos: la reducción del 58,5 % en tokens de razonamiento y la aceleración de 9,18× en varias tareas lo hacen adecuado para bucles agénticos donde el coste por paso es determinante.
- Atención al cliente multi-turno: la ventana de contexto de 262.144 tokens permite mantener historiales extensos de conversación sin truncar, y el perfil IQ3_XXS (10,09 GB) reduce el coste de despliegue.
- Procesamiento de documentos largos en español: la evaluación KLD en español es la más baja de todos los dominios retenidos (0,024186 en IQ3_S), lo que sugiere una degradación por cuantización especialmente contenida en ese idioma.
- Generación de código en pipelines de CI/CD: los archivos GGUF son compatibles con llama-server y `--jinja`, lo que facilita su exposición como API HTTP compatible con endpoints.
- Despliegue en equipos sin GPU dedicada de gama alta: la variante IQ2_XS (8,42 GB) permite ejecutar un modelo de 27B en GPUs de 12 GB o en configuraciones con offload parcial a CPU.
- Evaluación de cuantizaciones en investigación: el repositorio incluye `release-manifest.json`, `SHA256SUMS`, tablas KLD completas y metadatos de evaluación que permiten reproducir las mediciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible. La model card remite a la ficha del modelo base para los benchmarks a nivel de modelo y solo publica mediciones de divergencia KLD de las cuantizaciones frente al BF16 de Swift 1.5 (menor es mejor), a contexto de 512 tokens:

| Texto retenido | IQ2_XS | IQ2_S | IQ3_XXS | IQ3_S |
|---|---:|---:|---:|---:|
| Prosa C4 | 0,161594 | 0,107438 | 0,080238 | 0,041748 |
| Código CodeParrot | 0,120884 | 0,084739 | 0,062546 | 0,035447 |
| Texto matemático GSM8K | 0,117467 | 0,096348 | 0,075964 | 0,043916 |
| Alemán | 0,124482 | 0,091422 | 0,074645 | 0,035698 |
| Francés | 0,166785 | 0,113277 | 0,077791 | 0,046219 |
| Español | 0,082313 | 0,056393 | 0,039906 | 0,024186 |
| Chino | 0,207063 | 0,129485 | 0,103141 | 0,052241 |

KLD de desarrollo (`wiki.test.raw`, 100 fragmentos, contexto 512): IQ2_XS 0,189979; IQ2_S 0,134751; IQ3_XXS 0,097774; IQ3_S 0,051265.

Los cuatro archivos refinados mejoran el KLD respecto a sus cuantizaciones de partida de Swift en los siete dominios. No son uniformemente mejores que las cuantizaciones de comparación de ISTA: el KLD de texto matemático es un 4,9–7,7 % superior, e IQ3_S es peor en cinco de los siete dominios.

## Requisitos de hardware

- VRAM estimada para los pesos: 8,42 GB (IQ2_XS), 9,26 GB (IQ2_S), 10,09 GB (IQ3_XXS) y 11,77 GB (IQ3_S); las variantes `-mtp` añaden entre 0,35 y 0,35 GB. A esto hay que sumar la caché de contexto y los buffers de cómputo, que crecen con la longitud de contexto.
- GPU recomendadas: no se especifican en la documentación. Por tamaño de pesos, encajan en GPUs de consumo de 12–16 GB (por ejemplo, RTX 3060 12 GB, RTX 4070 Ti, RTX 4080) para los perfiles IQ2 e IQ3_XXS, y en 16 GB o más para IQ3_S con contexto moderado.
- Cabe en GPU de consumo: sí, con las cuantizaciones IQ2_XS e IQ2_S en tarjetas de 12 GB, y con IQ3_XXS/IQ3_S en tarjetas de 16 GB o superiores. Con contexto de 262.144 tokens hará falta offload a CPU o GPUs de datacenter (A100, H100) por el tamaño de la caché KV.
- Opciones de despliegue: llama.cpp (`llama-server`), con `--jinja -fa on -ngl 99 -c 262144`; parámetros de muestreo recomendados en la model card: `--temp 1.0 --top-p 0.95 --top-k 20 --min-p 0.0 --presence-penalty 0.0`. Requiere una build de llama.cpp con soporte para Qwen3.8.
- Latencia y throughput: no disponible. La model card menciona una aceleración de 9,18× de Swift 1.5 frente al base por la reducción de tokens de razonamiento, pero no publica cifras de tokens por segundo para estas cuantizaciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift 1.5 Qwen3.8-27B GSQ-RCO GGUF (este) | ≈26,9B | 262.144 tokens en uso; KLD evaluado a 512 | KLD retenido IQ3_S: 0,024–0,052 según dominio | swift-open-license-1.0 | GGUF en Hugging Face, más de 2M descargas |
| Swift 1.5 Qwen3.8-27B (BF16) | ≈26,9B | no disponible | Referencia de cuantización; benchmarks en su propia ficha | swift-open-license-1.0 | BF16 en Hugging Face |
| Qwen3.8-27B-GSQ-RCO-GGUF (ISTA-DASLab) | ≈27B | no disponible | Mejor KLD en texto matemático (4,9–7,7 % menor) y en 5 de 7 dominios con IQ3_S; medido contra su propio BF16 | no disponible | GGUF en Hugging Face |
| Swift 1.5 Qwen3.8-27B GGUF estándar | ≈26,9B | no disponible | Cuantizaciones sin refinación GSQ-RCO | swift-open-license-1.0 | GGUF en Hugging Face |

La comparación directa de capacidades entre Swift y Qwen3.8 no está establecida: las cifras de ISTA miden cada cuantización contra su propio BF16 y no constituyen un ranking de tareas.

## Limitaciones y advertencias

- Las mediciones KLD se realizaron a contexto de 512 tokens; no establecen la calidad a 32K ni a contextos más largos.
- Los datos de desarrollo (`wiki.test.raw`) informaron la refinación y no son validación independiente.
- El filtro de solapamiento léxico aplicado contra el texto de calibración no garantiza deduplicación semántica ni ausencia de sobreajuste.
- Las cuantizaciones refinadas son peores que las de ISTA en texto matemático (KLD 4,9–7,7 % superior) e IQ3_S es peor en cinco de siete dominios.
- La velocidad y calidad de la decodificación MTP no se han evaluado; los archivos `-mtp` requieren un runtime con soporte específico.
- La licencia swift-open-license-1.0 es de tipo "other": hay que revisar el texto de la licencia antes de cualquier uso comercial. La model card menciona licenciamiento empresarial por separado.
- El acceso al repositorio requiere autenticación con una cuenta autorizada (según la sección de uso).
- No se publican benchmarks de tareas ni datos sobre sesgos, riesgo de alucinación o idiomas soportados oficialmente.
- Requiere una build de llama.cpp que soporte Qwen3.8; versiones anteriores no cargarán el modelo.

## Enlaces

- [Hugging Face: ukisai/Swift-1.5-Qwen3.8-27B-GSQ-RCO-GGUF](https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27B-GSQ-RCO-GGUF)
- [Modelo base BF16: ukisai/Swift-1.5-Qwen3.8-27b](https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27b)
- [GGUF estándar: ukisai/Swift-1.5-Qwen3.8-27B-GGUF](https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27B-GGUF)
- [Cuantizaciones GSQ-RCO de ISTA-DASLab](https://huggingface.co/ISTA-DASLab/Qwen3.8-27B-GSQ-RCO-GGUF)
- [Sitio web de UkisAI](https://ukisai.com)
- [Página de producto Swift](https://ukisai.com/products/swift)
- [Licencia swift-open-license-1.0](https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27B-GSQ-RCO-GGUF/blob/main/LICENSE)
- [SHA256SUMS](https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27B-GSQ-RCO-GGUF/blob/main/SHA256SUMS)
- [Manifiesto de release (release-manifest.json)](https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27B-GSQ-RCO-GGUF/blob/main/release-manifest.json)
- [Tabla completa de KLD retenido (evaluation/heldout-kld.tsv)](https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27B-GSQ-RCO-GGUF/blob/main/evaluation/heldout-kld.tsv)
- [Metadatos de evaluación (evaluation/report.json)](https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27B-GSQ-RCO-GGUF/blob/main/evaluation/report.json)
- [Artículo arXiv 2604.18556](https://arxiv.org/abs/2604.18556)
- [Artículo arXiv 2605.00649](https://arxiv.org/abs/2605.00649)
