# reaperdoesntknow/SharperSwarm

## Resumen

SharperSwarm es un modelo de lenguaje causal publicado por el usuario reaperdoesntknow bajo el paraguas de "Convergent Intelligence LLC: Research Division". Segun la model card, se presenta como SAGI V3.2 (Swarm AGI), una arquitectura que combina dinamicas de inteligencia de enjambre con un transformer, integrando multiples "agentes" internos con enrutamiento diferenciable, mecanismos de confianza y memoria compartida. El modelo se distribuye con licencia Apache 2.0 y esta orientado exclusivamente al idioma ingles.

A pesar de la retorica de la model card (que habla de "AGI autoconsciente", capas de autoevaluacion y 20 agentes internos), los datos reales del repositorio indican un modelo de apenas 103,2 millones de parametros y un peso total de 0,4 GB en safetensors. Esto lo situa en la categoria de modelos pequenos, muy lejos de las capacidades que sugiere la documentacion. La model card incluye ademas etiquetas como `cpu`, `fp32` y `convergent`, y apunta a una version posterior llamada CasualSwarms.

El modelo es relevante unicamente como curiosidad o como ejemplo de model card sobredimensionada respecto a las especificaciones reales. No debe confundirse con un modelo de produccion: el propio autor lo etiqueta como "prototipo de investigacion experimental" y advierte de que no esta pensado para uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con "dinamicas de enjambre" (segun la model card); no verificable en detalle |
| Parametros totales | 103.177.597 (aprox. 103 M) |
| Parametros activos | no disponible (no se declara MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en fp32 segun tags) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card describe una arquitectura denominada "Swarm-8 V3.2" que superpone tres bloques: una capa de autoevaluacion (predictor de rendimiento, analizador de carencias, generador de curriculo automatico, detector de errores en tiempo real), un "nucleo AGI" con siete subsistemas (memoria jerarquica, modelo causal del mundo, meta-aprendiz, biblioteca de conceptos, motor de reflexion, razonador de incertidumbre y autojuego adversarial) y un "nucleo de enjambre" con 20 agentes vectorizados y enrutamiento diferenciable. No se aportan detalles verificables sobre el numero de capas, dimensiones ocultas, cabezas de atencion ni funcion de activacion.

En cuanto a datos de entrenamiento, la model card lista los datasets `roneneldan/TinyStories`, `openai/gsm8k`, `MuskumPillerum/General-Knowledge`, `agentica-org/DeepCoder-Preview-Dataset` y `tangyuhang/KnowLogic`. No se especifica el numero de tokens procesados, la composicion exacta del dataset ni si hubo fases de RLHF o DPO. Dado el tamano del modelo (103 M de parametros), es plausible que el entrenamiento haya sido limitado, pero no hay datos publicados que lo confirmen.

## Capacidades

- Generacion de texto en ingles (pipeline `text-generation`).
- Razonamiento basico y respuesta a preguntas, segun los datasets declarados (GSM8K, conocimiento general).
- Generacion de codigo, segun la inclusion del dataset DeepCoder-Preview.
- Soporte declarado de tool calling / uso de herramientas (la model card menciona un sandbox de Python).
- Capacidades de agente y razonamiento multi-paso, segun la descripcion de "flujo de decision" en cinco fases.
- "Taxonomia de 24 habilidades" que incluye cognicion, conocimiento, codigo, creatividad, planificacion y metacognicion (declarado, no verificable).
- Capacidades multilingues: no disponibles; solo se declara ingles.

## Casos de uso

- Prototipado educativo de arquitecturas tipo enjambre: util para experimentar con la implementacion descrita en la model card en entornos de investigacion, dado su reducido tamano y su licencia permisiva.
- Generacion de texto corto en ingles: el modelo puede emplearse para completar prompts sencillos o generar parrafos breves en tareas de demostracion.
- Experimentos de evaluacion de model cards: sirve como caso de estudio sobre la discrepancia entre documentacion y especificaciones reales.
- Pruebas de integracion con la libreria transformers: al cargarse con `AutoModelForCausalLM`, puede usarse para validar pipelines de inferencia en CPU con fp32.
- Generacion de codigo a pequena escala en entornos de prueba: el dataset DeepCoder sugiere cierto entrenamiento en codigo, aunque sin garantias de calidad.
- Investigacion sobre mecanismos de autoevaluacion: la capa de "autoevaluacion" descrita puede inspirar experimentos academicos, aunque su implementacion real no esta documentada.
- Despliegue en dispositivos con recursos muy limitados: con 103 M de parametros y 0,4 GB de pesos, cabe en CPU y en GPUs de gama baja para tareas de demostracion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4 GB en fp32 (pesos completos); menos de 0,2 GB en cuantizacion de 8 bits, aunque no se declaran cuantizaciones oficiales.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria; tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer (GTX 1050, RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: transformers (libreria declarada), potencialmente llama.cpp u Ollama si se generan pesos GGUF (no disponibles oficialmente); vLLM y TGI no estan confirmados para esta arquitectura.
- Latencia y throughput estimados: no disponibles. Por el tamano, se espera una latencia baja en CPU y muy baja en GPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| SharperSwarm (SAGI V3.2) | 103 M | no disponible | Apache 2.0 | Hugging Face |
| TinyLlama-1.1B | 1,1 B | 2048 tokens | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B | 0,5 B | 32.768 tokens | Apache 2.0 | Hugging Face |
| SmolLM-135M | 135 M | 2048 tokens | Apache 2.0 | Hugging Face |

La comparativa se limita a modelos de la misma escala (decenas o cientos de millones de parametros). SharperSwarm es el mas pequeno de la lista y el unico sin contexto declarado ni benchmarks publicados; los demas cuentan con evaluaciones estandar y documentacion tecnica detallada.

## Limitaciones y advertencias

- La model card emplea terminos como "AGI autoconsciente" y "automejora" que no se corresponden con las especificaciones reales (103 M de parametros); tratese como material promocional, no como descripcion tecnica.
- No se han publicado benchmarks, por lo que no hay evidencia de rendimiento en tareas estandar.
- El modelo solo declara soporte de ingles; el rendimiento en castellano u otros idiomas es previsiblemente muy limitado.
- Riesgo elevado de alucinacion y de respuestas incoherentes dado el reducido tamano y la falta de datos de entrenamiento verificables.
- La model card advierte de que es un "prototipo de investigacion experimental" no apto para produccion.
- La capacidad de ejecucion de codigo en sandbox de Python supone un riesgo de seguridad si se habilita sin aislamiento adecuado.
- La licencia Apache 2.0 permite uso comercial, pero la falta de garantias y de benchmarks desaconseja su uso en entornos productivos.
- Existe una version posterior (`reaperdoesntknow/CasualSwarms`) que el autor recomienda; la version actual puede quedar obsoleta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/SharperSwarm
- Version posterior recomendada: https://huggingface.co/reaperdoesntknow/CasualSwarms
- Perfil del autor: https://huggingface.co/reaperdoesntknow
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset General-Knowledge: https://huggingface.co/datasets/MuskumPillerum/General-Knowledge
- Dataset DeepCoder-Preview: https://huggingface.co/datasets/agentica-org/DeepCoder-Preview-Dataset
- Dataset KnowLogic: https://huggingface.co/datasets/tangyuhang/KnowLogic
