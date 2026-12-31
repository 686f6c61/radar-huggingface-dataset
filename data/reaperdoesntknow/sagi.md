# reaperdoesntknow/SAGI

## Resumen

SAGI (Swarm AGI Language Model) es un modelo de lenguaje causal de 52,72 millones de parámetros publicado por el usuario reaperdoesntknow en Hugging Face. Su propuesta es experimental: combina un decoder transformer convencional con una capa de dinamicas de inteligencia de enjambre ("Swarm-7 V2.2"), en la que varios agentes internos (hasta 20) colaboran mediante enrutamiento diferenciable, mecanismos de confianza, memoria episodica y semantica, y un motor de curiosidad.

La arquitectura mantiene el decoder transformer con embeddings RoPE y atencion/FFN condicionadas por el estado del enjambre, de modo que la informacion fluye en ambos sentidos entre tokens y dinamicas subsimbolicas. El contexto es de 2048 tokens, el vocabulario usa el tokenizador de GPT-2 (50.257 tokens) y el modelo esta entrenado sobre un subconjunto de TinyStories.

Es relevante ahora por su enfoque de investigacion (routing diferenciable tipo Mixture-of-Experts continuo, presupuestos de recursos, plasticidad y rollback) mas que por su calidad de generacion: el propio autor lo califica como modelo de investigacion temprana, subentrenado y no apto para produccion. Se distribuye bajo licencia Apache 2.0 y acumula unas 2.105 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder + dinamicas de enjambre (Swarm-7 V2.2), atencion y FFN condicionadas por estado; RoPE |
| Parametros totales | 52.729.731 (52,72 M) |
| Parametros activos | 52,72 M (no es un MoE estandar; usa routing diferenciable interno con top-k=5 sobre 20 agentes) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, PyTorch) |

Detalles adicionales de configuracion: hidden size 512, 6 capas, 8 cabezas de atencion, vocabulario GPT-2 de 50.257 tokens. Enjambre: `max_agents`=20, `dim_s`=64 (estado), `dim_t`=32 (tarea/objetivo), `dim_obs`=48 (observacion), `topk_route`=5, `K_thought_max`=5. Presupuestos de recursos: computo 60,0, memoria 20,0, energia 25,0. Confianza y plasticidad: learning rate de confianza 0,07, EMA rapida 0,10, EMA lenta 0,002; valores nucleo `["truth", "safety", "efficiency"]`.

## Arquitectura y entrenamiento

El modelo parte de un decoder transformer de 6 capas con embeddings RoPE, al que se acopla el modulo de dinamicas cognitivas "Swarm-7 V2.2". Las observaciones derivadas de los embeddings de tokens se procesan en un estado de enjambre S (dimension 64) y un estado de tarea T (dimension 32); ese estado condiciona los patrones de atencion y las activaciones de las capas feed-forward mediante proyecciones aprendidas. Las innovaciones declaradas incluyen un router diferenciable (DiffRouter, mezcla continua de expertos via atencion en lugar de seleccion dura), un MetaController con gating adaptativo y confianza que sesga hacia componentes fiables, memoria dual (episodica y semantica) con utilidad de recuperacion entrenable, un motor de curiosidad que inyecta objetivos novedosos cuando la sorpresa es baja, un automodelo con rollback para detectar anomalias, dinamicas de recursos con conservacion suave y convertidor aprendido, y monitorizacion de valores que congela la plasticidad ante deriva.

El entrenamiento es muy ligero: conjunto de datos TinyStories (subconjunto), optimizador AdamW con lr=3e-4, betas=(0,9, 0,999) y weight_decay=0,01, scheduler de cosine annealing, precision FP32 y entrenamiento en CPU (compatible con CUDA). No se especifica el numero de tokens procesados ni el uso de RLHF, DPO u otras tecnicas de alineacion posteriores.

## Capacidades

- Generacion de texto autoregresiva en ingles, orientada a narrativas simples por el dominio de TinyStories.
- Razonamiento iterativo interno de hasta 5 iteraciones de pensamiento por paso (`K_thought_max`=5).
- Routing diferenciable entre agentes internos con top-k=5 sobre 20 agentes.
- Mecanismos de confianza y gating adaptativo para seleccionar componentes internos.
- Memoria dual episodica y semantica con recuperacion entrenable.
- Mecanismo de curiosidad y automodelo con rollback para autocorreccion.
- Monitorizacion de valores nucleo y congelacion de plasticidad.
- No se detallan capacidades de tool calling, function calling, agentes externos, vision, audio ni multilingue fuera del ingles.

## Casos de uso

- Investigacion en arquitecturas multi-agente cognitivas: el modelo sirve como banco de pruebas para estudiar routing diferenciable y colaboracion entre agentes internos en un transformer pequeño y reproducible.
- Educacion sobre inteligencia de enjambre aplicada a LLM: permite inspeccionar como un estado de enjambre condiciona atencion y FFN en un modelo de 52 M de parametros que se puede ejecutar en CPU.
- Experimentos de presupuestos de recursos y plasticidad: los parametros de computo, memoria y energia, junto con las EMA de plasticidad, permiten investigar mecanismos de control de capacidad.
- Prototipado de generacion narrativa sencilla en ingles sobre prompts estilo "Once upon a time", dado su entrenamiento en TinyStories.
- Estudio de memoria episodica/semantica y curiosidad: util para evaluar como un modelo pequeño gestiona objetivos novedosos y recuperacion de memoria.
- Docencia y demostraciones de underfitting y calidad de generacion: su condicion de subentrenado lo hace util como caso negativo en cursos sobre entrenamiento de LLM.
- No es adecuado para produccion, sistemas criticos de seguridad ni generacion de contenido factual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El model-index declara la entrada "SAGI" con la lista de resultados vacia.

## Requisitos de hardware

- VRAM estimada para inferencia: con 52,72 M de parametros en FP32 (formato de pesos distribuido) el modelo ocupa aproximadamente 0,21 GB de pesos; en BF16/FP16 en torno a 0,11 GB, mas overhead del estado de enjambre y contexto. Cabe con holgura en cualquier GPU consumer.
- GPU recomendadas: no se requieren GPU dedicadas; el propio autor indica entrenamiento en CPU. Cualquier GPU consumer (GTX 1060, RTX 3060, RTX 4090) o incluso CPU es suficiente.
- Cabe en consumer GPU: si, en practicamente todas, incluidas integradas con suficiente memoria.
- Opciones de despliegue: transformers (PyTorch) segun la model card. No se mencionan vLLM, llama.cpp, Ollama ni TGI; la integracion con llama.cpp/Ollama no esta documentada y las dinamicas de enjambre custom requeririan soporte especifico.
- Latencia y throughput estimados: no disponibles. El autor advierte de que las dinamicas de enjambre anaden overhead respecto a un transformer estandar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SAGI (reaperdoesntknow) | 52,72 M | 2048 | Transformer + dinamicas de enjambre | Apache 2.0 | Hugging Face |
| GPT-2 small (OpenAI) | 124 M | 1024 | Transformer decoder estandar | MIT | Hugging Face |
| TinyStories-33M / 1M (Microsoft) | 33 M / 1 M | 2048 | Transformer decoder, entrenado en TinyStories | MIT | Hugging Face |
| DistilGPT-2 | 82 M | 1024 | Transformer destilado | Apache 2.0 | Hugging Face |

La comparativa se limita a arquitecturas de tamano similar; no se dispone de benchmarks que permitan comparar rendimiento numerico entre SAGI y estos modelos.

## Limitaciones y advertencias

- Modelo de investigacion temprana: el autor lo declara experimental y subentrenado.
- Entrenado unicamente en un subconjunto de TinyStories: las salidas tienden a ser simples, repetitivas o incoherentes, y de estilo narrativo.
- Riesgo alto de alucinacion y de contenido no factual; no debe usarse para generacion factual.
- Solo soporta ingles.
- Contexto limitado a 2048 tokens.
- Los datos de entrenamiento (TinyStories) pueden introducir sesgos propios de ese corpus sintetico y de historias infantiles.
- Overhead computacional adicional por las dinamicas de enjambre respecto a un transformer equivalente.
- No apto para produccion ni para sistemas criticos de seguridad, segun el autor.
- Aunque la licencia Apache 2.0 permite uso comercial, el estado experimental y la calidad de generacion desaconsejan cualquier uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/reaperdoesntknow/SAGI
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la informacion disponible.
