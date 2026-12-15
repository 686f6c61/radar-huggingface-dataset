# ytu-ce-cosmos/CulTURLU-Gemma3-4B

## Resumen

CulTURLU-Gemma3-4B es un ajuste fino de google/gemma-3-4b-it desarrollado por el grupo ytu-ce-cosmos, orientado a reforzar el conocimiento de la cultura turca sin degradar las capacidades generales del modelo base. Forma parte del proyecto CulTURLU: Learning Turkish Culture, Keeping General Skills, y esta pensado para ejecutarse en hardware local dada su escala de 4.300 millones de parametros.

El modelo emplea una receta en tres fases: entrenamiento continuado y ajuste supervisado (CPT+SFT) con aproximadamente 17.000 millones de tokens ponderados hacia contenido cultural, destilacion on-policy en matematicas desde Gemma 3 12B durante 19 rondas, y una fusion esferica (SLERP) con el modelo base original (t = 0.5). El resultado es un modelo conversacional bilingue (turco e ingles) que mejora de forma notable en pruebas de cultura turca (0,653 frente a 0,528 del base en CulTURLU-Bench) manteniendo un rendimiento muy cercano en tareas generales.

Su relevancia radica en que demuestra que es posible especializar un modelo pequeno en un dominio cultural concreto sin sacrificar competencias generales, y que el resultado cabe en GPUs de consumo. La arquitectura subyacente es la de Gemma 3 4B, multimodal (image-text-to-text) y con soporte de plantilla de chat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 3 4B, multimodal image-text-to-text) |
| Parametros totales | 4.300.079.472 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/otras no indicadas) |
| Idiomas soportados | turco (tr), ingles (en) |
| Licencia | Gemma Terms of Use (ai.google.dev/gemma/terms) |
| Formato de pesos | safetensors |
| Tamano del repo | 8,6 GB |
| Modelo base | google/gemma-3-4b-it |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-3-4b-it, un transformer de 4.300 millones de parametros con capacidad multimodal de entrada (image-text-to-text) y plantilla de chat. Sobre esa base se aplica una receta de tres etapas documentada en la model card: primero CPT+SFT con una mezcla ponderada hacia cultura turca de aproximadamente 17.000 millones de tokens, usando el CulTURLU-Corpus (datos de cultura turca verificados y con fuentes) combinado con datos generales en turco e ingles; despues destilacion on-policy en matematicas desde Gemma 3 12B en 19 rondas; y finalmente una fusion esferica SLERP con el modelo base original con parametro t = 0.5.

La innovacion tecnica destacable es el equilibrio entre especializacion cultural y retencion de habilidades generales: la fusion SLERP con el base actua como regularizador para no perder capacidades fuera del dominio, mientras que la destilacion en matematicas compensa la posible degradacion en razonamiento numerico. No se especifican detalles sobre atencion lineal, decodificacion especulativa ni otros mecanismos de eficiencia mas alla de los propios de Gemma 3.

## Capacidades

- Generacion de texto conversacional en turco e ingles con plantilla de chat.
- Conocimiento reforzado de cultura turca (historia, tradiciones, personajes, geografia, etc.), con mejora medida de +0,125 en CulTURLU-Bench respecto al base.
- Razonamiento general y respuesta a preguntas de conocimiento (MMLU-TR, TurkishMMLU).
- Matematicas y resolucion de problemas aritmeticos (GSM8K, GSM8K-TR), con rendimiento casi identico al base.
- Seguimiento de instrucciones (58/60 items frente a 55/60 del base).
- Capacidad multimodal de entrada heredada del base (image-text-to-text), aunque no se detallan evaluaciones de vision en la informacion disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo de razonamiento extendido (thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente en turco: el modelo puede gestionar conversaciones multi-turno con plantilla de chat y conocimiento cultural local, lo que permite respuestas contextualizadas sobre productos, tradiciones o servicios en Turquia sin requerir un modelo de mayor tamano.
- Asistentes educativos sobre cultura turca: ideal para aplicaciones de aprendizaje de historia, literatura o geografia de Turquia, aprovechando la mejora de 0,653 en CulTURLU-Bench frente al 0,528 del base.
- Generacion de contenido editorial en turco: redaccion de articulos, fichas o resumenes con matices culturales, ejecutable en hardware local para reducir costes de inferencia en la nube.
- Chatbots bilingues turco-ingles para soporte tecnico o comercial: el modelo mantiene competencias generales en ambos idiomas, lo que permite atender usuarios en las dos lenguas con un unico despliegue.
- Prototipado rapido en equipos con GPUs de consumo: al ser un modelo de 4.300 millones de parametros, cabe en tarjetas como RTX 4090 o incluso inferiores con cuantizacion, facilitando iteracion local sin depender de APIs.
- Evaluacion comparativa de tecnicas de especializacion: util como referencia para investigadores que estudian CPT+SFT, destilacion on-policy y fusion SLERP en modelos pequenos.
- Tareas de razonamiento matematico basico en turco: con GSM8K-TR en 0,498, es adecuado para asistentes de deberes o calculo cotidiano, aunque no para matematicas avanzadas.

## Benchmarks y rendimiento

Los resultados publicados en la model card comparan el modelo con su base google/gemma-3-4b-it usando los mismos scripts y conjuntos de prueba. La prueba de cultura (CulTURLU-Bench) usa plantilla de chat y log-probabilidades de la letra de respuesta, con cinco ejemplos de un conjunto de desarrollo separado como turnos previos. El resto usa lm-evaluation-harness con token de inicio de secuencia; ARC y HellaSwag reportan precision normalizada por longitud.

| Benchmark | gemma-3-4b-it | CulTURLU-Gemma3-4B |
|---|---:|---:|
| CulTURLU-Bench (cultura turca, 1.000 preguntas, 5-shot) | 0,528 | **0,653** |
| TurkishMMLU (5-shot) | 0,432 | **0,446** |
| MMLU-TR (4-shot) | 0,475 | **0,482** |
| Seguimiento de instrucciones (items superados / 60) | 55 | **58** |
| GSM8K (5-shot) | **0,759** | 0,750 |
| GSM8K-TR (5-shot) | **0,510** | 0,498 |
| ARC-Challenge (25-shot) | **0,608** | 0,590 |
| ARC-TR (25-shot) | **0,494** | 0,468 |
| HellaSwag (10-shot) | 0,756 | **0,764** |
| HellaSwag-TR (10-shot) | 0,492 | **0,520** |

El patron es claro: mejoras notables en conocimiento cultural, MMLU en turco, seguimiento de instrucciones y HellaSwag (especialmente en turco), con ligeras perdidas en matematicas y ARC, coherentes con la especializacion y la fusion con el base.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 8,6 GB solo de pesos, mas overhead de activaciones y KV cache; en la practica se recomienda al menos 12-16 GB para contexto moderado.
- En cuantizacion de 8 bits: aproximadamente 4,3-5 GB de pesos, viable en GPUs de 8 GB.
- En cuantizacion de 4 bits (si se genera GGUF/AWQ, no publicado en la info): aproximadamente 2,5-3 GB, viable en GPUs de 6-8 GB.
- GPUs recomendadas: NVIDIA A100 40/80 GB, H100 para despliegue en produccion con alto throughput; RTX 4090 (24 GB) para desarrollo e inferencia local sin cuantizar; RTX 3090 (24 GB) equivalente; RTX 4080/4070 Ti (16 GB) viable en bfloat16 con contexto limitado; RTX 3060 (12 GB) viable con cuantizacion 8 bits.
- Cabe en GPU de consumo: si, en RTX 4090, 3090, 4080 y, con cuantizacion, en 3060/4060.
- Opciones de despliegue: transformers (ejemplo oficial en la model card), text-generation-inference (tag endpoints_compatible), vLLM, llama.cpp/Ollama si se generan pesos GGUF (no publicados), y cualquier runtime compatible con safetensors.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento cultural (CulTURLU-Bench) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| CulTURLU-Gemma3-4B | 4,3B | no disponible | 0,653 | Gemma Terms of Use | Hugging Face (ytu-ce-cosmos) |
| google/gemma-3-4b-it | 4,3B | no disponible | 0,528 | Gemma Terms of Use | Hugging Face (google) |
| Gemma 3 12B (referencia de destilacion) | 12B | no disponible | no disponible | Gemma Terms of Use | Hugging Face (google) |

La comparativa directa con el base muestra la ganancia de especializacion cultural (+0,125 en CulTURLU-Bench, +0,014 en TurkishMMLU, +0,028 en HellaSwag-TR) con perdidas minimas en tareas generales. No se dispone de datos comparativos frente a otros modelos turcos especializados en la informacion proporcionada.

## Limitaciones y advertencias

- Puede producir hechos incorrectos; se recomienda verificar informacion importante en produccion.
- La evaluacion se realizo principalmente con pruebas de opcion multiple, lo que no garantiza el mismo rendimiento en generacion abierta o tareas conversacionales complejas.
- Entrenado con datos generados automaticamente a partir de textos web y respuestas de modelos Gemini, por lo que puede heredar errores, informacion incorrecta y sesgos de esas fuentes.
- Sesgos conocidos: no disponibles en la informacion proporcionada, aunque la model card advierte de posibles sesgos derivados de los datos.
- Cobertura linguistica limitada a turco e ingles; no se garantiza rendimiento en otros idiomas.
- Longitud de contexto no especificada en la informacion disponible; conviene consultar la ficha de Gemma 3 4B para planificar despliegues con contextos largos.
- Restricciones de licencia: Gemma Terms of Use, que imponen condiciones de uso (incluidas obligaciones de atribucion y restricciones de uso prohibido) que deben revisarse antes de uso comercial.
- El modelo conserva la capacidad multimodal de entrada del base, pero no se han publicado evaluaciones especificas de vision, por lo que su rendimiento en tareas de imagen no esta verificado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema y soporte comunitario limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ytu-ce-cosmos/CulTURLU-Gemma3-4B
- Dataset CulTURLU-Corpus: https://huggingface.co/datasets/ytu-ce-cosmos/CulTURLU-Corpus
- Dataset CulTURLU-Bench: https://huggingface.co/datasets/ytu-ce-cosmos/CulTURLU-Bench
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Terminos de licencia Gemma: https://ai.google.dev/gemma/terms
- Cita: Kesgin, H. Toprak y Amasyali, M. Fatih (2026), "CulTURLU: Learning Turkish Culture, Keeping General Skills" (articulo citado en la model card; no se proporciona URL directa)
