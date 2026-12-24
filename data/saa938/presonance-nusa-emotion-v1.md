# saa938/presonance-nusa-emotion-v1

## Resumen

Presonance Nusa emotion v1 es un clasificador de emociones lexico supervisado publicado por el usuario saa938 en Hugging Face, disenado para idiomas nusantares (familia de lenguas de Indonesia) como javanes, sundanés, balinés, buginés, madurés y otros. No es un transformer generativo ni un modelo de embeddings neuronal: es un lector de features que combina un clasificador de palabras y caracteres especifico por idioma con un clasificador de caracteres multilingue, cada uno aportando el 50 % de la puntuacion final.

El modelo devuelve siete puntuaciones float32 en el orden de clases 0 a 6 del release fijado de MTEB para la tarea NusaParagraphEmotionClassification. Aprende su vocabulario, IDF, coeficientes e interceptos a partir de los diez splits oficiales de entrenamiento, y el vocabulario publicado almacena digests SHA-256 de los terminos conservando las posiciones originales de las features.

Su relevancia radica en que cubre un nicho poco atendido, la clasificacion emocional en lenguas regionales de Indonesia, con una licencia Apache 2.0 permisiva, un tamano de repositorio de 0,1 GB y ejecucion en CPU. La evaluacion oficial reporta un macro-F1 medio de 0,854471 en test y 0,863366 en validacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador lexico supervisado (words + chars por idioma) combinado con clasificador de caracteres multilingue; empaquetado como wrapper de Sentence Transformers |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de contexto; opera sobre features de texto) |
| Tipos de cuantizacion | no disponible (pesos en float32; no se documentan variantes cuantizadas) |
| Idiomas soportados | bbc, bew, bug, jav, mad, mak, min, mui, rej, sun (codigos ISO de lenguas nusantares) |
| Licencia | Apache 2.0 |
| Formato de pesos | pesos incluidos en el repositorio (0,1 GB) con codigo de inferencia; formato concreto no disponible |

## Arquitectura y entrenamiento

El modelo es un lector lexico que fusiona dos clasificadores: uno especifico por idioma (con features de palabras y de caracteres) y otro de caracteres multilingue. Cada clasificador contribuye al 50 % de la puntuacion final, combinacion seleccionada por macro-F1 de validacion oficial. El vocabulario publicado no almacena los terminos en claro, sino digests SHA-256, manteniendo las posiciones originales de las features para que los coeficientes e interceptos aprendidos sigan siendo utilizables.

El entrenamiento utilizo los diez splits oficiales de entrenamiento del dataset mteb/NusaParagraphEmotionClassification (procedente de NusaParagraph en NusaWrites, introducido por Samuel Cahyawijaya y colaboradores en 2023). Se aprenden vocabulario, frecuencias inversas de documento, coeficientes e interceptos de forma supervisada; no se documenta RLHF, DPO ni tecnicas de ajuste por preferencias. Durante entrenamiento y evaluacion el lector utiliza el codigo de idioma publico del subset; si el idioma falta o no esta soportado, se recurre unicamente al clasificador pooled.

## Capacidades

- Clasificacion de emociones en texto para diez lenguas nusantares mediante codigo ISO (`bbc`, `bew`, `bug`, `jav`, `mad`, `mak`, `min`, `mui`, `rej`, `sun`).
- Salida de siete puntuaciones float32 correspondientes a las clases 0-6 del release fijado de MTEB.
- Integracion con Sentence Transformers (`encode(..., language="jav")`) y con MTEB 2.28.6 mediante un adaptador LanguageAwareEncoder incluido en el repositorio.
- Ejecucion completamente local en CPU con PyTorch 2.6.0; el texto de entrada no sale de la maquina.
- Fallback automatico al clasificador pooled cuando el idioma no se especifica o no esta soportado.
- No soporta generacion de texto, razonamiento, codigo, vision, tool calling, agentes ni modo thinking.

## Casos de uso

- Moderacion y monitorizacion de comunidades en lenguas regionales de Indonesia: el modelo clasifica emociones sobre parrafos de texto javanes, sundanés o balinés, algo que los modelos multilingues genericos suelen cubrir mal, con inferencia en CPU y sin costes de GPU.
- Analisis de sentimiento y emociones en encuestas y redes sociales locales: se procesan lotes de texto con `encode(..., batch_size=64)` (configuracion usada en la evaluacion MTEB) para obtener la distribucion emocional agregada por region o campana.
- Investigacion linguistica comparada en lenguas nusantares: permite etiquetar corpus de diez lenguas con un unico modelo y comparar patrones emocionales entre idiomas usando el codigo ISO correspondiente.
- Filtrado y enriquecimiento de datasets para entrenamiento: etiquetado previo de parrafos con las siete clases emocionales para alimentar modelos generativos o sistemas de recomendacion de contenido.
- Sistemas de atencion al cliente en mercados locales: preclasificacion de quejas o mensajes entrantes por carga emocional para enrutarlos a agentes humanos o respuestas plantilla, operando en local sin exponer texto sensible.
- Linea base reproducible para evaluacion MTEB: sirve como referencia lexica rapida (0,1 GB, CPU) frente a la que medir embeddings neuronales en la tarea NusaParagraphEmotionClassification.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Validacion oficial (macro-F1) | 0,863366 |
| Test oficial (macro-F1 medio) | 0,854471 |
| Tamano del conjunto de test | 5.700 filas en 10 idiomas |
| Solapamiento train/test | 9 filas coincidentes tras normalizar Unicode, mayusculas y espacios, todas en el mismo idioma |
| Entorno de evaluacion | Sentence Transformers 6.0.0, PyTorch 2.6.0 CPU, NumPy 2.2.6, Transformers 5.14.1, scikit-learn 1.9.1, MTEB 2.28.6 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, al no ser tareas propias de un clasificador de emociones.

## Requisitos de hardware

- Inferencia en CPU: el autor cualifica el modelo con PyTorch 2.6.0 en CPU y `device="cpu"`, por lo que no requiere GPU.
- Repositorio de 0,1 GB: cabe en cualquier portatil o contenedor ligero.
- VRAM estimada: no disponible; al ser un clasificador lexico de features dispersas, el consumo principal es memoria RAM, no VRAM.
- GPU recomendadas: no disponibles ni necesarias; el modelo esta validado en CPU.
- Cabe en GPU consumer: si, aunque no es necesario; no se documentan pruebas en GPU.
- Opciones de despliegue: Sentence Transformers 6.0.0 para inferencia directa y MTEB 2.28.6 con el adaptador `nusa_mteb.LanguageAwareEncoder` incluido; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Contexto | Licencia | Rendimiento reportado |
|---|---|---|---|---|---|
| Presonance Nusa emotion v1 | Clasificador lexico supervisado | 10 lenguas nusantares | no disponible | Apache 2.0 | macro-F1 0,854471 en test |
| Embeddings multilingues neuronales (p. ej. familia multilingual-e5) | Transformer de embeddings | cientos de idiomas (cobertura desigual en lenguas nusantares) | hasta 512 tokens tipicamente | variable segun modelo | no disponible para esta tarea en la informacion proporcionada |
| Modelos de sentimiento indonesio genericos (p. ej. indobert-based) | Transformer clasificador | indonesio estandar | 512 tokens tipicamente | variable | no disponible |

No se dispone de comparativas cuantitativas oficiales frente a alternativas en la informacion proporcionada; la tarea NusaParagraphEmotionClassification de MTEB es el marco de referencia natural para comparar.

## Limitaciones y advertencias

- Cobertura restringida a diez lenguas nusantares; para cualquier otro idioma solo opera el clasificador pooled, con rendimiento no garantizado.
- El modelo exige pasar el codigo ISO correcto; si se omite o se pasa uno no soportado, se degrada al modo pooled.
- Salida de siete clases fijas (0-6) del release MTEB concreto; no es un sistema abierto de emociones ni genera etiquetas textuales.
- Clasificador lexico: sensible a variaciones ortograficas, negaciones y sarcasmo que no esten representadas en el vocabulario; la normalizacion aplicada en la deteccion de solapamiento (Unicode, mayusculas, espacios) sugiere que esas variantes pueden afectar a la clasificacion.
- Riesgo de alucinacion bajo en el sentido generativo (no produce texto), pero puede asignar emociones con confianza alta a textos ambiguos al no modelar contexto largo.
- Se detectaron 9 filas de test coincidentes con entrenamiento tras normalizacion; aunque todas en el mismo idioma, implica una minima contaminacion del conjunto de evaluacion.
- La licencia Apache 2.0 permite uso comercial, pero los datos de origen (NusaWrites / NusaParagraph) tambien declaran Apache 2.0; conviene verificar atribuciones al redistribuir.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: no hay validacion de la comunidad ni soporte garantizado.
- El wrapper por defecto de Sentence Transformers en MTEB omite el nombre del subset al llamar al encoder, por lo que es necesario usar el adaptador incluido para reproducir la evaluacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/saa938/presonance-nusa-emotion-v1
- Dataset MTEB fijado: https://huggingface.co/datasets/mteb/NusaParagraphEmotionClassification/tree/5d4381326f7df57557c5a63032efba4a9a9b537a
- Paper NusaWrites (Cahyawijaya et al., 2023): https://aclanthology.org/2023.ijcnlp-main.60/
- Licencia del dataset original (NusaWrites): https://github.com/IndoNLP/nusa-writes/blob/b337f511185cd44c9c57ff906ecef1af6165adbc/LICENSE
- Codigo de evaluacion MTEB (clasificacion): https://github.com/embeddings-benchmark/mteb/blob/0dc7718992c48e77c6ce25da1947cccb69c5b1ff/mteb/abstasks/classification.py
- Wrapper de Sentence Transformers en MTEB: https://github.com/embeddings-benchmark/mteb/blob/0dc7718992c48e77c6ce25da1947cccb69c5b1ff/mteb/models/sentence_transformer_wrapper.py#L527-L587
- Ejemplo de seleccion de idioma en MTEB: https://github.com/embeddings-benchmark/mteb/blob/0dc7718992c48e77c6ce25da1947cccb69c5b1ff/mteb/models/model_implementations/bm25.py#L176-L185
