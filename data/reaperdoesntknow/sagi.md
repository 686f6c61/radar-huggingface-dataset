# reaperdoesntknow/SAGI

## Resumen

SAGI (Swarm AGI Language Model) es un modelo de lenguaje causal experimental desarrollado por el usuario reaperdoesntknow y publicado en Hugging Face bajo licencia Apache 2.0. Su propuesta consiste en integrar dinamicas de inteligencia de enjambre (swarm intelligence) dentro de un transformer decoder: el modelo mantiene un estado interno compuesto por hasta 20 "agentes" cognitivos que condicionan la atencion y las capas feed-forward mediante proyecciones aprendidas, creando un flujo de informacion bidireccional entre el procesamiento simbolico (tokens) y el subsimbolico (dinamicas de enjambre).

Con 52,72 millones de parametros, 6 capas, tamano oculto de 512 y 8 cabezas de atencion, SAGI es un modelo de escala reducida orientado a la investigacion, no a produccion. Emplea el tokenizador de GPT-2 (50.257 tokens) y una ventana de contexto de 2048 tokens. Incorpora innovaciones como enrutamiento diferenciable tipo mixture-of-experts, mecanismos de confianza y plasticidad adaptativa, memoria episodica y semantica dual, un motor de curiosidad y presupuestos de recursos (computo, memoria y energia) por paso.

Su relevancia actual es principalmente academica: explora como acoplar arquitecturas multi-agente dentro de un transformer estandar sin romper la diferenciabilidad del entrenamiento. El propio autor advierte de que se trata de un modelo poco entrenado (subconjunto de TinyStories) cuyas salidas pueden ser repetitivas o incoherentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder + dinamicas de enjambre (Swarm-7 V2.2) |
| Parametros totales | 52.729.731 (~52,72 M) |
| Parametros activos | No es MoE clasico; enrutamiento diferenciable con top-k = 5 sobre 20 agentes internos |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, PyTorch) |

Datos adicionales de configuracion: hidden size 512, 6 capas, 8 cabezas de atencion, vocabulario de 50.257 tokens (tokenizador GPT-2). Configuracion del enjambre: `max_agents` = 20, `dim_s` = 64, `dim_t` = 32, `dim_obs` = 48, `topk_route` = 5, `K_thought_max` = 5 iteraciones de pensamiento por paso. Presupuestos de recursos: computo 60,0, memoria 20,0, energia 25,0.

## Arquitectura y entrenamiento

SAGI combina un transformer decoder convencional con un modulo de dinamicas cognitivas denominado Swarm-7 V2.2. El enjambre procesa observaciones derivadas de los embeddings de tokens y actualiza un estado interno S que, mediante proyecciones aprendidas, condiciona los patrones de atencion y las activaciones feed-forward del transformer. El modelo usa embeddings RoPE y un LM head estandar. Entre sus componentes destacan: enrutamiento diferenciable (`DiffRouter`) que implementa un mixture-of-experts continuo basado en atencion en lugar de seleccion dura de modulos; un `MetaController` con gating adaptativo y dinamicas de confianza que sesgan hacia componentes fiables; memoria episodica y semantica dual con utilidad de recuperacion entrenable; un motor de curiosidad que inyecta objetivos novedosos cuando la sorpresa es baja; un automodelo con rollback que predice transiciones de estado y detecta anomalias; dinamicas de recursos con conservacion suave mediante un conversor aprendido; y monitorizacion de valores (`truth`, `safety`, `efficiency`) que congela la plasticidad ante deriva. La tasa de aprendizaje de confianza es 0,07, con EMA rapida de 0,10 (plasticidad) y EMA lenta de 0,002 (consolidacion).

El entrenamiento se realizo sobre un subconjunto del dataset TinyStories, con optimizador AdamW (lr = 3e-4, betas = (0,9; 0,999), weight_decay = 0,01), scheduler de cosine annealing y precision FP32. El autor indica que el entrenamiento se ejecuto en CPU (compatible con CUDA). No se documenta el numero total de tokens de entrenamiento ni si hubo fases de RLHF o DPO; la model card no menciona ninguna de ellas.

## Capacidades

- Generacion de texto autoregresiva en ingles con ventana de contexto de 2048 tokens.
- Razonamiento iterativo limitado: hasta 5 iteraciones de "pensamiento" por paso (`K_thought_max` = 5).
- Mecanismo interno de enrutamiento diferenciable entre hasta 20 agentes cognitivos con top-k = 5.
- Memoria dual episodica y semantica con recuperacion entrenable dentro del propio modelo.
- Monitorizacion interna de valores y congelacion de plasticidad ante deriva.
- Motor de curiosidad para exploracion ante baja sorpresa.
- No se documenta soporte de tool calling, function calling, capacidades de agente externas, vision, audio ni modo thinking explicito con etiquetas think.
- Multilingue: no; solo ingles.

## Casos de uso

- Investigacion academica sobre arquitecturas cognitivas multi-agente: el modelo sirve como banco de pruebas para estudiar como las dinamicas de enjambre condicionan atencion y FFN dentro de un transformer estandar, gracias a su escala manejable (52,72 M de parametros) y a su codigo abierto con licencia Apache 2.0.
- Docencia y formacion en inteligencia artificial: adecuado para explicar conceptos de mixture-of-experts diferenciable, memoria dual, mecanismos de confianza y presupuestos de recursos en modelos de lenguaje, porque la configuracion es pequena y los hiperparametros estan documentados.
- Experimentos de ablation sobre enrutamiento: el parametro `topk_route` y `max_agents` permiten variar el numero de agentes activos para medir el coste y el beneficio del enrutamiento diferenciable frente a un transformer plano.
- Reproduccion de lineas de investigacion en curiosidad y exploracion: el motor de curiosidad permite estudiar la inyeccion de objetivos novedosos ante baja sorpresa en un modelo causal pequeno entrenado con TinyStories.
- Prototipado de mecanismos de rollback y autodeteccion de anomalias: el automodelo con rollback puede evaluarse en tareas controladas de deteccion de estados anomalos dentro del propio modelo.
- Estudio de dinamicas de recursos computationales: los presupuestos de computo (60,0), memoria (20,0) y energia (25,0) permiten simular restricciones de recursos y analizar su efecto en la generacion.
- Generacion de texto muy simple y controlado en experimentos de investigacion: con TinyStories como corpus, puede generar narraciones infantiles breves, aunque el propio autor advierte de que la calidad es limitada.

## Benchmarks y rendimiento

La model card declara un `model-index` con el nombre "SAGI" y una lista `results` vacia. No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en safetensors ocupan aproximadamente 0,2 GB en el repositorio (52,72 M de parametros en precision reducida); en FP32 serian unos 0,21 GB de pesos mas el estado del enjambre y las activaciones, lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: ninguna especifica; al tratarse de un modelo de 52,72 M de parametros puede ejecutarse en CPU o en cualquier GPU con al menos 1-2 GB de VRAM (por ejemplo, GTX 1650, RTX 3050, RTX 4090, A100, H100).
- Cabe en GPU consumer: si, en practicamente cualquier tarjeta grafica actual; el autor indica que el entrenamiento se realizo en CPU y que el codigo es compatible con CUDA.
- Opciones de despliegue: la model card solo documenta `transformers` con `AutoModelForCausalLM` y `AutoTokenizer`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (el tag `endpoints_compatible` aparece en el Hub, pero no se detalla el uso). El modelo requiere el codigo personalizado de la arquitectura de enjambre, por lo que las herramientas que solo cargan transformers estandar pueden no ser compatibles sin revision.
- Latencia y throughput: no disponible. El autor advierte de que las dinamicas de enjambre anaden sobrecarga computacional frente a un transformer estandar del mismo tamano.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Idiomas | Benchmark publicado |
|---|---|---|---|---|---|---|
| SAGI | 52,72 M | 2048 | Transformer decoder + enjambre | Apache 2.0 | Ingles | No disponible |
| GPT-2 small | 124 M | 1024 | Transformer decoder | MIT | Ingles | Si (en literatura) |
| TinyLlama-1.1B | 1,1 B | 2048 | Transformer decoder | Apache 2.0 | Ingles | Si (en literatura) |
| DistilGPT-2 | 82 M | 1024 | Transformer decoder destilado | MIT | Ingles | Si (en literatura) |

SAGI es aproximadamente la mitad de GPT-2 small en parametros y algo menor que DistilGPT-2, pero incorpora componentes de enjambre y memoria dual ausentes en los transformers estandar. La comparativa en rendimiento no puede establecerse con datos porque SAGI no publica benchmarks; los modelos de la tabla tienen resultados reportados en literatura y se entrenaron con corpus mucho mayores que TinyStories.

## Limitaciones y advertencias

- Modelo de investigacion temprana: el autor lo describe como una arquitectura experimental para explorar la integracion enjambre-transformer; no esta destinado a produccion ni a sistemas criticos de seguridad.
- Entrenamiento insuficiente: entrenado solo con un subconjunto de TinyStories; las salidas pueden ser repetitivas, incoherentes o de calidad muy limitada.
- Sin datos de benchmarks: no hay resultados publicados que permitan evaluar su calidad objetiva frente a otros modelos.
- Riesgo de alucinacion: alto en contenido factual; el autor prohibe explicitamente su uso para generacion de contenido factual.
- Sesgos: no documentados por el autor; al entrenarse sobre TinyStories, el dominio esta restringido a narraciones infantiles y el vocabulario efectivo es limitado.
- Limitacion de idioma: solo ingles; no hay soporte multilingue documentado.
- Contexto limitado: 2048 tokens, poco para tareas de razonamiento largo.
- Sobrecarga computacional: las dinamicas de enjambre anaden coste frente a un transformer estandar del mismo tamano.
- Licencia Apache 2.0: permite uso comercial, pero las limitaciones tecnicas y de calidad recomendarian no usarlo en produccion.
- Carga del modelo: al incorporar componentes personalizados de enjambre, puede requerir codigo especifico y no ser compatible directamente con ecosistemas que solo cargan transformers estandar.
- Enlaces de la cita: el propio autor incluye una URL de cita con placeholder (`your-reaperdoesntknow`), lo que indica que la documentacion no esta completamente revisada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/SAGI
- Orange en Hugging Face (cita en la model card, con placeholder): https://huggingface.co/your-reaperdoesntknow/SAGI
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion proporcionada.
