# reaperdoesntknow/SAGI

## Resumen

SAGI (Swarm AGI Language Model) es un modelo de lenguaje causal experimental desarrollado por el usuario de Hugging Face reaperdoesntknow. Se trata de un transformer decoder de 52,72 millones de parametros que integra dinamicas de inteligencia de enjambre (swarm intelligence) mediante un modulo de agentes internos que condicionan la atencion y las activaciones feed-forward del transformer a traves de proyecciones aprendidas.

El modelo propone una arquitectura novedosa en la que la cognicion se trata como un sistema dinamico adaptativo: multiples "agentes" internos colaboran mediante enrutamiento diferenciable, mecanismos de confianza y memoria compartida. Con 6 capas, dimension oculta de 512, 8 cabezas de atencion y una longitud de contexto de 2048 tokens, SAGI es un modelo de investigacion temprana, no un sistema listo para produccion.

Su relevancia radica en explorar la integracion entre arquitecturas transformer clasicas y dinamicas de enjambre multi-agente, un area de investigacion emergente. El modelo esta entrenado sobre un subconjunto de TinyStories, por lo que sus capacidades generativas son limitadas y sus salidas tienden a ser simples o repetitivas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder + dinamicas de enjambre (Swarm-7 V2.2) |
| Parametros totales | 52.729.731 |
| Parametros activos | no disponible (no es MoE clasico; usa enrutamiento diferenciable top-k=5 sobre 20 agentes) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin versiones GGUF publicadas) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

SAGI combina un transformer decoder estandar con un modulo de dinamicas cognitivas denominado Swarm-7 V2.2. El modulo de enjambre procesa observaciones derivadas de los embeddings de tokens y actualiza un estado interno S (dimension 64) que condiciona los patrones de atencion y las activaciones feed-forward del transformer mediante proyecciones aprendidas. El modelo usa embeddings RoPE y un tokenizador GPT-2 con vocabulario de 50.257 tokens.

Las innovaciones tecnicas declaradas incluyen: enrutamiento diferenciable (DiffRouter) como mezcla continua de expertos via atencion; un MetaController con gating adaptativo y dinamicas de confianza que sesgan hacia componentes fiables; memoria episodica y semantica dual con utilidad de recuperacion entrenable; un motor de curiosidad que inyecta objetivos novedosos cuando la sorpresa es baja; un automodelo con rollback que predice transiciones de estado y detecta anomalias; dinamicas de recursos con presupuestos de computo (60.0), memoria (20.0) y energia (25.0); y monitorizacion de valores con congelacion de plasticidad ante deriva. La configuracion del enjambre incluye 20 agentes internos, dimension de tarea 32, dimension de observacion 48 y hasta 5 iteraciones de "pensamiento" por paso (K_thought_max).

El entrenamiento se realizo sobre un subconjunto de TinyStories, con optimizador AdamW (lr=3e-4, betas=(0.9, 0.999), weight_decay=0.01), scheduler de cosine annealing y precision FP32. El autor indica que el entrenamiento se ejecuto en CPU (compatible con CUDA). No se especifica el numero de tokens de entrenamiento ni si hubo fases de RLHF o DPO.

## Capacidades

- Generacion de texto autoregresiva en ingles con ventana de contexto de 2048 tokens.
- Razonamiento multi-paso interno mediante hasta 5 iteraciones de "pensamiento" por paso (K_thought_max).
- Enrutamiento diferenciable entre 20 agentes internos con top-k=5.
- Memoria dual (episodica y semantica) con recuperacion entrenable.
- Mecanismos de autocorreccion mediante automodelo y rollback.
- Monitorizacion de valores internos ("truth", "safety", "efficiency").
- Generacion de historias simples (limitada por el entrenamiento en TinyStories).
- No se declara soporte de tool calling, function calling, vision, audio ni capacidades de agente externo.
- Capacidades multilingues limitadas al ingles.

## Casos de uso

- Investigacion en arquitecturas cognitivas multi-agente: SAGI sirve como banco de pruebas para estudiar como las dinamicas de enjambre condicionan la atencion y las activaciones de un transformer, permitiendo experimentar con enrutamiento diferenciable y mecanismos de confianza en un modelo de 52 M de parametros.
- Educacion en inteligencia de enjambre aplicada a LLMs: el modelo ilustra de forma tangible conceptos como enrutamiento top-k, memoria episodica/semantica y presupuestos de recursos, adecuado para cursos y talleres.
- Experimentos de decodificacion y generacion creativa: con 2048 tokens de contexto y generacion por muestreo (temperature, top-k, top-p), puede usarse para explorar variaciones en la generacion de historias cortas.
- Estudio de mecanismos de autocorreccion: el automodelo con rollback y deteccion de anomalias permite investigar tecnicas de self-correction en modelos pequenos.
- Prototipado de sistemas de valores y alineacion: el monitor de valores con congelacion de plasticidad es un caso de estudio para experimentos de alineacion temprana.
- Benchmarking de eficiencia de arquitecturas hibridas: al anadir overhead de dinamicas de enjambre sobre un transformer estandar, SAGI permite medir el coste computacional de estas tecnicas frente a un transformer equivalente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El campo `model-index` de la model card declara una entrada para SAGI con una lista de resultados vacia.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,21 GB solo para pesos (52,7 M de parametros), mas overhead de activaciones y estado del enjambre; en la practica cabe en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM (GTX 1650, RTX 3060, RTX 4090); tambien ejecutable en CPU, ya que el autor entreno en CPU.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna.
- Opciones de despliegue: transformers (metodo oficial documentado); no se declaran integraciones con vLLM, llama.cpp, Ollama ni TGI, y no hay pesos GGUF publicados.
- Latencia y throughput estimados: no disponible. El autor advierte que las dinamicas de enjambre anaden overhead computacional respecto a un transformer estandar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| SAGI | 52,7 M | 2048 | Apache 2.0 | Hugging Face (transformers) | Transformer + dinamicas de enjambre, entrenado en TinyStories |
| GPT-2 small | 124 M | 1024 | MIT | Hugging Face | Transformer clasico, referencia habitual para modelos pequenos |
| TinyStories-33M | ~33 M | 512-1024 | variable segun version | Hugging Face | Modelo pequeno entrenado en TinyStories, comparable en dominio |
| SmolLM-135M | 135 M | 2048 | Apache 2.0 | Hugging Face | Modelo pequeno moderno con entrenamiento a mayor escala |

La comparativa se basa en datos publicos de cada modelo; no se dispone de resultados de benchmarks de SAGI para comparar rendimiento numerico.

## Limitaciones y advertencias

- Modelo de investigacion temprana: el autor lo describe explicitamente como experimental y no destinado a produccion.
- Entrenado sobre un subconjunto de TinyStories: las salidas tienden a ser simples, de tipo cuento, y pueden ser repetitivas o incoherentes.
- Modelo subentrenado: el autor advierte que la calidad de generacion es limitada.
- No apto para sistemas criticos de seguridad ni para generacion de contenido factual.
- Solo ingles: no se declara soporte multilingue.
- Ventana de contexto limitada a 2048 tokens.
- Overhead computacional: las dinamicas de enjambre anaden coste frente a un transformer estandar del mismo tamano.
- Licencia Apache 2.0: permite uso comercial, pero las limitaciones tecnicas descritas hacen desaconsejable su uso en produccion.
- No hay pesos cuantizados publicados (GGUF, etc.) ni resultados de benchmarks verificables.
- Sesgos conocidos: no disponibles; al entrenarse en TinyStories, el dominio y el vocabulario estan muy restringidos.

## Enlaces

- Hugging Face: https://huggingface.co/reaperdoesntknow/SAGI
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
