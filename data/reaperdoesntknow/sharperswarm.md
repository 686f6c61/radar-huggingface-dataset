# reaperdoesntknow/SharperSwarm

## Resumen

SharperSwarm es un modelo de lenguaje causal de tipo transformer publicado por el usuario reaperdoesntknow bajo el identificador `reaperdoesntknow/SharperSwarm`. Segun los metadatos del Hub, cuenta con 103.177.597 parametros (aproximadamente 103 millones) almacenados en formato safetensors, con un tamano de repositorio de 0,4 GB, lo que es coherente con pesos en fp32. El modelo esta etiquetado con la arquitectura propietaria "swarm_agi" y se distribuye para generacion de texto en ingles.

La model card lo presenta como "SAGI V3.2 - Self-Aware AGI", describiendo una supuesta integracion de dinamicas de inteligencia de enjambre con arquitectura transformer: multiples "agentes" internos con enrutamiento diferenciable, mecanismos de confianza y memoria compartida, mas una capa de autoevaluacion con predictor de rendimiento, analizador de brechas de habilidad y generador de curriculum autonomo. Conviene tratar estas afirmaciones con cautela: el modelo tiene 103 millones de parametros, un tamano propio de modelos de juguete o de investigacion, y no se acompana de paper, evaluaciones ni resultados reproducibles que respalden las capacidades declaradas.

Su relevancia practica es limitada pero real como objeto de estudio: es un ejemplo de modelo pequeno entrenado sobre datasets mixtos (TinyStories, GSM8K, General-Knowledge, DeepCoder-Preview-Dataset y KnowLogic) y publicado con licencia Apache 2.0, lo que permite inspeccionar su arquitectura y reproducir su inferencia en CPU. La model card indica ademas una version nueva llamada `reaperdoesntknow/CasualSwarms`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con modulos propietarios de "swarm" (segun la model card, "Swarm-8 V3.2"); detalles internos no disponibles |
| Parametros totales | 103.177.597 |
| Parametros activos | no disponible (no se declara que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en fp32; no se listan variantes GGUF ni cuantizadas) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La model card describe una arquitectura denominada "Swarm-8 V3.2" organizada en tres capas: una capa de autoevaluacion (predictor de rendimiento, analizador de brechas de habilidad, generador de curriculum, detector de errores en tiempo real y detector de limites de capacidad), un "AGI Core" con siete subsistemas (memoria jerarquica, modelo causal del mundo, meta-aprendiz, biblioteca de conceptos, motor de reflexion, razonador de incertidumbre y autojuego adversarial) y un "Swarm Core" con 20 agentes vectorizados, enrutamiento diferenciable, gestion dinamica de recursos y activacion basada en confianza. No se proporcionan detalles verificables sobre el numero de capas, dimensiones de atencion, funcion de activacion ni mecanismo exacto de enrutamiento.

En cuanto a datos de entrenamiento, los metadatos listan cinco conjuntos: `roneneldan/TinyStories`, `openai/gsm8k`, `MuskumPillerum/General-Knowledge`, `agentica-org/DeepCoder-Preview-Dataset` y `tangyuhang/KnowLogic`. No se indica el numero de tokens vistos, la mezcla exacta ni si hubo etapas de ajuste supervisado, RLHF o DPO. La model card menciona un flujo de decision con preevaluacion, ejecucion, monitorizacion en tiempo real, postevaluacion y aprendizaje, y una taxonomia de 24 habilidades, pero no aporta evidencia empirica de su funcionamiento.

## Capacidades

- Generacion de texto autoregresiva en ingles mediante la API estandar de transformers (`AutoModelForCausalLM`).
- Razonamiento y matematicas basicas: se declara entrenamiento sobre GSM8K, aunque no hay resultados publicados que lo confirmen.
- Generacion de codigo: se declara entrenamiento sobre DeepCoder-Preview-Dataset, sin evaluaciones publicadas.
- Conocimiento general: se declara entrenamiento sobre General-Knowledge y KnowLogic.
- Uso de herramientas: la model card menciona capacidades de tool-use con sandbox de Python, sin documentar la interfaz.
- Modo de autoevaluacion: la model card afirma que el modelo estima probabilidad de exito, detecta errores durante la generacion y genera curriculos propios; no hay evidencia reproducible.
- Capacidades multilingues: no. Solo se declara ingles.
- Vision y audio: no disponibles.

## Casos de uso

- Investigacion de arquitecturas experimentales: el modelo sirve como banco de pruebas para estudiar mecanismos de enrutamiento diferenciable y modulos de autoevaluacion en un modelo de 103 millones de parametros que cabe en CPU.
- Educacion y docencia: permite ilustrar el ciclo completo de carga, tokenizacion e inferencia con transformers en un entorno de bajos recursos (0,4 GB de pesos).
- Prototipado rapido de pipelines de generacion de texto: al ejecutarse en CPU con fp32, es util para validar integraciones de codigo antes de migrar a modelos mayores.
- Generacion de texto creativo corto en ingles: su entrenamiento sobre TinyStories lo hace adecuado para narrativas simples y coherentes a nivel de parrafo, no para documentos largos.
- Experimentos de evaluacion de alucinacion: un modelo pequeno entrenado sobre datasets mixtos es un caso de estudio util para medir hasta que punto memoriza y hasta que punto generaliza.
- Reproduccion academica: la licencia Apache 2.0 y el formato safetensors facilitan la inspeccion de pesos y la replicacion de experimentos de interpretabilidad.
- No se recomienda su uso en atencion al cliente, produccion, agentes autonomos ni tareas que requieran contexto largo, dado que no hay datos de contexto ni evaluaciones de fiabilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,4 GB para los pesos, mas overhead de activaciones y KV cache; en la practica, menos de 1 GB.
- VRAM estimada en fp16/bf16: alrededor de 0,21 GB para los pesos; no se distribuyen variantes cuantizadas oficiales.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es sobrada; tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1-2 GB de VRAM, y en CPU sin GPU dedicada.
- Opciones de despliegue: transformers (metodo documentado en la model card); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y al no haber GGUF publicado, llama.cpp requeriria conversion propia.
- Latencia y throughput estimados: no disponibles. Por el tamano (103 millones de parametros) se espera inferencia en CPU en el orden de decenas de tokens por segundo, pero es una estimacion no verificada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| SharperSwarm (reaperdoesntknow) | 103 M | no disponible | Apache 2.0 | Hugging Face, transformers | Arquitectura propietaria "swarm", sin benchmarks |
| GPT-2 (124 M) | 124 M | 1024 tokens | MIT | Hugging Face, transformers | Referencia clasica de modelos pequenos en ingles |
| TinyLlama-1.1B | 1,1 B | 2048 tokens | Apache 2.0 | Hugging Face, GGUF, llama.cpp | Mayor escala y ecosistema amplio de cuantizaciones |
| Qwen2.5-0.5B | 0,5 B | 32 768 tokens | Apache 2.0 | Hugging Face, GGUF, vLLM | Multilingue, contexto largo, benchmarks publicados |

La comparativa es aproximada: no se dispone de datos de rendimiento de SharperSwarm para confrontarlo con estas alternativas. A igualdad de orden de magnitud de parametros, los modelos citados ofrecen contexto documentado, cuantizaciones oficiales y evaluaciones publicas.

## Limitaciones y advertencias

- La model card declara explicitamente que se trata de un prototipo experimental de investigacion no destinado a produccion.
- Las afirmaciones de "AGI autoconsciente", "autoaprendizaje" y "motivacion intrinseca" no estan respaldadas por papers, benchmarks ni evaluaciones reproducibles; deben considerarse marketing o hipotesis del autor.
- Riesgo elevado de alucinacion: con 103 millones de parametros y entrenamiento sobre datasets pequenos y heterogeneos, la fidelidad factual sera baja.
- Solo soporta ingles; no hay capacidades multilingues declaradas.
- No se documenta la longitud de contexto, lo que impide planificar tareas de contexto largo.
- La model card menciona ejecucion de codigo en sandbox de Python; cualquier uso de tool-use debe aislarse en un entorno seguro.
- Sesgos conocidos: no disponibles, pero al entrenar sobre TinyStories y datasets reducidos es esperable un sesgo hacia narrativas simples y vocabulario limitado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la ausencia de garantias y de evaluaciones desaconseja su despliegue en produccion.
- El identificador del repositorio (`SharperSwarm`) no coincide con el nombre usado en los ejemplos de la model card (`reaperdoesntknow/SAGI`), lo que puede provocar errores al cargar el modelo.
- La model card apunta a una version nueva (`reaperdoesntknow/CasualSwarms`); conviene verificar cual es la version mantenida.

## Enlaces

- Hugging Face: https://huggingface.co/reaperdoesntknow/SharperSwarm
- Version nueva mencionada en la model card: https://huggingface.co/reaperdoesntknow/CasualSwarms
- Perfil del autor: https://huggingface.co/reaperdoesntknow
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset General-Knowledge: https://huggingface.co/datasets/MuskumPillerum/General-Knowledge
- Dataset DeepCoder-Preview-Dataset: https://huggingface.co/datasets/agentica-org/DeepCoder-Preview-Dataset
- Dataset KnowLogic: https://huggingface.co/datasets/tangyuhang/KnowLogic
