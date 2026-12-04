# orcarouter/OrcaSAQ-2-27B

## Resumen

OrcaSAQ2 27B es un checkpoint cuantizado del modelo Qwen3.8-27B desarrollado por OrcaRouter, un proveedor de infraestructura de inferencia que comercializa un gateway compatible con la API de OpenAI. El modelo aplica SAQ2, un sistema propietario de cuantizacion mixta sensible a la sensibilidad (sensitivity-aware mixed-precision), que reduce el checkpoint original en BF16 de 54 GB a 12,3 GB, es decir, un 77,2% menos de almacenamiento, manteniendo una fidelidad muy alta respecto al modelo de referencia: un incremento de perplejidad de solo el 0,02% en WikiText-2, una concordancia Top-1 a nivel de token del 93,2% y una divergencia KL media de 0,031.

El modelo esta pensado para agentes de horizonte largo, generacion de codigo, uso de herramientas y razonamiento con modo thinking. Conserva la ventana de contexto de 262K tokens del modelo base, el soporte de function calling y la decodificacion especulativa mediante MTP (multi-token prediction). La precision media del decodificador es de 3,21 bits por peso, lo que lo situa en la categoria de cuantizacion de 3 bits.

La relevancia actual del modelo radica en que demuestra que una cuantizacion agresiva bien disenada puede mantener el comportamiento util del modelo original dentro de un sobre de memoria de GPU mucho mas ajustado, lo que permite desplegar un modelo de clase 27B en hardware que no admitiria el checkpoint BF16 completo. La licencia es Apache 2.0 y los pesos se distribuyen en safetensors para su servicio con vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.8), con MTP para decodificacion especulativa |
| Parametros totales | 6.770.790.400 (segun safetensors del repo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262K tokens |
| Tipos de cuantizacion | Cuantizacion mixta propietaria SAQ2, media de 3,21 bits por peso (3-bit) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria vLLM) |

## Arquitectura y entrenamiento

OrcaSAQ2 27B no es un modelo entrenado desde cero, sino una cuantizacion del checkpoint Qwen3.8-27B. La arquitectura subyacente es la del modelo base Qwen3.8, un transformer con soporte de modo thinking, function calling y decodificacion especulativa mediante cabezas MTP. El sistema SAQ2 es una cuantizacion de precision mixta que asigna distintos niveles de bits a distintas partes del modelo en funcion de su sensibilidad, con una media resultante de 3,21 bits por peso en el decodificador.

No se dispone de informacion sobre el dataset de entrenamiento del modelo base ni sobre si hubo fases de RLHF o DPO, ya que la model card se centra en el proceso de cuantizacion y en las metricas de fidelidad frente a BF16. La innovacion tecnica destacable es el propio sistema SAQ2: la model card insiste en que el objetivo no es alcanzar 3 bits, sino preservar el maximo comportamiento util del modelo original dentro de ese presupuesto de bits. Las mediciones de fidelidad se realizaron con los pesos exactos del checkpoint frente a la referencia BF16 por la misma ruta de evaluacion.

## Capacidades

- Generacion de texto y razonamiento con modo thinking (etiquetas think).
- Generacion de codigo y tareas de programacion.
- Function calling y tool calling para integracion con APIs y entornos.
- Ejecucion agentica de multiples pasos y horizonte largo (planificar, actuar, observar, decidir, recuperar).
- Contexto largo de 262K tokens, adecuado para documentos extensos y trayectorias de agente prolongadas.
- Decodificacion especulativa mediante MTP para acelerar la inferencia.
- Capacidades multilingues limitadas a ingles y chino.
- Servicio en produccion mediante vLLM.

## Casos de uso

- Agentes de horizonte largo: el modelo esta disenado explicitamente para tareas donde pequenos errores se acumulan a lo largo de muchas iteraciones (planificar, actuar, observar, decidir, recuperar); su fidelidad del 93,2% en Top-1 y su KLD de 0,031 reducen la deriva acumulada frente a cuantizaciones mas agresivas.
- Automatizacion de uso de herramientas: con function calling y 262K de contexto puede mantener conversaciones multi-turno y ejecutar llamadas a APIs encadenadas sin perder el hilo de la tarea.
- Generacion de codigo en produccion: puede integrarse en pipelines de CI/CD y en asistentes de programacion que necesitan contexto amplio del repositorio, gracias a la ventana de 262K tokens y al soporte de vLLM.
- Analisis de documentos largos: informes, expedientes o bases de codigo que superan la ventana tipica de otros modelos, procesables en una sola pasada.
- Razonamiento con modo thinking: tareas que requieren descomposicion explicita de problemas, como diagnostico tecnico o planificacion de proyectos.
- Despliegue en infraestructura con memoria limitada: al ocupar 12,3 GB frente a los 54 GB del BF16, permite servir un modelo de clase 27B en GPUs que no admitirian el checkpoint completo.
- Backend de agentes de codigo y pentesting: la propia OrcaRouter ofrece el modelo a traves de su gateway y de su producto OrcaPod para harnesses de agentes.

## Benchmarks y rendimiento

Los datos publicados en la model card son metricas de fidelidad de la cuantizacion frente al modelo BF16, no benchmarks de capacidad estandar (MMLU, HumanEval, GSM8K). Se presentan a continuacion tal como aparecen:

| Metrica | Qwen3.8-27B BF16 | OrcaSAQ2 27B |
|---|---:|---:|
| Tamano del checkpoint | 54 GB | 12,3 GB |
| Tamano relativo | 100% | 22,8% |
| Reduccion de almacenamiento | — | 77,2% |
| Precision del decodificador | 16 bits | 3,21 bpw de media |
| Perplejidad (WikiText-2) | 5,6468 | 5,6482 |
| Delta de perplejidad | — | +0,02% |
| Concordancia Top-1 | 100% | 93,2% |
| KLD media | — | 0,031 |
| Contexto | 262K | 262K |

Las mediciones de WikiText-2 se realizaron sobre 16.376 tokens predichos. No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 12,3 GB solo para los pesos; con cache KV para 262K de contexto la huella crece de forma significativa y depende del lote y de la configuracion de vLLM.
- GPU recomendadas: no se especifican en la informacion disponible; por tamano de pesos, una GPU de 24 GB o mas permite cargar el modelo con margen para cache KV moderada.
- Cabe en GPU de consumo: si, en tarjetas con 24 GB o mas (por ejemplo, la clase RTX 4090), siempre que se limite el contexto efectivo o el tamano de lote para acomodar la cache KV.
- Opciones de despliegue: vLLM es la via soportada oficialmente (libreria declarada en el repo); no se confirma soporte de llama.cpp, Ollama u otros motores en la informacion disponible.
- Latencia y throughput: no disponibles; la model card menciona decodificacion especulativa MTP como mecanismo de aceleracion, pero sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OrcaSAQ2 27B | 6.770.790.400 (repo) | 262K | 3,21 bpw mixta | Apache 2.0 | Hugging Face, vLLM, OrcaRouter |
| Qwen3.8-27B (BF16) | no disponible en la informacion | 262K | 16 bits | no disponible en la informacion | Hugging Face (modelo base) |
| Qwen3.8-27B-Uncensored | no disponible en la informacion | 262K | no disponible | no disponible | Ollama, OrcaRouter |

No se dispone de datos de benchmarks de capacidad que permitan comparar el rendimiento de OrcaSAQ2 27B con alternativas de la misma categoria mas alla de la fidelidad frente a su modelo base.

## Limitaciones y advertencias

- La cuantizacion introduce una degradacion medible: 93,2% de concordancia Top-1 implica que aproximadamente 7 de cada 100 tokens difieren del modelo BF16, lo que puede alterar decisiones en tareas sensibles.
- En agentes de horizonte largo, los errores pequenos pueden acumularse a lo largo de la trayectoria; la propia model card advierte de este riesgo.
- Idiomas limitados a ingles y chino; no se garantiza un rendimiento adecuado en castellano ni en otros idiomas.
- No se han publicado benchmarks de capacidad estandar, por lo que el rendimiento en tareas concretas debe validarse de forma empirica.
- El sistema SAQ2 es propietario; no se detalla la receta de cuantizacion ni los criterios de asignacion de bits por capa.
- El soporte de despliegue documentado se limita a vLLM; otros motores no estan confirmados.
- La model card incluye promociones de productos de OrcaRouter (OrcaPod, OrcaCyber) que no forman parte de las capacidades tecnicas del modelo.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base Qwen3.8-27B antes de un uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/orcarouter/OrcaSAQ2-27B
- OrcaRouter: https://www.orcarouter.ai/
- Documentacion de OrcaRouter: https://docs.orcarouter.ai/introduction
- Obtencion de API key: https://docs.orcarouter.ai/getting-started/get-api-key
- OrcaPod: https://www.orcarouter.ai/pod
- OrcaCyber Zero 1.5: https://www.orcarouter.ai/models/orca/orcacyber-zero-1.5
- Catalogo de modelos: https://www.orcarouter.ai/models
- GitHub de Continuum AI Corp: https://github.com/Continuum-AI-Corp
- X (Twitter): https://x.com/OrcaRouter
- Discord: https://discord.gg/yAh6Tex6kx
- Qwen3.8-27B-Uncensored en Ollama: https://ollama.com/orcarouter/Qwen3.8-27B-Uncensored
