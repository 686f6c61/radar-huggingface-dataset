# Peterdgd/Triangulum

## Resumen

Triangulum es un modelo de lenguaje de tipo transformer decoder-only publicado en Hugging Face por el usuario Peterdgd bajo licencia Apache 2.0. Con 134.515.008 parametros (aproximadamente 134,5 millones), se situa en la categoria de modelos pequenos, en la linea de arquitecturas como GPT-2 small, distilgpt2 o los modelos Llama de menor escala. El tag `llama` en los metadatos sugiere que la arquitectura subyacente sigue el diseno de Llama, aunque la model card no aporta confirmacion explicita sobre la configuracion interna (numero de capas, dimension oculta, cabezas de atencion).

El modelo se presenta como un fine-tune de si mismo (`base_model: Peterdgd/Triangulum`), un artefacto habitual cuando se entrena con `Trainer` y se autodeclara el mismo repositorio como base. La model card esta generada automaticamente por la libreria `transformers` y no incluye descripcion del proposito, datos de entrenamiento ni resultados de evaluacion. El `model-index` esta vacio (`results: []`), por lo que no hay benchmarks publicados.

Su relevancia actual es limitada pero practica: se trata de un modelo ligero, con pesos en safetensors y compatible con `text-generation-inference` y `endpoints_compatible`, lo que permite desplegarlo en hardware modesto para tareas de generacion de texto conversacional. Resulta util como punto de partida para experimentacion, fine-tuning adicional o prototipado rapido, no como modelo de proposito general de alta calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (tag `llama`; configuracion interna no disponible) |
| Parametros totales | 134.515.008 (aprox. 134,5 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion a GGUF/INT8 posible via herramientas externas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La informacion disponible solo permite confirmar que se trata de un modelo transformer de tipo decoder-only etiquetado como `llama` y entrenado con la libreria `transformers` (version 5.24.0) sobre PyTorch 2.14.1+cu130. El numero de parametros (134,5 M) y el tamano del repositorio (2,4 GB) son coherentes con un modelo pequeno en precision fp32 o con un checkpoint que incluye estados del optimizador; en fp16 el peso puro rondaria los 270 MB.

Los hiperparametros de entrenamiento declarados en la model card son: learning rate 1,5e-4, batch size de entrenamiento 4, batch size de evaluacion 8, semilla 42, optimizador AdamW con betas (0,9; 0,999) y epsilon 1e-8, scheduler lineal y 5 epocas. No se especifica el dataset (`None dataset`), el numero de tokens, la composicion de los datos ni si hubo fases de RLHF, DPO o instruccion tuning. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa, atencion lineal o modos de razonamiento. La ausencia de estos datos impide evaluar la calidad o el sesgo del entrenamiento.

## Capacidades

- Generacion de texto autoregresiva en modo conversacional (pipeline `text-generation`).
- Compatibilidad con `text-generation-inference` (TGI) y con endpoints compatibles, segun los tags del repositorio.
- Fine-tuning adicional mediante `transformers` y `Trainer`, ya que el modelo se genero con esa libreria.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (no se declaran idiomas).
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Prototipado rapido de chatbots: al ser un modelo de 134 M de parametros, se puede cargar en una GPU consumer o incluso en CPU para validar pipelines conversacionales antes de migrar a modelos mayores.
- Fine-tuning especifico de dominio: su tamano reducido permite reentrenarlo con `Trainer` sobre datasets pequenos (soporte tecnico, clasificacion de tickets, respuestas FAQ) en horas y con hardware modesto.
- Generacion de texto en entornos con recursos limitados: despliegue en dispositivos edge o contenedores sin GPU dedicada, donde un modelo de 134 M en fp16 ocupa aproximadamente 270 MB de memoria.
- Educacion e investigacion: util como caso de estudio para analizar el comportamiento de modelos pequenos entrenados con hiperparametros concretos (lr 1,5e-4, 5 epocas) y comparar con arquitecturas similares.
- Pruebas de integracion con TGI: al ser compatible con `text-generation-inference`, sirve para validar infraestructura de serving y pipelines de despliegue antes de usar modelos de produccion.
- Generacion de borradores y autocompletado: para tareas de baja exigencia como sugerencias de texto corto, resumenes preliminares o generacion de variaciones, donde la latencia prima sobre la calidad.
- Base para decodificacion especulativa: por su tamano, podria actuar como modelo draft en tecnicas de speculative decoding junto a un modelo mayor, aunque esta capacidad no esta documentada por el autor.

## Benchmarks y rendimiento

El `model-index` de la model card declara `results: []`, es decir, no se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 270 MB en fp16 y unos 540 MB en fp32 para los pesos; el repositorio ocupa 2,4 GB, probablemente por incluir estados adicionales del entrenamiento.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (GTX 1050 Ti, RTX 3050, T4). En A100 o H100 el modelo queda sobredimensionado en capacidad y solo tendria sentido para serving de alto throughput.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna e incluso en iGPU con memoria compartida.
- Opciones de despliegue: `transformers` (pipeline `text-generation`), `text-generation-inference` (TGI), y conversion a GGUF para llama.cpp u Ollama mediante herramientas externas (no se proporcionan pesos GGUF en el repositorio).
- Latencia y throughput estimados: no disponibles; al ser un modelo de 134 M, se espera latencia de decenas de milisegundos por token en GPU consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Triangulum | 134,5 M | no disponible | Apache 2.0 | Hugging Face | Sin benchmarks ni model card completa |
| GPT-2 small | 124 M | 1024 tokens | MIT | Hugging Face | Referencia clasica de modelos pequenos |
| distilgpt2 | 82 M | 1024 tokens | Apache 2.0 | Hugging Face | Version destilada de GPT-2 |
| TinyLlama-1.1B | 1,1 B | 2048 tokens | Apache 2.0 | Hugging Face | Mayor escala, con benchmarks publicados |

La comparacion con GPT-2 small y distilgpt2 es la mas directa por orden de magnitud. Frente a ellos, Triangulum no aporta datos de evaluacion que permitan establecer una ventaja objetiva; su interes radica en la licencia permisiva y en la facilidad de reentrenamiento. TinyLlama-1.1B, aunque ocho veces mayor, ofrece contexto y evaluaciones documentadas que lo hacen preferible para uso en produccion.

## Limitaciones y advertencias

- Model card generada automaticamente: no hay descripcion del proposito, los datos de entrenamiento ni las limitaciones previstas por el autor.
- Ausencia total de benchmarks: no es posible verificar la calidad de las respuestas ni comparar con alternativas de forma objetiva.
- Riesgo elevado de alucinacion: los modelos de 134 M tienen capacidad limitada para mantener coherencia factual en generaciones largas.
- Idiomas no declarados: no se puede garantizar un rendimiento aceptable en castellano ni en ningun otro idioma concreto.
- Longitud de contexto desconocida: no se puede planificar su uso en conversaciones multi-turno largas sin verificar la configuracion del tokenizador y del modelo.
- Dataset de entrenamiento no especificado (`None dataset`): imposible evaluar sesgos, contaminacion de datos o cobertura tematica.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la falta de documentacion sobre el origen de los datos de entrenamiento traslada al usuario la responsabilidad de verificar el cumplimiento normativo.
- No apto para produccion sin evaluacion previa: la ausencia de benchmarks y de model card completa desaconseja su uso directo en sistemas criticos.

## Enlaces

- Hugging Face: https://huggingface.co/Peterdgd/Triangulum
- Repositorio base declarado: https://huggingface.co/Peterdgd/Triangulum
- Libreria transformers: https://github.com/huggingface/transformers
- Text generation inference: https://github.com/huggingface/text-generation-inference
