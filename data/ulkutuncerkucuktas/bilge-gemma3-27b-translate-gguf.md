# UlkuTuncerKucuktas/Bilge-gemma3-27b-translate-GGUF

## Resumen

Bilge-gemma3-27b-translate-GGUF es una coleccion de cuantizaciones GGUF no oficiales del modelo Bilge-gemma3-27B-translate, desarrollado por TUBITAK BILGEM y especializado en traduccion entre ingles y turco. La cuantizacion la firma el usuario UlkuTuncerKucuktas y convierte el checkpoint original de 27.009.346.304 parametros (unos 54,86 GB en precision original) en siete ficheros GGUF que van desde 10,50 GB (Q2_K) hasta 28,71 GB (Q8_0), permitiendo ejecutar el modelo con llama.cpp en GPUs de consumo y en servidores con VRAM limitada.

El modelo base esta construido sobre la familia Gemma 3 de Google, por lo que hereda su arquitectura transformer y su licencia Gemma, ademas de los terminos adicionales de TUBITAK Bilge. Al estar cuantizado en GGUF, el modelo es compatible con endpoints conversacionales y con herramientas de inferencia local como llama.cpp, Ollama o servidores compatibles con la API de OpenAI.

Su relevancia practica reside en que ofrece una alternativa cuantizada, ligera y lista para produccion de un traductor especializado en el par turco-ingles, con metricas de calidad (M-ETA) y de rendimiento (tokens/s, memoria) medidas sobre una GPU H200 para cada nivel de cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Gemma 3, segun el modelo base) |
| Parametros totales | 27.009.346.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M, Q2_K |
| Idiomas soportados | tr, en |
| Licencia | gemma (Gemma Terms of Use + TUBITAK Bilge Additional Terms) |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es Bilge-gemma3-27B-translate, desarrollado por TUBITAK BILGEM a partir de la familia Gemma 3. Se trata de un transformer denso de 27.009.346.304 parametros orientado a la tarea de traduccion ingles-turco. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni sobre si se aplicaron tecnicas de RLHF o DPO. Tampoco se especifican innovaciones tecnicas particulares del modelo base en la informacion disponible.

La contribucion de esta ficha es la cuantizacion GGUF realizada por UlkuTuncerKucuktas, que genera siete variantes con distintos niveles de precision (de Q2_K a Q8_0). El autor reporta que las versiones cuantizadas se construyeron y evaluaron en TRUBA, la infraestructura HPC nacional gestionada por TUBITAK ULAKBIM. La evaluacion de calidad se realiza mediante la metrica M-ETA, definida como la proporcion de 1.375 frases en ingles cuya traduccion al turco conserva el nombre aceptado de la entidad mencionada.

## Capacidades

- Traduccion de texto entre ingles y turco (pipeline translation), con foco en preservar nombres propios y entidades.
- Generacion de texto conversacional (modelo etiquetado como conversational y endpoints_compatible).
- Soporte de chat multi-turno mediante plantillas de mensajes (system, user, assistant).
- Compatibilidad con la API de chat de llama.cpp y con servidores compatibles con OpenAI.
- Capacidad multilingue limitada a los idiomas declarados: turco (tr) e ingles (en).
- No se documentan capacidades de vision, audio, tool calling ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Traduccion automatica de documentacion tecnica: el modelo puede traducir manuales, articulos y guias del ingles al turco manteniendo los nombres de entidades y terminos tecnicos, gracias a su entrenamiento especifico en el par en-tr y a la metrica M-ETA que evalua la preservacion de entidades.
- Localizacion de interfaces y contenido web: integrado en un pipeline de preprocesado, el modelo traduce cadenas de texto y contenidos dinamicos del ingles al turco con latencia baja usando las variantes Q4_K_M o Q5_K_M (83 y 79 tokens generados/s en H200).
- Atencion al cliente bilingue: el modelo puede gestionar conversaciones multi-turno en turco e ingles a traves de la API de chat de llama.cpp, siendo adecuado para soporte en mercados turcos.
- Traduccion de correos y comunicaciones internas: despliegue local con Ollama o llama.cpp en GPUs de consumo (Q4_K_M ocupa unos 22,10 GB de VRAM), permitiendo procesar correos sin enviar datos a la nube.
- Generacion de subtitulos y transcripciones traducidas: el modelo traduce segmentos cortos de texto de forma rapida, adecuado para pipelines de postproduccion donde se requiera privacidad.
- Investigacion academica en traduccion automatica: al estar disponible en GGUF y con metricas M-ETA por cuantizacion, sirve como linea base reproducible para experimentos en entornos HPC o de laboratorio con recursos limitados.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye datos de memoria, velocidad y calidad para cada nivel de cuantizacion, lo que permite a equipos de ingenieria elegir el compromiso optimo entre precision y recursos.

## Benchmarks y rendimiento

El autor reporta la metrica M-ETA (proporcion de 1.375 frases en ingles cuya traduccion al turco conserva el nombre aceptado de la entidad) junto con memoria y velocidad medidas en una GPU H200, con 512 tokens de entrada y 128 de salida:

| Version | Tamano (GB) | M-ETA | Memoria GPU (GB) | Tokens prompt/s | Tokens generados/s |
|---|---|---|---|---|---|
| Original con transformers | 54,86 | 43,42 | 56,32 | 6542 | 15 |
| Q8_0 | 28,71 | 43,42 | 34,26 | 2898 | 70 |
| Q6_K | 22,17 | 42,98 | 27,72 | 2303 | 77 |
| Q5_K_M | 19,27 | 43,27 | 24,83 | 2458 | 79 |
| Q4_K_M | 16,55 | 43,27 | 22,10 | 2428 | 83 |
| Q3_K_M | 13,44 | 41,24 | 18,99 | 2207 | 85 |
| Q2_K | 10,50 | 29,31 | 16,06 | 1861 | 96 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, BLEU, COMET, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun tabla del autor en H200): 16,06 GB (Q2_K), 18,99 GB (Q3_K_M), 22,10 GB (Q4_K_M), 24,83 GB (Q5_K_M), 27,72 GB (Q6_K), 34,26 GB (Q8_0) y 56,32 GB para el modelo original en transformers.
- GPU recomendadas: H200 (mediciones del autor); por VRAM, las variantes Q4_K_M y Q5_K_M encajan en GPUs de 24 GB como RTX 4090 o A10G; Q8_0 y Q6_K requieren GPUs de 32-40 GB (A100 40GB, L40S); el modelo original requiere A100 80GB o H100.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con Q4_K_M o Q5_K_M; en GPUs de 16 GB solo con Q2_K (con perdida notable de calidad, M-ETA 29,31 frente a 43,42).
- Opciones de despliegue: llama.cpp (llama_cpp), Ollama, servidores compatibles con la API de OpenAI, y la libreria llama-cpp-python; el modelo base tambien puede servirse con transformers.
- Latencia y throughput: medidos en H200 con 512 tokens de prompt y 128 de salida; los tokens generados/s van de 70 (Q8_0) a 96 (Q2_K), y los tokens de prompt/s de 1861 (Q2_K) a 2898 (Q8_0). No se dispone de mediciones en GPUs de consumo.

## Comparativa con modelos similares

No se dispone de datos de benchmarks estandar para comparar directamente con otros modelos de traduccion. Como referencia estructural:

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Bilge-gemma3-27b-translate-GGUF | 27,0 B | no disponible | gemma + terminos Bilge | GGUF | Hugging Face (este repo) |
| Bilge-gemma3-27b-translate (base) | 27,0 B | no disponible | gemma + terminos Bilge | safetensors | Hugging Face (BILGEM-AI) |
| Modelos de traduccion en-tr genericos | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la informacion proporcionada modelos comparables concretos con datos de rendimiento verificables.

## Limitaciones y advertencias

- La cuantizacion Q2_K degrada significativamente la calidad: M-ETA cae a 29,31 frente a 43,42 del original, por lo que no se recomienda para produccion.
- El modelo esta especializado en traduccion ingles-turco; su uso como asistente general puede ser limitado.
- Solo se declaran los idiomas tr y en; no hay soporte documentado para otros idiomas.
- Riesgo de alucinacion y de errores en la traduccion de entidades y terminos tecnicos, especialmente en cuantizaciones bajas.
- Restricciones de licencia: sujeto a Gemma Terms of Use, Gemma Prohibited Use Policy y TUBITAK Bilge Additional Terms; el uso comercial debe revisarse contra esas condiciones.
- Es una version no oficial: no es un lanzamiento oficial de Bilge ni de TUBITAK BILGEM.
- No se dispone de informacion sobre longitud de contexto maxima, sesgos conocidos ni datos de entrenamiento.
- El repositorio ocupa 110,6 GB en total, lo que puede ser un inconveniente para descargas completas; conviene descargar solo el fichero GGUF necesario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/UlkuTuncerKucuktas/Bilge-gemma3-27b-translate-GGUF
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-gemma3-27b-translate
- Terminos de Gemma: https://ai.google.dev/gemma/terms
- Licencia Bilge: https://bilge.gov.tr/license
- Portal TRUBA: https://portal.truba.gov.tr
- Convocatoria MareNostrum 5: https://indico.truba.gov.tr/e/marenostrum5
- BSC AI Factory: https://bsc-aifactory.eu
