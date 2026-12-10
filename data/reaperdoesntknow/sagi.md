# reaperdoesntknow/SAGI

## Resumen

SAGI (Swarm AGI Language Model) es un modelo de lenguaje causal experimental desarrollado por el usuario independiente reaperdoesntknow que propone integrar dinámicas de inteligencia de enjambre con una arquitectura transformer. El modelo trata la cognición como un sistema adaptativo en el que múltiples "agentes" internos colaboran mediante enrutamiento diferenciable, mecanismos de confianza y memoria compartida, condicionando las activaciones del decoder transformer a través de un estado de enjambre aprendido.

Con 52,73 millones de parámetros, 6 capas, tamaño oculto de 512 y 8 cabezas de atención, SAGI se sitúa en la categoría de modelos pequeños orientados a investigación, no a producción. Su ventana de contexto es de 2048 tokens y utiliza el tokenizador de GPT-2 con un vocabulario de 50.257 tokens. A pesar de su nombre, no es un modelo de propósito general: está entrenado sobre un subconjunto de TinyStories y el propio autor lo describe como un modelo infraentrenado cuyas salidas pueden ser repetitivas o incoherentes.

La relevancia de SAGI es fundamentalmente conceptual: explora cómo acoplar mecanismos simbólicos de planificación multiagente (presupuestos de recursos, confianza, curiosidad, memoria episódica y semántica) con un transformer estándar de forma diferenciable. Es una pieza de investigación educativa sobre arquitecturas cognitivas, no una alternativa a modelos de lenguaje de gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder con dinamicas de enjambre (Swarm-7 V2.2) |
| Parametros totales | 52.729.731 |
| Parametros activos | No aplica (no es MoE en sentido estricto; usa enrutamiento diferenciable top-k=5 sobre 20 agentes) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | No disponible (entrenado en FP32; pesos en safetensors) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

Especificaciones adicionales declaradas por el autor: hidden size 512, 6 capas, 8 cabezas de atencion, tokenizador GPT-2 (50.257 tokens), 20 agentes internos maximos, dimension de estado 64, dimension de tarea/objetivo 32, dimension de observacion 48, hasta 5 iteraciones de pensamiento por paso.

## Arquitectura y entrenamiento

SAGI combina un transformer decoder convencional con un modulo de dinamicas cognitivas denominado Swarm-7 V2.2. El enjambre procesa observaciones derivadas de los embeddings de tokens y actualiza un estado interno S que condiciona, mediante proyecciones aprendidas, los patrones de atencion y las activaciones feed-forward del transformer. Esto crea un flujo bidireccional entre el procesamiento simbolico (tokens) y el subsimbolico (dinamicas de enjambre). Emplea embeddings RoPE y un enrutador diferenciable (`DiffRouter`) que implementa una mezcla de expertos continua mediante atencion, en lugar de una seleccion dura de modulos. Un `MetaController` adapta la capacidad bajo restricciones de recursos y sesga la seleccion hacia componentes fiables mediante dinamicas de confianza.

El sistema incorpora memoria dual (episodica y semantica) con utilidad de recuperacion entrenable, un motor de curiosidad que inyecta objetivos novedosos cuando la sorpresa es baja, un automodelo con rollback que predice transiciones de estado y detecta anomalias, dinamicas de recursos con conservacion suave (presupuestos de computo 60,0, memoria 20,0 y energia 25,0 por paso) y monitorizacion de valores con congelacion de plasticidad ante deriva. El entrenamiento se realizo sobre un subconjunto de TinyStories con AdamW (lr=3e-4, betas 0,9/0,999, weight decay 0,01), scheduler de cosine annealing y precision FP32 sobre CPU (compatible con CUDA). No se declaran numero de tokens de entrenamiento, composicion detallada del dataset ni fases de RLHF o DPO.

## Capacidades

- Generacion de texto autoregresiva basica en ingles, con calidad limitada por el entrenamiento sobre TinyStories.
- Razonamiento multi-paso interno mediante hasta 5 iteraciones de pensamiento por paso (K_thought_max=5).
- Enrutamiento diferenciable entre hasta 20 agentes internos con seleccion top-k=5.
- Mecanismos de autocorreccion mediante automodelo y rollback ante anomalias de estado.
- Memoria episodica y semantica con recuperacion entrenable.
- Monitorizacion de alineacion a valores nucleares (truth, safety, efficiency) con congelacion de plasticidad ante deriva.
- No se declara soporte de tool calling ni function calling.
- No se declara soporte de vision, audio ni otras modalidades.
- Multilingue: solo ingles.

## Casos de uso

- Investigacion en arquitecturas cognitivas multiagente: sirve como banco de pruebas reproducible (52,7 M de parametros, repo de 0,2 GB) para estudiar como un estado de enjambre condiciona la atencion de un transformer sin salir del ecosistema Hugging Face Transformers.
- Educacion en inteligencia de enjambre aplicada a LLM: permite ilustrar en un aula o taller como se implementan enrutamiento diferenciable, confianza y presupuestos de recursos sobre un decoder causal pequeno.
- Experimentos de memoria dual: el sistema episodico/semantico con utilidad de recuperacion entrenable puede evaluarse en tareas sinteticas de recuperacion de contexto dentro de la ventana de 2048 tokens.
- Estudio de mecanismos de curiosidad y exploracion: el motor de curiosidad que inyecta objetivos cuando la sorpresa es baja es un objeto de analisis para investigar deriva de objetivos en agentes internos.
- Prototipado de monitores de alineacion: el modulo de monitorizacion de valores y congelacion de plasticidad puede usarse como caso de estudio de salvaguardas internas en modelos pequenos.
- Pruebas de infraestructura de inferencia: al ser un modelo de 52,7 M de parametros en safetensors, es util para validar pipelines de despliegue (transformers, contenedores, CI) sin coste de GPU relevante.
- Docencia sobre limitaciones de modelos pequenos: comparar sus salidas con las de modelos mayores permite ilustrar el efecto del tamano y de los datos de entrenamiento en la coherencia.

## Benchmarks y rendimiento

El model-index oficial declara una entrada para SAGI con una lista de resultados vacia. No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,21 GB solo para pesos (52,7 M x 4 bytes), mas overhead de activaciones y estado de enjambre; en la practica cabe en cualquier GPU consumer con 2 GB o mas.
- En FP16/BF16 el peso del modelo ronda los 0,11 GB; en cuantizacion de 8 bits, unos 0,05 GB (aunque no se documentan recetas de cuantizacion oficiales).
- GPU recomendadas: cualquier GPU moderna es suficiente; una RTX 3060, RTX 4090, A100 o H100 estan sobradamente dimensionadas. Tambien funciona en CPU, que es el hardware usado por el autor para el entrenamiento.
- Cabe en GPU consumer y en placas integradas con suficiente RAM; el cuello de botella no es la memoria sino el coste de las dinamicas de enjambre, que anaden overhead frente a un transformer estandar.
- Opciones de despliegue: transformers (via `AutoModelForCausalLM`), y potencialmente llama.cpp, Ollama o vLLM si se realiza una conversion a GGUF, aunque no se documenta soporte oficial para estas herramientas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SAGI | 52,7 M | 2048 | Transformer + dinamicas de enjambre | Apache 2.0 | Hugging Face |
| GPT-2 small | 124 M | 1024 | Transformer decoder clasico | MIT | Hugging Face |
| TinyLlama-1.1B | 1,1 B | 2048 | Transformer decoder con RoPE | Apache 2.0 | Hugging Face |
| SmolLM-135M | 135 M | 2048 | Transformer decoder | Apache 2.0 | Hugging Face |

La comparativa es orientativa: SAGI no es directamente comparable en calidad de generacion con estos modelos porque su entrenamiento se limita a un subconjunto de TinyStories, mientras que las alternativas se entrenan sobre corpus web a gran escala. Su interes esta en la propuesta arquitectonica, no en el rendimiento de lenguaje.

## Limitaciones y advertencias

- Modelo de investigacion temprana: el propio autor lo describe como experimental y no apto para produccion.
- Entrenado sobre un subconjunto de TinyStories: las salidas tienden a ser simples, de estilo cuento, repetitivas o incoherentes.
- Modelo infraentrenado: la calidad de generacion es baja y no debe usarse para contenido factual.
- Solo soporta ingles.
- Ventana de contexto limitada a 2048 tokens.
- Las dinamicas de enjambre anaden overhead computacional frente a un transformer estandar del mismo tamano.
- No apto para sistemas de seguridad critica.
- Riesgo de alucinacion elevado por el limitado corpus de entrenamiento y el bajo numero de parametros.
- Sesgos: no documentados por el autor; al entrenarse sobre TinyStories, puede reflejar los sesgos de ese corpus sintetico.
- Licencia Apache 2.0: permite uso comercial, pero las limitaciones tecnicas desaconsejan cualquier despliegue productivo.
- No se documentan recetas de cuantizacion ni soporte oficial en llama.cpp, Ollama o vLLM.
- El model-index no incluye resultados de benchmarks, por lo que no hay evidencia cuantitativa de rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/reaperdoesntknow/SAGI
- Model card (README): https://huggingface.co/reaperdoesntknow/SAGI/blob/main/README.md
- Repositorio de pesos (safetensors): https://huggingface.co/reaperdoesntknow/SAGI/tree/main
- TinyStories (dataset de entrenamiento): https://huggingface.co/datasets/roneneldan/TinyStories
- Documentacion de transformers: https://huggingface.co/docs/transformers
- No se han encontrado papers, blogs ni demos adicionales en la informacion disponible.
