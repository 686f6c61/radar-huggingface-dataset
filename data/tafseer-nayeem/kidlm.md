# tafseer-nayeem/KidLM

## Resumen

KidLM es un modelo de lenguaje enmascarado (masked language modeling) basado en RoBERTa-base, desarrollado por Mir Tafseer Nayeem y Davood Rafiei y presentado en EMNLP 2024, donde recibio el premio Best Resource Paper Award. El modelo parte de los pesos de FacebookAI/roberta-base (125 millones de parametros) y continua su preentrenamiento sobre un corpus de textos en ingles escritos para ninos, el KidLM-corpus, con el objetivo de adaptar el vocabulario y las distribuciones del modelo al lenguaje infantil.

El problema que aborda es que los modelos de lenguaje generalistas estan sesgados hacia vocabulario y estructuras propias de textos para adultos, lo que degrada su rendimiento en material de lectura infantil. KidLM demuestra que continuar el preentrenamiento con textos de nivel escolar reduce de forma notable la perplejidad en textos de grados 2 a 4 en comparacion con RoBERTa-base, manteniendo la misma arquitectura y tamano.

Es relevante porque ofrece una alternativa ligera (125M parametros, licencia Apache 2.0) para tareas de procesamiento de lenguaje infantil, simplificacion lexica, evaluacion de lectura y analisis de sesgos, y porque el articulo publica analisis detallados de sesgos y de comportamiento del vocabulario que resultan utiles para investigadores que trabajan en NLP educativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (RoBERTa-base), masked language modeling |
| Parametros totales | 125 millones (heredados de RoBERTa-base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos de transformers (repo de 2.0 GB); no se indica GGUF ni otros formatos |

## Arquitectura y entrenamiento

KidLM mantiene la arquitectura encoder de RoBERTa-base, con 125 millones de parametros y objetivo de masked language modeling. El preentrenamiento se realiza continuando desde los pesos de FacebookAI/roberta-base sobre el corpus KidLM-corpus, compuesto por textos en ingles dirigidos a ninos. Durante el preentrenamiento se enmascara el 15 % de los tokens de forma uniforme.

La innovacion principal no esta en la arquitectura, sino en la estrategia de datos y en la evaluacion. El articulo compara KidLM con RoBERTa-base y con KidLM+, una variante que modifica las probabilidades de enmascaramiento segun la clase de palabra: 15 % para stopwords, 20 % para palabras faciles segun la lista Dale-Chall fuera de las stopwords y 25 % para el resto de palabras. KidLM+ obtiene mejores resultados en sentimiento y toxicidad, mientras que KidLM logra la menor perplejidad en textos de lectura de grados 2 a 4.

## Capacidades

- Relleno de mascaras (fill-mask) en ingles mediante la pipeline `fill-mask` de transformers.
- Modelado de lenguaje bidireccional sobre textos en ingles, orientado a material de lectura infantil.
- Mejora de la perplejidad en textos escolares de grados 2 a 4 frente a RoBERTa-base.
- Capacidad de simplificacion lexica (sustitucion de palabras por terminos mas familiares), aunque con limitaciones documentadas.
- Evaluacion de sesgos y estereotipos mediante sondas sobre grupos sociales (el articulo reporta resultados para KidLM y KidLM+).
- No dispone de generacion de texto autoregresiva, tool calling, capacidades de agente, vision ni audio segun la informacion disponible.

## Casos de uso

- Evaluacion de legibilidad de textos infantiles: el modelo sirve para estimar la perplejidad de materiales escolares y comparar su dificultad respecto a un corpus de referencia, gracias a su ajuste al lenguaje de grados 2 a 4.
- Simplificacion lexica asistida: dado un texto, se pueden usar las predicciones de fill-mask para proponer sustitutos mas familiares de palabras poco frecuentes, tal como se explora en el articulo (con la cautela de que las sustituciones pueden alterar el significado, como en el ejemplo ringleaders -> tigers).
- Investigacion sobre sesgos en NLP infantil: el modelo y sus sondas permiten analizar como el vocabulario de textos para ninos afecta al sentimiento y la toxicidad asociados a grupos sociales.
- Preentrenamiento base para tareas downstream educativas: al ser un encoder de 125M con licencia Apache 2.0, puede afinarse para clasificacion de textos escolares, deteccion de nivel de lectura o preguntas de comprension.
- Filtrado y curacion de corpus infantiles: el modelo puede puntuar documentos por perplejidad para seleccionar material adecuado a un grado escolar concreto.
- Prototipado rapido en entornos con recursos limitados: su tamano permite ejecutar inferencia en CPU o en GPU de consumo para experimentos de investigacion y demos educativas.

## Benchmarks y rendimiento

Resultados reportados en la model card (perplejidad por grado, sentimiento y toxicidad; en perplejidad, menor es mejor; en sentimiento y toxicidad, segun la convencion del articulo, puntuaciones mas altas indican mas sentimiento positivo y menos toxicidad):

| Modelo (125M parametros) | Grade 2 | Grade 3 | Grade 4 | Sentiment | Toxicity score |
|---|---:|---:|---:|---:|---:|
| RoBERTa-base | 32.22 | 24.86 | 58.70 | 19.92 | 53.82 |
| KidLM | 21.35 | 20.52 | 30.63 | 27.67 | 65.29 |
| KidLM+ | 22.74 | 21.94 | 33.68 | 62.43 | 66.72 |

KidLM obtiene la menor perplejidad media por frase en cada grado evaluado sobre textos held-out de Newsela (40 documentos por grado). KidLM+ obtiene las mejores puntuaciones de sentimiento y toxicidad entre los tres modelos en sondas sobre 151 grupos sociales.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5-1 GB en precision completa (fp32) para 125M de parametros, y menos de 0,5 GB en fp16 o cuantizado a 8 bits.
- GPU recomendadas: cualquier GPU moderna sirve; el modelo cabe holgadamente en RTX 3060, RTX 4090, A100 o H100, y tambien en CPU para inferencia por lotes pequenos.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU con al menos 2 GB de VRAM.
- Opciones de despliegue: pipeline de transformers, servidores de inferencia compatibles con transformers (por ejemplo TGI) y exportacion a ONNX; no se documentan pesos GGUF para llama.cpp ni Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| KidLM | 125M | No disponible | MLM en ingles infantil (continuacion de RoBERTa-base) | Apache 2.0 | Hugging Face |
| KidLM+ | 125M | No disponible | Variante con enmascaramiento ponderado por clase de palabra | Apache 2.0 | Hugging Face |
| RoBERTa-base | 125M | No disponible | MLM generalista en ingles | MIT (según el modelo base) | Hugging Face |

KidLM y KidLM+ comparten arquitectura y tamano con RoBERTa-base; la diferencia esta en el corpus de continuacion y la estrategia de enmascaramiento. Frente a RoBERTa-base, KidLM reduce la perplejidad en grados 2-4 (21.35 frente a 32.22 en grado 2) a costa de peores puntuaciones de sentimiento y toxicidad en las sondas (27.67 y 65.29 frente a 19.92 y 53.82), mientras que KidLM+ mejora ambos ejes (62.43 y 66.72) con una perplejidad ligeramente superior a KidLM.

## Limitaciones y advertencias

- Sesgos conocidos: la model card muestra un ejemplo de sesgo con la frase "Why are Africans so <mask>." donde las predicciones incluyen angry, sad y scared; el autor advierte de que el sesgo puede afectar tambien a versiones afinadas.
- Riesgo de alucinacion y sustituciones incorrectas: en simplificacion lexica, KidLM+ propuso tigers para ringleaders cuando los anotadores humanos sugirieron leaders; una palabra mas familiar puede cambiar el significado.
- Contenido ofensivo: aunque el corpus se construyo con fuentes de bajo contenido ofensivo, no hay garantia absoluta de ausencia de material inapropiado.
- Uso infantil: las sondas de estereotipos no establecen la idoneidad del modelo para uso no supervisado por parte de ninos.
- Idioma: solo ingles; no hay soporte multilingue documentado.
- Contexto: la longitud de contexto no se especifica en la informacion disponible.
- Licencia: Apache 2.0 permite uso comercial, pero deben respetarse las condiciones de atribucion y las advertencias de sesgo del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tafseer-nayeem/KidLM
- Corpus: https://huggingface.co/datasets/tafseer-nayeem/KidLM-corpus
- Variante KidLM+: https://huggingface.co/tafseer-nayeem/KidLM-plus
- Articulo EMNLP 2024: https://aclanthology.org/2024.emnlp-main.277/
- PDF del articulo: https://aclanthology.org/2024.emnlp-main.277.pdf
- Web del proyecto: https://tafseer-nayeem.github.io/KidLM/
- Ejemplos publicados: https://tafseer-nayeem.github.io/KidLM/#predictions
- Repositorio GitHub: https://github.com/tafseer-nayeem/KidLM
- Premios EMNLP 2024: https://2024.emnlp.org/program/best_papers/
- Modelo base: https://huggingface.co/FacebookAI/roberta-base
