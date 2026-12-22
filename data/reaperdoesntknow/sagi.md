# reaperdoesntknow/SAGI

## Resumen

SAGI (Swarm AGI Language Model) es un modelo de lenguaje causal de 52,7 millones de parámetros desarrollado por el usuario reaperdoesntknow y publicado en Hugging Face bajo licencia Apache 2.0. Su propuesta es experimental: combina un decoder transformer convencional con una capa de dinámicas de inteligencia de enjambre (swarm intelligence) que actúa como estado cognitivo interno, condicionando la atención y las capas feed-forward mediante proyecciones aprendidas.

El modelo tiene 6 capas, tamaño oculto de 512, 8 cabezas de atención y una longitud de contexto de 2048 tokens, con el tokenizador de GPT-2 (50.257 tokens). La innovación principal es el módulo Swarm-7 V2.2, que mantiene un estado interno con hasta 20 agentes cognitivos, enrutamiento diferenciable top-5, mecanismos de confianza, memoria episódica y semántica, y un motor de curiosidad que inyecta objetivos novedosos cuando la sorpresa es baja.

Es relevante como pieza de investigación sobre arquitecturas híbridas símbolo-subsímbolo, no como modelo de producción. El propio autor advierte que está entrenado solo con un subconjunto de TinyStories, que está infraentrenado y que sus salidas pueden ser repetitivas o incoherentes. No obstante, la combinación de enrutamiento diferenciable, presupuestos de recursos y dinámicas de confianza lo convierte en un banco de pruebas interesante para estudiar sistemas multiagente dentro de un transformer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder + dinamicas de enjambre (Swarm-7 V2.2) |
| Parametros totales | 52.729.731 |
| Parametros activos | No aplica (no es MoE clasico; usa enrutamiento diferenciable top-5 sobre 20 agentes internos) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, PyTorch) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder de 6 capas con hidden size 512, 8 cabezas de atencion y embeddings RoPE. Sobre ese backbone se acopla un modulo de dinamicas cognitivas denominado Swarm-7 V2.2 que mantiene un estado interno S (dimension 64) y un vector de tarea T (dimension 32), actualizados a partir de observaciones derivadas de los embeddings de tokens (dimension 48). Ese estado condiciona la atencion y las activaciones feed-forward mediante proyecciones aprendidas, generando un flujo bidireccional entre el procesamiento simbolico (tokens) y el subsimbolico (dinamicas de enjambre).

El modulo de enjambre incluye hasta 20 agentes internos con enrutamiento diferenciable top-5, un MetaController con gating adaptativo y dinamicas de confianza, memoria dual (episodica y semantica) con utilidad de recuperacion entrenable, un motor de curiosidad que inyecta metas cuando la sorpresa es baja, un automodelo con rollback para detectar anomalias, presupuestos de recursos (computo 60,0; memoria 20,0; energia 25,0) y monitorizacion de valores con congelacion de plasticidad ante deriva. Los hiperparametros de confianza y plasticidad son: learning rate de confianza 0,07, EMA rapida 0,10 y EMA lenta 0,002, con valores nucleares `["truth", "safety", "efficiency"]`.

El entrenamiento se realizo sobre un subconjunto de TinyStories, con optimizador AdamW (lr=3e-4, betas=(0,9; 0,999), weight_decay=0,01), scheduler de cosine annealing y precision FP32 en CPU (compatible con CUDA). No se documenta el numero de tokens de entrenamiento ni si hubo etapas de RLHF o DPO. El modelo se describe como infraentrenado.

## Capacidades

- Generacion de texto causal en ingles con prompts simples y muestreo (temperatura, top-k, top-p).
- Razonamiento iterativo limitado: hasta 5 iteraciones de "pensamiento" por paso (`K_thought_max` = 5), segun la configuracion del enjambre.
- Enrutamiento interno adaptativo entre agentes cognitivos (top-5 de 20) con gating y confianza aprendida.
- Memoria episodica y semantica interna con recuperacion entrenable.
- Motor de curiosidad que activa exploracion cuando la sorpresa es baja.
- Automodelo con deteccion de anomalias y rollback para autocorreccion.
- Monitorizacion de alineacion a valores nucleares con congelacion de plasticidad.
- No se documenta soporte de tool calling, function calling, agentes externos, vision, audio ni modo thinking explicito con etiquetas think.

## Casos de uso

- Investigacion en arquitecturas multiagente: el modelo sirve como banco de pruebas para estudiar enrutamiento diferenciable top-5 sobre 20 agentes internos y medir como afecta al flujo de gradientes y a la calidad de generacion.
- Estudio de dinamicas de confianza y plasticidad: los parametros de trust learning rate (0,07) y las EMA rapida/lenta (0,10 / 0,002) permiten experimentar con consolidacion de memoria y deriva de comportamiento en modelos pequenos.
- Educacion en inteligencia de enjambre aplicada a LLM: el diagrama de flujo del modelo y la separacion entre estado S, tarea T y observaciones facilitan explicar conceptos de sistemas adaptativos a estudiantes.
- Experimentos de presupuestos de recursos: los budgets de computo (60,0), memoria (20,0) y energia (25,0) permiten simular restricciones computacionales y observar su efecto en la generacion.
- Prototipado de memoria dual: la memoria episodica y semantica con utilidad de recuperacion entrenable puede evaluarse en tareas de continuidad narrativa con TinyStories como dominio controlado.
- Generacion de cuentos cortos simples: dado su entrenamiento en TinyStories, puede producir historias breves en ingles para validar pipelines de inferencia con transformers antes de escalar a modelos mayores.
- Evaluacion de mecanismos de rollback y deteccion de anomalias: el automodelo permite probar estrategias de autocorreccion en generacion autoregresiva con contexto de 2048 tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El campo `model-index` de la model card declara el nombre "SAGI" con una lista de resultados vacia (`results: []`), por lo que no existen metricas oficiales (MMLU, HumanEval, GSM8K u otras) reportadas por el autor.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,21 GB solo para pesos (52,7 M de parametros x 4 bytes), mas activaciones y estado del enjambre; en la practica cabe holgadamente en cualquier GPU consumer.
- VRAM estimada en FP16/BF16: alrededor de 0,11 GB para pesos; el overhead del estado de enjambre (dim_s=64, dim_t=32, dim_obs=48, 20 agentes) es despreciable frente a los pesos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; RTX 3060, RTX 4090, A100 o H100 funcionan sin problema, aunque el modelo no aprovechara su capacidad.
- Cabe en GPU consumer y tambien en CPU: el autor indica que el entrenamiento se hizo en CPU, y la inferencia es viable en CPU sin GPU.
- Opciones de despliegue: transformers (metodo documentado por el autor), y en principio cualquier runtime que cargue safetensors de PyTorch; no se documentan recetas para vLLM, llama.cpp, Ollama ni TGI, y la arquitectura custom del enjambre probablemente requiera el codigo del modelo en transformers.
- Latencia y throughput estimados: no disponibles; al ser un modelo de 52,7 M de parametros con contexto de 2048, la latencia sera baja en GPU y aceptable en CPU, pero el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SAGI | 52,7 M | 2048 | Transformer decoder + swarm dynamics | Apache 2.0 | Hugging Face (transformers) |
| GPT-2 small | 124 M | 1024 | Transformer decoder | MIT | Hugging Face, ampliamente soportado |
| TinyLlama-1.1B | 1,1 B | 2048 | Transformer decoder (Llama) | Apache 2.0 | Hugging Face, vLLM, llama.cpp, Ollama |
| SmolLM-135M | 135 M | 2048 | Transformer decoder | Apache 2.0 | Hugging Face, llama.cpp, transformers |

SAGI es aproximadamente la mitad de GPT-2 small en parametros y un orden de magnitud menor que TinyLlama-1.1B. Frente a SmolLM-135M, tiene menos de la mitad de parametros pero incorpora mecanismos de enjambre, memoria dual y presupuestos de recursos que no existen en los modelos comparables. La contrapartida es que SAGI esta entrenado solo con TinyStories y no reporta benchmarks, mientras que los alternativos tienen evaluaciones publicas y soporte en multiples runtimes de inferencia. No se dispone de datos de rendimiento de SAGI para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- Modelo de investigacion temprana: el autor lo describe como arquitectura experimental de integracion swarm-transformer, no apto para produccion.
- Entrenamiento limitado: solo un subconjunto de TinyStories, por lo que las salidas son simples, de estilo cuento y probablemente repetitivas o incoherentes.
- Infraentrenamiento reconocido: la model card advierte explicitamente de calidad de generacion baja.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento en tareas estandar.
- Solo ingles: el campo `language` declara unicamente `en`; no hay soporte multilingue documentado.
- Contexto corto: 2048 tokens, insuficiente para documentos largos o conversaciones extensas.
- Riesgo de alucinacion: al estar entrenado en historias sinteticas, no debe usarse para generacion de contenido factual.
- Sin soporte documentado de tool calling, function calling ni integracion con agentes externos.
- Overhead computacional: el propio autor senala que las dinamicas de enjambre anaden coste frente a un transformer estandar.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor desaconseja explicitamente aplicaciones de produccion y sistemas criticos de seguridad.
- Dependencia de codigo custom: la arquitectura de enjambre requiere el codigo del modelo en transformers; no hay garantia de compatibilidad con runtimes alternativos.
- Sin datos de sesgos: no se documenta analisis de sesgos ni evaluaciones de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/reaperdoesntknow/SAGI
- Model card (README): https://huggingface.co/reaperdoesntknow/SAGI/blob/main/README.md
- Repositorio de pesos: https://huggingface.co/reaperdoesntknow/SAGI/tree/main
- Perfil del autor: https://huggingface.co/reaperdoesntknow
- TinyStories (dataset de entrenamiento): https://huggingface.co/datasets/roneneldan/TinyStories
- Tokenizador GPT-2: https://huggingface.co/gpt2
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion proporcionada.
