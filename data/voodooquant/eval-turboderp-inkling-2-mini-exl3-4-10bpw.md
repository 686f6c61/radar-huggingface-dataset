# voodooquant/Eval-turboderp-Inkling-2-Mini-exl3-4.10bpw

## Resumen

Inkling-2-Mini es un modelo multimodal de tipo image-text-to-text desarrollado originalmente por Thinking Machines Lab. Esta ficha concreta, publicada por el usuario voodooquant bajo el identificador `voodooquant/Eval-turboderp-Inkling-2-Mini-exl3-4.10bpw`, no es un modelo nuevo sino una copia de evaluacion de los pesos EXL3 cuantizados a 4.10 bits por peso (sc_4.10bpw) publicados por turboderp. Su proposito es fijar una revision concreta de esos pesos para reproducir comparaciones dentro del registro de experimentos PTQR.

El modelo base cuenta con 7.142.714.704 parametros segun los metadatos de safetensors, lo que lo situa en la categoria de modelos de aproximadamente 7B. La copia se distribuye en dos ficheros safetensors con un tamano total de repositorio de 14,3 GB, coherente con pesos cuantizados a 4.10 bpw mas posibles componentes adicionales. La licencia declarada es Apache 2.0, heredada del modelo original.

La relevancia de esta publicacion es acotada: se trata de un artefacto de evaluacion y no de un lanzamiento de modelo. Resulta util para quien necesite reproducir exactamente los resultados de PTQR sobre esta cuantizacion concreta, pero no aporta mejoras ni cambios respecto a los pesos de turboderp. No se dispone de informacion sobre el contexto, los idiomas o los datos de entrenamiento en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 7.142.714.704 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 4.10 bpw (sc_4.10bpw) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (2 shards) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo en la informacion proporcionada. El tag `inkling2_loop` sugiere una variante de la familia Inkling 2, pero no se detalla si emplea transformer denso, mezcla de expertos, atencion lineal u otro esquema. Tampoco se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

Lo unico documentado es el proceso de cuantizacion: los pesos originales de `turboderp/Inkling-2-Mini-exl3` se han comprimido con el formato EXL3 a 4.10 bits por peso. Esta copia preserva los nombres de fichero y el contenido del checkpoint original, y se publica como rama de evaluacion para el registro PTQR.

## Capacidades

- Generacion de texto conversacional, segun el tag `conversational`.
- Procesamiento de imagen y texto combinados (pipeline `image-text-to-text`), lo que implica capacidad de entrada visual.
- Compatibilidad con endpoints (`endpoints_compatible`), lo que facilita su despliegue mediante la infraestructura de Hugging Face.
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking, audio u otras capacidades especiales: no disponible en la informacion proporcionada.

## Casos de uso

- Reproduccion de experimentos PTQR: esta copia existe precisamente para fijar los pesos EXL3 a 4.10 bpw y poder repetir comparaciones de forma determinista dentro del registro de experimentos del proyecto.
- Evaluacion de cuantizacion: util para medir la perdida de calidad de la cuantizacion EXL3 a 4.10 bpw frente a los pesos originales en tareas de generacion de texto e imagen-texto.
- Despliegue en entornos con VRAM limitada: al tratarse de una cuantizacion de aproximadamente 7B a 4.10 bpw, puede ejecutarse en GPUs de consumo con suficiente memoria, aunque no se dispone de cifras exactas de VRAM en la informacion.
- Prototipado de aplicaciones image-text-to-text: el pipeline declarado permite experimentar con descripcion de imagenes o respuesta a preguntas visuales, siempre que se valide la calidad real del modelo base.
- Integracion via endpoints compatibles: el tag correspondiente sugiere que puede servirse a traves de infraestructura compatible con la API de Hugging Face para pruebas internas.
- Benchmarking comparativo de modelos multimodales de ~7B: sirve como punto de referencia cuantizado en estudios que comparen alternativas de distinto tamano o formato.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia orientativa, un modelo de ~7B a 4.10 bpw ocupa del orden de 3,7 GB solo en pesos, a lo que hay que sumar KV cache y overhead del runtime; no se confirma esta cifra en la informacion.
- GPUs recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: probable por el nivel de cuantizacion, pero no confirmada en la informacion.
- Opciones de despliegue: la libreria declarada es `transformers`; el formato EXL3 requiere runtimes especificos compatibles con dicha cuantizacion. No se detallan soportes para vLLM, llama.cpp, Ollama o TGI en la informacion.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| voodooquant/Eval-turboderp-Inkling-2-Mini-exl3-4.10bpw | 7.142.714.704 | no disponible | EXL3 4.10 bpw | Apache 2.0 | Hugging Face |
| turboderp/Inkling-2-Mini-exl3 | no disponible | no disponible | EXL3 | Apache 2.0 | Hugging Face (modelo base) |
| thinkingmachines/Inkling-2-Mini | no disponible | no disponible | pesos originales | Apache 2.0 | Hugging Face (modelo original) |

No se dispone de datos de rendimiento ni de contexto para establecer una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Es una copia de evaluacion, no un modelo entrenado ni mejorado: cualquier limitacion del modelo original se hereda integramente.
- La cuantizacion a 4.10 bpw puede degradar la calidad respecto a los pesos originales; no se aportan metricas de esa degradacion.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni comportamiento en idiomas distintos del ingles.
- La licencia Apache 2.0 se hereda del modelo original, pero tambien aplica la politica de uso aceptable de Thinking Machines Lab, que puede imponer restricciones adicionales al uso comercial.
- El repositorio registra 0 descargas y 0 likes, por lo que no hay evidencia de validacion por parte de la comunidad.
- No se documentan requisitos de runtime especificos para EXL3, lo que puede complicar el despliegue en herramientas estandar.
- No debe tratarse como una version oficial ni como sustituto del modelo original para produccion.

## Enlaces

- Repositorio de esta copia: https://huggingface.co/voodooquant/Eval-turboderp-Inkling-2-Mini-exl3-4.10bpw
- Modelo base (turboderp): https://huggingface.co/turboderp/Inkling-2-Mini-exl3
- Model card del publicador (revision fijada): https://huggingface.co/turboderp/Inkling-2-Mini-exl3/blob/695fb8e18d3fead8bf87a5db15038fd6da236435/README.md
- Ficheros originales en esa revision: https://huggingface.co/turboderp/Inkling-2-Mini-exl3/tree/695fb8e18d3fead8bf87a5db15038fd6da236435
- Registro de experimentos PTQR: https://github.com/curvedinf/ptqr/tree/main/experiments
- Modelo original (Thinking Machines Lab): https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Politica de uso aceptable: https://thinkingmachines.ai/model-acceptable-use-policy/
