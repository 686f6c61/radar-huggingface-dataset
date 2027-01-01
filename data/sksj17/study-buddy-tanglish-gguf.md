# SkSj17/study-buddy-tanglish-GGUF

## Resumen
Study Buddy Tanglish es un ajuste fino (finetune) de Qwen/Qwen2.5-1.5B-Instruct orientado a tutoría escolar en tanglish, es decir, tamil escrito con alfabeto latino y mezclado con inglés. Lo desarrolla el usuario SkSj17 y se distribuye únicamente en formato GGUF para llama.cpp, con el objetivo de ejecutarse de forma offline en dispositivos modestos, incluidos teléfonos.

El modelo aborda un problema concreto: los modelos pequeños apenas comprenden el tanglish, la forma en que millones de niños de Tamil Nadu escriben y conversan con la IA. Study Buddy se entrena para responder preguntas escolares (matemáticas con pasos, definiciones, traducción, tablas de multiplicar) en tanglish breve y sencillo, y para indicar explícitamente cuándo los hechos proporcionados no contienen la respuesta.

La versión 3 es relevante porque combina una huella reducida (986 MB en Q4_K_M, 1,6 GB en Q8_0) con mejoras sustanciales de calidad frente a sus versiones anteriores y al modelo base. El repositorio ocupa 4,6 GB y contiene varias versiones y cuantizaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen 2.5 1.5B Instruct) |
| Parametros totales | 1.5B (modelo base Qwen 2.5 1.5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (986 MB), Q8_0 (1.6 GB) |
| Idiomas soportados | Tamil en escritura latina (tanglish), inglés (ta, en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen2.5-1.5B-Instruct, un transformer de 1.500 millones de parámetros, y se ajusta mediante LoRA de rango 32 con Unsloth sobre una Google Colab T4, hasta 2 épocas con parada temprana. El entrenamiento se realiza sobre el modelo en 16 bits, que es la misma base de la que se generan los archivos GGUF.

Los datos de entrenamiento consisten en 48.999 conversaciones cortas construidas a partir de 672 hechos escolares. El reparto incluye: uso de hechos dados (10.000), matemáticas (7.241), explicación de hechos, lengua, tablas de multiplicar, lectura de hechos inventados para inducir lectura en lugar de adivinación, respuestas "no está en los hechos", respuestas seguras y chistes. Frente a la versión 2 se triplicaron las filas de entrenamiento, se añadieron versiones en inglés para cada hecho y 8.000 filas para enseñar a leer los hechos proporcionados en lugar de memorizarlos. No se indica si se empleó RLHF o DPO.

## Capacidades
- Generación de texto conversacional breve en tanglish.
- Matemáticas escolares con resolución paso a paso y marca final "Badhil".
- Explicación de hechos dados, con instrucción de usar solo los hechos proporcionados.
- Traducción inglés <-> tanglish.
- Tablas de multiplicar.
- Reconocimiento explícito de cuando los hechos no responden la pregunta.
- Aceptación de contexto estructurado del tipo "Facts: ... Question: ...".
- Multilingüe limitado: tamil (en escritura latina) e inglés.
- Compatible con servidores expuestos en formato OpenAI (endpoints_compatible) mediante llama.cpp.

## Casos de uso
- Apoyo a deberes en matemáticas de primaria: el modelo resuelve operaciones con pasos intermedios y termina con el resultado, lo que encaja con el entrenamiento en 7.241 filas de matemáticas.
- Tutoría offline en teléfonos: con la versión Q4_K_M (986 MB) puede ejecutarse en dispositivos sin conexión, útil en zonas con conectividad limitada.
- Explicación de conceptos concretos: responde definiciones y explicaciones breves sobre hechos escolares.
- Traducción inglés-tanglish en tareas de idioma: permite a los niños comprender frases en inglés en formato tanglish.
- Soporte con contexto factual: usando el esquema "Facts: ... Question: ..." se emplea como asistente que responde únicamente con la información entregada.
- Generación de respuestas seguras: ante incertidumbre, responde que no sabe y remite al profesor, útil como medida de seguridad en educación.
- Integración en pipelines con API compatible OpenAI: mediante `llama-server` se expone `/v1/chat/completions`, facilitando su incorporación en aplicaciones educativas.

## Benchmarks y rendimiento
Datos publicados en la model card para un conjunto de 206 preguntas no usadas en entrenamiento, evaluados en llama.cpp con Q4_K_M en un PC:

| Prueba | Qwen 2.5 1.5B base | Study Buddy v2 | Study Buddy v3 |
|---|---|---|---|
| Matemáticas | 2 / 60 | 52 / 60 | 58 / 60 |
| Reconoce que los hechos no responden | 0 / 16 | 16 / 16 | 16 / 16 |
| Temas conocidos de memoria | 0 / 60 | 16 / 60 | 55 / 60 |
| Lengua y traducción | 0 / 30 | 16 / 30 | 26 / 30 |
| Temas nuevos con hechos dados | 6 / 40 | 22 / 40 | 20 / 40 |
| Total | 8 / 206 (4 %) | 122 / 206 (59 %) | 175 / 206 (85 %) |

Además, el autor indica que en 16 bits v3 alcanzó 179 / 206 (87 %) y en Q8_0 182 / 206 (88 %). La evaluación se basa en coincidencia de palabras tanglish esperadas, por lo que la puntuación del modelo base es inferior a su conocimiento real.

## Requisitos de hardware
- VRAM estimada: aproximadamente 1 GB para Q4_K_M y 1,6 GB para Q8_0, más el overhead del runtime.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; A100, H100 no son necesarias. Se entrenó con una T4 de Colab.
- Cabe en GPU de consumo: sí, incluidas RTX 3060 en adelante y, sobre todo, en dispositivos móviles.
- Despliegue: llama.cpp (`llama-server`) y cualquier cliente compatible con la API OpenAI; el autor no documenta vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en el test del autor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Study Buddy Tanglish v3 | 1.5B (finetune de Qwen 2.5) | No disponible | 175 / 206 (85 %) en Q4_K_M | Apache 2.0 | Hugging Face, GGUF |
| Qwen 2.5 1.5B Instruct (base) | 1.5B | No disponible en la información | 8 / 206 (4 %) con el mismo test de coincidencia | Apache 2.0 | Hugging Face |
| Study Buddy Tanglish v2 | 1.5B | No disponible | 122 / 206 (59 %) | Apache 2.0 | En este repositorio |
| Study Buddy Tanglish v1 | 1.5B | No disponible | No disponible | Apache 2.0 | En este repositorio |

## Limitaciones y advertencias
- El modelo está en estado beta según su model card.
- El autor reconoce que comete errores: la model card incluye ejemplos de respuestas incorrectas.
- Evaluación basada en coincidencia de palabras clave tanglish, no en juicio humano ni métricas estandarizadas.
- Idiomas limitados a tamil en escritura latina e inglés; no se garantiza tamil nativo en escritura tamil.
- Longitud de contexto no documentada.
- Riesgo de alucinación en temas fuera de los hechos proporcionados; el propio modelo está entrenado para responder "no está en los hechos", pero no se garantiza.
- Licencia Apache 2.0, permisiva para uso comercial; aun así, se desaconseja su uso fuera del ámbito educativo para el que fue entrenado.
- Repositorio con archivos de diferentes versiones, lo que exige seleccionar explícitamente el archivo v3.

## Enlaces
- Hugging Face: https://huggingface.co/SkSj17/study-buddy-tanglish-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Aplicación Study Buddy: https://github.com/IamSakthivel777/StudyBuddy
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Gráfico de puntuaciones: https://huggingface.co/SkSj17/study-buddy-tanglish-GGUF/resolve/main/assets/scores.svg
- Banner: https://huggingface.co/SkSj17/study-buddy-tanglish-GGUF/resolve/main/assets/banner.png
