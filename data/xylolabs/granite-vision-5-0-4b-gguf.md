# Xylolabs/granite-vision-5.0-4b-GGUF

## Resumen

Granite Vision 5.0 4B es un modelo de visión-lenguaje (VLM) compacto desarrollado por IBM, orientado a la comprensión de documentos visuales: extracción de datos de gráficos, conversión de tablas complejas a formatos estructurados, captura de campos en formularios y facturas, y descripción de imágenes y diagramas. Está diseñado para complementar conversores de documentos como Docling: el conversor analiza la página y Granite Vision enriquece el resultado extrayendo y resumiendo los elementos visuales complejos.

La versión que nos ocupa es una cuantización GGUF publicada por Xylolabs para su uso con llama.cpp, que incluye cuantizaciones de los pesos del modelo y proyectores de visión en Q8_0 y BF16. El modelo base tiene 3.402.836.480 parámetros (aproximadamente 3,4 B) y se distribuye bajo licencia Apache-2.0.

Su relevancia actual radica en que ofrece capacidades de extracción estructurada de documentos en un tamaño que cabe en GPUs de consumo (6 GB o más) y en Apple Silicon, con soporte multilingüe en 12 idiomas y un enfoque específico en tareas de document understanding donde los VLM generalistas suelen fallar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language model (VLM); arquitectura exacta no disponible |
| Parametros totales | 3.402.836.480 (~3,4 B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | Hasta 32K (según la model card de la cuantización) |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, IQ3_XXS, IQ3_S, IQ3_M, Q3_K_M, IQ4_XS, IQ4_NL, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0; proyectores de visión en Q8_0 y BF16 |
| Idiomas soportados | en, de, es, fr, ja, pt, ar, cs, it, ko, nl, zh (12 idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (para llama.cpp); el modelo base en safetensors |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base en la información proporcionada. Se trata de un modelo de visión-lenguaje (pipeline image-text-to-text) que procesa imágenes junto con texto para generar respuestas textuales. La model card de la cuantización menciona que se incluyen proyectores de visión cuantizados (Q8_0) y en BF16, lo que implica una arquitectura con un codificador visual separado conectado al modelo de lenguaje mediante un proyector.

En cuanto al entrenamiento, la model card del modelo base indica que la versión 5.0 incorpora una etapa de post-entrenamiento con GRPO (Group Relative Policy Optimization) con recompensas específicas por tarea, junto con datos de entrenamiento reelaborados. Esto se tradujo en una mayor precisión en la extracción de gráficos y pares clave-valor, y un rendimiento igual o ligeramente superior en tablas recortadas. No se especifican el número de tokens de entrenamiento ni la composición del dataset.

La cuantización GGUF publicada por Xylolabs incluye una tabla de precisión (divergencia KL media y acuerdo top-1 frente a BF16 en WikiText-2, chat y texto reservado) para cada nivel de cuantización, lo que permite elegir el compromiso entre tamaño y fidelidad.

## Capacidades

- Extracción de datos de gráficos: extrae los datos subyacentes como CSV, escribe un resumen o genera código Python que recrea el gráfico. Para figuras multi-panel, extrae los datos de cada panel y resume la figura completa. La extracción de gráficos soporta 12 idiomas.
- Conversión de tablas complejas: convierte tablas recortadas, incluidas celdas combinadas y diseños complejos, a HTML u OTSL.
- Extracción de formularios y pares clave-valor: extrae los campos definidos por un esquema JSON de facturas, recibos, formularios y otros documentos.
- Descripción de imágenes y figuras: describe y resume imágenes, diagramas y fotos, y responde preguntas simples sobre imágenes de documentos.
- Extracción de elementos de interfaz: extrae elementos UI (bounding box, clase y texto) de capturas de pantalla de aplicaciones web y de escritorio.
- Capacidades multilingües: soporte en 12 idiomas (en, de, es, fr, ja, pt, ar, cs, it, ko, nl, zh).
- Soporte conversacional: el modelo está etiquetado como conversacional.
- No se menciona soporte de tool calling, function calling ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Extracción de datos de gráficos financieros: el modelo puede procesar imágenes de gráficos de informes y devolver los datos subyacentes en CSV o generar código Python que reproduzca el gráfico, lo que facilita la integración en pipelines de análisis de datos.
- Digitalización de facturas y recibos: dado un esquema JSON, el modelo extrae los campos definidos (importes, fechas, proveedores) de imágenes de facturas, reduciendo la necesidad de OCR especializado y reglas manuales.
- Conversión de tablas complejas a HTML: en pipelines de procesamiento documental, el modelo convierte tablas con celdas combinadas y diseños irregulares a HTML u OTSL, manteniendo la estructura para su posterior renderizado o indexación.
- Enriquecimiento de documentos con Docling: integrado con el conversor Docling, Granite Vision extrae y resume los elementos visuales complejos (gráficos, tablas, diagramas) que el conversor no puede interpretar, mejorando la calidad del documento estructurado resultante.
- Descripción automática de diagramas técnicos: el modelo puede resumir diagramas y figuras de documentación técnica, facilitando la generación de descripciones accesibles o índices de contenido visual.
- Extracción de elementos UI de capturas de pantalla: en herramientas de automatización de pruebas o accesibilidad, el modelo identifica bounding boxes, clases y texto de elementos de interfaz en capturas de aplicaciones web y de escritorio.
- Análisis de figuras multi-panel en artículos científicos: el modelo extrae los datos de cada panel y resume la figura completa, útil para revisiones sistemáticas o extracción de resultados de publicaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card de la cuantización incluye una tabla de precisión de cuantización (divergencia KL media y acuerdo top-1 frente a BF16 en WikiText-2, chat y texto reservado) para cada nivel de cuantización, pero no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) del modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: desde aproximadamente 0,845 GB (IQ1_S) hasta 3,620 GB (Q8_0) para los pesos del modelo, más el proyector de visión (Q8_0: ~0,75 GB). La model card indica que cabe en GPUs de 6 GB o más y en Apple Silicon Macs con hasta 32K de contexto (Q8_0 3,6 GB + mmproj-Q8_0 0,75 GB).
- GPU recomendadas: no se especifican modelos concretos; el requisito indicado es GPU de 6 GB o más. Por tamaño, cabría en RTX 3060 6 GB, RTX 4060 8 GB, RTX 4070, RTX 4090, A100, H100, etc.
- Cabe en consumer GPU: sí, en GPUs de 6 GB o más (por ejemplo, RTX 3060 6 GB con cuantizaciones Q4_K_M o inferiores).
- Opciones de despliegue: llama.cpp (requiere build b12531 o posterior), mediante `llama-mtmd-cli` con `--mmproj`; también compatible con endpoints (etiqueta `endpoints_compatible`). No se mencionan vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Granite Vision 5.0 4B (este) | ~3,4 B | Hasta 32K | Apache-2.0 | GGUF en HF (Xylolabs), base en HF (IBM) |
| Granite Docling v2 2B | 2 B | No disponible | No disponible | HF (ibm-granite) |
| Granite Docling v2 500M | 500 M | No disponible | No disponible | HF (ibm-granite) |
| Granite Embedding Vision 748M | 748 M | No disponible | No disponible | HF (ibm-granite) |

Los modelos comparables mencionados en la model card son parte de la misma familia de IBM para procesamiento documental: Granite Docling v2 (conversión de páginas completas) y Granite Embedding Vision (búsqueda de documentos). No se dispone de datos de benchmarks comparativos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Riesgo de alucinación: no se cuantifica; como modelo generativo, existe riesgo de alucinación en la extracción de datos, especialmente con cuantizaciones agresivas (IQ1_S, IQ1_M) donde el acuerdo top-1 cae por debajo del 50 % en WikiText-2.
- Limitaciones de contexto o idioma: el contexto máximo indicado es de hasta 32K; el soporte multilingüe se limita a los 12 idiomas listados. La extracción de gráficos soporta 12 idiomas.
- Restricciones de licencia: Apache-2.0, permite uso comercial con atribución y sin restricciones copyleft.
- Caveats para producción: la cuantización GGUF requiere llama.cpp build b12531 o posterior; las cuantizaciones de muy baja precisión (IQ1, IQ2) degradan significativamente la fidelidad respecto a BF16 (por ejemplo, IQ1_S: 35,99 % de acuerdo top-1 en WikiText-2). Para producción se recomienda Q4_K_M o superior (91,68 % de acuerdo top-1 en WikiText-2, 93,93 % en chat). El modelo está especializado en document understanding y puede no rendir igual en tareas generales de visión.

## Enlaces

- Hugging Face (cuantización GGUF): https://huggingface.co/Xylolabs/granite-vision-5.0-4b-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-vision-5.0-4b
- Guía de ejecución Model Zoo: https://modelzoo.xylolabs.com/m/granite-vision-5.0-4b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Docling: https://github.com/docling-project/docling
- Granite Docling v2 2B: https://huggingface.co/ibm-granite/granite-docling-v2-2b
- Granite Docling v2 500M: https://huggingface.co/ibm-granite/granite-docling-v2-500m
- Granite Embedding Vision: https://huggingface.co/ibm-granite/granite-embedding-748m-vision-r2
