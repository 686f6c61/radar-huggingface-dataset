# w373q8u/LucIA_test3

## Resumen

LucIA 3.5 0.8B es un ajuste fino (fine-tune) del modelo Qwen/Qwen3.5-0.8B, desarrollado por el usuario w373q8u y publicado en Hugging Face. Se trata de un modelo multimodal de tipo image-text-to-text orientado a la extension LucIA, cuyo procesamiento se ejecuta de forma local en el navegador mediante WebGPU (WebLLM), sin depender de servidores externos. El ajuste se realizo con LoRA sobre un corpus bilingue espanol/ingles compuesto por prompts de produccion, uso de herramientas del modo Agente y respuestas en formato JSON.

El modelo cuenta con 852.985.920 parametros reales (segun los pesos en safetensors), lo que lo situa en la categoria de modelos pequenos, aptos para inferencia en el cliente. Su proposito principal es servir como motor conversacional y de invocacion de herramientas dentro de la extension LucIA, con capacidad de procesar imagenes y texto de entrada.

Es relevante porque ejemplifica la tendencia de fine-tunes comunitarios de bajo coste pensados para despliegue en el navegador, con licencia Apache-2.0 heredada del modelo base. No es un modelo oficial de Qwen/Alibaba y el autor advierte explicitamente de que puede cometer errores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), derivada de Qwen3.5-0.8B; no se detalla la arquitectura interna en la informacion disponible |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors; orientado a WebLLM/WebGPU) |
| Idiomas soportados | no disponible oficialmente; el corpus de ajuste es bilingue ES/EN |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, un modelo de ~0,85 mil millones de parametros con capacidad multimodal (entrada de imagen y texto). Sobre esa base se aplico un ajuste fino con LoRA, segun indica la model card, empleando un corpus bilingue espanol/ingles compuesto por prompts de produccion, ejemplos de uso de herramientas del modo Agente y respuestas en formato JSON.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset, el rango de LoRA, la tasa de aprendizaje ni si hubo etapas de RLHF o DPO. Tampoco se detalla la arquitectura interna (atencion, tipo de positional encoding, etc.) mas alla de su naturaleza transformer multimodal. La innovacion practica del proyecto reside en su orientacion al despliegue en navegador mediante WebGPU (WebLLM), con procesamiento 100% local.

## Capacidades

- Generacion de texto conversacional en espanol e ingles (idiomas del corpus de ajuste).
- Procesamiento de entrada multimodal image-text-to-text (imagenes y texto).
- Uso de herramientas (tool calling) en el modo Agente, segun el corpus de entrenamiento.
- Generacion de respuestas estructuradas en formato JSON.
- Razonamiento multi-paso orientado a agentes, segun los ejemplos de entrenamiento.
- Ejecucion local en el navegador mediante WebGPU/WebLLM, sin servidores.
- Capacidades de codigo, matematicas o thinking mode: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente conversacional embebido en navegador: el modelo puede gestionar dialogos multi-turno dentro de la extension LucIA ejecutandose localmente con WebGPU, sin enviar datos a servidores externos, lo que resulta adecuado por privacidad y por su tamano reducido.
- Invocacion de herramientas en el cliente: gracias al ajuste sobre ejemplos del modo Agente, puede emitir llamadas a funciones y estructurar la respuesta, integrandose en flujos de automatizacion del navegador.
- Generacion de JSON estructurado: util para rellenar formularios, extraer campos o producir respuestas parseables en aplicaciones web, dado el entrenamiento especifico en formato JSON.
- Descripcion y analisis de imagenes en local: al ser image-text-to-text, puede procesar capturas o imagenes del usuario y devolver texto descriptivo sin salir del navegador.
- Prototipado rapido de agentes web: su tamano (~0,85B) y su licencia Apache-2.0 permiten experimentar con agentes conversacionales de bajo coste en entornos de desarrollo.
- Traduccion y asistencia bilingue ES/EN: el corpus de ajuste bilingue lo hace util para tareas de asistencia en ambos idiomas, con la cautela de verificar la calidad.
- Educacion y demos interactivas: permite desplegar asistentes de demostracion en paginas web sin infraestructura de servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Por el tamano (~0,85B parametros), en precision de 16 bits requeriria del orden de 1,7 GB de memoria; en cuantizaciones de 8 o 4 bits, aproximadamente 0,9 GB y 0,5 GB respectivamente (estimaciones orientativas, no confirmadas por el autor).
- GPU recomendadas: no disponibles. El modelo esta pensado para ejecucion en navegador con WebGPU, por lo que depende de la GPU del cliente y del soporte WebGPU del navegador.
- Cabe en GPU de consumo: previsiblemente si, dado su tamano, aunque no se confirma en la informacion.
- Opciones de despliegue: transformers (libreria declarada), WebLLM/WebGPU (objetivo del proyecto). No se confirma soporte de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| LucIA 3.5 0.8B (este) | 852.985.920 | no disponible | Apache-2.0 | Fine-tune comunitario multimodal para WebLLM |
| Qwen/Qwen3.5-0.8B (base) | ~0,8B | no disponible | no disponible | Modelo base multimodal de Qwen |
| Otros fine-tunes de Qwen3.5-0.8B | variable | no disponible | variable | Ajustes comunitarios |

No se dispone de datos de rendimiento comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- El autor advierte de que el modelo puede cometer errores y que deben verificarse siempre las respuestas.
- No es un modelo oficial de Qwen/Alibaba; es un fine-tune comunitario sin garantias de calidad.
- Riesgo de alucinacion inherente a modelos de este tamano, especialmente en tareas de razonamiento complejo.
- Idiomas soportados no declarados oficialmente; el ajuste se limita a espanol e ingles.
- Longitud de contexto no documentada, lo que dificulta planificar conversaciones largas.
- Su uso esta orientado a WebGPU/WebLLM; el rendimiento depende del navegador y del hardware del cliente.
- Licencia Apache-2.0 permite uso comercial, pero al derivar de un modelo base cuyos terminos no se detallan, conviene verificar la licencia del modelo original antes de produccion.

## Enlaces

- Hugging Face: https://huggingface.co/w373q8u/LucIA_test3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
