# ProjectEuphoria/Euphoria-9B

## Resumen

Euphoria-9B es un modelo de lenguaje de 9.409.813.744 parametros desarrollado por ProjectEuphoria, una iniciativa independiente y no comercial centrada en la generacion de texto creativo. El modelo parte de la arquitectura Qwen3.5 y se ha construido en dos fases: un preentrenamiento continuado sobre 70 millones de articulos del corpus Euphoria-Writing-Pretrain-Corpus-70M y un ajuste posterior mediante aprendizaje por refuerzo guiado por rubricas sobre 15.000 prompts unicos repartidos en 14 tareas de escritura.

Su relevancia radica en el enfoque metodologico: en lugar de un RLHF generico, utiliza recompensas derivadas de 15-20 criterios ponderados por prompt (requisitos binarios de idioma, longitud y punto de vista, y calidad de escritura en escala 0-4 que cubre coherencia narrativa, motivacion de personajes y ritmo). El autor declara un enfasis explicito en la generacion de contenido NSFW, lo que lo situa en un nicho poco cubierto por los modelos comerciales.

El modelo se distribuye en formato safetensors con un tamano de repositorio de 18,8 GB, lo que corresponde a pesos en precision de 16 bits. No se han publicado datos sobre licencia, idiomas soportados ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basada en Qwen3.5 (detalles de capas y atencion no disponibles) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo solo distribuye safetensors; no se publican GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | ProjectEuphoria/Euphoria-9B-Base |
| Tamano del repositorio | 18,8 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La arquitectura es una transformer derivada de Qwen3.5, segun indica la model card. No se especifican el numero de capas, la dimension oculta, el mecanismo de atencion ni la ventana de contexto. El modelo tiene 9.409.813.744 parametros, lo que a 16 bits por parametro justifica el tamano de 18,8 GB del repositorio.

El entrenamiento se divide en dos etapas documentadas. Primero, un preentrenamiento continuado con prediccion del siguiente token sobre 70 millones de articulos del corpus Euphoria-Writing-Pretrain-Corpus-70M, optimizado con el optimizador Muon, con calentamiento de la tasa de aprendizaje seguido de decaimiento coseno. La model card incluye curvas de perdida de preentrenamiento para las variantes de 9B y 27B. Segundo, un aprendizaje por refuerzo guiado por rubricas sobre Euphoria-Writing-RL-15k, un conjunto de 15.000 prompts unicos en 14 tareas de escritura, cada uno con 15-20 criterios ponderados que actuan como recompensa: requisitos binarios (idioma, longitud, punto de vista) y calidad de escritura en escala 0-4 (coherencia narrativa, motivacion de personajes, ritmo). La model card muestra la curva de recompensa de RL hasta el paso 306 para la variante de 9B. No se menciona el uso de DPO, decodificacion especulativa ni tecnicas de atencion lineal.

## Capacidades

- Generacion de texto creativo: narrativa, ficcion y escritura de historias, con enfasis declarado en contenido NSFW.
- Razonamiento de escritura: el ajuste por rubricas entrena la coherencia narrativa, la motivacion de personajes y el ritmo.
- Conversacion multi-turno: la etiqueta `conversational` figura en los metadatos del Hub.
- Control de requisitos de generacion: idioma, longitud y punto de vista, segun los criterios binarios del dataset de RL.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (los idiomas no se documentan).
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Generacion de ficcion interactiva: el modelo puede continuar historias ramificadas manteniendo coherencia narrativa y motivacion de personajes, gracias al ajuste por rubricas que premia explicitamente esos criterios.
- Escritura creativa asistida en produccion editorial: util como generador de borradores de relatos o capitulos con restricciones de longitud y punto de vista configurables mediante prompts.
- Investigacion sobre alineacion y recompensas: el pipeline de RL guiado por rubricas y sus curvas de recompensa lo convierten en un caso de estudio reproducible para estudiar como los criterios de evaluacion moldean el estilo generado.
- Generacion de contenido para adultos: es el caso de uso declarado por el autor; el modelo se ha entrenado con enfasis en NSFW, un nicho que los modelos comerciales suelen restringir.
- Prototipado de asistentes conversacionales de escritura: la etiqueta `conversational` y el formato safetensors permiten desplegarlo con frameworks de inferencia estandar para experimentar con dialogos de coescritura.
- Evaluacion comparativa de modelos de escritura: sirve como referencia abierta de 9B para comparar calidad narrativa frente a modelos generalistas en tareas de redaccion creativa.
- Filtrado y puntuacion de textos: el modelo puede usarse para generar variantes de un texto y seleccionar la mejor segun criterios de calidad, replicando el esquema de rubricas del entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye curvas de perdida de preentrenamiento y de recompensa de RL, sin metricas estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 19 GB en FP16/BF16 (18,8 GB de pesos mas overhead de activaciones y cache KV); en cuantizacion de 8 bits unos 10-11 GB y en 4 bits unos 6-7 GB, aunque no se distribuyen cuantizaciones oficiales.
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 4090 24 GB para FP16. En consumer GPU cabe en RTX 4090 (24 GB) en FP16 con contexto moderado, y en GPUs de 12-16 GB solo con cuantizacion.
- Opciones de despliegue: al ser safetensors con arquitectura Qwen3.5, es compatible con vLLM, TGI y transformers; para cuantizacion en consumer se requeriria convertir a GGUF para llama.cpp u Ollama, sin conversiones oficiales publicadas.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Euphoria-9B | 9,41B | no disponible | Escritura creativa y NSFW, RL por rubricas | no disponible | Hugging Face (87 descargas, 2 likes) |
| Euphoria-27B | no disponible | no disponible | Misma familia, variante mayor | no disponible | Hugging Face (mismo autor) |
| Qwen3.5 (base) | no disponible | no disponible | Modelo generalista del que deriva | no disponible | Hugging Face |
| Modelos generalistas de ~9B (p. ej. Llama 3.1 8B, Mistral 7B) | 7-8B | 8K-128K segun modelo | Proposito general | Licencias abiertas conocidas | Amplia disponibilidad |

La comparativa cuantitativa de rendimiento no esta disponible porque Euphoria-9B no publica benchmarks. La principal diferencia frente a modelos generalistas del mismo orden de parametros es su especializacion en escritura creativa y su politica permisiva con contenido NSFW.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; el entrenamiento con 70 millones de articulos y RL sobre prompts sensibles puede introducir sesgos de estilo y contenido no evaluados.
- Riesgo de alucinacion: no evaluado; al ser un modelo afinado para ficcion, puede generar afirmaciones factuales incorrectas con fluidez.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no se documentan, por lo que no se puede garantizar un rendimiento multilingue ni ventanas largas.
- Restricciones de licencia: la licencia no esta disponible, lo que impide confirmar si se permite uso comercial. El autor declara que la iniciativa es no comercial y que comparte los modelos solo para investigacion, aprendizaje y discusion.
- Contenido sensible: los prompts de entrenamiento incluyen material explicito o sensible y el modelo esta optimizado para NSFW, lo que exige moderacion y politicas de uso en cualquier despliegue publico.
- Caveats de produccion: no hay cuantizaciones oficiales, ni benchmarks, ni documentacion de contexto; el numero de descargas (87) y likes (2) indica una adopcion muy limitada y poca validacion comunitaria.
- Fecha de creacion en el Hub: 19 de diciembre de 2026, lo que sugiere un lanzamiento muy reciente y sin historial de uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ProjectEuphoria/Euphoria-9B
- Modelo base: https://huggingface.co/ProjectEuphoria/Euphoria-9B-Base
- Dataset de preentrenamiento: https://huggingface.co/datasets/ProjectEuphoria/Euphoria-Writing-Corpus-70M
- Dataset de SFT: https://huggingface.co/datasets/ProjectEuphoria/Euphoria-Creative-Writing-Reasoning-SFT-300k
