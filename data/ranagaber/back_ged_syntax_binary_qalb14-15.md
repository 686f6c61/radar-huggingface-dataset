# RanaGaber/back_ged_syntax_binary_qalb14-15

## Resumen

Back-GED with syntactic features es un modelo de clasificacion de tokens basado en BERT, afinado por RanaGaber a partir del checkpoint `CAMeL-Lab/bert-base-arabic-camelbert-msa`, especializado en arabe. Su tarea no es corregir texto, sino predecir, para cada palabra de un texto arabe ya corregido, si un estudiante de arabe como lengua extranjera (L2) probablemente la escriba mal y de que tipo de error se trata (etiquetas ARETA en granularidad binaria, con dos clases: `I` y `UC`).

El modelo incorpora como innovacion principal la inyeccion de rasgos sintacticos obtenidos con CamelParser (relacion de dependencia, POS, persona, genero, numero, estado, caso, aspecto, voz, modo, entre otros), cada uno con su propia tabla de embeddings sumada a los embeddings de tokens. Esta combinacion de representacion morfosintactica y etiquetas de error de aprendices lo hace util para sistemas de evaluacion y feedback en ensenanza de arabe.

El repositorio tiene 108,6 millones de parametros, un tamano de 2,6 GB y requiere `trust_remote_code=True` para cargar la clase personalizada `back_ged.py`. El modelo fue creado el 16 de diciembre de 2026 y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT (CamelBERT-MSA) con embeddings sintacticos adicionales |
| Parametros totales | 108.621.314 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (limitada por BERT base, tipicamente 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | arabe (ar) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tarea | token-classification (deteccion de errores gramaticales, granularidad binaria) |
| Modelo base | CAMeL-Lab/bert-base-arabic-camelbert-msa |
| Etiquetas | I, UC (2 clases) |
| Codigo personalizado | si (`back_ged.py`, requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo parte de CamelBERT-MSA, un encoder BERT base preentrenado sobre arabe estandar moderno (MSA). Sobre esa base se anaden 14 tablas de embeddings sintacticos (DEPREL, POS, PER, GEN, NUM, STT, CAS, ASP, VOX, MOD, PRC0, HEAD_POS, HEAD_REL y HEAD_DIST), que se suman a los embeddings de tokens. Los rasgos se extraen con CamelParser y se pasan al modelo como `syn_ids`, construidos a partir de `config.syn_vocab` mediante la funcion `featurize()` incluida en `back_ged.py`.

El afinado se realizo sobre el fichero `qalb14-15_train.cor.syntax+areta.nopnx.tsv`, con feature dropout 0.0, 10 epocas, learning rate 5e-05 y semilla 42. La salida es una prediccion por token con dos etiquetas (`I`, `UC`) que indican si el aprendiz tiende a equivocarse en esa palabra y de que tipo de error se trata segun la taxonomia ARETA. No se documenta en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se empleo RLHF o DPO (poco habitual en un modelo discriminativo de este tipo).

## Capacidades

- Clasificacion por token de texto arabe corregido para predecir la probabilidad de error de un aprendiz L2.
- Deteccion de errores gramaticales en granularidad binaria (etiquetas `I` y `UC`).
- Integracion de rasgos morfosintacticos (POS, caso, genero, numero, aspecto, voz, modo, dependencias) como entrada adicional.
- Salida compatible con el pipeline `token-classification` de Hugging Face Transformers.
- Uso como componente en sistemas de evaluacion de produccion escrita en arabe.
- No soporta generacion de texto, razonamiento generativo, tool calling, agentes, vision ni audio.
- Capacidad multilingue limitada al arabe (MSA).

## Casos de uso

- Evaluacion de redacciones de estudiantes de arabe L2: el modelo senala que palabras de un texto corregido son propensas a errores, permitiendo al docente priorizar la correccion y generar feedback dirigido.
- Sistemas de correccion asistida: integrado en un pipeline de correccion automatica, el modelo actua como filtro previo para decidir que tokens requieren revision ortografica o gramatical adicional.
- Analisis de errores por tipo: las etiquetas ARETA permiten agregar estadisticas por tipo de error (por ejemplo, concordancia de caso o genero) y construir informes por estudiante o por nivel.
- Plataformas de aprendizaje adaptativo: el modelo puede alimentar ejercicios personalizados centrados en las construcciones donde el aprendiz comete mas errores.
- Investigacion en adquisicion de segundas lenguas: permite analizar patrones de error en corpus de aprendices de arabe (como QALB) con rasgos sintacticos anotados.
- Clasificacion de tokens en tareas de deteccion de errores gramaticales (GED) sobre arabe, como baseline o componente de un sistema mayor.
- Integracion en herramientas de escritura asistida para hablantes no nativos de arabe que necesiten avisos sobre construcciones propensas a error.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 0,5-1 GB en fp32 para los 108,6 M de parametros, mas el coste de los embeddings sintacticos y del tokenizador; con cuantizacion a 8 bits o 4 bits el consumo baja a unos 150-500 MB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; RTX 3060, RTX 4090, A100 o H100 funcionan sin problema, aunque el modelo es pequeno y no aprovecha GPUs de gran capacidad.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: Hugging Face Transformers con `trust_remote_code=True` (obligatorio por la clase `back_ged.py`); tambien es posible exportar a ONNX o TorchScript, aunque no se documenta soporte nativo para vLLM, llama.cpp, Ollama o TGI (no son adecuados para un encoder de clasificacion de tokens).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por tamano, se espera inferencia en milisegundos por frase en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RanaGaber/back_ged_syntax_binary_qalb14-15 | 108,6 M | no disponible (~512) | Token classification GED arabe | no disponible | Hugging Face |
| CAMeL-Lab/bert-base-arabic-camelbert-msa | ~110 M | ~512 | Encoder BERT arabe (base) | no disponible | Hugging Face |
| CAMeL-Lab/bert-base-arabic-camelbert-ca | ~110 M | ~512 | Encoder BERT arabe (dialectal/CA) | no disponible | Hugging Face |
| Modelos GED para arabe basados en AraBERT | ~110 M | ~512 | Token classification GED | no disponible | Hugging Face |

La comparativa se limita a modelos de la misma familia (CamelBERT) y a encoders BERT para arabe; no se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; conviene contactar con el autor antes de usarlo en produccion.
- Modelo muy especifico: solo predice errores de aprendices L2 en arabe; no es un corrector gramatical general ni un modelo generativo.
- Requiere `trust_remote_code=True` y la clase `back_ged.py` incluida en el repo, lo que implica ejecutar codigo del autor.
- Dependencia de CamelParser para generar los rasgos sintacticos (`syn_ids`); sin ese preprocesado el modelo no funciona correctamente.
- Entrenado sobre un unico fichero de entrenamiento (`qalb14-15_train.cor.syntax+areta.nopnx.tsv`), lo que limita la generalizacion a otros dominios o variantes del arabe.
- No se han publicado metricas de evaluacion, por lo que no es posible valorar su precision real.
- Riesgo de alucinacion bajo en sentido generativo (es un clasificador), pero puede producir falsos positivos o negativos en la deteccion de errores.
- Contexto limitado a la longitud tipica de BERT base (~512 tokens); textos mas largos deben dividirse en fragmentos.
- Solo soporta arabe; no hay capacidades multilingues.
- El modelo tiene 0 descargas y 0 likes, sin evidencia de uso en produccion ni validacion por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/RanaGaber/back_ged_syntax_binary_qalb14-15
- Modelo base: https://huggingface.co/CAMeL-Lab/bert-base-arabic-camelbert-msa
- Repositorio del modelo base (CamelBERT): no disponible en la informacion proporcionada
- Paper de CamelBERT: no disponible en la informacion proporcionada
- Paper de QALB / ARETA: no disponible en la informacion proporcionada
- Demo: no disponible
