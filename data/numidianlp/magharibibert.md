# NumidiaNLP/MagharibiBERT

## Resumen

MagharibiBERT es un modelo de lenguaje basado en la arquitectura BERT, desarrollado por NumidiaNLP (Universidad Ferhat Abbas Sétif 1, Argelia) y especializado en árabe magrebí (darija) tal y como se manifiesta en redes sociales de Argelia, Marruecos, Túnez y Libia. Se inicializa desde UBC-NLP/MARBERT y se somete a un preentrenamiento continuado con objetivo de modelado de lenguaje enmascarado (MLM) sobre un corpus curado de 17 fuentes que cubre escritura árabe, arabizi (transliteración latina) y texto con code-switching árabe-francés/inglés.

El modelo resuelve un problema concreto: los modelos BERT árabes generalistas como MARBERT o CAMeL-BERT están entrenados mayoritariamente sobre árabe moderno estándar y dialectos orientales, y rinden peor sobre la variación ortográfica y el cambio de código típicos de la comunicación magrebí en redes. MagharibiBERT adapta las representaciones a ese registro mediante un entrenamiento adicional de 120.000 pasos con batch efectivo de 48 y longitud de secuencia de 128, manteniendo el vocabulario original de 100.000 tokens.

Con 162,9 millones de parámetros, 12 capas, tamaño oculto de 768 y 12 cabezas de atención, es un modelo compacto de tipo encoder-only orientado a extracción de características y clasificación, no a generación de texto. Su relevancia actual radica en que cubre una variedad lingüística infrarrepresentada en los modelos multilingües y en que su tamaño reducido permite inferencia en CPU y en GPU de consumo, algo relevante para investigación y despliegues de moderación de contenido en la región.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder-only) |
| Parametros totales | 162.942.880 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 512 tokens (maximum position embeddings) |
| Tipos de cuantizacion | no disponible (el repo solo publica safetensors en BF16/FP32; no se documentan variantes GGUF, ONNX ni cuantizaciones oficiales) |
| Idiomas soportados | ar (árabe, con foco en árabe magrebí, arabizi y code-switching árabe-francés/inglés) |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo de 0,7 GB) |
| Capas transformer | 12 |
| Tamano oculto | 768 |
| Cabezas de atencion | 12 |
| Vocabulario | 100.000 tokens |
| Objetivo de entrenamiento | Masked Language Modeling (MLM) |
| Modelo base | UBC-NLP/MARBERT |
| Pipeline | fill-mask |

## Arquitectura y entrenamiento

La arquitectura es un transformer encoder-only estándar de tipo BERT, heredada íntegramente de UBC-NLP/MARBERT: 12 capas, hidden size 768, 12 cabezas de atención, vocabulario de 100.000 tokens y embeddings posicionales de hasta 512 posiciones. No introduce modificaciones estructurales; la adaptación es exclusivamente de pesos mediante preentrenamiento continuado.

El entrenamiento consistió en MLM sobre una mezcla curada de 17 corpus de árabe magrebí y lenguaje de redes sociales de África del Norte, con cobertura explícita de escritura árabe, arabizi y texto con code-switching. La configuración publicada es: longitud de secuencia 128, 120.000 pasos de optimizador, batch efectivo de 48, learning rate 2e-5, 6.000 pasos de warmup, weight decay 0,01, precisión BF16 y semilla 42. No se documenta en la información disponible el número total de tokens procesados, la composición exacta por fuente ni si hubo etapas de ajuste con RLHF o DPO (no aplicable en un modelo MLM). Tampoco se especifica la composición del held-out de evaluación intrínseca más allá de que es un conjunto fijo usado durante el desarrollo.

## Capacidades

- Modelado de lenguaje enmascarado (fill-mask): predice tokens ocultos en una secuencia, útil para sonda léxica y evaluación de representaciones.
- Extracción de representaciones contextuales: al ser un encoder BERT, produce embeddings de token y de secuencia aptos para clasificación, NER y similitud semántica.
- Procesamiento de árabe magrebí en escritura árabe, incluyendo variantes ortográficas dialectales.
- Procesamiento de arabizi (transliteración latina del dialecto) según la cobertura declarada del corpus de entrenamiento.
- Procesamiento de texto con code-switching árabe-francés e árabe-inglés.
- Base para ajuste fino en tareas de clasificación de texto de redes sociales.
- No soporta generación de texto libre, tool calling, function calling, razonamiento multi-paso ni capacidades de agente.
- No dispone de modo thinking, visión ni audio.
- Capacidades multilingües limitadas al árabe y a los fenómenos de cambio de código presentes en el corpus; no se declara soporte funcional de otros idiomas.

## Casos de uso

- Detección de discurso de odio y lenguaje ofensivo en redes sociales magrebíes: el modelo se ajusta con una cabeza de clasificación sobre las representaciones del token [CLS]; su entrenamiento sobre 17 corpus de redes sociales de Argelia, Marruecos, Túnez y Libia lo hace adecuado para moderación en registros dialectales que los modelos de árabe estándar cubren peor.
- Análisis de sentimiento en comentarios y publicaciones: ajuste fino con etiquetas de polaridad sobre texto en darija y arabizi, aprovechando que el vocabulario de 100.000 tokens de MARBERT ya incluye segmentos de arabizi frecuentes.
- Identificación de dialecto y variedad regional: clasificador multi-clase para distinguir argelino, marroquí, tunecino y libio, o para separar árabe estándar de dialecto en un pipeline de enrutamiento previo.
- Normalización y procesamiento de arabizi: uso de las representaciones y de la cabeza MLM para tareas auxiliares de transliteración o etiquetado de tokens en texto latino-dialectal.
- Clasificación de textos con code-switching: etiquetado de temas o intenciones en mensajes que mezclan árabe y francés, frecuentes en comunidades magrebíes.
- Extracción de entidades nombradas en publicaciones sociales: ajuste fino con capas de token classification para nombres de personas, lugares y organizaciones en registros no estándar.
- Filtrado y deduplicación semántica de corpus: generación de embeddings de frase a partir de la media de estados ocultos para agrupar documentos dialectales en tareas de curación de datos.
- Investigación lingüística computacional: sonda sobre las representaciones para estudiar variación ortográfica y cambio de código en árabe magrebí.

## Benchmarks y rendimiento

La model card publica únicamente evaluación intrínseca sobre el conjunto de test MLM fijo usado durante el desarrollo. No se han publicado resultados de benchmarks downstream (MMLU, HumanEval, GSM8K u otros) en la información disponible, y la comparación con MARBERT y otros modelos árabes se declara "en curso".

| Metrica (test MLM interno) | MagharibiBERT |
|---|---|
| MLM loss | 2,8099 |
| Perplexity | 16,6080 |
| Precision en token enmascarado | 52,42% |

No se dispone de cifras comparativas con MARBERT ni con otros modelos árabes sobre el mismo conjunto, por lo que no es posible cuantificar la mejora atribuible al preentrenamiento regional a partir de la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,7 GB en BF16/FP16 para los pesos (162,9 M de parámetros), y del orden de 1,5-2,5 GB incluyendo activaciones y overhead de runtime con batch pequeño y secuencias de 128-512 tokens.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; modelos como RTX 3060, RTX 4060, RTX 4090, A100 o H100 funcionan sin problema, aunque para este tamaño las GPU de gama alta quedan infrautilizadas.
- Cabe holgadamente en GPU de consumo: sí, en cualquier GPU consumer moderna e incluso en iGPU con suficiente memoria compartida.
- Inferencia en CPU: viable para lotes pequeños; el modelo es pequeño y el cuello de botella será el throughput, no la memoria.
- Opciones de despliegue: transformers (AutoModelForMaskedLM, AutoTokenizer) y pipeline fill-mask de forma nativa; exportación a ONNX o TorchScript es posible pero no está documentada oficialmente. No se publican pesos GGUF, por lo que llama.cpp y Ollama requerirían conversión manual. vLLM y TGI no están optimizados para modelos encoder-only de este tipo y no se documenta soporte.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Objetivo | Licencia | Foco |
|---|---|---|---|---|---|
| MagharibiBERT | 162,9 M | 512 | MLM | no disponible | Árabe magrebí, arabizi, code-switching |
| UBC-NLP/MARBERT | ~163 M | 512 | MLM | no disponible en la informacion | Árabe general y dialectal (modelo base) |
| CAMeL-Lab/CAMeLBERT | ~163 M (base) | 512 | MLM | no disponible en la informacion | Árabe multi-dialecto (MSA, golfo, egipcio, magrebí) |
| aubmindlab/bert-base-arabertv02 | ~136 M | 512 | MLM | no disponible en la informacion | Árabe moderno estándar |

La comparación cuantitativa de rendimiento entre estos modelos no está disponible: MagharibiBERT no publica resultados downstream frente a MARBERT ni frente a las alternativas, y la model card indica que esa evaluación se está realizando por separado. La diferencia principal documentada es de cobertura de datos (17 corpus magrebíes con arabizi y code-switching) y de configuración de entrenamiento, no de arquitectura, que es idéntica a la de MARBERT.

## Limitaciones y advertencias

- Heterogeneidad dialectal: el árabe magrebí varía fuertemente por país, región, sistema de escritura y comunidad; el rendimiento puede degradarse en variedades o dominios poco representados en los 17 corpus.
- El propio autor advierte que el modelo no debe interpretarse como representativo de todas las lenguas de África del Norte ni de todos los hablantes magrebíes por igual.
- Sesgos: al entrenarse sobre texto de redes sociales, puede absorber estereotipos, toxicidad y sesgos de género, origen o ideología presentes en ese material; no se documenta ninguna mitigación.
- Riesgo de alucinación: limitado en el sentido generativo (no genera texto libre), pero el pipeline fill-mask puede producir predicciones plausibles y erróneas; las puntuaciones del ejemplo de la model card dependen del contexto y no constituyen una evaluación.
- Limitación de contexto: 512 posiciones máximas, insuficiente para documentos largos; el entrenamiento se realizó con secuencias de 128, lo que puede reducir el rendimiento en entradas cercanas al máximo.
- Cobertura de idiomas: declarada únicamente para `ar`; el soporte de francés o inglés se limita a los fragmentos de code-switching vistos en entrenamiento y no debe asumirse como capacidad multilingüe general.
- Licencia no disponible: la ausencia de licencia explícita impide confirmar si el uso comercial está permitido; conviene contactar con los autores antes de cualquier despliegue en producción.
- Madurez: 103 descargas y 1 like en el momento de la consulta, sin evaluación downstream publicada; no se recomienda como componente crítico de producción sin una validación propia sobre el dominio objetivo.
- Sin soporte documentado de cuantización, GGUF ni integración con servidores de inferencia de alto rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NumidiaNLP/MagharibiBERT
- Modelo base UBC-NLP/MARBERT: https://huggingface.co/UBC-NLP/MARBERT
- Organización NumidiaNLP: https://huggingface.co/NumidiaNLP
- Paper de referencia (aceptado, pendiente de publicación): Messalti, A. Z. y Bessou, S., "MagharibiBERT: A Regionally Adapted Language Model for Maghrebi Arabic Social Media", International Journal of Computers and Their Applications, vol. 33, n.º 4, diciembre de 2026
- Contacto del autor correspondiente: ahmedzoubir.messalti@univ-setif.dz
- Repositorio, demo o blog adicionales: no disponibles en la información proporcionada
