# WariHima/LinearMemBert

## Resumen

LinearMemBert es un modelo de lenguaje en japones desarrollado por el usuario WariHima, publicado bajo licencia Apache 2.0. Se trata de una variante experimental de ModernBERT en la que todas las capas de atencion han sido sustituidas por mecanismos de atencion lineal (denominados "cyfa" en la model card), con el objetivo de reducir la complejidad computacional del mecanismo de atencion clasico y habilitar contextos mas largos. El modelo incorpora ademas componentes propios del autor (mobius, memT, mhc y PLE) derivados de su proyecto "mockwen4", orientados a ampliar la capacidad de memoria y a explorar arquitecturas de transformer con bucles.

El modelo se presenta como una prueba de concepto de las lineas de investigacion que el autor anticipaba para futuras generaciones de modelos tipo Qwen: linealizacion de la atencion, aumento de memoria mediante PLE y conversion en looped transformer. El repositorio ocupa 0,3 GB y los pesos estan en formato safetensors. El modelo fue preentrenado sobre el dataset Japanese-Wikipedia-202506 y evaluado en tareas de embeddings y NER con datos japoneses.

Su relevancia actual es limitada pero informativa: se trata de un experimento abierto y replicable sobre atencion lineal en modelos tipo BERT, con resultados de evaluacion publicados en MTEB (tarea JSTS) que permiten comparar el impacto de sustituir la atencion estandar por atencion lineal en un modelo de embeddings en japones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT modificado con atencion lineal ("cyfa") en todas las capas, mas componentes mobius, memT, mhc y PLE |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

LinearMemBert parte de ModernBERT, un transformer encoder con mejoras sobre BERT clasico (RoPE, atencion alterna local/global, FlashAttention). Sobre esa base, el autor sustituye la atencion estandar de todas las capas por una atencion lineal propia denominada "cyfa", lo que reduce la complejidad asintotica del mecanismo de atencion de cuadratica a lineal respecto a la longitud de secuencia. Ademas, incorpora cuatro componentes propios procedentes de su proyecto "mockwen4": mobius, memT, mhc y PLE (probablemente "Positional Language Embedding" o similar; la model card no lo detalla). La model card menciona tambien una variante "membert" sin la linealizacion completa, lo que sugiere que el autor compara ambas configuraciones.

El preentrenamiento se realizo sobre el dataset OmniAICreater/Japanese-Wikipedia-202506. Para la tarea de NER se utilizo stockmark/ner-wikipedia-dataset, y para embeddings se empleo hotchpotch/sentence_transformer_japanese. La model card indica que el numero exacto de tokens de entrenamiento puede consultarse en el codigo de entrenamiento del autor, pero no lo proporciona directamente. No se menciona el uso de RLHF, DPO ni tecnicas de alineacion, lo cual es coherente con un modelo encoder orientado a embeddings y NER.

## Capacidades

- Generacion de embeddings de frases en japones, evaluados en la tarea JSTS de MTEB.
- Reconocimiento de entidades nombradas (NER) en japones, entrenado con stockmark/ner-wikipedia-dataset.
- Procesamiento de texto en japones con arquitectura encoder (no es un modelo generativo autoregresivo).
- Atencion lineal en todas las capas, lo que en teoria permite escalar a secuencias mas largas con coste computacional reducido.
- Componentes de memoria extendida (PLE, memT) orientados a ampliar la capacidad de retencion de informacion.
- No se documenta soporte de tool calling, function calling, agentes ni modos de razonamiento multi-paso.
- No se documenta capacidad multimodal (vision, audio) ni modo "thinking".

## Casos de uso

- Busqueda semantica en japones: el modelo puede generar embeddings de documentos y consultas para un motor de recuperacion vectorial. Su evaluacion en JSTS (Spearman 0,733 en la variante linear) indica una calidad razonable para similitud semantica en japones.
- Sistemas de recomendacion de contenido en japones: los embeddings permiten calcular similitud entre articulos, productos o noticias y generar recomendaciones basadas en contenido.
- Clasificacion y agrupamiento de textos japoneses: los embeddings sirven como entrada para clustering (k-means, HDBSCAN) o clasificadores lineales en tareas de moderacion, etiquetado o analisis de opinion.
- Extraccion de entidades nombradas en corpus japoneses: el modelo fue entrenado especificamente para NER con el dataset de Wikipedia en japones, por lo que es adecuado para pipelines de extraccion de personas, organizaciones y lugares.
- Deduplicacion de documentos: comparando embeddings de pares de textos se pueden detectar duplicados o near-duplicates en bases documentales japonesas.
- Investigacion sobre atencion lineal: el modelo sirve como referencia reproducible para estudiar el efecto de sustituir atencion cuadratica por atencion lineal en tareas de representacion del lenguaje, comparando la variante "membert" con la "linear membert".

## Benchmarks y rendimiento

Los unicos resultados publicados corresponden a la tarea JSTS (Japanese Semantic Textual Similarity) de MTEB, version 2.26.30, sobre el split de validacion y con el idioma jpn-Jpan:

| Metrica | membert embed | linear membert embed |
|---|---|---|
| Pearson | 0,7698 | 0,773029 |
| Spearman | 0,734432 | 0,73295 |
| Cosine Pearson | 0,7698 | 0,773029 |
| Cosine Spearman | 0,734431 | 0,73295 |
| Manhattan Pearson | 0,739255 | 0,742553 |
| Manhattan Spearman | 0,733027 | 0,732857 |
| Euclidean Pearson | 0,740533 | 0,743852 |
| Euclidean Spearman | 0,734431 | 0,73295 |
| Main score | 0,734431 | 0,73295 |
| Tiempo de evaluacion (s) | 2,6039774417877197 | 5,635067462921143 |

La diferencia entre ambas variantes es minima (main score 0,7344 frente a 0,7330), lo que sugiere que la linealizacion de la atencion no degrada de forma apreciable la calidad de los embeddings en esta tarea, aunque el tiempo de evaluacion de la variante lineal es aproximadamente el doble en este entorno concreto. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repositorio ocupa 0,3 GB en safetensors, lo que sugiere un modelo de tamano moderado (probablemente en el rango de decenas a cientos de millones de parametros, coherente con ModernBERT-base o similar).
- GPU recomendadas: al tratarse de un modelo pequeno, cabe en GPUs de consumo como RTX 3060, RTX 4070 o RTX 4090; tambien es viable en CPU para inferencia por lotes pequenos.
- Cabe en consumer GPU: si, previsiblemente en cualquier GPU con al menos 4-8 GB de VRAM, aunque no se especifica el requisito exacto.
- Opciones de despliegue: al ser un modelo con pesos safetensors y arquitectura tipo encoder, es compatible con la libreria transformers de Hugging Face; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (estas herramientas estan orientadas a modelos generativos, no a encoders de embeddings).
- Latencia y throughput estimados: no disponibles. El unico dato temporal es el tiempo de evaluacion en MTEB (2,6 s y 5,6 s para las dos variantes), que no equivale a latencia de inferencia en produccion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento JSTS (main score) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LinearMemBert (linear membert) | no disponible | no disponible | 0,73295 | Apache 2.0 | Hugging Face (WariHima/LinearMemBert) |
| membert embed (variante del mismo autor) | no disponible | no disponible | 0,734431 | Apache 2.0 | Hugging Face (mismo repo o relacionado) |
| ModernBERT (base) | ~149 M | 8192 tokens | no disponible en la informacion | Apache 2.0 | Hugging Face (answerdotai/ModernBERT) |
| hotchpotch/sentence_transformer_japanese | no disponible | no disponible | no disponible en la informacion | no disponible | Hugging Face |

La comparativa con alternativas de la misma categoria (encoders de embeddings en japones) no esta disponible en la informacion proporcionada mas alla de la referencia al sentence transformer japones usado como base para embeddings. No se dispone de datos de benchmarks de esos modelos en la informacion suministrada.

## Limitaciones y advertencias

- Modelo experimental y de nicho: publicado por un autor individual, con 0 descargas y 0 likes en el momento de la consulta, sin pipeline declarado en Hugging Face. No debe asumirse estabilidad de API ni mantenimiento continuado.
- Solo japones: la model card declara unicamente el idioma "ja"; no se ha evaluado su rendimiento en castellano ni en otros idiomas.
- Sin datos de parametros ni contexto: no se especifica el numero de parametros, la longitud de contexto soportada ni los tipos de cuantizacion, lo que dificulta planificar el despliegue en produccion.
- Riesgo de alucinacion: al ser un encoder orientado a embeddings y NER, no genera texto libre, por lo que el riesgo de alucinacion en generacion no aplica directamente; sin embargo, los embeddings pueden producir similitudes erroneas en dominios alejados de Wikipedia.
- Sesgos: el preentrenamiento se realizo sobre Wikipedia en japones, lo que puede introducir sesgos enciclopedicos y de cobertura tematica limitada a lo presente en esa fuente.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no obstante, el autor no ofrece garantias ni soporte.
- Caveat para produccion: la diferencia de rendimiento entre las variantes membert y linear membert es minima, pero el tiempo de evaluacion de la variante lineal fue mayor en el entorno medido; conviene validar latencia y throughput en el hardware objetivo antes de adoptarlo.
- La model card contiene comentarios informales y especulativos del autor sobre futuras generaciones de modelos (Qwen, atencion lineal, looped transformers) que no deben interpretarse como caracteristicas verificadas del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/WariHima/LinearMemBert
- Dataset de preentrenamiento: https://huggingface.co/datasets/OmniAICreater/Japanese-Wikipedia-202506
- Dataset de NER: https://huggingface.co/datasets/stockmark/ner-wikipedia-dataset
- Modelo de embeddings de referencia: https://huggingface.co/hotchpotch/sentence_transformer_japanese
- MTEB (referencia de la evaluacion JSTS): https://github.com/embeddings-benchmark/mteb
- ModernBERT (arquitectura base): https://huggingface.co/answerdotai/ModernBERT
