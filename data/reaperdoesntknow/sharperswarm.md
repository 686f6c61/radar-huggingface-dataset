# reaperdoesntknow/SharperSwarm

## Resumen
SharperSwarm (identificado en su model card como SAGI V3.2, "Swarm AGI") es un modelo de lenguaje causal de tipo transformer desarrollado por el usuario reaperdoesntknow, publicado bajo el paraguas de Convergent Intelligence LLC. Su propuesta es integrar dinamicas de inteligencia de enjambre en la arquitectura: varios "agentes" internos (la model card menciona 20 en el bloque Swarm Core) que colaboran mediante enrutamiento diferenciable, mecanismos de confianza y memoria compartida.

El modelo tiene 103.177.597 parametros de pesos completos segun los metadatos del Hub y un repositorio de 0,4 GB, lo que indica pesos en fp32. La model card anade una capa de autoevaluacion con predictor de rendimiento, analizador de brechas de habilidad y generador de curriculo automatico, asi como una taxonomia de 24 habilidades. La longitud de contexto no se especifica en la informacion disponible.

Es relevante para desarrolladores e investigadores por su caracter de prototipo experimental abierto (Apache 2.0) que plantea un enfoque alternativo al escalado clasico de parametros, con enfasis en ejecucion en CPU y en fp32. El propio autor advierte de que no esta pensado para produccion y remite a una version posterior llamada CasualSwarms.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de lenguaje causal con "Swarm Core" (20 agentes internos, enrutamiento diferenciable y activacion basada en confianza) y capa de autoevaluacion |
| Parametros totales | 103.177.597 (metadatos del Hub) |
| Parametros activos | No disponible (no se describe como MoE con activacion dispersa) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repo se distribuye en fp32; no se documentan variantes cuantizadas) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento
La model card describe una arquitectura en tres capas: una capa de autoevaluacion (predictor de rendimiento, analizador de brechas de habilidad, generador de curriculo automatico, detector de errores en tiempo real y detector de limites de capacidad), un "AGI Core" con siete subsistemas (memoria jerarquica, modelo causal del mundo, meta-aprendiz, biblioteca de conceptos, motor de reflexion, razonador de incertidumbre y autoaprendizaje adversario) y un "Swarm Core" con 20 agentes vectorizados, enrutamiento diferenciable, gestion dinamica de recursos y activacion basada en confianza. El flujo de decision descrito pasa por preevaluacion, ejecucion, monitorizacion en tiempo real, postevaluacion y aprendizaje.

Los datasets listados en la model card son roneneldan/TinyStories, openai/gsm8k, MuskumPillerum/General-Knowledge, agentica-org/DeepCoder-Preview-Dataset y tangyuhang/KnowLogic. No se informa del numero de tokens de entrenamiento, de la composicion exacta del dataset ni de si se aplicaron fases de RLHF o DPO. Tampoco se documentan innovaciones verificadas de inferencia como decodificacion especulativa o atencion lineal. La model card declara capacidades de uso de herramientas con sandbox de Python, pero no se aportan detalles tecnicos de implementacion.

## Capacidades
- Generacion de texto en ingles con `pipeline_tag: text-generation` y carga estandar via `transformers` (`AutoModelForCausalLM`).
- Razonamiento y resolucion de problemas matematicos, coherente con el dataset gsm8k declarado (sin datos de rendimiento publicados).
- Generacion y comprension de codigo, coherente con DeepCoder-Preview-Dataset y las habilidades de sintaxis, diseno de algoritmos, depuracion y optimizacion que enumera la model card.
- Uso de herramientas (tool use) con sandbox de Python, segun la seccion de seguridad de la model card; el autor recomienda precaucion.
- Taxonomia de 24 habilidades declarada en cinco areas: cognicion, conocimiento, codigo, creatividad, planificacion y metacognicion.
- Comportamiento de agente y razonamiento multietapa segun la descripcion del flujo de decision de cinco fases.
- Autoevaluacion declarada: prediccion de exito, deteccion de errores en tiempo real y generacion de curriculo propio.
- Capacidad multilingue limitada al ingles: no se documentan otros idiomas.
- Compatible con endpoints de Hugging Face (etiqueta `endpoints_compatible`).

## Casos de uso
- Prototipado e investigacion academica de enrutamiento tipo enjambre: el modelo permite experimentar con activacion basada en confianza y enrutamiento diferenciable sobre un checkpoint pequeno (103 M de parametros) que cabe en un equipo domestico.
- Evaluacion de mecanismos de autoevaluacion en LLM: util para medir si las predicciones de exito y la deteccion de errores declaradas correlationan con el resultado real en tareas controladas de generacion.
- Generacion de codigo en entornos de pruebas: con 103 M de parametros y soporte de tool calling declarado, sirve para validar pipelines de ejecucion de codigo asistida en un sandbox antes de pasar a modelos mayores.
- Experimentos de curriculo de aprendizaje automatico: el generador de curriculo automatico de la model card facilita estudiar estrategias de autoentrenamiento sobre tareas sinteticas derivadas de TinyStories y GSM8K.
- Docencia y formacion en arquitecturas transformer: un checkpoint de 0,4 GB en fp32 ejecutable en CPU es adecuado para demostraciones en aula de inferencia autoregresiva y atencion.
- Base para fine-tuning en tareas de razonamiento de juguete: su tamano permite iteraciones rapidas de ajuste supervisado en GPU consumer antes de migrar a modelos de mayor escala.
- Pruebas de integracion en aplicaciones de chat en ingles: mediante el pipeline estandar de transformers se puede montar una API de generacion de texto para validar el flujo de extremo a extremo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. Aunque la model card menciona gsm8k y deepcoder como datasets y describe tasas de exito predictivas en su capa de autoevaluacion, no se aportan cifras comparables (MMLU, HumanEval, GSM8K u otras) para este checkpoint.

## Requisitos de hardware
- VRAM estimada para inferencia en fp32: aproximadamente 0,4 GB de pesos, con overhead adicional de activaciones y cache KV segun la longitud de secuencia; cifra exacta de contexto no disponible.
- GPU recomendadas: cualquier GPU con >= 1 GB de VRAM es suficiente; el modelo esta etiquetado como compatible con CPU.
- Cabe en GPU consumer: si, en cualquier GPU moderna (RTX 20/30/40 series, incluso iGPU con suficiente memoria compartida).
- Opciones de despliegue: carga directa con `transformers`; no se confirma soporte documentado de vLLM, llama.cpp, Ollama, TGI ni de formatos GGUF (solo safetensors).
- Latencia y throughput estimados: no se han publicado datos. Con 103 M de parametros la generacion en CPU debe ser viable, pero no se documentan mediciones.

## Comparativa con modelos similares
No disponible: la informacion proporcionada no incluye modelos comparables de la misma categoria con datos verificables. El autor menciona una version posterior del mismo linaje (reaperdoesntknow/CasualSwarms) y la model card incluye una tabla de descargas del "laboratorio", pero no ofrece cifras de parametros, contexto ni rendimiento de esas alternativas.

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| SharperSwarm (SAGI V3.2) | 103.177.597 | No disponible | Apache 2.0 | Disponible |
| CasualSwarms (reaperdoesntknow) | No disponible | No disponible | No disponible | Anunciado como nueva version |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias
- Prototipo experimental: la propia model card indica explicitamente que no esta destinado a uso en produccion.
- Solo ingles: la etiqueta de idiomas es exclusivamente `en`, sin evidencia de soporte multilingue.
- Longitud de contexto no documentada: no se puede planificar el uso en conversaciones o documentos largos sin medirla previamente.
- Riesgo de alucinacion: no hay benchmarks publicados ni evaluacion de fidelidad, por lo que la calidad de la generacion no esta contrastada.
- Capacidades declaradas no verificadas: las funciones de autoevaluacion, deteccion de errores en tiempo real y curriculo autonomico aparecen en la model card sin datos de soporte.
- Ejecucion de codigo: la model card advierte de que incluye capacidades de tool use con sandbox de Python y recomienda precaucion; en produccion seria necesario aislar la ejecucion.
- Sistemas auto-mejorables: el autor senala que estos sistemas pueden mostrar patrones de crecimiento impredecibles.
- Sesgos: no hay informacion sobre datos de filtrado o analisis de sesgos en los datasets declarados (TinyStories, GSM8K, General-Knowledge, DeepCoder-Preview-Dataset, KnowLogic).
- Coherencia de identificadores: la model card describe el modelo como SAGI/Swarm-8 V3.2, mientras que el repositorio se llama SharperSwarm y el ejemplo de codigo carga `reaperdoesntknow/SAGI`; conviene verificar el repo efectivo antes de integrarlo.
- Licencia Apache 2.0 permite uso comercial con atribucion, pero el caracter experimental del checkpoint desaconseja su empleo directo en produccion.

## Enlaces
- Hugging Face: https://huggingface.co/reaperdoesntknow/SharperSwarm
- Version posterior anunciada en la model card: reaperdoesntknow/CasualSwarms (no se proporciona URL en la informacion)
- Perfil del autor: https://huggingface.co/reaperdoesntknow
- Organizacion referida en la model card: Convergent Intelligence LLC, Research Division (sin URL adicional)
- Datasets declarados: roneneldan/TinyStories, openai/gsm8k, MuskumPillerum/General-Knowledge, agentica-org/DeepCoder-Preview-Dataset, tangyuhang/KnowLogic (hospedados en Hugging Face)
- Paper, blog, demo o repositorio adicionales: no disponibles en la informacion proporcionada
