# ytu-ce-cosmos/CulTURLU-Gemma4-E2B

## Resumen

CulTURLU-Gemma4-E2B es un ajuste fino del modelo base google/gemma-4-E2B, desarrollado por el grupo ytu-ce-cosmos (Universidad Tecnica de Yildiz), orientado a reforzar el conocimiento de la cultura turca sin degradar las capacidades generales del modelo original. Forma parte del proyecto *CulTURLU: Learning Turkish Culture, Keeping General Skills*, y su principal aportacion es demostrar que un ajuste cuidadoso sobre un modelo pequeno permite mejorar de forma notable una tarea cultural especifica (CulTURLU-Bench pasa de 0,498 a 0,588) manteniendo un rendimiento razonable en benchmarks generales.

El modelo tiene 5.104.297.539 parametros segun los metadatos del Hub y un tamano de repositorio de 10,2 GB, lo que lo situa en la categoria de modelos pequenos aptos para ejecucion en hardware local. Esta etiquetado con el pipeline `text-generation` y los tags `image-text-to-text`, `turkish`, `culture` y `gemma`, y declara soporte para turco (tr) e ingles (en), aunque los tags de idioma incluyen tambien arabe (ar) en los metadatos del Hub.

Su relevancia actual radica en que propone una receta reproducible de adaptacion cultural (CPT+SFT con ponderacion cultural, GRPO, fusion lineal con el modelo instruct y destilacion on-policy) sobre un modelo base pequeno, con datos verificados y un benchmark propio de 1.000 preguntas sobre cultura turca.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, modelo base google/gemma-4-E2B); detalles internos no disponibles |
| Parametros totales | 5.104.297.539 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el uso mostrado emplea bfloat16) |
| Idiomas soportados | Turco (tr), ingles (en); el tag de idiomas del Hub incluye tambien arabe (ar) |
| Licencia | other (pendiente de confirmar la licencia de Gemma 4; la model card indica "TODO: Gemma 4 lisansini dogrula") |
| Formato de pesos | safetensors |
| Tamano del repositorio | 10,2 GB |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base google/gemma-4-E2B, un transformer de la familia Gemma 4. La model card no detalla la arquitectura interna (numero de capas, dimensiones, atencion, etc.), por lo que esos datos no estan disponibles en la informacion proporcionada.

La receta de entrenamiento es el elemento mas destacable y esta documentada paso a paso: se parte del modelo base preentrenado gemma-4-E2B y se aplica CPT+SFT con ponderacion hacia datos culturales; a continuacion se ejecuta GRPO durante 200 rondas; despues se realiza una fusion lineal con gemma-4-E2B-it (lambda = 0,05); posteriormente se aplica destilacion on-policy desde gemma-4-E2B-it sobre prompts de instruccion con una recompensa basada en un verificador (20 rondas); y finalmente se hace una fusion 50/50 con el paso anterior. Los datos de entrenamiento provienen de CulTURLU-Corpus (datos de cultura turca contrastados con fuentes y verificados), mezclados con datos generales en ingles y turco.

## Capacidades

- Generacion de texto conversacional en turco e ingles, con plantilla de chat (`apply_chat_template`).
- Conocimiento reforzado de cultura turca (CulTURLU-Bench: 0,588 frente a 0,498 del modelo base).
- Razonamiento matematico basico: GSM8K 0,529 y GSM8K-TR 0,329 (5-shot).
- Comprension lectora y sentido comun: ARC-Challenge 0,543, HellaSwag 0,701 (10-shot).
- Capacidad de seguir instrucciones limitada: 47 de 60 items superados, por debajo del modelo instruct (57).
- El tag `image-text-to-text` sugiere capacidades multimodales heredadas del modelo base, aunque la model card no las describe ni las evalua.
- No se documenta soporte de tool calling, function calling ni uso como agente multi-paso.
- No se documenta modo de razonamiento explicito ni etiquetas think.

## Casos de uso

- Asistente educativo sobre cultura turca: el modelo responde preguntas de historia, tradiciones, literatura o gastronomia turca con un conocimiento reforzado (0,588 en CulTURLU-Bench frente a 0,498 del base), adecuado para aplicaciones de aprendizaje cultural en turco.
- Chatbot de atencion al publico en turco: puede gestionar conversaciones multi-turno mediante su plantilla de chat, aunque la longitud de contexto no esta documentada y conviene validar el limite real antes de desplegarlo.
- Generacion de contenido editorial en turco: redaccion de textos divulgativos o culturales con mezcla de datos generales en ingles y turco, aprovechando que el ajuste preserva competencias generales.
- Prototipado en hardware local: con 5,1 mil millones de parametros y pesos safetensors, es viable ejecutarlo en equipos de consumo mediante cuantizacion, lo que facilita pruebas rapidas sin infraestructura de servidor.
- Investigacion en adaptacion cultural de LLM: sirve como referencia reproducible de la receta CPT+SFT, GRPO, fusion y destilacion on-policy para replicar el metodo en otros dominios o idiomas.
- Evaluacion comparativa de modelos pequenos: util como linea base en estudios sobre compromisos entre especializacion cultural y rendimiento general (por ejemplo, la caida en TurkishMMLU de 0,449 a 0,413).
- Resolucion de problemas matematicos sencillos en turco: con GSM8K-TR en 0,329, puede emplearse en tutoria basica de matematicas en turco, siempre con verificacion humana.

## Benchmarks y rendimiento

Resultados publicados en la model card (mismos scripts y conjuntos de prueba para todos los modelos; CulTURLU-Bench con plantilla de chat y log-probabilidades de la letra de respuesta, 5-shot con cinco ejemplos de desarrollo como turnos previos; el resto con lm-evaluation-harness y token de inicio de secuencia; ARC y HellaSwag con precision normalizada por longitud):

| Benchmark | gemma-4-E2B (base) | gemma-4-E2B-it | CulTURLU-Gemma4-E2B |
| --- | ---: | ---: | ---: |
| CulTURLU-Bench (cultura turca, 1.000 preguntas, 5-shot) | 0,498 | 0,497 | **0,588** |
| TurkishMMLU (5-shot) | 0,421 | **0,449** | 0,413 |
| MMLU-TR (4-shot) | 0,455 | **0,458** | 0,419 |
| Seguimiento de instrucciones (items superados / 60) | – | **57** | 47 |
| GSM8K (5-shot) | 0,232 | **0,537** | 0,529 |
| GSM8K-TR (5-shot) | 0,156 | **0,333** | 0,329 |
| ARC-Challenge (25-shot) | **0,582** | 0,573 | 0,543 |
| ARC-TR (25-shot) | 0,440 | **0,487** | 0,451 |
| HellaSwag (10-shot) | **0,753** | 0,561 | 0,701 |
| HellaSwag-TR (10-shot) | **0,517** | 0,415 | 0,484 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia orientativa por tamano (5,1 mil millones de parametros), en bfloat16 los pesos ocupan aproximadamente 10,2 GB, por lo que se necesitarian del orden de 12 GB o mas de VRAM contando cache de clave-valor y overhead; en cuantizacion de 8 bits rondaria los 5-6 GB y en 4 bits los 3-4 GB. Estas cifras son estimaciones por tamano, no datos publicados por el autor.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, cabria en GPUs de consumo con 12-16 GB o mas (por ejemplo, RTX 3060 de 12 GB, RTX 4070 Ti, RTX 4090) en cuantizacion, y en GPUs de datacenter (A100, H100) sin cuantizar.
- Cabe en GPU de consumo: previsiblemente si, en cuantizacion y con GPUs de 12 GB o superiores; no confirmado por el autor.
- Opciones de despliegue: la model card muestra uso con `transformers` (`AutoTokenizer`, `AutoModelForCausalLM`, `torch_dtype="bfloat16"`, `device_map="auto"`). No se documentan instrucciones para vLLM, llama.cpp, Ollama ni TGI, aunque el tag `endpoints_compatible` del Hub sugiere compatibilidad con endpoints gestionados.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento cultural (CulTURLU-Bench) | Licencia | Disponibilidad |
| --- | ---: | --- | ---: | --- | --- |
| CulTURLU-Gemma4-E2B | 5,10 mil millones | no disponible | 0,588 | other (pendiente de confirmar) | Hugging Face (ytu-ce-cosmos) |
| gemma-4-E2B (base) | no disponible | no disponible | 0,498 | licencia Gemma 4 | Hugging Face (google) |
| gemma-4-E2B-it | no disponible | no disponible | 0,497 | licencia Gemma 4 | Hugging Face (google) |

Frente al modelo base y a la version instruct del mismo modelo, CulTURLU-Gemma4-E2B mejora la prueba cultural en 9 puntos porcentuales, a costa de ligeras perdidas en TurkishMMLU (0,413 frente a 0,449), MMLU-TR (0,419 frente a 0,458) y seguimiento de instrucciones (47 frente a 57 items). No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Puede producir hechos incorrectos; la model card recomienda verificar la informacion importante.
- La evaluacion se ha realizado principalmente con pruebas de opcion multiple, lo que no garantiza el comportamiento en generacion abierta.
- Entrenado con datos generados automaticamente a partir de textos web y respuestas de modelos Gemini, por lo que puede contener errores, informacion incorrecta y sesgos.
- El seguimiento de instrucciones es inferior al del modelo instruct (47 frente a 57 de 60), por lo que no es la mejor opcion para tareas estrictas de seguimiento de instrucciones.
- La licencia figura como "other" y la propia model card marca como pendiente ("TODO") la verificacion de la licencia de Gemma 4; antes de un uso comercial es imprescindible confirmar los terminos aplicables.
- La longitud de contexto no esta documentada; conviene medirla empiricamente antes de desplegar conversaciones largas.
- El soporte multilingue se limita principalmente a turco e ingles; el tag de arabe no esta respaldado por evaluaciones en la model card.
- El repositorio ocupa 10,2 GB, lo que exige espacio en disco y ancho de banda considerables para descarga y despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ytu-ce-cosmos/CulTURLU-Gemma4-E2B
- Dataset CulTURLU-Corpus: https://huggingface.co/datasets/ytu-ce-cosmos/CulTURLU-Corpus
- Dataset CulTURLU-Bench: https://huggingface.co/datasets/ytu-ce-cosmos/CulTURLU-Bench
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- Articulo (arXiv): https://arxiv.org/abs/2612.25428
- Imagen de portada: https://huggingface.co/ytu-ce-cosmos/CulTURLU-Gemma4-E2B/resolve/main/culturlu-cover-v1-1024.jpg
