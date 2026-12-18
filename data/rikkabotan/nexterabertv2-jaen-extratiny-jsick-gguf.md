# RikkaBotan/NexteraBERTv2-JaEn-extratiny-jsick-gguf

## Resumen

NexteraBERTv2-JaEn-extratiny-jsick-gguf es la version cuantizada en formato GGUF de NexteraBERTv2-JaEn-extratiny-jsick, un modelo encoder de tipo BERTv2 afinado para clasificacion de secuencias (text-classification) en japones e ingles. Lo publica el investigador independiente RikkaBotan y deriva de un modelo base del mismo autor, cuantizado mediante la herramienta propia NexteraBERTv2.cpp.

El modelo resuelve tareas de clasificacion de texto (pares de frases o frases individuales) con un encoder pequeno, lo que permite ejecutarlo en entornos con recursos muy limitados: el archivo F32 ocupa 126,0 MiB y el Q4_K_M tan solo 24,4 MiB. Su relevancia actual radica en que ofrece pesos autocontenidos (pesos, hiperparametros, tokenizer y cabeza de clasificacion en un solo archivo GGUF) y una cuantizacion con perdida de precision medida y documentada frente al modelo fp32.

No es un modelo generativo ni de chat: es un encoder de clasificacion, por lo que no dispone de ventana de contexto conversacional ni de capacidades de razonamiento o generacion de codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo BERTv2 (NexteraBERTv2), modelo de clasificacion de secuencias |
| Parametros totales | No disponible (el prefijo "extratiny" sugiere un tamano muy reducido, sin cifra publicada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | Japones (ja) e ingles (en) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | GGUF (contenedor GGUF con cuantizacion ggml) |

## Arquitectura y entrenamiento

Se trata de un encoder transformer de tipo BERTv2 afinado para clasificacion de secuencias. La model card no detalla el numero de capas, dimensiones ocultas ni el numero de tokens de entrenamiento, ni si el ajuste fino empleo datos de JSICK (el sufijo "jsick" del nombre apunta a un corpus de inferencia de lenguaje natural en japones, aunque no se confirma en la informacion disponible).

La innovacion tecnica destacable es el proceso de cuantizacion: solo se cuantizan los pesos bidimensionales de las capas lineales y la matriz de embeddings, mientras que las normas, los kernels de convolucion, los sesgos y otros tensores pequenos permanecen en float de 32 bits. Los tipos K requieren filas con un multiplo de 256 pesos; el resto de filas usan el tipo uniforme mas cercano, siguiendo la regla de llama.cpp. Cada archivo GGUF es autocontenido e incluye pesos, hiperparametros, tokenizer y cabeza del modelo.

## Capacidades

- Clasificacion de texto (pipeline text-classification): clasificacion de pares de frases o de frases individuales.
- Procesamiento multilingue limitado a japones e ingles.
- Inferencia de tipo encoder con posiciones enmascaradas (masked positions), segun la evaluacion documentada.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision, audio, tool calling ni agentes.
- No dispone de modo de pensamiento ni etiquetas think.

## Casos de uso

- Clasificacion de pares de frases en japones: el modelo puede puntuar si dos frases mantienen una relacion de inferencia o similitud, aprovechando el ajuste sobre un corpus tipo JSICK; es adecuado por su tamano minimo (24,4 MiB en Q4_K_M) y su soporte nativo de pares de frases.
- Filtrado de contenido en pipelines de datos: al ser un encoder pequeno, puede ejecutarse en CPU para etiquetar grandes volumenes de texto japones o ingles antes de alimentar un modelo mayor.
- Moderacion o clasificacion en el borde: con 24,4 MiB en Q4_K_M cabe en dispositivos con memoria muy limitada y permite clasificar texto localmente sin GPU.
- Deteccion de relacion entre consultas: en sistemas de busqueda o FAQ en japones, el modelo puede clasificar si una consulta equivale a otra o la implica.
- Analisis de sentimiento o categoria en textos cortos: clasificacion de frases individuales en japones e ingles mediante la cabeza de clasificacion incluida en el GGUF.
- Evaluacion comparativa de cuantizaciones: el modelo sirve como banco de pruebas para medir el impacto de F16, Q8_0, Q6_K, Q5_K_M y Q4_K_M frente al fp32, con una precision documentada (98,40 % de acuerdo en Q4_K_M).

## Benchmarks y rendimiento

La model card incluye una tabla de fidelidad de la cuantizacion frente al modelo fp32 (500 ejemplos de validacion, puntuaciones multiplicadas por 100 salvo el coseno):

| Tipo de archivo | Acuerdo con fp32 | Coseno con fp32 | Tamano |
|---|---:|---:|---:|
| F32 | 100,00 | 1,0000 | 126,0 MiB |
| F16 | 100,00 | 1,0000 | 66,2 MiB |
| Q8_0 | 99,80 | 0,9999 | 38,2 MiB |
| Q6_K | 99,40 | 0,9992 | 31,4 MiB |
| Q5_K_M | 99,40 | 0,9985 | 27,8 MiB |
| Q4_K_M | 98,40 | 0,9956 | 24,4 MiB |

No se han publicado resultados de benchmarks estandar (MMLU, GLUE, JGLUE, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: practicamente nula; el archivo mas grande (F32) ocupa 126,0 MiB y el Q4_K_M 24,4 MiB, por lo que cabe en CPU y en cualquier GPU.
- GPU recomendadas: no se requiere GPU; cualquier GPU consumer (RTX 4090, RTX 3060, integradas) es suficiente. No hay datos de rendimiento especificos por GPU.
- Cabe en GPU consumer: si, en todas, incluidos dispositivos de memoria muy reducida.
- Opciones de despliegue: los archivos NO cargan en llama.cpp, llama-server ni llama-embedding, porque llama.cpp no conoce esta arquitectura. Deben cargarse mediante `python/nexterabert_v2_gguf.py` del repositorio NexteraBERTv2.cpp, que descomprime los pesos al modelo PyTorch.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NexteraBERTv2-JaEn-extratiny-jsick-gguf | No disponible | No disponible | Clasificacion de secuencias (ja/en) | CC-BY-SA-4.0 | GGUF en Hugging Face |
| NexteraBERTv2-JaEn-extratiny-jsick (base) | No disponible | No disponible | Clasificacion de secuencias (ja/en) | CC-BY-SA-4.0 | Pesos PyTorch en Hugging Face |
| Otros encoders BERT japoneses (p. ej. variantes de BERT-base japones) | ~110 M (tipico, no verificado para este caso) | No disponible | Clasificacion/embeddings | Variable | Variable |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no puede usarse para chat, generacion de texto, codigo ni razonamiento.
- Soporte linguistico restringido a japones e ingles; el rendimiento en otros idiomas no esta documentado.
- Riesgo de alucinacion no aplica en el sentido generativo, pero la clasificacion puede ser erronea en dominios fuera de los datos de ajuste.
- Sesgos conocidos: no documentados en la model card.
- Licencia CC-BY-SA-4.0: permite uso comercial con atribucion y obliga a compartir las obras derivadas bajo la misma licencia; la cuantizacion no cambia los terminos.
- Los archivos GGUF no son compatibles con llama.cpp ni con las herramientas estandar basadas en ggml; requieren el cargador especifico de NexteraBERTv2.cpp.
- No se documenta la longitud de contexto, el numero de parametros ni el dataset de entrenamiento, lo que dificulta evaluar su idoneidad en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-extratiny-jsick-gguf
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-extratiny-jsick
- Repositorio NexteraBERTv2.cpp: https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- X (Twitter) del autor: https://twitter.com/peony__snow
