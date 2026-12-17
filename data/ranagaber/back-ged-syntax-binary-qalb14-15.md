# RanaGaber/back-ged-syntax-binary-qalb14-15

## Resumen

Back-GED with syntactic features (variante `binary`, entrenamiento `qalb14-15`) es un modelo de clasificación de tokens basado en BERT para árabe, desarrollado por RanaGaber. Su tarea no es corregir texto, sino predecir, palabra a palabra sobre texto árabe ya corregido, qué tokens es probable que un estudiante de árabe como segunda lengua cometa mal (etiqueta UC) y cuáles no (etiqueta I), según el esquema ARETA en granularidad binaria.

El modelo parte de `CAMeL-Lab/bert-base-arabic-camelbert-msa` (BERT base árabe preentrenado en árabe estándar moderno) y le añade catorce tablas de embeddings de rasgos sintácticos generadas con CamelParser (DEPREL, POS, PER, GEN, NUM, STT, CAS, ASP, VOX, MOD, PRC0, HEAD_POS, HEAD_REL, HEAD_DIST) que se suman a los embeddings de token. Se entrenó durante 10 épocas con lr 5e-5, seed 42 y dropout de rasgos 0.0 sobre el fichero `qalb14-15_train.cor.syntax+areta.nopnx.tsv`.

Es relevante en el ámbito de la detección de errores gramaticales (GED) para árabe como lengua extranjera, un nicho con pocos recursos abiertos. El modelo requiere código personalizado (`trust_remote_code=True`, clase en `back_ged_v1.py`) y entradas sintácticas precalculadas, lo que condiciona su integración en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder) con embeddings adicionales de rasgos sintacticos |
| Parametros totales | 108.621.314 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (arquitectura BERT base, tipicamente 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | arabe (ar) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tarea | token-classification (2 etiquetas: I, UC) |
| Modelo base | CAMeL-Lab/bert-base-arabic-camelbert-msa |
| Tamano del repo | 0.4 GB |
| Codigo personalizado | si (`back_ged_v1.py`, requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo es un BERT base árabe (CAMeL-BERT MSA) al que se le incorporan catorce tablas de embeddings de rasgos sintácticos, una por rasgo (DEPREL, POS, PER, GEN, NUM, STT, CAS, ASP, VOX, MOD, PRC0, HEAD_POS, HEAD_REL, HEAD_DIST), cuyos vectores se suman a los embeddings de token antes de pasar por el encoder. Los rasgos se obtienen con CamelParser, por lo que la inferencia exige ejecutar el analizador sintáctico y construir `syn_ids` a partir de `config.syn_vocab` mediante la función `featurize()` incluida en el repositorio.

El entrenamiento se realizó sobre el fichero `qalb14-15_train.cor.syntax+areta.nopnx.tsv` con 10 épocas, learning rate 5e-5, seed 42 y feature dropout 0.0. La tarea es de clasificación de tokens con dos etiquetas (I, UC) en granularidad binaria del esquema ARETA. No se indica en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo ajuste adicional (RLHF, DPO u otro).

## Capacidades

- Predicción token a token de la probabilidad de error de un estudiante sobre texto árabe corregido (etiquetas I / UC).
- Detección de errores gramaticales en árabe como lengua extranjera (back-GED), orientada a análisis de producción de aprendices.
- Integración de información sintáctica (dependencias, POS, caso, género, número, aspecto, voz, modo, entre otros) mediante embeddings adicionales.
- Clasificación de tokens con pipeline `token-classification` de transformers.
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso: es un modelo discriminativo.
- Capacidades multilingües: no; solo árabe.
- Capacidad especial: requiere código personalizado y rasgos sintácticos precalculados con CamelParser.

## Casos de uso

- Análisis de errores en corpus de aprendices de árabe: dado un texto corregido de un estudiante, el modelo marca las palabras con mayor probabilidad de error, permitiendo construir perfiles de dificultad por fenónemo gramatical.
- Sistemas de tutoría de árabe como L2: el modelo señala qué palabras son propensas a fallo para que la plataforma priorice explicaciones o ejercicios sobre esos puntos.
- Evaluación formativa en cursos de árabe: integrado en un pipeline que recibe la producción del alumno, la corrige y luego aplica el modelo para identificar zonas de riesgo y generar retroalimentación dirigida.
- Investigación en adquisición de segundas lenguas: permite cuantificar la dificultad relativa de construcciones sintácticas en corpus anotados con ARETA, usando las etiquetas binarias como señal débil.
- Filtrado y priorización en anotación humana: el modelo ordena los tokens candidatos a error para que los anotadores revisen primero los de mayor probabilidad, reduciendo el coste de anotación.
- Análisis comparativo de materiales didácticos: aplicado sobre textos de libros de texto o ejercicios, permite estimar qué palabras o estructuras presentan mayor riesgo de error para el alumnado y ajustar el diseño curricular.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,45 GB para los pesos (108,6 M de parámetros), más el overhead de activaciones y del parser sintáctico externo (CamelParser) que debe ejecutarse antes.
- En fp16/bf16: aproximadamente 0,22 GB de pesos; el cuello de botella real es el analizador sintáctico, no el modelo.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; también funciona en CPU para lotes pequeños.
- Cabe en GPU de consumo: sí, en cualquier RTX o equivalente moderna; incluso en CPU con latencia aceptable para uso por lotes.
- Opciones de despliegue: transformers con `trust_remote_code=True` (única vía documentada); no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a generación y el modelo es de clasificación).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RanaGaber/back-ged-syntax-binary-qalb14-15 | 108,6 M | no disponible | Token classification (GED binario, árabe) | no disponible | Hugging Face, requiere código custom |
| CAMeL-Lab/bert-base-arabic-camelbert-msa | ~108 M | 512 (BERT base) | Modelo base árabe (MLM) | no disponible en esta ficha | Hugging Face |
| Modelos GED árabes basados en AraBERT | ~110-135 M | 512 | Token classification | variable | Hugging Face (varias variantes) |

No se dispone de datos comparativos de rendimiento entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- El modelo no corrige texto: solo predice probabilidad de error sobre texto ya corregido; usarlo como corrector requiere un sistema externo que genere la corrección.
- Requiere código personalizado (`back_ged_v1.py`) y `trust_remote_code=True`, lo que implica revisar el código antes de ejecutarlo en producción.
- Depende de CamelParser y de la construcción correcta de `syn_ids` con `config.syn_vocab`; errores en el featurizado degradan la salida sin aviso.
- Solo árabe; no cubre otros idiomas ni variantes dialectales más allá de lo que el modelo base y los datos de entrenamiento soporten.
- Licencia no disponible: antes de uso comercial es imprescindible verificar los términos del modelo base (CAMeL-BERT) y del repositorio.
- Riesgo de alucinación no aplica en sentido generativo, pero sí existe riesgo de falsos positivos y negativos en la clasificación de tokens.
- El modelo tiene 0 descargas y 0 likes en el Hub y fue creado en diciembre de 2026; no hay evidencia pública de validación externa.
- El feature dropout de 0.0 durante el entrenamiento implica que el modelo espera siempre los catorce rasgos sintácticos completos; entradas parciales o mal formadas pueden producir predicciones poco fiables.
- No se documentan sesgos específicos ni evaluación por subgrupos (dialectos, niveles de competencia).

## Enlaces

- Hugging Face: https://huggingface.co/RanaGaber/back-ged-syntax-binary-qalb14-15
- Modelo base: https://huggingface.co/CAMeL-Lab/bert-base-arabic-camelbert-msa
- CamelParser (analizador sintáctico árabe): https://github.com/CAMeL-Lab/camel_parser
- CamelBERT (paper del modelo base): https://arxiv.org/abs/2103.06678
- Esquema ARETA (referencia de etiquetas de error árabe): no disponible en la información proporcionada
