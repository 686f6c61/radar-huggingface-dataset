# turkishai/Mecellem-Qwen3-4B-TR

## Resumen
Mecellem-Qwen3-4B-TR es un modelo de lenguaje de 4.400 millones de parámetros derivado de Qwen/Qwen3-4B mediante preentrenamiento continuo (continual pre-training, CPT) sobre textos legales y oficiales en turco. Lo desarrolla el equipo Mecellem (newmindai) con el marco del paper «Mecellem Models: Turkish Models Trained from Scratch and Continually Pre-trained for the Legal Domain» (arXiv:2601.16018). El repositorio analizado es un espejo comunitario gestionado por turkishai que no modifica los pesos y solo añade la documentación de atribución y licencia.

El problema que aborda es la falta de modelos abiertos con conocimiento específico del ordenamiento jurídico turco (jurisprudencia del Yargıtay y del Danıştay, tesis académicas de YÖKTEZ) sin sacrificar capacidades generales de lengua turca. Para ello emplea una estrategia de una sola fase sobre aproximadamente 270.800 millones de tokens, frente al currículo de cuatro fases usado en la variante de 1,7B.

Es relevante porque demuestra que un modelo denso de 4B, con 40.960 tokens de contexto y licencia Apache 2.0, puede adaptarse a un dominio jurídico de alta especialización y seguir siendo desplegable en hardware asequible, con soporte directo en transformers y text-generation-inference.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only Qwen3 con GQA, SwiGLU, RoPE y RMSNorm |
| Parametros totales | 4.411.424.256 (4,4B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 40.960 tokens (max position embeddings); entrenamiento con secuencias de 4.096 tokens |
| Tipos de cuantizacion | no disponible en la model card (solo se indica entrenamiento en BF16) |
| Idiomas soportados | Turco (tr) y inglés (en); el corpus de CPT incluye además contenido multilingüe (español, árabe, ruso, chino) y código Python |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repositorio de 8,8 GB) |

Detalles arquitectónicos adicionales: 36 capas, hidden size 2.560, FFN hidden size 9.728, 32 cabezas de atención y 8 cabezas KV (GQA).

## Arquitectura y entrenamiento
El modelo conserva íntegra la arquitectura Qwen3-4B: decoder-only con 36 capas, atención con grouped query attention (32 cabezas de consulta y 8 de clave-valor), función de activación SwiGLU, codificación posicional rotatoria RoPE y normalización RMSNorm. No incluye mezcla de expertos, decodificación especulativa ni técnicas de atención lineal.

El entrenamiento consistió en un único proceso de continual pre-training de 270.791.712.595 tokens, ejecutado con NVIDIA NeMo y Megatron-Core en precisión mixta BF16 sobre 100 nodos (400 GPU NVIDIA H100 de 64 GB SXM, 4 por nodo, interconexión InfiniBand a 800 Gb/s y NVLink intra-nodo) en la partición ACC de MareNostrum 5 del Barcelona Supercomputing Center. Hiperparámetros: longitud de secuencia 4.096, optimizador Adam con schedule coseno, learning rate máximo 5·10⁻⁵, mínimo 5·10⁻⁶, weight decay 0,01, 7.675 pasos de warmup, 153.508 pasos máximos, batch global de 400 con acumulación de gradiente 16. Se reporta una MFU mediana del 18,7 % y un throughput de 2,57 millones de tokens por segundo.

La composición del conjunto de datos combina fuentes legales turcas (Yargıtay: 10,3 millones de secuencias y ~3,43B tokens; Danıştay: 151.000 secuencias y ~0,11B tokens; tesis de YÖKTEZ: 21,1 millones de secuencias y ~9,61B tokens tras procesado DocsOCR) con datos generales de turco (FineWeb2 y CulturaX, 212 millones de secuencias y ~96,17B tokens), además de categorías auxiliares de inglés, matemáticas, código Python y contenido multilingüe. La model card no documenta fases de RLHF, DPO ni ajuste supervisado posteriores; el proceso descrito es exclusivamente CPT.

## Capacidades
- Generación de texto conversacional en turco e inglés, con tag conversacional en los metadatos del repositorio.
- Conocimiento específico del dominio jurídico turco: jurisprudencia del Tribunal de Casación (Yargıtay) y del Consejo de Estado (Danıştay), y literatura académica indexada en YÖKTEZ.
- Razonamiento y respuesta en contextos largos: la arquitectura admite hasta 40.960 tokens de posición, útil para expedientes, sentencias y contratos extensos, aunque el entrenamiento se realizó con secuencias de 4.096 tokens.
- Conservación de capacidades generales de lengua turca gracias a la mezcla de FineWeb2 y CulturaX en el corpus de CPT.
- Datos auxiliares de matemáticas y código Python en el entrenamiento, aunque la model card no cuantifica su rendimiento en estas tareas.
- Compatibilidad declarada con el pipeline text-generation, transformers, text-generation-inference y endpoints compatibles del Hub.
- No se documentan capacidades de visión, audio, tool calling explícito ni modo de razonamiento dedicado; no disponibles.

## Casos de uso
- Asistencia jurídica interna en despachos: redacción de borradores de escritos y resúmenes de jurisprudencia del Yargıtay, aprovechando el conocimiento inyectado sobre ~3,43B tokens de sentencias del Tribunal de Casación.
- Búsqueda y resumen sobre expedientes largos: el contexto de hasta 40.960 tokens permite introducir contratos, demandas o autos completos y solicitar extracción de cláusulas, cronologías procesales o alegaciones, si bien conviene validar la calidad en longitudes muy superiores a los 4.096 tokens vistos en entrenamiento.
- Chatbot de orientación ciudadana sobre procedimiento administrativo turco: atención multi-turno en turco con recuperación de contexto sobre normativa y resoluciones del Danıştay.
- Análisis de tesis y producción científica: el corpus de YÖKTEZ (~9,61B tokens) hace al modelo adecuado para resumir, clasificar o reescribir apartados de tesis y TFG en turco académico.
- Clasificación y etiquetado de documentos legales en pipelines de back office: triaje de expedientes por materia, extracción de partes intervinientes o detección de plazos, desplegable con vLLM o TGI en una GPU de 24 GB en cuantización 4 bits.
- Evaluación comparativa de modelos como línea base: el paper reporta evaluación con el modelo de recompensa Muhakim sobre objetivos de calidad jurídica, por lo que sirve como referencia reproducible en experimentos de adaptación de dominio.
- Generación de borradores en contextos administrativos con requisitos de licencia permisiva: la licencia Apache 2.0 permite uso comercial e integración en productos propietarios sin restricciones de atribución más allá de las habituales.
- Investigación sobre CPT: la transparencia del proceso (única fase, 270,8B tokens, infraestructura H100, hiperparámetros completos) lo convierte en un caso de estudio reproducible para quien evalúe estrategias de adaptación de dominio en modelos de 4B.

## Benchmarks y rendimiento
La model card no publica cifras numéricas de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). Documenta exclusivamente la evaluación con el modelo de recompensa Muhakim sobre tareas legales turcas y compara Mecellem-Qwen3-4B-TR con el Qwen3-4B base, indicando que la versión ajustada supera al base en los cinco objetivos de calidad jurídica evaluados y en distintas longitudes de contexto. Los valores concretos no aparecen en el texto proporcionado.

No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware
- VRAM en BF16: alrededor de 9 a 10 GB solo para los pesos (4,4B parámetros × 2 bytes), más caché KV y activaciones; con contexto largo de 40.960 tokens la caché KV crece de forma apreciable (8 cabezas KV × 36 capas), por lo que se recomienda margen adicional.
- Cuantización: la model card no publica variantes cuantizadas; en la práctica, GGUF de 4 bits de modelos Qwen3-4B suelen ocupar del orden de 2,5 a 3 GB, lo que permitiría inferencia en GPU de 8 GB, aunque esos pesos no están publicados en este repositorio.
- GPU recomendadas: H100 o A100 (64/80 GB) para contexto largo y serving de alto tráfico; RTX 4090 o L40S de 24 GB para contexto moderado sin cuantizar; RTX 3090/4080 de 16 GB sirven con margen ajustado.
- Cabe en GPU de consumo: sí, en tarjetas de 16 GB o más en BF16/FP16, y en tarjetas de 8 GB si en el futuro se publican pesos en 4 bits.
- Opciones de despliegue: transformers, text-generation-inference (tag declarado en los metadatos), vLLM y llama.cpp/Ollama previa conversión a GGUF, que no se distribuye en el repositorio.
- Latencia y throughput: no disponible en la model card. El dato de 2,57 millones de tokens por segundo corresponde al entrenamiento con 400 GPU H100, no a inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio especifico | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mecellem-Qwen3-4B-TR | 4,4B densos | 40.960 tokens | Juridico turco (CPT sobre 270,8B tokens) | Apache 2.0 | Hugging Face (espejo de newmindai/Mecellem-Qwen3-4B-TR) |
| Qwen/Qwen3-4B | ~4B densos | Hasta 32.768–131.072 tokens segun variante | Generalista | Apache 2.0 | Hugging Face |
| Mecellem-Qwen3-1.7B-TR (misma familia) | ~1,7B densos | No disponible | Juridico turco (curriculo de 4 fases) | Apache 2.0 | Hugging Face |
| Modelos legales abiertos en otros idiomas (p. ej. familia Legal-Llama o similares) | 7B–8B tipicamente | 4.096–8.192 tokens | Juridico anglosajon | Licencias abiertas con condiciones | No disponible como referencia directa |

La comparación directa con el modelo base Qwen3-4B es la más pertinente: mismo tamaño y licencia, con la diferencia del preentrenamiento continuo sobre corpus legal turco. Frente a la variante de 1,7B de la propia familia, el 4B emplea una sola fase de entrenamiento masiva en lugar de cuatro fases curriculares.

## Limitaciones y advertencias
- Sesgos: el corpus legal incluye jurisprudencia y tesis reales, que reflejan sesgos sociales y de redacción de las instituciones turcas; no hay información sobre controles de sesgo.
- Alucinación: es un modelo de CPT sin ajuste instructivo documentado, por lo que puede generar citas, números de sentencia o artículos inventados. Todo uso jurídico requiere verificación con la fuente original.
- Contexto efectivo: aunque la configuración admite 40.960 tokens, el entrenamiento se hizo con 4.096 tokens de secuencia; el rendimiento en ventanas muy largas no está verificado en la información disponible.
- Idiomas: la model card declara turco e inglés; el soporte real en otros idiomas mencionados en el corpus (español, árabe, ruso, chino) no está cuantificado.
- Licencia: Apache 2.0 permite uso comercial; las fuentes de datos (Yargıtay, Danıştay, YÖKTEZ, FineWeb2, CulturaX) pueden tener condiciones propias sobre los textos, que conviene revisar antes de redistribuir contenido.
- Repositorio espejo: el repo turkishai/Mecellem-Qwen3-4B-TR es un espejo comunitario con 0 descargas y 0 likes; conviene usar el original newmindai/Mecellem-Qwen3-4B-TR y citar a los autores originales.
- Longitud máxima de pesos: el repositorio pesa 8,8 GB, consistente con pesos BF16 sin cuantizaciones publicadas.
- Evaluación escasa: no hay cifras públicas de benchmarks generalistas ni de tareas legales fuera del modelo de recompensa Muhakim.
- Uso en producción: para aplicaciones de cara al usuario se recomienda añadir instrucción/RLHF posterior, filtros de seguridad y una capa de recuperación (RAG) sobre textos legales verificados.

## Enlaces
- Hugging Face (espejo comunitario): https://huggingface.co/turkishai/Mecellem-Qwen3-4B-TR
- Repositorio original: https://huggingface.co/newmindai/Mecellem-Qwen3-4B-TR
- Revisión original citada: https://huggingface.co/newmindai/Mecellem-Qwen3-4B-TR/tree/b5a41d3cccc150ee96c9e96539f91bfef7e8179c
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Paper: https://huggingface.co/papers/2601.16018 y https://arxiv.org/abs/2601.16018
- Repositorio GitHub: https://github.com/newmindai/mecellem-models
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
