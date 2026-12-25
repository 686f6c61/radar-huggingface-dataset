# reaperdoesntknow/SAGI

## Resumen

SAGI (Swarm AGI Language Model) es un modelo de lenguaje causal experimental desarrollado por el usuario reaperdoesntknow y publicado en Hugging Face bajo licencia Apache 2.0. Propone una arquitectura hibrida que combina un decoder transformer convencional con una capa de dinamicas de enjambre (*swarm intelligence*) compuesta por hasta 20 agentes cognitivos internos que se comunican mediante enrutado diferenciable, mecanismos de confianza y memoria compartida.

El modelo tiene 52,73 millones de parametros totales, 6 capas, dimension oculta de 512, 8 cabezas de atencion y una ventana de contexto de 2048 tokens con el tokenizador de GPT-2 (50.257 tokens de vocabulario). Su interes principal es conceptual: explora como acoplar un estado dinamico subsimbolico (denominado Swarm-7 V2.2) al calculo de atencion y feed-forward del transformer mediante proyecciones aprendidas.

Es relevante como objeto de estudio para investigadores interesados en arquitecturas multiagente y modelos adaptativos, no como herramienta de produccion. El propio autor lo califica como modelo de investigacion temprana, entrenado solo con un subconjunto de TinyStories y con calidad de generacion limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder con dinamicas de enjambre acopladas (state-conditioned attention y FFN con RoPE) |
| Parametros totales | 52,73 M (52.729.731 segun metadatos del Hub) |
| Parametros activos | No es un MoE clasico; el enrutado top-k (k=5) sobre 20 agentes internos es diferenciable, no disperso en parametros; valor de parametros activos no disponible |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | No disponible (el repo solo publica safetensors en precision completa) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, PyTorch) |

Detalles adicionales de configuracion: hidden size 512, 6 capas, 8 cabezas de atencion, vocabulario de 50.257 tokens (tokenizador GPT-2), dimension de estado del enjambre dim_s=64, dimension de tarea dim_t=32, dimension de observacion dim_obs=48, max_agents=20, topk_route=5 y K_thought_max=5 iteraciones de "pensamiento" por paso. Presupuestos de recursos por paso: computo 60,0, memoria 20,0 y energia 25,0.

## Arquitectura y entrenamiento

La arquitectura acopla dos flujos de informacion en bucle bidireccional. Por un lado, un modulo de dinamicas cognitivas (Swarm-7 V2.2) procesa observaciones derivadas de los embeddings de los tokens y actualiza un estado interno S y un estado de tarea T. Por otro, un transformer decoder de 6 capas cuyas patrones de atencion y activaciones feed-forward estan condicionados por ese estado mediante proyecciones aprendidas. El resultado es una mezcla de procesamiento simbolico (tokens) y subsimbolico (dinamicas del enjambre).

Las innovaciones declaradas por el autor incluyen: enrutado diferenciable tipo mixture-of-experts continuo (DiffRouter) en lugar de seleccion dura de modulos; un MetaController con gating adaptativo y dinamicas de confianza que sesgan los componentes mas fiables; un sistema de memoria dual (episodica y semantica) con utilidad de recuperacion entrenable; un motor de curiosidad que inyecta objetivos novedosos cuando la sorpresa es baja; un automodelo con rollback para predecir transiciones de estado y detectar anomalias; dinamicas de recursos con conservacion suave (computo, memoria y energia); y monitorizacion de valores (`truth`, `safety`, `efficiency`) que congela la plasticidad si detecta deriva. Las tasas declaradas son trust learning rate 0,07, EMA rapida 0,10 y EMA lenta 0,002.

Entrenamiento: subconjunto de TinyStories, optimizador AdamW (lr=3e-4, betas 0,9 y 0,999, weight decay 0,01), scheduler de cosine annealing y precision FP32. El autor indica que el entrenamiento se realizo en CPU (compatible con CUDA). No se documentan numero de tokens totales ni fases de RLHF, DPO o ajuste por instrucciones.

## Capacidades

- Generacion de texto autoregresiva condicionada por el estado del enjambre.
- Iteracion de "pensamiento" interna de hasta 5 pasos por token (K_thought_max=5).
- Enrutado adaptativo entre agentes cognitivos internos con estimacion de confianza.
- Memoria dual (episodica y semantica) con recuperacion entrenable, persistida en el estado del modelo.
- Mecanismo de autocorreccion basado en prediccion de transiciones y rollback de estado.
- Monitorizacion de deriva respecto a valores nucleares con congelacion de plasticidad.
- Generacion de historias sencillas en ingles, dentro del dominio de TinyStories.
- No dispone de tool calling, function calling, capacidades de agente externo, vision, audio ni modo thinking expuesto mediante etiquetas think.

## Casos de uso

- Investigacion sobre arquitecturas multiagente: el modelo permite estudiar como un estado dinamico condicionado por la observacion modifica la atencion y las FFN de un transformer, reutilizando el codigo de transformers.
- Educacion en inteligencia de enjambre aplicada a LLM: los parametros expuestos (max_agents=20, topk_route=5, presupuestos de recursos y valores nucleares) sirven como material didactico reproducible con un modelo de 0,2 GB.
- Experimentos de memoria persistente: la memoria dual con utilidad de recuperacion entrenable permite probar mecanismos de recuperacion episodica en tareas de continuidad de narrativa a 2048 tokens.
- Estudios de asignacion de recursos computacionales: el modulo de dinamicas de recursos (computo 60, memoria 20, energia 25) permite evaluar politicas de consumo/recuperacion de capacidades bajo restricciones.
- Evaluacion de tecnicas de autocorreccion: el automodelo con rollback se puede instrumentar para medir deteccion de anomalias en transiciones de estado en tareas sinteticas.
- Prototipado rapido en CPU: al ser un modelo de 52,73 M de parametros entrenable y ejecutable en CPU, sirve para validar pipelines de entrenamiento (AdamW, cosine annealing, FP32) antes de escalar.
- No se recomienda su uso en atencion al cliente, generacion de codigo en produccion ni cualquier aplicacion orientada a usuarios finales con requisitos de factualidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El campo `model-index` de la model card declara una entrada `SAGI` con la lista `results` vacia. No se han reportado cifras de MMLU, HumanEval, GSM8K ni de perplejidad sobre TinyStories.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,22 GB solo para pesos (52,73 M x 4 bytes), mas activaciones; cabe holgadamente en cualquier GPU consumer.
- Almacenamiento: 0,2 GB de repositorio en el Hub, con pesos en safetensors.
- GPU recomendadas: cualquier GPU consumer con al menos 1 GB de VRAM, incluidas GTX 1050 Ti o superiores. GPU de datacenter (A100, H100) solo tienen sentido para experimentacion con lotes grandes y el estado del enjambre.
- Cabe en consumer GPU: si, en todas las NVIDIA RTX actuales y en CPU.
- Opciones de despliegue: transformers con `AutoModelForCausalLM` (metodo documentado por el autor). No hay conversiones publicadas a GGUF, ni soporte verificado en llama.cpp, Ollama, vLLM o TGI. El tag `endpoints_compatible` esta presente en el Hub, pero no hay configuraciones de inferencia publicadas.
- Latencia y throughput: no disponible. El autor advierte de que las dinamicas de enjambre anaden sobrecarga frente a un transformer estandar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad | Benchmarks |
|---|---|---|---|---|---|---|
| SAGI (este modelo) | 52,73 M | 2048 | Transformer decoder + swarm dynamics | Apache 2.0 | Hugging Face, transformers | No publicados |
| GPT-2 small | 124 M | 1024 | Transformer decoder | MIT (pesos OpenAI) | Hugging Face, transformers | Publicados (perplejidad en WebText) |
| SmolLM-135M | 135 M | 2048 | Transformer decoder | Apache 2.0 | Hugging Face, transformers | Publicados por Hugging Face |
| Alternativa de enjambre con LLM | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

Tres modelos de tamano comparable en la misma libreria (GPT-2 small y SmolLM-135M) ofrecen calidad de generacion sustancialmente superior por estar entrenados sobre corpus de gran escala; SAGI prioriza la exploracion arquitectonica sobre el rendimiento. No se han identificado alternativas publicas que integren un estado de enjambre diferenciable en un transformer con el mismo diseno.

## Limitaciones y advertencias

- Modelo de investigacion temprana: el autor lo califica explicitamente como experimental.
- Entrenado solo con un subconjunto de TinyStories: los textos de salida son simples, de estilo cuento, y pueden resultar repetitivos o incoherentes.
- Infraentrenado: no se garantiza coherencia mas alla de unas pocas frases.
- Unico idioma documentado: ingles. No hay evidencia de uso en castellano.
- Ventana de contexto limitada a 2048 tokens.
- Sobrecarga computacional de las dinamicas de enjambre frente a un transformer de igual tamano.
- Sesgos: no se han documentado evaluaciones de sesgos; el dominio TinyStories puede inducir estereotipos narrativos.
- Riesgo de alucinacion: alto en cualquier uso orientado a contenido factual, ya que el modelo no ha sido entrenado para ello.
- Licencia Apache 2.0: permite uso comercial, pero el autor desaconseja expresamente produccion, sistemas criticos para la seguridad y generacion de contenido factual.
- No se documenta soporte de tool calling, function calling ni integracion con agentes externos.
- La URL de citacion de la model card contiene un error tipografico (`your-reaperdoesntknow`), por lo que conviene usar la URL canonica del Hub.
- No se han publicado datos de evaluacion reproductibles; cualquier cifra de calidad debe obtenerse mediante evaluacion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/SAGI
- Ficha del autor en Hugging Face: https://huggingface.co/reaperdoesntknow
- Paper, repositorio de codigo, demo y blog: no disponibles en la informacion proporcionada.
