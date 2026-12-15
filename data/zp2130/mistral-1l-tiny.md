# zp2130/mistral-1L-tiny

## Resumen

mistral-1L-tiny es un modelo de lenguaje causal extremadamente pequeno (35,1 millones de parametros) desarrollado por el usuario zp2130. Se trata de una reproduccion a escala minima de la arquitectura Mistral, con una sola capa, un tamano de capa oculta de 512 y una capa MLP intermedia de 1024. El modelo se inspira en el GPT-Neo de una capa y 21 millones de parametros descrito en el articulo de TinyStories (arXiv:2305.07759) y se ha entrenado exclusivamente sobre el conjunto de datos roneneldan/TinyStories.

El proposito declarado no es la produccion, sino el analisis de dinamicas de caracteristicas y emergencia en modelos de lenguaje reales. El autor busco obtener checkpoints de alta frecuencia durante el entrenamiento para estudiar como surgen capacidades linguisticas en redes de muy baja profundidad y tamano. Con 35,1 millones de parametros y una sola capa, el modelo es capaz de generar texto en ingles "bastante consistente" segun la model card, lo que lo convierte en una pieza de investigacion util para estudiar fenomenos de aprendizaje a escala reducida.

Su relevancia actual radica en que permite reproducir experimentos de interpretabilidad y emergencia con un coste computacional minimo (aproximadamente dos horas en una sola H100), y en que sigue la estela de la linea de trabajo TinyStories, que demuestra que modelos muy pequenos pueden aprender gramatica y coherencia basica cuando se entrenan con datos sinteticos simplificados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo Mistral, 1 capa |
| Parametros totales | 35.128.832 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; sin versiones GGUF publicadas) |
| Idiomas soportados | ingles (segun la model card, generacion de texto en ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano de capa oculta | 512 |
| Tamano MLP intermedio | 1024 |
| Numero de capas | 1 |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer decoder-only de una sola capa con estilo Mistral, con un tamano de capa oculta de 512 y una capa MLP intermedia de 1024, lo que da un total de 35,1 millones de parametros. No es un modelo MoE ni hibrido; se trata de un transformer denso convencional. El autor indica que se inspira en el GPT-Neo de una capa y 21 millones de parametros del articulo TinyStories, y que el objetivo era reproducir resultados para obtener checkpoints de alta frecuencia con fines de analisis.

El entrenamiento se realizo sobre el conjunto roneneldan/TinyStories durante 90.171 pasos, lo que corresponde a aproximadamente dos horas en una unica GPU H100. Los hiperparametros fueron: tasa de aprendizaje 0,0006, tamano de lote de entrenamiento 64, tamano de lote de evaluacion 8, semilla 42, optimizador Adam con betas (0,9, 0,999) y epsilon 1e-08, planificador de tasa de aprendizaje coseno y 3,0 epocas. Las versiones de framework fueron Transformers 4.38.1, PyTorch 2.2.0+cu121, Datasets 2.17.1 y Tokenizers 0.15.2. No se menciona el uso de RLHF, DPO ni tecnicas de alineacion adicionales.

## Capacidades

- Generacion de texto en ingles con coherencia basica, segun la model card ("quite consistent English text generation").
- Modelado de lenguaje causal (Causal Language Modeling), tarea principal para la que fue entrenado.
- Aprendizaje de estructuras gramaticales y narrativas simples gracias al dataset TinyStories.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingue; el entrenamiento se limita a un dataset en ingles.
- No se documentan capacidades especiales como modo de pensamiento, vision o audio.
- Utilidad principal como objeto de estudio para analisis de dinamicas de caracteristicas y emergencia.

## Casos de uso

- Investigacion sobre emergencia de capacidades: el modelo permite estudiar como surgen habilidades linguisticas basicas en una red de una sola capa y 35 millones de parametros, sirviendo de banco de pruebas controlado para hipotesis sobre scaling y profundidad.
- Analisis de interpretabilidad: al ser un modelo diminuto con checkpoints de alta frecuencia, se puede aplicar tecnicas de probing, analisis de activaciones o atribucion de caracteristicas sin el coste de modelos grandes.
- Reproduccion de experimentos de TinyStories: investigadores que quieran replicar los hallazgos del articulo arXiv:2305.07759 pueden usar este modelo como punto de partida con una arquitectura Mistral en lugar de GPT-Neo.
- Educacion y docencia: su tamano reducido (0,2 GB de repo) permite ejecutarlo en portatiles o incluso en CPU para demostraciones practicas de generacion de texto y de como funciona un transformer.
- Generacion de micro-relatos sinteticos: el modelo puede producir historias cortas y simples en ingles, utiles como datos sinteticos para tareas de juguete o para aumentar datasets de entrenamiento de modelos mas pequenos.
- Validacion de pipelines de entrenamiento: por su rapidez de entrenamiento (unas dos horas en H100) y su bajo coste, sirve para probar configuraciones de hiperparametros, tokenizadores o tecnicas de evaluacion antes de escalar a modelos mayores.
- Estudio de sesgos y artefactos en modelos pequenos: permite analizar que tipo de sesgos y patrones linguisticos aparecen cuando el entrenamiento se limita a un corpus sintetico y simplificado.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card:

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Causal Language Modeling (text-generation) | roneneldan/TinyStories | Accuracy | 0,5792 |
| Evaluacion (conjunto de evaluacion) | roneneldan/TinyStories | Loss | 1,6868 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los valores anteriores corresponden al conjunto de evaluacion de TinyStories y no son comparables directamente con benchmarks estandar de modelos de proposito general.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 35,1 millones de parametros, por lo que en fp32 ocupa aproximadamente 140 MB y en fp16 unos 70 MB. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU moderna es suficiente; el entrenamiento se realizo en una H100, pero la inferencia funciona en RTX 3060, RTX 4090, A100, H100 o incluso en CPU.
- Cabe en GPU consumer: si, en practicamente todas las GPU consumer actuales e incluso en GPUs integradas.
- Opciones de despliegue: al estar en formato safetensors y usar arquitectura Mistral, es compatible con Transformers; no se han publicado versiones GGUF para llama.cpp ni Ollama, aunque podrian generarse a partir de los pesos. vLLM y TGI son tecnicamente compatibles con arquitecturas Mistral, aunque para un modelo de este tamano el overhead de estos servidores no aporta ventajas.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Dado el tamano, la latencia seria del orden de milisegundos por token en GPU consumer.

## Comparativa con modelos similares

| Modelo | Parametros | Capas | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| mistral-1L-tiny | 35,1 M | 1 | no disponible | TinyStories | no disponible | Hugging Face (zp2130) |
| GPT-Neo 1L (TinyStories paper) | 21 M | 1 | no disponible | TinyStories | no disponible | Referencia en arXiv:2305.07759 |
| Modelos TinyStories tipicos | 1-33 M | 1-8 | no disponible | TinyStories | variable | Hugging Face (varios autores) |

La comparativa se limita a modelos de la misma familia de investigacion (TinyStories) porque no se dispone de datos de benchmarks estandar para comparar con modelos de proposito general. El modelo de referencia del articulo TinyStories (GPT-Neo de una capa y 21 millones de parametros) es el comparable mas directo; mistral-1L-tiny lo supera en numero de parametros (35,1 M frente a 21 M) y emplea arquitectura Mistral en lugar de GPT-Neo.

## Limitaciones y advertencias

- El modelo esta entrenado exclusivamente con TinyStories, un corpus sintetico de historias infantiles en ingles; su vocabulario y dominio son muy limitados y no es adecuado para tareas generales.
- Riesgo alto de alucinacion y de generar texto incoherente fuera del dominio de TinyStories.
- No se documenta la longitud de contexto soportada, lo que dificulta planificar su uso en produccion.
- No se documenta la licencia; se debe contactar con el autor antes de cualquier uso comercial o redistribucion.
- El modelo no ha pasado por procesos de alineacion (RLHF, DPO) ni de filtrado de seguridad; puede generar contenido inapropiado si se le induce.
- Su proposito declarado es la investigacion sobre dinamicas de caracteristicas, no el despliegue en produccion.
- No se han publicado versiones cuantizadas (GGUF, AWQ, GPTQ) ni pipelines de despliegue optimizados.
- El model-index marca el resultado de accuracy como "verified: false", por lo que los numeros no han sido verificados de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zp2130/mistral-1L-tiny
- Articulo TinyStories: https://arxiv.org/abs/2305.07759
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
