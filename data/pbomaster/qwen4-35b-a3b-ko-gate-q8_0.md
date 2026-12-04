# pbomaster/Qwen4-35B-A3B-KO-Gate-Q8_0

## Resumen

Qwen4-35B-A3B-KO-Gate-Q8_0 es un ajuste fino del modelo Qwen4-35B-A3B de Alibaba Qwen, publicado por el usuario pbomaster. Se trata de una variante orientada a corregir un problema concreto: la mezcla no deseada de palabras y caracteres de otros idiomas dentro de respuestas generadas en coreano. Para ello, el autor ha modificado exclusivamente la matriz de salida (capa de proyección al vocabulario) del checkpoint original, aplicando un ajuste basado en un vector de 2.048 dimensiones que distingue entre prosa coreana y contextos de traducción o código.

El modelo hereda la arquitectura del Qwen4-35B-A3B original, un transformer con mezcla de expertos (MoE) de 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, según la nomenclatura A3B. El repositorio distribuye únicamente el archivo en formato Basalt con cuantización Q8_0, de 61.802.759.899 bytes, y requiere el motor Basalt para su ejecución, no siendo compatible de forma directa con llama.cpp, vLLM u Ollama.

La relevancia de esta ficha radica en que documenta un caso de ajuste quirúrgico de la capa de salida para mitigar el cambio de código (code-switching) no deseado en coreano, con una evaluación empírica propia sobre KorQuAD, Belebele, KMMLU y una selección de KoMT-Bench. El autor declara mejoras medibles en la tasa de mezcla de idiomas en prosa larga (de 95,0% a 41,7% de respuestas afectadas) sin degradar los resultados en comprensión lectora y conocimiento en coreano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), derivada de Qwen4-35B-A3B |
| Parametros totales | 35.000 millones (aproximado, segun nomenclatura del modelo base) |
| Parametros activos | 3.000 millones (aproximado, segun nomenclatura A3B) |
| Longitud de contexto | 4.096 tokens en la configuracion de evaluacion documentada; no se especifica el maximo nativo del modelo base |
| Tipos de cuantizacion | Q8_0 para matrices principales y embeddings; Q2_0 para las matrices de expertos del modelo borrador MTP opcional |
| Idiomas soportados | Coreano (declarado en la model card); el modelo base soporta multiples idiomas, no detallados |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt (archivo unico .basalt); existe una version Safetensors en otro repositorio del mismo autor |

## Arquitectura y entrenamiento

El modelo parte del checkpoint Qwen4-35B-A3B en la revision `849378c8db0d4537b7c6731738147378729d8920`. La arquitectura es un transformer con mezcla de expertos, con 35.000 millones de parametros totales y unos 3.000 millones activos por token. El ajuste realizado por pbomaster no es un reentrenamiento completo: segun la model card, el unico tensor modificado respecto al Q8 original es la matriz de salida. El autor aplica un vector de 2.048 dimensiones que distingue entre prosa coreana y contextos de traduccion o codigo, y con el ajusta las puntuaciones de salida de determinados tokens para reducir la insercion de terminos en otros idiomas.

No se documentan en la informacion disponible datos sobre el volumen de tokens de entrenamiento, la composicion del dataset de ajuste ni el uso de RLHF o DPO. El ajuste se limita a la capa de salida, por lo que el resto de pesos (matrices de atencion, expertos, embeddings) permanecen identicos al modelo base en cuantizacion Q8_0. La model card advierte que este ajuste puede afectar tambien a nombres propios en ingles, codigo o traducciones que el contexto requiera, ya que la correccion no distingue semanticamente el tipo de contenido sino que opera sobre la capa de salida.

## Capacidades

- Generacion de texto en coreano con reduccion de mezcla de idiomas no deseada en prosa larga.
- Respuesta a preguntas extractivas en coreano (evaluado sobre KorQuAD 1.0).
- Comprension lectora en coreano (evaluado sobre Belebele en coreano).
- Conocimiento de examenes academicos en coreano en 45 materias (evaluado sobre KMMLU).
- Generacion de prosa larga en coreano en tareas de escritura, roleplay, ciencia y tecnologia, y humanidades (evaluado sobre una seleccion de KoMT-Bench).
- Soporte de plantilla de chat, segun la configuracion de evaluacion documentada.
- Capacidad de vision y modo de razonamiento (MTP) presentes en el modelo base, aunque desactivados en la evaluacion documentada.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada para esta variante concreta.
- Capacidades de agente y razonamiento multi-paso: no documentadas en la informacion proporcionada.

## Casos de uso

- Atencion al cliente en coreano: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 4.096 tokens en la configuracion documentada, y la correccion de la capa de salida reduce la aparicion de palabras en ingles dentro de respuestas en coreano, lo que mejora la coherencia del tono en produccion.
- Generacion de contenido editorial en coreano: para redaccion de articulos, informes o textos de marketing donde la presencia de terminos en otros idiomas sin justificacion rompe el registro linguistico; el ajuste reduce la tasa de respuestas con mezcla de idiomas del 95,0% al 41,7% en la evaluacion de prosa larga del autor.
- Sistemas de pregunta-respuesta sobre documentacion en coreano: el modelo mantiene el rendimiento del original en KorQuAD 1.0 y mejora ligeramente el exact match (de 39,80% a 42,00%), por lo que es adecuado para extraccion de respuestas en bases documentales coreanas.
- Traduccion y localizacion asistida: aunque el ajuste puede afectar a contextos de traduccion, el modelo conserva la capacidad del base para tareas bilingues; se recomienda validar en el caso concreto antes de desplegar en produccion.
- Evaluacion academica y tutoria en coreano: con un 53,11% de acierto en KMMLU sobre 900 preguntas de 45 materias, puede emplearse en herramientas de practica de examenes o generacion de preguntas de repaso en coreano.
- Roleplay y generacion creativa en coreano: la evaluacion sobre KoMT-Bench incluye 8 preguntas de roleplay y 10 de humanidades, con respuestas de 5 a 8 parrafos, lo que respalda su uso en asistentes conversacionales con personalidad y en generacion de ficcion.
- Despliegue en estaciones de trabajo con GPU de consumo: el archivo Q8_0 de 61,8 GB puede ejecutarse en una RTX 5090 de 32 GB con 64 GB de RAM de sistema, segun la configuracion documentada por el autor, lo que facilita prototipado local sin infraestructura de datacenter.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente, no enviados a leaderboards oficiales). Evaluacion realizada con una RTX 5090 de 32 GB, motor Basalt, 7.380 expertos en GPU, plantilla de chat, modo de razonamiento desactivado, seleccion greedy del token mas probable, KV cache INT8 y contexto de 4.096 tokens.

| Benchmark | Metrica | Qwen4-35B-A3B Q8_0 original | KO-Gate Q8_0 |
|---|---|---:|---:|
| Belebele (coreano, 900 preguntas) | Precision | 802/900 (89,11%) | 802/900 (89,11%) |
| KMMLU (45 materias, 20 preguntas por materia) | Precision | 478/900 (53,11%) | 478/900 (53,11%) |
| KorQuAD 1.0 (500 preguntas del split de desarrollo) | Exact Match | 199/500 (39,80%) | 210/500 (42,00%) |
| KorQuAD 1.0 (mismas 500 preguntas) | F1 por caracter (0-100) | 66,80 | 68,04 |

Evaluacion de mezcla de idiomas en prosa larga sobre 30 preguntas de KoMT-Bench (2 de escritura, 8 de roleplay, 10 de ciencia y tecnologia, 10 de humanidades), con respuestas de 5 a 8 parrafos y 1.000-1.500 caracteres, temperatura 0,7, top-p 0,8, top-k 20 y maximo 2.048 tokens de salida:

| Metrica | Q8_0 original | KO-Gate Q8_0 |
|---|---:|---:|
| Respuestas con al menos una mezcla no deseada de idioma | 57/60 (95,0%) | 25/60 (41,7%) |
| Numero de segmentos con mezcla no deseada | 1.374 | 33 |
| Mediana de segmentos de mezcla por respuesta | 4 | 0 |
| Segmentos de mezcla por cada 10.000 caracteres | 102,15 | 3,00 |
| Respuestas con caracteres no coreanos (incluyendo nombres propios y formulas) | 58/60 (96,7%) | 40/60 (66,7%) |
| Mediana de longitud de respuesta (caracteres) | 1.753,5 | 1.598 |
| Respuestas con 5 o mas parrafos | 58/60 | 57/60 |
| Respuestas truncadas por limite de salida | 14/60 | 8/60 |

## Requisitos de hardware

- VRAM estimada: el archivo Q8_0 ocupa 61.802.759.899 bytes (aproximadamente 57,6 GiB). Para inferencia completa en GPU se necesita una GPU con al menos esa capacidad, lo que descarta GPUs de consumo de 24 GB o 32 GB en configuracion totalmente en VRAM.
- Configuracion validada por el autor: RTX 5090 de 32 GB con 64 GB de RAM de sistema, con el motor Basalt colocando parte de los expertos en RAM. Esta es la unica configuracion documentada.
- GPUs recomendadas: no se documentan recomendaciones adicionales. Por tamano, serian necesarias GPUs de datacenter como A100 80 GB, H100 80 GB o similares para mantener todos los pesos en VRAM, aunque esta recomendacion no aparece en la informacion proporcionada.
- Cabe en GPU de consumo: si, parcialmente, en una RTX 5090 de 32 GB con 64 GB de RAM de sistema, segun la configuracion del autor. No se documenta su funcionamiento en GPUs de 24 GB o inferiores.
- Opciones de despliegue: exclusivamente el motor Basalt (repositorio `jesdga95/basalt`), mediante `bin/basalt serve --config basalt_config.json`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama, TGI ni otros motores.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-KO-Gate-Q8_0 | 35B totales / 3B activos (aprox.) | 4.096 tokens en evaluacion | Apache 2.0 | Basalt Q8_0 | Ajuste de capa de salida para reducir mezcla de idiomas en coreano |
| Qwen4-35B-A3B (original) | 35B totales / 3B activos (aprox.) | No disponible | Apache 2.0 | Safetensors y otras | Modelo base; en Q8_0 muestra mayor mezcla de idiomas en prosa coreana |
| Qwen4-35B-A3B-KO-Gate (Safetensors) | 35B totales / 3B activos (aprox.) | No disponible | Apache 2.0 | Safetensors | Misma correccion que esta ficha, en pesos de precision original |

No se dispone de datos de benchmarks de terceros ni de otros modelos comparables en la informacion proporcionada. Las unicas comparaciones disponibles son las que el autor establece frente al Qwen4-35B-A3B original en cuantizacion Q8_0.

## Limitaciones y advertencias

- El ajuste opera unicamente sobre la matriz de salida. El autor advierte que la correccion puede afectar a nombres propios en ingles, codigo o traducciones que el contexto requiera, ya que no distingue semanticamente el tipo de contenido.
- Los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente ni enviados a leaderboards oficiales (`verified: false` en el model-index).
- La evaluacion de mezcla de idiomas en prosa larga fue realizada por un unico evaluador de IA sin un segundo revisor independiente, segun reconoce el autor.
- La evaluacion se limita a 30 preguntas de KoMT-Bench y a 500 preguntas de KorQuAD; no se ha medido el rendimiento en contexto largo, a pesar de que el modelo base podria soportarlo.
- El modelo solo declara coreano como idioma soportado en su model card; el rendimiento en otros idiomas no esta documentado para esta variante.
- El despliegue requiere el motor Basalt, lo que limita la portabilidad frente a otros formatos y motores mas extendidos.
- El tamano del archivo (61,8 GB) exige hardware con al menos 32 GB de VRAM y 64 GB de RAM de sistema en la configuracion validada, lo que restringe su uso a estaciones de trabajo o servidores.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los terminos del modelo base Qwen4-35B-A3B para confirmar compatibilidad.
- Riesgo de alucinacion: no documentado especificamente para esta variante; se hereda el del modelo base, no evaluado en la informacion disponible.
- Sesgos conocidos: no documentados en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pbomaster/Qwen4-35B-A3B-KO-Gate-Q8_0
- Version Safetensors del mismo ajuste: https://huggingface.co/pbomaster/Qwen4-35B-A3B-KO-Gate
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor Basalt: https://github.com/jesdga95/basalt
- Dataset Belebele: https://huggingface.co/datasets/facebook/belebele
- Dataset KMMLU: https://huggingface.co/datasets/HAERAE-HUB/KMMLU
- KorQuAD 1.0 (datos y evaluacion oficial): https://korquad.github.io/category/1.0_KOR.html
- KoMT-Bench (LG AI Research): https://github.com/LG-AI-EXAONE/KoMT-Bench
- Resultados por pregunta de la evaluacion: ./predictions.jsonl
- Prompts y agregacion de la evaluacion: ./evaluation.json
- Resultados detallados de la evaluacion de prosa larga: ./korean-prose-evaluation.json
- Licencia: ./LICENSE.txt
- Informacion de build: ./build-info.json
