# saikarthikabburi/telugu-44m-base

## Resumen
Telugu 44M (base) es un modelo de lenguaje de tipo Llama entrenado desde cero por saikarthikabburi, con 43,8 millones de parametros, orientado al telugu, el ingles y el telugu romanizado ("Tenglish"). Es un modelo base de continuacion de texto, no un asistente conversacional: no esta alineado para instrucciones ni preguntas-respuestas. Su proposito es servir como pieza didactica de un pipeline completo de entrenamiento (datos, tokenizer, preentrenamiento y conversion a formato Llama) y como punto de partida para ajustes finos en telugu.

El proyecto destaca por la eficiencia del entrenamiento: 26.728 pasos de 32.000 tokens cada uno, completados en 9 horas y 45 minutos sobre una unica GPU de portatil RTX 4050 con 6 GB de VRAM, en precision mixta bfloat16. El contexto es de 1.024 tokens y el tokenizer es un BPE a nivel de byte de 16.384 entradas entrenado especificamente para el proyecto.

Es relevante para quienes investigan modelos de lenguas de bajos recursos, entrenamiento de extremo a extremo en hardware de consumo y pipelines reproducibles sin infraestructura de gran escala. El autor publica el codigo, el pipeline de datos y los registros de entrenamiento, ademas de una variante ajustada con herramientas para preguntas de Panchangam.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM: RMSNorm, RoPE, SwiGLU, atencion con consultas agrupadas (GQA), embeddings atados |
| Parametros totales | 43.790.848 (43,8 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en float16, cargados como float32) |
| Idiomas soportados | Telugu (te), ingles (en), telugu romanizado ("Tenglish") |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | safetensors (float16) |

Detalles arquitectonicos adicionales: 12 capas, dimension del modelo de 512, 8 cabezas de atencion con 4 cabezas clave/valor y dimension de feed-forward de 1.408.

## Arquitectura y entrenamiento
El modelo sigue la arquitectura transformer tipo Llama con 12 capas, dimension 512, 8 cabezas de atencion y 4 cabezas clave/valor (consulta agrupada), feed-forward de 1.408 y embeddings atados. Emplea RMSNorm, RoPE y activaciones SwiGLU. Fue escrito y entrenado en PyTorch plano y posteriormente convertido al formato Llama; segun la model card, el modelo convertido reproduce las mismas elecciones de siguiente token que el original sobre texto retenido. El tokenizer es un BPE a nivel de byte de 16.384 tokens, entrenado para el proyecto sobre telugu, ingles y Tenglish.

Los datos de entrenamiento suman 724 millones de tokens de entrenamiento, leidos durante 876 millones de tokens (20 por parametro) en 26.728 pasos de 32.000 tokens. La composicion es: texto web en telugu (57 %), Wikipedia en telugu (12 %), Wikipedia en ingles simple (14 %), telugu romanizado (13 %) y texto de Panchangam generado por el motor del proyecto (4 %). El optimizador fue AdamW con tasa de aprendizaje pico de 1e-3, calentamiento y decaimiento coseno, en bfloat16. Las perdidas de validacion por fuente publicadas son 3,44 (texto web en telugu), 2,86 (Wikipedia en telugu), 2,61 (Wikipedia en ingles simple), 2,74 (telugu romanizado de Sangraha), 3,18 (telugu romanizado del proyecto) y 0,22 (texto de Panchangam).

## Capacidades

- Continuacion de texto autoregresiva en telugu, ingles y telugu romanizado ("Tenglish").
- Uso correcto de la etiqueta BOS al inicio del texto (el token `<|bos|>`), tal como se entreno.
- Generacion con muestreo (temperatura, top-p) mediante la API estandar de transformers.
- Compatible con text-generation-inference y endpoints compatibles segun las etiquetas del Hub.
- No dispone de ajuste por instrucciones ni de modo conversacional: no responde preguntas.
- No dispone de capacitades de tool calling, agentes, vision ni audio.
- La variante ajustada para preguntas de Panchangam con herramienta existe como modelo separado (saikarthikabburi/telugu-panchangam-44m).

## Casos de uso

- Estudio didactico de un entrenamiento completo: permite reproducir paso a paso el pipeline en el repositorio del autor, desde la tokenizacion hasta la conversion a formato Llama, con una sola GPU de consumo.
- Punto de partida para ajuste fino en telugu: al ser un modelo base pequeño y de licencia abierta, se puede adaptar a tareas concretas (clasificacion, generacion de resumenes breves o completado de frases) con coste minimo de computo.
- Experimentos de investigacion sobre lenguas de bajos recursos: su mezcla de telugu nativo, telugu romanizado e ingles permite estudiar transferencia entre escrituras y dominios con un modelo controlable en tamano.
- Pruebas de pipelines de inferencia ligera: con 43,8 M de parametros y un repo de 0,1 GB, encaja en entornos de pruebas de transformers, text-generation-inference o cuantizacion para validar infraestructura antes de escalar a modelos mayores.
- Generacion de texto de dominio especifico con ajuste adicional: la fuente de Panchangam del entrenamiento (perdida de validacion de 0,22) muestra que pequenos modelos pueden aprender registros muy concretos cuando el corpus es consistente.
- Educacion en procesamiento de lenguas indias: como material de laboratorio para ensenar tokenizacion BPE, atencion con consultas agrupadas y evaluacion por fuente de datos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta perdidas de validacion por fuente:

| Fuente de texto | Perdida (menor es mejor) |
|---|---:|
| Texto web en telugu | 3,44 |
| Wikipedia en telugu | 2,86 |
| Wikipedia en ingles simple | 2,61 |
| Telugu romanizado (Sangraha) | 2,74 |
| Telugu romanizado del proyecto | 3,18 |
| Texto de Panchangam | 0,22 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en float16 (43,8 M de parametros, ~88 MB de pesos); en float32, alrededor de 175 MB mas el estado de la cache KV para 1.024 tokens.
- GPU recomendadas: cualquier GPU moderna es suficiente; el entrenamiento se realizo en una RTX 4050 con 6 GB. Para fines de comparacion, tambien se ejecuta sin problemas en RTX 3060, RTX 4090, A100 o H100.
- Cabe en GPU de consumo muy basicas e inclusa en CPU; el repo completo ocupa 0,1 GB.
- Opciones de despliegue: transformers (Python), text-generation-inference y endpoints compatibles segun las etiquetas del Hub. No se mencionan exports a GGUF, Ollama ni llama.cpp en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Telugu 44M (base) | 43,8 M | 1.024 | te, en (y Tenglish) | CC-BY-SA-4.0 | Hugging Face |
| No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la informacion proporcionada de modelos directamente comparables de la misma categoria y tamano.

## Limitaciones y advertencias

- El modelo es muy pequeno: el texto se mantiene fluido una o dos frases y despues diverge; los hechos que genera suelen ser incorrectos.
- No ha recibido entrenamiento de instrucciones ni de seguridad; el texto web puede provocar contenidos erroneos u ofensivos.
- El contexto maximo es de 1.024 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- El corpus esta dominado por texto web en telugu; otros temas y el ingles estan poco representados.
- La licencia CC-BY-SA-4.0 es de tipo share-alike: las obras derivadas deben distribuirse bajo la misma licencia, lo que condiciona el uso comercial y la integracion en productos propietarios.
- Para tareas de respuesta a preguntas o asistencia hay que usar la variante ajustada, no este modelo base.
- El modelo debe recibir la etiqueta BOS al inicio del texto para un comportamiento correcto.

## Enlaces

- Hugging Face: https://huggingface.co/saikarthikabburi/telugu-44m-base
- Variante ajustada: https://huggingface.co/saikarthikabburi/telugu-panchangam-44m
- Repositorio de codigo, datos y registros: https://github.com/abburisaikarthik/telugu-panchangam-llm
- Dataset AI4Bharat Sangraha: https://huggingface.co/datasets/ai4bharat/sangraha
- Dataset Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset AI4Bharat Aksharantar: https://huggingface.co/datasets/ai4bharat/Aksharantar
- Licencia CC-BY-SA-4.0: https://creativecommons.org/licenses/by-sa/4.0/
