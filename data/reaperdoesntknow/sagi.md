# reaperdoesntknow/SAGI

## Resumen

SAGI (Swarm AGI Language Model) es un modelo de lenguaje causal experimental desarrollado por el usuario reaperdoesntknow, publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un transformer decoder de 52,72 millones de parámetros que integra dinámicas de inteligencia de enjambre (swarm intelligence) en su arquitectura: el modelo mantiene un estado interno de "agentes cognitivos" que condiciona las pautas de atención y las activaciones de las capas feed-forward mediante proyecciones aprendidas.

El modelo no pretende competir en calidad de generación con LLMs convencionales. Su relevancia es fundamentalmente investigadora: explora cómo acoplar un sistema subsimbólico dinámico (un enjambre de hasta 20 agentes internos con mecanismos de confianza, memoria episódica y semántica, motor de curiosidad y presupuestos de recursos) con un transformer estándar. La arquitectura usa RoPE, tokenizador GPT-2 (50.257 tokens), 6 capas, tamaño oculto de 512 y 8 cabezas de atención, con una longitud de contexto de 2.048 tokens.

Es importante subrayar que, pese al nombre, no es un modelo de propósito general ni un "AGI": está entrenado únicamente sobre un subconjunto de TinyStories, en FP32 y sobre CPU, y el propio autor lo describe como un modelo infraentrenado cuyas salidas pueden ser repetitivas o incoherentes. Su valor está en la propuesta arquitectónica, no en el rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder con dinamicas de enjambre (swarm-conditioned attention y FFN) |
| Parametros totales | 52.729.731 |
| Parametros activos | no disponible (no es MoE en sentido estricto; usa enrutamiento diferenciable con top-k=5 sobre 20 agentes) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el autor entrena en FP32) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

Otros parametros arquitectonicos declarados: hidden size 512, 6 capas, 8 cabezas de atencion, vocabulario GPT-2 de 50.257 tokens. Configuracion del enjambre: `max_agents` 20, `dim_s` 64, `dim_t` 32, `dim_obs` 48, `topk_route` 5, `K_thought_max` 5. Presupuestos de recursos por paso: computo 60,0, memoria 20,0, energia 25,0.

## Arquitectura y entrenamiento

SAGI combina un transformer decoder convencional con un modulo de dinamicas cognitivas denominado Swarm-7 V2.2. El enjambre procesa observaciones derivadas de los embeddings de tokens y actualiza un estado interno S que, mediante proyecciones aprendidas, condiciona las pautas de atencion y las activaciones feed-forward del transformer, generando un flujo de informacion bidireccional entre el procesamiento simbolico (tokens) y el subsimbolico (dinamicas del enjambre). Entre los mecanismos destacados estan el enrutamiento diferenciable (DiffRouter, mezcla continua de expertos via atencion en lugar de seleccion dura de modulos), un MetaController con gating adaptativo y dinamicas de confianza, memoria dual episodica y semantica con recuperacion entrenable, un motor de curiosidad que inyecta objetivos novedosos cuando la sorpresa es baja, un automodelo con rollback para deteccion de anomalias y autocorreccion, dinamicas de recursos con conservacion suave, y monitorizacion de valores (`truth`, `safety`, `efficiency`) que congela la plasticidad ante deriva.

El entrenamiento es minimo: subconjunto de TinyStories, optimizador AdamW (lr=3e-4, betas 0,9/0,999, weight decay 0,01), scheduler de annealing coseno, precision FP32 y hardware CPU (compatible con CUDA). No se documenta numero de tokens de entrenamiento, composicion detallada del dataset ni fases de RLHF o DPO. El propio autor califica el modelo de infraentrenado.

## Capacidades

- Generacion de texto causal autoregresiva en ingles, con salidas tipicamente simples y de estilo narrativo (herencia del dataset TinyStories).
- Razonamiento iterativo interno: hasta 5 iteraciones de "pensamiento" por paso (`K_thought_max`).
- Enrutamiento interno adaptativo entre agentes cognitivos (top-k=5 sobre 20) con mecanismos de confianza.
- Memoria dual (episodica y semantica) con recuperacion entrenable.
- Autocorreccion mediante automodelo y deteccion de anomalias con rollback.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes externos y multi-step reasoning orquestado: no disponible (los "agentes" son internos al modelo, no un framework de agentes).
- Capacidades multilingues: no, solo ingles.
- Modo thinking explicito con etiquetas visibles: no; el bucle de pensamiento es interno y no expone etiquetas think.
- Vision, audio u otras modalidades: no disponible.

## Casos de uso

- Investigacion en arquitecturas multi-agente cognitivas: sirve como banco de pruebas reproducible (52,7M de parametros, 0,2 GB) para estudiar como un estado de enjambre condiciona la atencion de un transformer y que efecto tiene sobre la generacion.
- Experimentos educativos sobre swarm intelligence aplicada a LLMs: el modelo y su configuracion (dimensiones, presupuestos de recursos, tasas de aprendizaje de confianza) permiten ilustrar conceptos de enrutamiento diferenciable y gating adaptativo en cursos o talleres.
- Estudio de mecanismos de memoria dual: util para comparar recuperacion episodica frente a semantica en un modelo pequeno y controlado, con retrieval entrenable.
- Analisis de dinamicas de plasticidad y consolidacion: las EMA rapida (0,10) y lenta (0,002) permiten investigar como se estabiliza el aprendizaje y como responde el modelo a la congelacion por deriva de valores.
- Prototipado de bucles de autocorreccion: el automodelo con rollback es un caso de estudio para probar deteccion de anomalias y recuperacion de estado en modelos generativos pequenos.
- Generacion de cuentos cortos y textos narrativos simples: dado su entrenamiento en TinyStories, puede producir historias breves en ingles para demos o pruebas de integracion de pipelines de `transformers`.
- Benchmark de coste computacional: util para medir el overhead que introduce el enjambre frente a un transformer de tamano equivalente en CPU o GPU consumer.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye un bloque `model-index` con el nombre "SAGI" pero la lista de resultados esta vacia, por lo que no existen cifras de MMLU, HumanEval, GSM8K ni otras metricas que puedan presentarse sin inventar datos.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja. Con 52,7M de parametros, los pesos en FP32 ocupan aproximadamente 0,21 GB; en FP16 unos 0,11 GB; en cuantizacion de 8 bits alrededor de 0,05 GB. El cuello de botella real es el estado del enjambre y el bucle de pensamiento, no los pesos.
- GPU recomendadas: cualquier GPU consumer moderna es sobrada; una RTX 3060, RTX 4060 o incluso una GTX 1650 son suficientes. Tambien funciona en CPU, que es precisamente el hardware usado para el entrenamiento.
- Cabe en GPU consumer: si, en practicamente todas las GPU con al menos 1-2 GB de VRAM libre.
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM` (soporte nativo segun la model card); el tag `endpoints_compatible` sugiere compatibilidad con Hugging Face Inference Endpoints. La integracion con vLLM, llama.cpp, Ollama o TGI no esta documentada y, dado que la arquitectura incluye modulos de enjambre personalizados, es probable que requiera adaptaciones.
- Latencia y throughput estimados: no disponible. El autor advierte que las dinamicas de enjambre anaden overhead respecto a un transformer estandar, pero no publica cifras.

## Comparativa con modelos similares

La categoria exacta (transformers pequenos con dinamicas de enjambre acopladas) no tiene equivalentes publicos conocidos con datos verificables. Como referencia de tamano y proposito investigador, se comparan con modelos pequenos de generacion de texto:

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| SAGI | 52,7M | 2.048 | Apache 2.0 | Transformer + swarm dynamics | Hugging Face |
| GPT-2 small | 124M | 1.024 | MIT | Transformer decoder clasico | Hugging Face |
| DistilGPT-2 | 82M | 1.024 | Apache 2.0 | Transformer destilado | Hugging Face |
| TinyLlama-1.1B | 1,1B | 2.048 | Apache 2.0 | Transformer decoder | Hugging Face |

No se dispone de datos de rendimiento comparativo (benchmarks) para SAGI, por lo que la comparacion se limita a parametros, contexto, licencia y disponibilidad. En calidad de generacion, los modelos de referencia citados estan entrenados sobre corpus mucho mayores y probablemente superan a SAGI, que solo vio un subconjunto de TinyStories.

## Limitaciones y advertencias

- Modelo de investigacion temprana: el autor lo describe explicitamente como arquitectura experimental, no apto para produccion ni para sistemas de seguridad critica.
- Calidad de generacion baja: entrenado sobre un subconjunto de TinyStories e infraentrenado; las salidas pueden ser repetitivas, incoherentes o de estilo narrativo simple.
- No apto para contenido factual: el autor prohibe su uso para generar informacion factual; el riesgo de alucinacion es alto.
- Solo ingles: no hay soporte multilingue declarado.
- Contexto limitado a 2.048 tokens, insuficiente para tareas de contexto largo.
- Overhead computacional: las dinamicas de enjambre anaden coste frente a un transformer equivalente, sin que se documente la magnitud.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento que permita evaluar su calidad de forma objetiva.
- Sesgos: no documentados por el autor; al entrenar sobre TinyStories, hereda los sesgos y simplificaciones de ese corpus.
- Licencia Apache 2.0: permite uso comercial, pero las limitaciones tecnicas y la advertencia del autor desaconsejan cualquier despliegue productivo.
- La model card contiene una URL de citacion con un placeholder erroneo (`your-reaperdoesntknow`), lo que indica falta de pulido en la documentacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/SAGI
- Model card (README): https://huggingface.co/reaperdoesntknow/SAGI/blob/main/README.md
- TinyStories (dataset de entrenamiento): https://huggingface.co/datasets/roneneldan/TinyStories
- Libreria transformers: https://github.com/huggingface/transformers
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion proporcionada.
