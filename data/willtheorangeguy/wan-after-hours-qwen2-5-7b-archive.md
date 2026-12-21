# willtheorangeguy/wan-after-hours-qwen2.5-7b-archive

## Resumen

WAN After Hours · archive es un adaptador LoRA (entrenado con QLoRA) sobre el modelo base Qwen2.5-7B-Instruct, publicado por el usuario willtheorangeguy. El adaptador está ajustado para generar diálogos ficticios de dos presentadores sobre temas tecnológicos, imitando el estilo de un programa de discusión. No es un modelo independiente: requiere cargar el modelo base Qwen2.5-7B-Instruct junto con el adaptador PEFT.

El repositorio incluye pesos del adaptador en formato safetensors y una versión alternativa en GGUF (adapter.gguf) para su uso con llama.cpp mediante la opción --lora. El entrenamiento se realizó durante una época sobre 833 ejemplos etiquetados automáticamente, muestreados de 736 episodios, e incluye ejemplos de un solo presentador cuando no había un intercambio fiable entre dos. El autor advierte de que las etiquetas y ventanas de audio son imperfectas y que el texto generado puede reproducir fragmentos de diálogo grabado.

Su relevancia es limitada: se trata de un experimento de ajuste fino con fines creativos o de archivo, sin licencia declarada, con 0 descargas y 0 likes en el momento de la consulta. Resulta útil como ejemplo de QLoRA aplicado a generación de diálogo con estilo, pero no está pensado para producción ni para tareas generales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre Qwen2.5-7B-Instruct (transformer decoder-only con atención completa y RoPE, según el modelo base) |
| Parametros totales | No disponible (el adaptador LoRA no declara recuento; el modelo base Qwen2.5-7B-Instruct tiene 7,6 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información del adaptador (el modelo base Qwen2.5-7B-Instruct soporta hasta 131 072 tokens) |
| Tipos de cuantizacion | El adaptador se distribuye en safetensors y GGUF; el modelo base se carga en 4 bits (bnb-4bit) o en la cuantización GGUF que se elija |
| Idiomas soportados | Inglés (según la model card) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (PEFT) y GGUF (adapter.gguf) |

## Arquitectura y entrenamiento

El adaptador se entrenó con QLoRA sobre unsloth/Qwen2.5-7B-Instruct-bnb-4bit, es decir, el modelo base Qwen2.5-7B-Instruct cuantizado a 4 bits. Se trata de un ajuste LoRA de bajo rango que añade pesos entrenables a las capas del transformer sin modificar los pesos originales. El conjunto de entrenamiento consta de 833 ejemplos etiquetados automáticamente, extraídos de 736 episodios, con una sola época de entrenamiento.

El autor indica que las ventanas de audio y las etiquetas son imperfectas, que el conjunto de datos no se incluye y que el modelo puede reproducir fragmentos de diálogo grabado. No se especifican hiperparámetros de LoRA (rango, alpha, capas objetivo), ni la composición exacta del dataset, ni si hubo etapas de alineación adicionales como RLHF o DPO. La innovación técnica es mínima: se trata de un ajuste de estilo sobre un modelo instructivo existente.

## Capacidades

- Generación de texto en inglés con estilo de diálogo entre dos presentadores ficticios sobre temas tecnológicos.
- Soporte de prompts estructurados con campos como "Topic:", "Panel:" y número de turnos solicitado.
- Generación de turnos concisos y alternos entre presentadores.
- Capacidad de producir ejemplos con un solo presentador cuando el prompt lo indica.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidades multilingües: solo inglés según la model card.
- No se documenta ninguna capacidad especial más allá del ajuste de estilo conversacional.

## Casos de uso

- Generación de guiones ficticios para pódcast tecnológico: el adaptador produce diálogos de dos presentadores a partir de un tema y una lista de nombres, útil para prototipos de contenido o archivo creativo.
- Simulación de debates sobre temas técnicos: se puede pedir un número fijo de turnos sobre una pregunta concreta (por ejemplo, "Should laptop GPUs be replaceable?") y obtener un intercambio breve con estilo de programa.
- Pruebas de estilo conversacional en investigación: sirve como banco de pruebas para estudiar cómo un LoRA de bajo rango modifica el tono y la estructura de un modelo instructivo sin reentrenar el base.
- Generación de material de archivo para proyectos de preservación de audio: el adaptador puede ayudar a reconstruir o completar fragmentos de diálogo a partir de transcripciones, siempre revisando posibles memorizaciones.
- Experimentos de QLoRA reproducibles: el repositorio documenta un flujo completo (base bnb-4bit, adaptador PEFT, exportación a GGUF) que puede replicarse con otros corpus de diálogo.
- Integración en pipelines de llama.cpp con --lora: permite cargar el adaptador junto a un GGUF de Qwen2.5-7B-Instruct en entornos locales sin GPU dedicada, para generar diálogos de prueba.
- Evaluación de riesgos de memorización: el propio autor sugiere revisar el texto generado antes de compartirlo, lo que convierte al adaptador en un caso práctico para estudiar la fuga de datos de entrenamiento en LoRA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador en concreto. Como referencia, el modelo base Qwen2.5-7B-Instruct en 4 bits (bnb-4bit) requiere aproximadamente 5-6 GB de VRAM para los pesos, más overhead de contexto y activaciones; en GGUF Q4_K_M ronda los 4,5-5 GB.
- GPU recomendadas: no disponible en la información del adaptador. Para el modelo base en 4 bits, una RTX 3060 de 12 GB o superior es suficiente; una RTX 4090, A100 o H100 ofrecen margen amplio para contextos largos y mayor throughput.
- Cabe en GPU de consumo: sí, el modelo base en 4 bits o GGUF Q4 cabe en tarjetas de 8-12 GB (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090).
- Opciones de despliegue: PEFT con transformers (cargando el base y el adaptador), llama.cpp con --lora sobre un GGUF de Qwen2.5-7B-Instruct, y potencialmente vLLM u Ollama si se fusiona el adaptador con el base (no documentado en la model card).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WAN After Hours · archive (este adaptador) | Adaptador LoRA sobre Qwen2.5-7B-Instruct (7,6 B en el base) | No disponible en el adaptador (131 072 en el base) | Sin benchmarks publicados | No disponible | Hugging Face, 0 descargas |
| Qwen2.5-7B-Instruct (modelo base) | 7,6 B | 131 072 tokens | Benchmarks públicos de Qwen2.5-7B-Instruct (no incluidos aquí) | Apache 2.0 (según el modelo base) | Hugging Face, ampliamente usado |
| unsloth/Qwen2.5-7B-Instruct-bnb-4bit | 7,6 B (4 bits) | 131 072 tokens | Similar al base en 4 bits | Apache 2.0 (según el modelo base) | Hugging Face |
| Adaptadores LoRA de diálogo similares | Variable | Depende del base | No disponible | Variable | No disponible |

La comparativa se limita al modelo base y su versión cuantizada, ya que no se han identificado adaptadores LoRA comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados explícitamente, pero el corpus proviene de un programa concreto y puede heredar sesgos de sus presentadores y temas.
- Riesgo de alucinación: alto en el sentido de que el modelo genera afirmaciones ficticias por diseño; el autor advierte de que las declaraciones generadas son ficticias y pueden ser inexactas.
- Riesgo de memorización: el autor indica que el texto generado puede reproducir fragmentos de diálogo grabado y recomienda revisar las frases memorizadas antes de compartir.
- Limitaciones de contexto o idioma: solo inglés; no se documenta la longitud de contexto efectiva del adaptador.
- Restricciones de licencia: la licencia no está disponible, lo que impide determinar si se permite uso comercial. El modelo base Qwen2.5-7B-Instruct es Apache 2.0, pero el adaptador no declara licencia propia.
- Caveats para producción: es un adaptador experimental, no un modelo independiente; requiere el modelo base; las etiquetas de entrenamiento son automáticas e imperfectas; no debe atribuirse el contenido generado a los presentadores reales; el repositorio tiene 0 descargas y 0 likes, sin validación comunitaria.
- El recuento de parámetros no está verificado y no debe inferirse tamaño de pesos ni VRAM a partir del tamaño del repositorio (0,2 GB).

## Enlaces

- Hugging Face: https://huggingface.co/willtheorangeguy/wan-after-hours-qwen2.5-7b-archive
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-7B-Instruct-bnb-4bit
- Modelo base original (Qwen2.5-7B-Instruct): no se proporciona enlace en la información disponible
- Paper, blog, repositorio o demo adicionales: no disponible
