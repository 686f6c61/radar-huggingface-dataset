# prithivMLmods/chandra-ocr-2-XL-GGUF

## Resumen

chandra-ocr-2-XL-GGUF es una cuantización en formato GGUF del modelo Chandra-OCR-2, desarrollado por Datalab, un modelo especializado en reconocimiento óptico de caracteres (OCR) y extracción de estructura documental. El repack lo firma prithivMLmods y está pensado para inferencia local con llama.cpp y llama-cli. El modelo base es multimodal de tipo image-text-to-text: recibe una imagen o página de PDF y devuelve texto estructurado en markdown, HTML o JSON preservando la disposición espacial del documento original.

El modelo resuelve el problema de convertir documentos del mundo real (escaneos históricos, estados financieros, artículos científicos, formularios multilingües) en datos estructurados listos para pipelines de automatización. Según la model card, alcanza resultados SOTA con un 85,9 % en olmocr y un 77,8 % de puntuación multilingüe, con mejoras notables en ecuaciones matemáticas, tablas con celdas combinadas, escritura manual, casillas de verificación y maquetaciones de documentos anchos.

Técnicamente, el modelo base cuenta con 4.326.350.848 parámetros (aproximadamente 4,3 mil millones). Esta versión GGUF añade soporte de decodificación especulativa mediante Multi-Token Prediction (MTP) integrada en los pesos, lo que acelera la inferencia local sin necesidad de un modelo borrador separado. El repo incluye cuantizaciones desde IQ4_NL (2,77 GB) hasta Q8_K_XL (5,52 GB), además de los proyectores multimodales necesarios para el procesamiento de visión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con cabeceras MTP para decodificación especulativa |
| Parametros totales | 4.326.350.848 (~4,3 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens (configuración de prueba documentada) |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, Q4_K_XL, Q5_K_XL, Q6_K_XL, Q8_K_XL; proyector multimodal en BF16 y Q8_0 |
| Idiomas soportados | 90+ idiomas según la model card del modelo base; el tag del repo indica "en" |
| Licencia | openrail |
| Formato de pesos | GGUF (con archivo imatrix separado y proyectores mmproj en GGUF) |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de aproximadamente 4,3 mil millones de parámetros que combina un codificador visual con un decodificador de lenguaje. Procesa imágenes y páginas de PDF y genera salida estructurada en markdown, HTML o JSON conservando información de layout (posiciones, tablas, celdas combinadas, elementos de formulario). La versión GGUF de prithivMLmods incorpora cabeceras de Multi-Token Prediction (MTP) que permiten decodificación especulativa directamente sobre los pesos, prediciendo varios tokens futuros en un único forward pass.

No se dispone en la información proporcionada de detalles sobre el volumen de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card del modelo base menciona mejoras específicas frente a Chandra 1 en parseo de ecuaciones, reconstrucción de tablas complejas, reconocimiento de escritura manual y extracción de diagramas, lo que sugiere un entrenamiento orientado a documentos difíciles. La innovación técnica destacable de este repack es la integración de MTP en GGUF, que evita el modelo borrador externo típico de la decodificación especulativa clásica.

## Capacidades

- OCR de imágenes y PDF con salida en markdown, HTML o JSON preservando el layout.
- Reconstrucción de tablas complejas, incluidas celdas combinadas.
- Parseo de ecuaciones matemáticas y fórmulas.
- Reconocimiento de escritura manual.
- Detección de elementos de formulario como casillas de verificación.
- Procesamiento de maquetaciones de documento anchas (wide-document layouts).
- Generación de pies de imagen y extracción de diagramas.
- Soporte multilingüe amplio (90+ idiomas según el modelo base).
- Decodificación especulativa MTP para acelerar la inferencia local.
- Conversacional (tag "conversational") y compatible con endpoints de TGI.
- No se documenta soporte explícito de tool calling ni de razonamiento multi-paso en la información disponible.

## Casos de uso

- Digitalización de archivos históricos: el modelo convierte escaneos de baja calidad en texto estructurado, aprovechando su reconocimiento de escritura manual y su tolerancia a maquetaciones irregulares.
- Extracción de datos de estados financieros: reconstruye tablas con celdas combinadas y las emite en JSON o markdown, listo para ingestión en bases de datos o hojas de cálculo.
- Procesamiento de artículos científicos: parsea ecuaciones y fórmulas junto con el texto, útil para construir corpus de investigación estructurados.
- Automatización de formularios multilingües: detecta casillas de verificación y campos de formulario en documentos de 90+ idiomas, adecuado para back-offices con documentación heterogénea.
- Enriquecimiento de pipelines RAG: convierte PDFs e imágenes en markdown semánticamente rico que alimenta índices vectoriales con estructura preservada.
- Despliegue en local o edge: gracias a las cuantizaciones de 2,68 a 5,52 GB y al proyector multimodal de 367 MB en Q8_0, puede ejecutarse en estaciones de trabajo sin GPU de datacenter.
- Extracción de diagramas y pies de imagen: genera descripciones de figuras para bases de datos documentales o accesibilidad.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| olmocr | 85,9 % |
| Puntuación multilingüe | 77,8 % (+12 % sobre Chandra 1) |

Métricas de inferencia documentadas por el autor del repack (Q8_K_XL + mmproj BF16, RTX PRO 6000 Blackwell 96 GB, llama-cli, Flash Attention, MTP con draft_n_max=2, contexto 4.096):

| Métrica | Valor |
|---|---|
| Velocidad media de procesamiento de prompt | 1.314,02 tokens/s |
| Velocidad media de generación | 275,93 tokens/s |
| Tiempo total de pared | 21,7 s |
| VRAM pico | 7,29 GiB |
| Utilización de GPU pico | 85 % |

No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K, que además no son directamente aplicables a un modelo OCR.

## Requisitos de hardware

- VRAM estimada: aproximadamente 7,3 GiB en pico con Q8_K_XL y proyector BF16 según la prueba del autor; las cuantizaciones IQ4 rondan 2,7 GB de pesos más el proyector (367 MB en Q8_0 o 676 MB en BF16), por lo que caben en GPUs de 6-8 GB.
- GPU recomendadas: cualquier GPU consumer con 8 GB o más (RTX 3060/4060/4070) para cuantizaciones IQ4 o Q4; RTX 4090 o A100/H100 para Q8_K_XL con contexto completo y mayor throughput.
- Cabe en GPU consumer: sí, incluso en tarjetas de 8 GB con cuantizaciones IQ4_XS o IQ4_NL.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), llama-cpp-python, Ollama (mediante importación del GGUF), TGI (tag text-generation-inference) y endpoints compatibles.
- Latencia y throughput: 275,93 tokens/s de generación y 1.314,02 tokens/s de preprocesado en RTX PRO 6000 Blackwell con MTP activo; en GPUs consumer se espera un throughput notablemente menor, aunque no se documentan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| chandra-ocr-2-XL-GGUF | ~4,3 B | 4.096 (prueba) | OCR y layout documental | openrail | GGUF |
| Chandra-OCR-2 (base) | ~4,3 B | no disponible | OCR y layout documental | openrail | safetensors |
| Chandra 1 | no disponible | no disponible | OCR y layout documental | no disponible | no disponible |

No se dispone en la información proporcionada de datos de benchmarks ni especificaciones de otros modelos OCR comparables (por ejemplo, olmOCR o Nougat) para establecer una comparación cuantitativa fiable.

## Limitaciones y advertencias

- La model card del repack etiqueta el idioma como "en", aunque el modelo base declara 90+ idiomas; conviene validar el rendimiento en idiomas distintos del inglés antes de usarlo en producción.
- Riesgo de alucinación inherente a los modelos generativos: puede inventar texto en regiones ilegibles o de baja calidad, especialmente en escaneos deteriorados.
- El contexto documentado en la prueba es de 4.096 tokens; documentos muy largos pueden requerir segmentación en páginas.
- La licencia openrail impone condiciones de uso (incluidas restricciones de uso comercial según los términos del modelo base); es necesario revisar el LICENSE enlazado antes de desplegar en producción.
- El repack es una cuantización no oficial: la calidad puede diferir del modelo base en función del tipo de cuantización elegido.
- No se documentan evaluaciones de sesgo ni de robustez frente a documentos adversariales.
- El rendimiento de MTP depende de la versión de llama.cpp y de los parámetros de decodificación especulativa; configuraciones incorrectas pueden degradar la calidad.

## Enlaces

- Repo Hugging Face: https://huggingface.co/prithivMLmods/chandra-ocr-2-XL-GGUF
- Modelo base: https://huggingface.co/datalab-to/chandra-ocr-2
- Licencia del modelo base: https://huggingface.co/datalab-to/chandra-ocr-2/blob/main/LICENSE
