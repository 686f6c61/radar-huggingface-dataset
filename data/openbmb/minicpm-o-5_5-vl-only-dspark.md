# openbmb/MiniCPM-o-5_5-VL-only-DSpark

## Resumen

MiniCPM-o-5_5-VL-only-DSpark es un checkpoint borrador (draft) del tipo DSpark, desarrollado por OpenBMB, disenado para emparejarse de forma exacta con el modelo objetivo MiniCPM-o-5.5 y su tokenizador. No es un modelo autonomo: su funcion es acelerar la decodificacion especulativa del modelo objetivo en dominios de texto y vision, quedando explicitamente excluido el modo duplex.

El checkpoint tiene 389.235.457 parametros, 5 capas de borrador, se distribuye en BF16 y propone 15 tokens por pasada de forward. El repo ocupa 0,8 GB y se publica bajo licencia Apache 2.0, lo que facilita su integracion en despliegues comerciales y en entornos de borde (edge-ai) una vez emparejado con el modelo objetivo.

Su relevancia radica en que permite reducir la latencia de generacion en despliegues con vLLM y SGLang-Omni mediante verificacion especulativa, manteniendo la calidad de las respuestas del modelo objetivo, que es quien genera el texto final. La evaluacion publicada mide longitud de aceptacion, no calidad de respuesta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de borrador (draft) para decodificacion especulativa DSpark; 5 capas de borrador; consume estados ocultos de las capas [3, 11, 19, 27, 35] del modelo objetivo |
| Parametros totales | 389.235.457 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens (secuencia maxima de entrenamiento); el despliegue de referencia configura hasta 40.960 tokens en el modelo objetivo |
| Tipos de cuantizacion | no disponible (checkpoint publicado en BF16) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un borrador DSpark de 5 capas que se apoya en los estados ocultos intermedios del modelo objetivo MiniCPM-o-5.5 (capas 3, 11, 19, 27 y 35) para proponer hasta 15 tokens por pasada de forward, que despues son verificados por el modelo objetivo. El checkpoint se distribuye en precision BF16 y requiere el tokenizador y el modelo objetivo correspondientes; no incluye cabecera de modo duplex.

El entrenamiento se realizo sobre respuestas generadas por el propio MiniCPM-o-5.5 a partir de una mezcla de prompts multimodales: 2 millones de secuencias fuente, 6 epocas, longitud maxima de secuencia de 16.384 tokens y optimizador AdamW. La funcion objetivo combina perdida de entropia cruzada (CE), perdida L1 y una perdida de confianza, orientadas a maximizar la tasa de aceptacion de los tokens propuestos.

## Capacidades

- Decodificacion especulativa para generacion de texto y comprension de vision en el modelo objetivo MiniCPM-o-5.5.
- Propuesta de hasta 15 tokens por pasada de forward con verificacion por el modelo objetivo.
- Soporte de modo thinking del modelo objetivo (la evaluacion reporta longitud de aceptacion con y sin thinking).
- Compatibilidad con tool calling y vision understanding heredada del modelo objetivo.
- Soporte de contextos largos (evaluado en LongBench y GraphWalks; despliegue configurado hasta 40.960 tokens).
- Idiomas: ingles y chino.
- Integracion con vLLM (metodo `dspark`) y SGLang-Omni (`speculative_algorithm DSPARK`).
- Excluido el modo duplex: solo texto y vision.

## Casos de uso

- Servicio de atencion al cliente multimodal: el borrador acelera la generacion sobre el modelo objetivo en conversaciones con imagenes adjuntas, manteniendo la verificacion exacta de cada token propuesto por el modelo objetivo.
- Asistente de analisis de documentos con OCR: en tareas como OCRBench, la longitud de aceptacion (4,86 sin thinking, 6,07 con thinking) permite servir respuestas sobre capturas y PDFs con menor latencia que la decodificacion autorregresiva pura.
- Razonamiento visual en produccion: para consultas sobre graficos y figuras (CharXiv, MMMU, MathVista), el borrador reduce el numero de pasos de verificacion necesarios por respuesta.
- Generacion de codigo asistida: con HumanEval, la aceptacion media alcanza 8,18 tokens sin thinking, adecuada para autocompletado en IDE con verificacion del modelo objetivo.
- Despliegue en borde (edge-ai): el checkpoint de 0,8 GB en BF16 puede ejecutarse junto al modelo objetivo en infraestructura limitada, reduciendo el coste por token generado.
- Procesamiento de contextos largos: en tareas de resumen o QA sobre documentos extensos (LongBench, GraphWalks), el borrador disminuye la latencia de generacion con hasta 40.960 tokens configurados en el servidor.
- Evaluacion de infraestructura de inferencia: util para medir el impacto de la verificacion adaptativa y el tamano de bloque (15 tokens) en vLLM y SGLang-Omni antes de escalar a produccion.

## Benchmarks y rendimiento

La model card publica longitud de aceptacion (tokens de finalizacion totales divididos entre pasos de verificacion especulativa), con terminacion EOS natural y `max_new_tokens=8192`. No se publican metricas de calidad de respuesta.

| Dominio | Benchmark | Aceptacion sin thinking | Aceptacion con thinking |
|---|---|---|---|
| Vision | MMMU | 4,82 | 4,81 |
| Vision | MathVista | 5,77 | 5,64 |
| Vision | CharXiv reasoning | 5,41 | 5,29 |
| Vision | OCRBench | 4,86 | 6,07 |
| Vision | MM-Arena | 9,78 | 5,70 |
| Texto | Arena | 4,18 | 4,90 |
| Texto | HumanEval | 8,18 | 5,12 |
| Contexto largo | LongBench | 5,05 | 3,70 |
| Contexto largo | GraphWalks | 5,16 | 5,01 |

## Requisitos de hardware

- VRAM del checkpoint: 0,8 GB en BF16 (389 millones de parametros); debe sumarse la memoria del modelo objetivo MiniCPM-o-5.5, no disponible en la informacion proporcionada.
- GPU recomendadas: no disponibles en la informacion; la configuracion de vLLM de referencia usa `--tensor-parallel-size 2`, lo que implica al menos dos GPU para el despliegue mostrado.
- Ejecucion en GPU de consumo: el checkpoint por si solo cabe en cualquier GPU consumer moderna, pero el despliegue completo depende del modelo objetivo y de su presupuesto de memoria.
- Opciones de despliegue: vLLM (`--speculative-config '{"method":"dspark",...}'`) y SGLang-Omni (`--thinker.engine.speculative_algorithm DSPARK`). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican cifras absolutas; la model card advierte de que las aceleraciones dependen de hardware, carga de trabajo y configuracion del servidor.

## Comparativa con modelos similares

No se han publicado modelos comparables en la informacion disponible. La model card solo referencia el modelo objetivo MiniCPM-o-5.5; no se listan otros borradores especulativos ni alternativas de la misma categoria.

## Limitaciones y advertencias

- Requiere obligatoriamente el modelo objetivo MiniCPM-o-5.5 y su tokenizador; no funciona de forma autonoma.
- No soporta modo duplex: solo texto y vision.
- Las metricas publicadas miden longitud de aceptacion y no la calidad de las respuestas.
- Las aceleraciones reportadas dependen del hardware, la carga de trabajo y la configuracion de servicio.
- El modelo puede producir contenido inexacto, sesgado u ofensivo; los prompts manipulados pueden generar salidas no previstas.
- Las respuestas sobre salud, finanzas o derecho no deben considerarse asesoramiento profesional.
- Distribucion "AS IS", sin garantias; los usuarios son responsables del uso legal y etico y del etiquetado de contenido generado por IA cuando proceda.
- Licencia Apache 2.0: permite uso comercial con atribucion y cumplimiento de sus terminos.
- Cobertura linguistica limitada a ingles y chino.

## Enlaces

- Hugging Face: https://huggingface.co/openbmb/MiniCPM-o-5_5-VL-only-DSpark
- Modelo objetivo: https://huggingface.co/openbmb/MiniCPM-o-5_5
- Paper DSpark: https://arxiv.org/abs/2607.05147
