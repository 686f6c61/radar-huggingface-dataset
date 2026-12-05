# WangSenQWQ/Senova-4B-v5

## Resumen

Senova-4B-v5 es un ajuste fino de parametros completos (full-parameter fine-tune) del modelo Qwen/Qwen3.5-4B, publicado por el usuario WangSenQWQ en Hugging Face. El modelo parte de una arquitectura multimodal de tipo image-text-to-text (etiqueta qwen3_5) y se ha especializado para una tarea concreta denominada "Decision Index", un tipo de evaluacion de seleccion entre opciones etiquetadas que el autor describe como "pointwise nothink v2". Se trata, por tanto, de un modelo de nicho orientado a la toma de decisiones puntual sobre opciones, no de un modelo conversacional general.

El checkpoint publicado corresponde al paso 801 de un entrenamiento de tres epocas sobre 6.495.355 ejemplos en cache. El paquete incluye pesos en BF16 safetensors, tokenizer, plantilla de chat y configuracion del procesador, lo que permite su carga directa con la libreria transformers. La licencia es Apache 2.0 y el repositorio ocupa 9,1 GB.

Su relevancia es limitada y muy especifica: sirve como referencia para quien necesite reproducir o evaluar el pipeline de Decision Index 0.3 con el metodo "Read Twice" descrito por el autor, o como ejemplo de fine-tune completo sobre una base Qwen3.5-4B. No debe confundirse con un modelo de proposito general: su entrenamiento esta orientado a puntuar opciones y su uso fuera de ese dominio no esta documentado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (familia qwen3_5) |
| Parametros totales | 4.539.265.536 (4,54 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16 safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen/Qwen3.5-4B, etiquetada en Hugging Face como qwen3_5 y con pipeline image-text-to-text, es decir, un transformer multimodal capaz de procesar imagenes y texto. El autor no detalla en la model card la composicion interna (numero de capas, dimensiones, mecanismo de atencion ni parametros de vision), por lo que esos datos no estan disponibles. Los pesos publicados son de parametros completos, no un adaptador LoRA, con 4.539.265.536 parametros en BF16.

El entrenamiento consistio en tres epocas sobre 6.495.355 ejemplos en cache, dentro de una ejecucion denominada "pointwise nothink v2", y el checkpoint publicado es el paso 801. La tarea de entrenamiento es "Decision Index": el modelo puntua opciones etiquetadas y el paquete de inferencia companion utiliza probabilidades de log-verosimilitud del siguiente token nativo de SGLang sobre etiquetas de opcion unificadas, con el modo thinking desactivado. No se documentan en la informacion disponible detalles sobre RLHF, DPO, composicion del dataset ni innovaciones tecnicas adicionales.

## Capacidades

- Puntuacion de opciones etiquetadas para Decision Index: el modelo emite log-probabilidades del siguiente token sobre etiquetas de opcion unificadas, lo que permite rankear alternativas de forma determinista.
- Inferencia con thinking desactivado: el pipeline companion opera en modo "nothink", coherente con el entrenamiento pointwise nothink v2.
- Procesamiento multimodal image-text-to-text: al heredar la base Qwen3.5-4B, conserva la capacidad de recibir entradas de imagen y texto, aunque el autor no documenta su rendimiento en esa modalidad tras el fine-tune.
- Evaluacion "Read Twice": el paquete de resultados companion registra la evaluacion publica Decision Index 0.3 con este metodo.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el entrenamiento esta orientado a decisiones puntuales.
- Capacidades multilingues: no disponibles; el autor no declara idiomas.

## Casos de uso

- Evaluacion de sistemas de decision con opciones etiquetadas: el modelo puede integrarse en un pipeline SGLang que calcule log-probabilidades sobre etiquetas de opcion y seleccione la mas probable, adecuado porque fue entrenado exactamente para esa tarea pointwise.
- Reproduccion de resultados de Decision Index 0.3: util para investigadores que quieran replicar la evaluacion publicada con el metodo Read Twice usando el paquete de resultados companion.
- Baseline para experimentos de fine-tune completo sobre Qwen3.5-4B: sirve como referencia de un ajuste de parametros completos de 4,54 B con 6,5 M de ejemplos en cache y tres epocas.
- Clasificacion de alternativas en entornos controlados: al puntuar opciones unificadas, puede emplearse para tareas de seleccion multiple donde las etiquetas esten predefinidas y el espacio de respuestas sea cerrado.
- Analisis comparativo de metodos de puntuacion: permite contrastar la aproximacion pointwise nothink frente a otros esquemas de evaluacion sobre la misma base Qwen3.5-4B.
- Prototipado de pipelines multimodales de decision: si se aprovecha la herencia image-text-to-text, puede explorarse la puntuacion de opciones a partir de entradas que combinen imagen y texto, aunque el autor no documenta esta modalidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor menciona una evaluacion publica "Decision Index 0.3" con el metodo Read Twice, pero no se proporcionan las cifras en la model card ni en los metadatos consultados.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 9 GB solo para pesos (4,54 B x 2 bytes), mas overhead de activaciones y cache KV; en la practica, se recomienda al menos 12-16 GB para comodidad.
- Cuantizacion: no se publican pesos GGUF ni cuantizados; para reducir VRAM habria que generarlos a partir de los safetensors BF16.
- GPU recomendadas: A100, H100 o L40S para produccion con SGLang; en consumer, una RTX 4090 (24 GB) o RTX 3090 (24 GB) deberia alojar los pesos BF16 con margen.
- Cabe en GPU consumer: si, en tarjetas con 16-24 GB en BF16; en 8-12 GB requeriria cuantizacion no publicada.
- Opciones de despliegue: el autor indica SGLang como motor de inferencia companion (log-probabilidades nativas del siguiente token); tambien es cargable con transformers. No se documentan vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Senova-4B-v5 | 4,54 B | no disponible | Apache 2.0 | Hugging Face (4 descargas) | Fine-tune para Decision Index |
| Qwen/Qwen3.5-4B | ~4 B | no disponible en la informacion | no disponible en la informacion | Hugging Face | Modelo base multimodal |
| Alternativas de 4 B para seleccion multiple | no disponible | no disponible | no disponible | no disponible | No se dispone de comparadores directos documentados |

No se dispone de datos de rendimiento comparables entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de nicho: entrenado especificamente para Decision Index; su comportamiento fuera de esa tarea no esta documentado ni validado.
- Sin datos de benchmarks publicos: no es posible verificar su calidad frente al modelo base ni frente a alternativas.
- Idiomas no declarados: la model card no especifica cobertura linguistica, lo que impide garantizar un rendimiento multilingue.
- Contexto no documentado: se desconoce la longitud maxima de contexto soportada tras el fine-tune.
- Riesgo de alucinacion: no evaluado; al operar sobre log-probabilidades de etiquetas cerradas, el riesgo se reduce en ese modo, pero no en generacion abierta.
- Sesgos: no documentados por el autor; al derivar de Qwen3.5-4B, podria heredar sesgos de la base, sin que se haya publicado analisis alguno.
- Licencia Apache 2.0: permite uso comercial, pero el autor remite a LICENSE y NOTICE para la atribucion; conviene revisar ambos ficheros antes de desplegar.
- Madurez: solo 4 descargas y 0 likes en el momento de la consulta, sin senales de validacion por parte de la comunidad.
- Dependencia de SGLang: el pipeline de inferencia companion asume log-probabilidades nativas del siguiente token en SGLang con thinking desactivado; otros motores pueden no reproducir los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WangSenQWQ/Senova-4B-v5
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
