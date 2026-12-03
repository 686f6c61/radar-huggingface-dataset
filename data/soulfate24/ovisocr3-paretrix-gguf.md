# Soulfate24/OvisOCR3-Paretrix-GGUF

## Resumen

OvisOCR3-Paretrix-GGUF es una colección de cuantizaciones GGUF del modelo multimodal ATH-MaaS/OvisOCR3, publicada por el usuario Soulfate24 bajo el paraguas de su suite de cuantización Paretrix. El modelo base es un sistema de OCR y parsing de documentos de tipo image-text-to-text, orientado a la conversión de imágenes de documentos en Markdown estructurado, extracción de tablas, fórmulas, información clave y generación de pies de figura. La relevancia de esta publicación no reside en el modelo original sino en el método de cuantización: Paretrix aplica una asignación no uniforme de tipos de cuantización por clase de tensor, guiada por mediciones empíricas de perplejidad y divergencia KL frente a los logits en BF16.

El modelo base cuenta con 752.393.024 parámetros según los pesos en safetensors, lo que lo sitúa en la franja de modelos pequeños y desplegables en hardware de consumo. La colección incluye trece variantes GGUF con tamaños que van de 774 MiB (Q8_0 estándar) hasta 323 MiB (Femto-21pc), cada una con métricas de calidad publicadas (PPL, KLD, RMS Δp y top-p) que permiten elegir el punto de la frontera de Pareto adecuado para cada despliegue. La licencia es Apache 2.0 y los pesos están disponibles en formato GGUF, compatibles con llama.cpp y, según los tags, también con vLLM.

La ficha describe tanto el modelo base (arquitectura, capacidades, limitaciones) como las particularidades de esta publicación cuantizada, que es lo que el usuario encontrará realmente al descargar el repositorio. No se dispone de información sobre la composición del dataset de entrenamiento del modelo original ni sobre resultados de benchmarks estándar (MMLU, HumanEval, etc.), por lo que esos apartados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (detalles internos del modelo base no disponibles) |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el régimen de verificación de las cuantizaciones se midió a 4096 tokens) |
| Tipos de cuantizacion | Q8_0, Q6_K-imx, Q5_K_M-imx, IQ4_XS-imx, IQ3_M-imx (estándar) y variantes Paretrix: Fidelity-48pc, Precision-42pc, Quality-36pc, Compact-33pc, Mini-30pc, Nano-27pc, Pico-24pc, Femto-21pc |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 12,3 GB con múltiples variantes) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base ATH-MaaS/OvisOCR3 en la documentación proporcionada. Los tags del repositorio incluyen `qwen3_5` y `vision`, lo que sugiere un backbone de la familia Qwen con un codificador visual acoplado, pero este dato no se confirma en la model card. La pipeline declarada es `image-text-to-text`, coherente con un modelo multimodal que recibe imágenes y texto y genera texto estructurado.

Lo que sí está documentado con detalle es el proceso de cuantización. Paretrix es una suite de cuantización consciente de la activación que, partiendo de cuatro bases (Q8_0, Q6_K-imx, IQ4_XS-imx y Q4_K-pure), mueve cada clase de tensor de forma aislada a cada tipo de cuantización y mide la respuesta frente a los logits en BF16. Con esas mediciones, un problema de mochila exacto planifica cada escalón de la frontera de Pareto, y un duelo en el régimen de verificación (contexto 4096, llama.cpp build 12420) decide si el plan sustituye al campeón. El resultado son variantes con tipos mixtos por tensor que dominan estrictamente a las cuantizaciones uniformes equivalentes en 25 casos según la documentación de la suite. No se documentan datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- OCR y parsing de documentos: conversión de imágenes de documentos a Markdown estructurado.
- Extracción de tablas: reconstrucción de tablas en formato Markdown.
- Reconocimiento de fórmulas: transcripción de expresiones matemáticas presentes en documentos.
- Extracción de información clave (key-information-extraction) a partir de documentos escaneados o fotografiados.
- Generación de pies de figura (figure-captioning) para imágenes.
- Procesamiento multimodal imagen-texto: entrada de imagen más instrucción en texto, salida de texto.
- Compatibilidad con tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; no se declaran idiomas soportados.
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Digitalización de archivos administrativos: el modelo recibe imágenes de facturas, formularios o expedientes y devuelve Markdown con la estructura preservada, lo que permite indexar el contenido en un pipeline de búsqueda documental sin OCR tradicional por capas.
- Extracción de tablas financieras: a partir de capturas de balances o informes, el modelo reconstruye la tabla en Markdown, lo que facilita su conversión posterior a CSV o su carga en una base de datos relacional.
- Procesamiento de literatura científica: transcripción de fórmulas y ecuaciones de PDFs renderizados como imagen, útil para construir bases de conocimiento técnico donde el OCR convencional falla con notación matemática.
- Enriquecimiento de repositorios de imágenes: generación automática de pies de figura para catálogos, archivos fotográficos o datasets de visión, reduciendo el trabajo manual de anotación descriptiva.
- Extracción de información clave en KYC o seguros: identificación de campos concretos (titular, importe, fecha, número de póliza) en documentos escaneados, con salida estructurada en Markdown que un parser posterior puede consumir.
- Despliegue en local o en el borde: al tratarse de un modelo de 752 M de parámetros con variantes desde 323 MiB, es viable ejecutarlo en un portátil o en una máquina sin GPU dedicada mediante llama.cpp, lo que permite procesar documentos sensibles sin enviarlos a la nube.
- Integración en pipelines de digitalización masiva: las variantes de menor tamaño (Mini-30pc, Nano-27pc, Pico-24pc) permiten procesar grandes volúmenes de páginas con un coste de memoria reducido, aceptando una degradación controlada y medida de la perplejidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card sí publica métricas de calidad de las cuantizaciones frente a los logits en BF16, medidas a contexto 4096 con llama.cpp build 12420:

| Variante | MiB | PPL | ΔPPL | KLD | RMS Δp | top-p |
|---|---:|---:|---:|---:|---:|---:|
| Q8_0 (stock) | 774 | 29,2728 | +0,1538 | 0,0016 | 0,93% | 97,9% |
| Fidelity-48pc | 704 | 29,3854 | +0,2664 | 0,0025 | 1,17% | 97,3% |
| Precision-42pc | 612 | 29,2914 | +0,1724 | 0,0050 | 1,66% | 95,9% |
| Q6_K-imx (stock) | 601 | 29,5483 | +0,4293 | 0,0060 | 1,73% | 95,6% |
| Q5_K_M-imx (stock) | 554 | 29,8970 | +0,7780 | 0,0122 | 2,57% | 94,0% |
| Quality-36pc | 529 | 29,8733 | +0,7543 | 0,0138 | 2,69% | 93,4% |
| Compact-33pc | 487 | 30,9775 | +1,8585 | 0,0275 | 3,87% | 90,7% |
| IQ4_XS-imx (stock) | 486 | 32,5747 | +3,4557 | 0,0509 | 5,29% | 88,4% |
| Mini-30pc | 447 | 31,1018 | +1,9828 | 0,0479 | 5,03% | 87,4% |
| IQ3_M-imx (stock) | 438 | 37,1052 | +7,9862 | 0,1647 | 10,57% | 80,4% |
| Nano-27pc | 405 | 32,8358 | +3,7167 | 0,0786 | 6,25% | 85,0% |
| Pico-24pc | 364 | 35,7626 | +6,6435 | 0,1464 | 8,84% | 80,2% |
| Femto-21pc | 323 | 42,4749 | +13,3558 | 0,2776 | 12,68% | 72,0% |

## Requisitos de hardware

- VRAM estimada: entre 323 MiB y 774 MiB para los pesos según variante, más el overhead de contexto y del codificador visual. En la práctica, un despliegue con contexto moderado requiere del orden de 1 a 2 GB de memoria total.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente para las variantes pequeñas; RTX 3060, RTX 4060, RTX 4090 o superiores trabajan con holgura. En entornos de servidor, A100 o H100 no son necesarias para el tamaño del modelo, pero pueden usarse para servir muchas peticiones concurrentes.
- Cabe en GPU de consumo: sí, en todas las variantes, incluidas las integradas y las de portátil con memoria compartida.
- Opciones de despliegue: llama.cpp y, según los tags, vLLM; también es compatible con Ollama si se importa el GGUF. El tag `endpoints_compatible` sugiere compatibilidad con endpoints estándar de inferencia.
- Latencia y throughput: no disponibles. La model card solo documenta el régimen de verificación (contexto 4096, llama.cpp build 12420) sin cifras de latencia o tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---:|---|---|---|---|
| OvisOCR3-Paretrix-GGUF (esta ficha) | 752 M | no disponible | Apache 2.0 | GGUF | Cuantizaciones no uniformes con métricas publicadas |
| ATH-MaaS/OvisOCR3 (base) | 752 M | no disponible | Apache 2.0 | safetensors | Modelo original sin cuantizar |
| Otras cuantizaciones GGUF del mismo base | 752 M | no disponible | Apache 2.0 | GGUF | Cuantizaciones uniformes estándar (Q8_0, Q6_K, IQ4_XS, IQ3_M) incluidas en esta misma tabla |

No se dispone de información sobre modelos comparables de otros autores en la misma categoría (OCR multimodal de menos de 1 000 M de parámetros) dentro de la documentación proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información proporcionada.
- Riesgo de alucinación: no cuantificado; como modelo generativo de OCR, puede producir texto plausible que no aparece en la imagen, especialmente en las variantes de menor tamaño donde la divergencia KL crece (Femto-21pc alcanza KLD 0,2776 y top-p 72,0%).
- Limitaciones de contexto: no se declara la longitud máxima de contexto del modelo base; las métricas de cuantización se midieron a 4096 tokens, pero eso no garantiza que el modelo entrene o funcione correctamente más allá de esa longitud.
- Idiomas: no se declaran idiomas soportados, lo que impide garantizar calidad en castellano u otros idiomas distintos del inglés sin evaluación previa.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; conviene conservar el aviso de licencia y verificar la licencia del modelo base ATH-MaaS/OvisOCR3.
- Caveat de producción: las variantes por debajo de Quality-36pc presentan degradaciones medibles y no triviales (ΔPPL superior a 1,8 y KLD superior a 0,027); para tareas de extracción estructurada donde un error de transcripción tiene coste, se recomienda Q8_0, Fidelity-48pc o Precision-42pc.
- El repositorio tiene 12,3 GB porque incluye todas las variantes; descargar solo el archivo GGUF necesario para el despliegue previsto.
- No se han publicado evaluaciones de calidad de OCR (precisión de caracteres, exactitud de tablas, etc.) sobre las variantes cuantizadas; las métricas publicadas son de perplejidad y divergencia de logits, no de la tarea final.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Soulfate24/OvisOCR3-Paretrix-GGUF
- Modelo base: https://huggingface.co/ATH-MaaS/OvisOCR3
- Suite de cuantización Paretrix: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
- Documentación de benchmarks de la suite Paretrix: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite#-benchmarks
- Resumen de dominaciones estrictas de Pareto: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite#summary--strict-pareto-dominations
