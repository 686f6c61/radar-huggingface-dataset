# SLM-Records/EleutherAI__pythia-31m

## Resumen

Pythia-31M es un modelo de lenguaje causal basado en transformer, desarrollado por EleutherAI como parte de la suite Pythia. Se trata de la variante mas pequena de la familia y fue entrenada despues de la publicacion original del resto de la suite, a peticion de la comunidad de investigacion en interpretabilidad, que necesitaba un modelo de menor escala con exactamente el mismo esquema de entrenamiento.

El modelo cuenta con 30.494.720 parametros totales (4.739.072 no correspondientes a embeddings) y una configuracion de 6 capas, dimension de modelo de 256 y 8 cabezas de atencion. Se entreno sobre el dataset the Pile con un batch size de 2 millones de tokens y una tasa de aprendizaje de 1.0e-3, compartiendo tokenizador, convenciones de hiperparametros y calendario de checkpoints con el resto de la familia Pythia.

Su relevancia es estrictamente cientifica: es un objeto de estudio controlado con 154 checkpoints publicados como ramas del repositorio, lo que permite analizar la evolucion del entrenamiento y el comportamiento interno de los modelos sin las barreras de coste computacional de las variantes mayores. No esta disenado para despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (GPT-NeoX) |
| Parametros totales | 30.494.720 |
| Parametros activos | no disponible (no es MoE) |
| Parametros no de embedding | 4.739.072 |
| Capas | 6 |
| Dimension del modelo | 256 |
| Cabezas de atencion | 8 |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | safetensors y PyTorch nativo; cuantizaciones GGUF/awq int8 no disponibles de forma oficial |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, PyTorch (bin) |
| Dataset de entrenamiento | EleutherAI/pile |
| Batch size | 2M tokens |
| Learning rate | 1.0e-3 |
| Checkpoints | 154 (step0, 10 log-espaciados, 143 uniformes de step1000 a step143000) |

## Arquitectura y entrenamiento

Pythia-31M emplea una arquitectura transformer causal implementada con la libreria GPT-NeoX, bajo la clase `GPTNeoXForCausalLM` de Transformers. La configuracion concreta es de 6 capas, dimension de embedding de 256 y 8 cabezas de atencion, lo que arroja 4.739.072 parametros no de embedding y 30.494.720 parametros totales (incluyendo el vocabulario del tokenizador). Utiliza el mismo tokenizador que el resto de la suite Pythia.

El entrenamiento se realizo sobre the Pile con un batch size de 2 millones de tokens y una tasa de aprendizaje de 1.0e-3, siguiendo el calendario de 143.000 pasos y la convencion de 154 checkpoints publicados como ramas del repositorio. No se aplico RLHF ni DPO; es un modelo de lenguaje preentrenado puro, sin ajuste por instrucciones. Existe una variante entrenada sobre el Pile deduplicado, `EleutherAI/pythia-31m-deduped`; este repositorio aloja el modelo entrenado sobre el Pile estandar.

La innovacion principal no es arquitectonica, sino metodologica: la publicacion integra de todos los checkpoints intermedios y la equivalencia exacta entre la rama `step143000` y el estado final convierte al modelo en una referencia reproducible para estudios de interpretabilidad, mecanica interna y dinamica de entrenamiento.

## Capacidades

- Generacion de texto autoregresiva en ingles (prediccion del siguiente token).
- Modelado de lenguaje causal y evaluacion de perplejidad.
- Reproduccion de estudios de escalado y de trayectorias de entrenamiento gracias a sus 154 checkpoints.
- Base para fine-tuning en tareas concretas (clasificacion, generacion controlada) conforme a la licencia Apache 2.0.
- Inspeccion de representaciones internas y analisis de mecanica interpretativa capa por capa.
- No dispone de tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No es multilingue: solo ingles.
- No tiene modo de pensamiento (thinking), vision ni audio.

## Casos de uso

- Investigacion en interpretabilidad: analizar la evolucion de activaciones, atenciones y circuitos internos a lo largo de los 143.000 pasos usando las 154 ramas del repositorio como snapshots reproducibles.
- Estudio de escalado controlado: comparar el comportamiento de Pythia-31M con el resto de la suite (14M, 70M, 160M, etc.) manteniendo tokenizador, datos y calendario identicos, lo que aisla el efecto del tamano.
- Docencia y experimentacion academica: ejecutar entrenamientos y analisis en una unica GPU de consumo o incluso en CPU, con coste minimo y sin necesidad de infraestructura de cluster.
- Prototipado de pipelines de evaluacion: validar metricas de perplejidad, tests de sesgo o baterias de evaluacion en un modelo de 30M antes de portarlas a variantes mayores.
- Pruebas de herramientas de inferencia y despliegue: verificar integraciones con Transformers, text-generation-inference y endpoints compatibles usando un modelo que cabe en 0,5 GB de repositorio.
- Fine-tuning de bajo coste para tareas especificas en ingles: clasificacion de texto, completado de plantillas o modelado de dominio sobre conjuntos pequenos, con riesgo acotado de sobreajuste por el tamano reducido.
- Benchmarking de cuantizacion y tecnicas de compresion: medir el impacto de tecnicas de cuantizacion o poda en un modelo pequeno y con checkpoints intermedios disponibles para comparar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 120 MB para los pesos (30,5M x 4 bytes) mas el overhead de activaciones y cache KV, en torno a 0,5-1 GB en total.
- En float16/bfloat16: unos 60 MB de pesos; el cuello de botella sera el overhead del framework, no el modelo.
- GPU recomendadas: cualquier GPU consumer sirve (RTX 3060, RTX 4090, incluso integradas); tambien es viable en CPU.
- Cabe en cualquier GPU de consumo y en Raspberry Pi con suficiente RAM.
- Opciones de despliegue: Transformers (`GPTNeoXForCausalLM`), text-generation-inference (el repo esta marcado como compatible con endpoints), y en principio llama.cpp/Ollama si se generan pesos GGUF (no hay conversiones oficiales publicadas en la informacion disponible).
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano, la generacion en GPU consumer sera del orden de miles de tokens por segundo, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pythia-31M | 30,5M | no disponible | the Pile, sin RLHF, 154 checkpoints | Apache 2.0 | Hugging Face |
| Pythia-14M | 14,2M (1.189.888 no embedding) | no disponible | the Pile, mismo calendario | Apache 2.0 | Hugging Face |
| Pythia-70M | 70M (18.915.328 no embedding) | no disponible | the Pile, mismo calendario | Apache 2.0 | Hugging Face |
| Pythia-31M deduped | 30,5M | no disponible | Pile deduplicado | Apache 2.0 | Hugging Face |

Las alternativas directas son las demas variantes de la propia suite Pythia. No se dispone de informacion sobre modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos documentados: el Pile contiene lenguaje ofensivo y sesgos de genero, religion y raza (seccion 6 del paper del Pile); el modelo puede generar contenido socialmente inaceptable incluso con prompts neutros.
- Riesgo de alucinacion: el modelo predice el siguiente token sin garantia de veracidad; nunca debe usarse como fuente de hechos.
- Solo ingles: no es apto para traduccion ni generacion en otros idiomas.
- Sin ajuste por instrucciones ni RLHF: no responde como un asistente conversacional ni sigue instrucciones al estilo de ChatGPT.
- Uso fuera de alcance: la model card indica explicitamente que la suite Pythia no esta pensada para despliegue ni interacciones con humanos.
- Licencia Apache 2.0: permite uso comercial y modificaciones, pero exige mantener avisos de copyright y atribucion; no hay restricciones adicionales conocidas.
- Caveat de version: antes del 27 de febrero de 2026 este repositorio alojaba el modelo entrenado sobre Pile deduplicado; ahora el deduplicado esta en `EleutherAI/pythia-31m-deduped`. Verificar la revision al cargar el modelo.
- La ventana de contexto no se detalla en la informacion proporcionada; no asumir valores por encima de los de la configuracion oficial de GPT-NeoX sin consultarla.

## Enlaces

- Hugging Face (repositorio): https://huggingface.co/SLM-Records/EleutherAI__pythia-31m
- Hugging Face (modelo original): https://huggingface.co/EleutherAI/pythia-31m
- Variante deduplicada: https://huggingface.co/EleutherAI/pythia-31m-deduped
- Paper de Pythia: https://arxiv.org/pdf/2304.01373.pdf
- Paper de the Pile: https://arxiv.org/abs/2101.00027
- Articulo adicional (arxiv:2201.07311): https://arxiv.org/abs/2201.07311
- Repositorio GitHub: https://github.com/EleutherAI/pythia
- Libreria de entrenamiento: https://github.com/EleutherAI/gpt-neox
- Web de EleutherAI: http://eleuther.ai
- Dataset the Pile: https://pile.eleuther.ai/
- Discord de EleutherAI: https://discord.gg/zBGx3azzUn
