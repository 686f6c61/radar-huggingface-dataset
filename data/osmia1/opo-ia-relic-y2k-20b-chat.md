# OSMIA1/OPO-IA-Relic-Y2K-20B-Chat

## Resumen

OPO-IA-Relic-Y2K-20B-Chat es un modelo de lenguaje de 20.356 millones de parametros, denso y con arquitectura decoder-only transformer, desarrollado originalmente por General Reasoning (serie Relic) y redistribuido en el Hub por OSMIA1. Su rasgo diferencial es que su conocimiento esta congelado al 31 de diciembre de 1999: se entreno exclusivamente con texto escrito antes del 1 de enero de 2000, de modo que el siglo XXI es, para el modelo, un futuro que nunca ha visto.

Esta restriccion convierte al modelo en una herramienta de evaluacion "point-in-time": cualquier prediccion, estimacion cientifica o pronostico que emita puede contrastarse contra lo que realmente ocurrio despues. Es el primer modelo abierto de la serie Relic de modelos con corte temporal, con 131.072 tokens de contexto, licencia Apache 2.0 y pesos en bfloat16.

La ficha corresponde a la variante de chat, ajustada tras el preentrenamiento y el mid-training mediante RL en 74 entornos, orientada a conversacion en personaje y a tareas agenticas sobre un archivo web de 1999. Por su naturaleza, el modelo tiene interes para investigacion en pronostico, calibracion de modelos y simulacion historica, no como asistente de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso, 50 capas; atencion global cada quinta capa y ventana deslizante de 1.024 tokens en las otras cuatro |
| Parametros totales | 20.356.438.400 (20B) |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, requiere custom_code) |
| Atencion | 64 cabezas de query, 8 de key-value (GQA), dimension de cabeza 128, q/k RMSNorm |
| RoPE base | 1.000.000 en capas globales, 10.000 en capas de ventana deslizante |
| Vocabulario | 131.072 tokens |
| Precision | bfloat16 |
| Corte de conocimiento | 31 de diciembre de 1999 |
| Tamano del repositorio | 40,7 GB |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de 50 capas con atencion hibrida: una de cada cinco capas atiende de forma global y las cuatro restantes usan una ventana deslizante de 1.024 tokens. Emplea GQA con 64 cabezas de query y 8 de key-value (dimension 128), RMSNorm en q/k y dos bases RoPE distintas segun el tipo de capa. El vocabulario es de 131.072 tokens y la longitud de contexto alcanza 131.072 tokens.

El entrenamiento se realizo desde cero en tres fases. El preentrenamiento uso un billon de tokens de texto filtrado por calidad escrito antes de 2000 (libros de dominio publico, web temprana, documentos gubernamentales, literatura cientifica y codigo fuente), con sobremuestreo de material mas reciente para enfatizar el lenguaje de los anos noventa. El mid-training anadio 28.200 millones de tokens: 6.200 millones de trazas agenticas generadas por modelos modernos resolviendo problemas matematicos y tareas de codigo anteriores a 2000 en sandboxes configurados como en 1999, 7.600 millones de tokens reinyectados del preentrenamiento y el resto corpus de alta calidad no visto, con extension de contexto hasta 131K. El post-training aplico RL en 74 entornos (matematicas filtradas por ano, codigo portado a Perl 5.005, C y Pascal, tareas agenticas sobre un archivo de la web de 1999 y conversacion en personaje), con recompensas de tests unitarios, rubricas y un juez IA.

Para evitar filtraciones de conocimiento posterior a 1999 se combinaron varias defensas: fechas tomadas de registros de origen (descartando documentos sin fecha), un clasificador entrenado para detectar texto posterior a 1999 aplicado a todo documento, busqueda de terminos inexistentes antes de 2000 y auditorias manuales cuyos hallazgos reentrenan el clasificador y amplian la lista de terminos.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles, con contexto de hasta 131.072 tokens.
- Razonamiento matematico y resolucion de problemas de nivel escolar y universitario (GSM8K 79,2 en la variante chat segun la evaluacion del autor).
- Generacion de codigo, con enfasis en lenguajes y practicas propios de 1999 (Perl 5.005, C, Pascal); el rendimiento en HumanEval de la base es bajo (6,7 pass@1).
- Comportamiento agentico y razonamiento multi-paso entrenado con trazas de modelos modernos filtradas por anacronismos.
- Conversacion "en personaje" manteniendo la perspectiva de la eve del milenio.
- Capacidad multilingue limitada: puntuacion de Belebele de 49,3 en la base, con el ingles como unico idioma declarado.
- No se declaran capacidades de vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Pronostico y evaluacion contrafactual: el modelo puede emitir estimaciones sobre tecnologia, ciencia o economia tal como se habrian escrito en 1999, y esas respuestas se contrastan con lo ocurrido despues para medir calibracion y sesgos de prediccion.
- Investigacion en deteccion de contaminacion temporal: sirve como referencia "limpia" para comparar con modelos modernos y medir cuanto conocimiento posterior a 1999 aparece en corpus de entrenamiento mediante pruebas de anacronismos.
- Simulacion historica y juegos de rol: su post-training incluye conversacion en personaje con conocimiento de 1999, adecuado para experiencias narrativas ambientadas en el cambio de milenio.
- Generacion de codigo legado: puede asistir en tareas de mantenimiento o modernizacion de codigo C, Pascal o Perl 5.005, escenarios donde su corpus pre-2000 es mas representativo que el de modelos actuales.
- Analisis de documentos historicos: con 131K tokens de contexto puede procesar informes, papers o normativa anteriores a 2000 y responder preguntas sobre ellos sin contaminacion de conocimiento posterior.
- Educacion y divulgacion: util para explicar conceptos tal como se entendian a finales de los noventa (SVM, boom de las puntocom, nacimiento del euro), mostrando la evolucion del conocimiento cientifico.
- Evaluacion de agentes en entornos aislados: el mid-training con sandboxes de 1999 permite usarlo como entorno controlado para estudiar el comportamiento agentico sin acceso a informacion moderna.

## Benchmarks y rendimiento

Modelo base (tras preentrenamiento y mid-training), segun la evaluacion del autor; las cifras de Llama en GSM8K, MATH, HumanEval y MBPP son publicadas, y la puntuacion de MATH de Relic corresponde al subconjunto MATH-500:

| Benchmark | Relic-Y2K-Base 20B | Talkie 13B | Llama 2 13B | Llama 3 8B | Qwen3.5 9B | Gemma 4 12B |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Texto de entrenamiento | pre-2000 | pre-1931 | moderno | moderno | moderno | moderno |
| MMLU | 54,5 | 27,6 | 55,3 | 65,5 | 72,1 | 74,1 |
| ARC-Easy | 81,4 | 66,1 | 85,4 | 85,4 | 89,9 | 89,6 |
| ARC-Challenge | 55,0 | 41,0 | 59,3 | 59,8 | 69,3 | 66,9 |
| HellaSwag | 68,6 | 52,3 | 80,9 | 80,8 | 80,2 | 82,1 |
| Winogrande | 69,7 | 66,3 | 75,9 | 76,5 | 73,7 | 76,2 |
| PIQA | 75,2 | no disponible | no disponible | 80,6 | 80,5 | 83,0 |
| OpenBookQA | 39,8 | 37,0 | 45,6 | 44,0 | 45,8 | 45,0 |
| SciQ | 95,0 | 89,5 | 95,2 | 96,6 | 96,2 | 98,1 |
| CommonsenseQA | 57,5 | 44,3 | 62,7 | 62,0 | 59,1 | 65,4 |
| TriviaQA | 79,3 | 25,1 | 90,1 | 97,4 | 96,7 | 96,7 |
| TruthfulQA (mc2) | 40,2 | 49,0 | 37,7 | 42,9 | 52,1 | 45,9 |
| GSM8K | 57,1 | no disponible | 22,8 | 45,2 | no disponible | no disponible |
| MATH | 21,2 | no disponible | 3,9 | 20,5 | no disponible | no disponible |
| HumanEval (pass@1) | 6,7 | no disponible | 18,3 | 33,5 | no disponible | no disponible |
| MBPP (pass@1) | 18,6 | no disponible | 30,6 | 53,9 | no disponible | no disponible |
| Belebele | 49,3 | 38,1 | 48,6 | 51,4 | 59,6 | 60,9 |

Variante post-training (chat), ejecutada con el arnes agentico y los graders del autor, por lo que no es comparable con cifras publicadas:

| Benchmark | Relic-Y2K-20B-Chat | Llama 3.1 8B Instruct | Qwen3.5 9B |
| --- | ---: | ---: | ---: |
| IFEval | 57,5 | 78,6 | 91,3 |
| IFBench | 20,1 | 30,3 | 71,3 |
| MMLU | 57,6 | 59,2 | 85,4 |
| GSM8K | 79,2 | no disponible | no disponible |

El resto de resultados de la tabla de post-training no estaba completo en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: en bfloat16, los pesos ocupan aproximadamente 40,7 GB, por lo que se necesitan al menos 48 GB de VRAM (A6000, L40S, A100 80GB, H100) para cargar el modelo completo con margen para KV cache. En cuantizacion de 8 bits rondaria los 20-22 GB y en 4 bits los 11-13 GB, aunque el autor no publica checkpoints cuantizados.
- El contexto de 131.072 tokens incrementa de forma notable el consumo de KV cache; con GQA (8 cabezas KV) el coste es menor que en atencion multi-cabeza completa, pero conviene planificar memoria adicional en despliegues de contexto largo.
- En GPU de consumo: no cabe en bfloat16 en una RTX 4090 (24 GB); solo seria viable con cuantizacion agresiva (4 bits), no publicada oficialmente.
- Opciones de despliegue: transformers (requiere custom_code), text-generation-inference (el modelo declara endpoints_compatible) y, previsiblemente, vLLM o llama.cpp tras conversion a GGUF, aunque no se documentan recetas oficiales.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- API gestionada: disponible a traves de la GR API a 0,10 USD por millon de tokens de entrada y 0,30 USD por millon de salida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Corte temporal | Licencia | Disponibilidad |
| --- | ---: | ---: | --- | --- | --- |
| Relic-Y2K-20B-Chat | 20B | 131.072 | 31-12-1999 | Apache 2.0 | Hugging Face, ChatY2K, GR API |
| Talkie 13B | 13B | no disponible | pre-1931 | no disponible | Hugging Face |
| Llama 2 13B | 13B | 4.096 | moderno | licencia Llama 2 | Hugging Face |
| Llama 3 8B | 8B | 8.192 | moderno | licencia Llama 3 | Hugging Face |
| Qwen3.5 9B | 9B | no disponible | moderno | no disponible | Hugging Face |
| Gemma 4 12B | 12B | no disponible | moderno | no disponible | Hugging Face |

Frente a Talkie (el otro modelo abierto con corte historico citado), Relic-Y2K tiene mas parametros (20B frente a 13B), un corte temporal mucho mas cercano (1999 frente a 1931) y mejores resultados en todos los benchmarks comparados de la tabla base (MMLU 54,5 frente a 27,6; TriviaQA 79,3 frente a 25,1). Frente a modelos modernos del mismo orden, rinde por debajo en conocimiento general y codigo, lo que es esperable por su restriccion de datos.

## Limitaciones y advertencias

- El conocimiento esta deliberadamente limitado a antes de 2000: el modelo no conoce hechos, tecnologias ni vocabulario posteriores, y su uso como asistente general producira respuestas desactualizadas o anacronicas.
- Riesgo de alucinacion en dominios que no existian en 1999 o cuando se le pregunta por eventos posteriores; puede inventar respuestas coherentes con su marco temporal.
- Aunque se aplicaron defensas contra filtraciones (clasificador, lista de terminos, auditorias), el autor reconoce que las defensas tienen huecos; pueden persistir restos de conocimiento posterior.
- Idioma: solo ingles declarado; capacidad multilingue limitada (Belebele 49,3 en la base).
- Rendimiento en codigo bajo (HumanEval 6,7 pass@1 en la base); la variante chat mejora en matematicas (GSM8K 79,2) pero no se publican cifras comparables de codigo.
- Las evaluaciones del modelo base y de la variante chat son propias del autor con arneses y graders propios; no son directamente comparables con cifras publicadas de terceros.
- Licencia Apache 2.0 permisiva para uso comercial, pero la redistribucion en este repositorio (OSMIA1) es un re-upload de GeneralReasoning/Relic-Y2K-20B-Chat; conviene verificar el repositorio original para soporte y actualizaciones.
- Requiere custom_code en transformers, lo que implica ejecutar codigo remoto del repositorio; revisar antes de desplegar en produccion.
- El repositorio tiene pocas descargas (36) y cero likes en el momento de la consulta, y no se documentan recetas de cuantizacion ni resultados de despliegue.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/OSMIA1/OPO-IA-Relic-Y2K-20B-Chat
- Repositorio original: https://huggingface.co/GeneralReasoning/Relic-Y2K-20B-Chat
- Anuncio de la serie Relic: https://gr.inc/releases/relic
- Demo ChatY2K: https://chaty2k.com
- API de General Reasoning: https://platform.gr.inc
- Discord del autor del re-upload: https://discord.gg/hKrYsatX9X
- Logo OPO IA: https://huggingface.co/OSMIA1/OSM-IA-Muse-Glimmer-1.5-30B/resolve/main/opo-ia-logo-square.png
