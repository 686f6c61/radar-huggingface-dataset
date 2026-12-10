# North-ML1/Aurora-Proelia-Thinking

## Resumen

Aurora Proelia Thinking es un ajuste fino experimental del modelo Aurora Proelia, un modelo de lenguaje causal en ingles de 207M de parametros desarrollado por North ML. Este checkpoint parte del modelo base `North-ML1/Aurora-Proelia` y se ha especializado en razonamiento matematico paso a paso mediante un ajuste fino supervisado con enmascaramiento de respuesta sobre 500 trazas verificadas de razonamiento matematico. El objetivo declarado es mejorar la resolucion de problemas multi-paso sin perder el comportamiento conversacional conciso del modelo original.

La relevancia de este modelo es acotada y debe entenderse en su contexto: se trata de un experimento de investigacion a pequena escala, no de un modelo de razonamiento de frontera. El autor lo presenta explicitamente como un fine-tune de investigacion, con 221.278.208 parametros reales en safetensors (frente a los 207M nominales del modelo base) y un repositorio de 0,9 GB. Su interes practico reside en servir como plataforma ligera para experimentar con tecnicas de destilacion de trazas de razonamiento en modelos pequenos y para prototipado local en hardware modesto.

El modelo esta entrenado exclusivamente en ingles, emplea la libreria transformers con codigo personalizado (`trust_remote_code=True`) y se distribuye bajo una licencia restrictiva que no concede derechos de codigo abierto. Con 14 descargas en el momento de la consulta y sin resultados de benchmarks publicados, debe tratarse como una pieza de investigacion reproducible mas que como un componente listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (causal-lm), arquitectura personalizada `ember_proelia` con `custom_code` |
| Parametros totales | 221.278.208 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el ejemplo de la model card usa `torch.float32`) |
| Idiomas soportados | Ingles (en) |
| Licencia | other (sin licencia de codigo abierto concedida; derechos reservados por North ML) |
| Formato de pesos | safetensors (repo de 0,9 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer causal autorregresivo con una arquitectura propia identificada como `ember_proelia`, que requiere cargar codigo personalizado desde el repositorio (`trust_remote_code=True`). No se dispone de informacion publica sobre el numero de capas, dimensiones ocultas, mecanismo de atencion ni vocabulario. El checkpoint Thinking hereda la arquitectura del modelo base Aurora Proelia y anade un ajuste fino especifico para razonamiento.

El entrenamiento consistio en un ajuste fino supervisado con enmascaramiento de respuesta (response-masked SFT) sobre 500 ejemplos verificados del subconjunto `default` del dataset `open-r1/OpenR1-Math-220k`, cuyas trazas fueron generadas por DeepSeek R1 y filtradas mediante verificacion matematica automatizada. Para preservar el comportamiento conversacional se anadio un conjunto de replay de 40 ejemplos de identidad, factuales y conversacionales de Proelia, repetidos dos veces. El entrenamiento se ejecuto en Apple Silicon con backend MPS, con una tasa de aprendizaje de 2e-7, y la perdida en el conjunto retenido bajo de 2.648 a 2.309. No se menciona uso de RLHF ni DPO, ni se detalla el volumen total de tokens de entrenamiento (aunque por el tamano del dataset, 500 ejemplos, es necesariamente reducido).

## Capacidades

- Generacion de texto conversacional en ingles con respuestas concisas, heredada del modelo base.
- Razonamiento matematico multi-paso: el ajuste fino busca producir trazas de resolucion de problemas, aunque el autor advierte que el modelo puede responder directamente sin mostrar el razonamiento visible.
- Resolucion de problemas tecnicos y de aritmetica basica en formato de chat.
- Plantilla de chat integrada (`apply_chat_template`) compatible con el formato de mensajes rol/contenido de transformers.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso autonomo: no disponible; el autor indica explicitamente que no es un agente autonomo.
- Capacidades multilingues: limitadas al ingles.
- Capacidades especiales: variante de "thinking" orientada a trazas de razonamiento matematico; sin vision ni audio.

## Casos de uso

- Prototipado de razonamiento matematico en local: el modelo permite experimentar con prompts de aritmetica y problemas de varios pasos en un portatil con Apple Silicon, usando el ejemplo de la model card como punto de partida.
- Investigacion sobre destilacion de trazas: sirve para estudiar como un modelo de 221M parametros absorbe trazas generadas por DeepSeek R1 y verificar empiricamente la perdida retenida reportada.
- Educacion y demostraciones: util para ilustrar en clase o talleres como un fine-tune pequeno modifica el comportamiento de un modelo base y que limites aparecen en aritmetica exacta.
- Evaluacion de pipelines de verificacion: al ser un modelo con errores frecuentes en calculo, es un buen banco de pruebas para capas de validacion automatica de respuestas en aplicaciones educativas.
- Generacion de borradores de soluciones tecnicas: para prompts de matematicas o problemas tecnicos donde un humano revisara y corregira la salida, integrado en un flujo con retrieval y validacion posterior.
- Comparacion de variantes de un mismo modelo base: permite contrastar el comportamiento conversacional de Aurora Proelia frente a su variante Thinking en tareas de chat y razonamiento, con el mismo tokenizador y plantilla.
- Experimentos de bajo coste en entornos con GPU consumer: su tamano permite ejecutar inferencia en CPU o en GPUs modestas, lo que lo hace adecuado para pruebas de concepto sin infraestructura dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato cuantitativo reportado por el autor es la perdida en conjunto retenido, que paso de 2.648 a 2.309 tras el ajuste fino. No hay cifras de MMLU, GSM8K, HumanEval ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 0,9 GB solo para pesos (221M parametros x 4 bytes), mas overhead de activaciones y cache; en la practica, menos de 2 GB en la mayoria de configuraciones.
- En cuantizacion de 8 bits o 4 bits, si se generan pesos compatibles, el modelo cabria en menos de 0,5 GB, aunque no se han publicado pesos cuantizados en el repositorio.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el autor entreno en Apple Silicon MPS, lo que indica que el modelo esta pensado para hardware de consumo.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con 4 GB o mas de VRAM, y tambien en CPU.
- Opciones de despliegue: transformers con `trust_remote_code=True` es la via documentada. No se confirma soporte de vLLM, llama.cpp, Ollama ni TGI, y la dependencia de codigo personalizado complica la conversion a GGUF.
- Latencia y throughput: no disponibles. El ejemplo de la model card usa `use_cache=False` y `do_sample=False`, lo que sugiere generacion determinista y sin cache KV, con impacto negativo en velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Aurora Proelia Thinking | 221M | no disponible | Razonamiento matematico via SFT | other (derechos reservados) | Hugging Face, 14 descargas |
| Aurora Proelia (base) | 207M | no disponible | Chat general en ingles | other | Hugging Face |
| SmolLM2-135M-Instruct | 135M | 8K (segun su model card publica) | Chat e instrucciones | Apache 2.0 | Hugging Face, ampliamente usado |
| Qwen2.5-0.5B-Instruct | 494M | 32K (segun su model card publica) | Chat multilingue e instrucciones | Apache 2.0 | Hugging Face, ampliamente usado |

La comparativa es orientativa: no existen datos de benchmarks publicados para Aurora Proelia Thinking que permitan una comparacion de rendimiento rigurosa con SmolLM2 o Qwen2.5. La diferencia principal frente a estos es la licencia restrictiva y la ausencia de ecosistema de cuantizaciones y herramientas de despliegue.

## Limitaciones y advertencias

- El autor advierte de errores frecuentes en aritmetica exacta, pruebas largas y hechos poco conocidos; no debe usarse como calculadora ni como fuente de verdad.
- Riesgo elevado de alucinacion en preguntas factuales o especializadas; se recomienda anadir una capa de retrieval y validar la respuesta final.
- Puede responder directamente sin mostrar traza de razonamiento, lo que reduce la utilidad del modo "thinking" en algunos prompts.
- Entrenado solo en ingles; no se garantiza un comportamiento correcto en castellano ni en otros idiomas.
- La licencia `other` no concede derechos de codigo abierto: la redistribucion y el uso comercial quedan reservados por North ML, por lo que no es apto para produccion sin acuerdo explicito.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor; conviene auditar el repositorio antes de desplegarlo.
- El ajuste fino se hizo sobre solo 500 ejemplos y 40 de replay, con una tasa de aprendizaje muy baja (2e-7); la mejora en razonamiento es limitada y no comparable a modelos de mayor escala.
- No hay informacion sobre sesgos, contexto maximo ni cuantizaciones oficiales, lo que dificulta planificar su integracion en pipelines existentes.
- El ejemplo de la model card desactiva la cache KV (`use_cache=False`), lo que penaliza la latencia en generaciones largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/North-ML1/Aurora-Proelia-Thinking
- Modelo base Aurora Proelia: https://huggingface.co/North-ML1/Aurora-Proelia
- Organizacion North ML: https://huggingface.co/North-ML1
- Dataset de razonamiento OpenR1-Math-220k: https://huggingface.co/datasets/open-r1/OpenR1-Math-220k
