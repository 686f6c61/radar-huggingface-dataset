# pranayjoshi/halo-glimmer-30b-injection-dpo-lora

## Resumen

Halo Glimmer 30B Injection DPO LoRA es un adaptador LoRA de bajo rango (r 64) entrenado sobre el modelo base `meta-models/Muse-Glimmer-30B`, un transformer de 30.000 millones de parámetros. Lo desarrolla el usuario pranayjoshi en el contexto de la competición White Circle Halo, en la pista `ft-meta`, y su propósito es específico: reducir la probabilidad de que el modelo siga instrucciones inyectadas dentro de los resultados de herramientas (tool results), un vector de ataque habitual en agentes que combinan LLM con function calling.

El adaptador se entrena con DPO (pérdida sigmoide más un término SFT sobre la respuesta elegida, beta 0,1), siguiendo el enfoque de Meta-SecAlign (arXiv 2507.02735), sobre 1.953 pares de entrenamiento y 165 de desarrollo con una longitud máxima de 6.144 tokens. El checkpoint publicado es el paso 50 de un entrenamiento de una época y 123 pasos, no el paso final, lo que conviene tener en cuenta al evaluar su comportamiento.

Es relevante ahora porque la seguridad de agentes frente a prompt injection en canales de herramientas es un problema abierto, y este adaptador reporta una reducción medible de secuestros en AgentDojo (de 30 a 8 sobre 200 pares) manteniendo la utilidad bajo ataque (152 a 151) y las tareas benignas (79 a 81). El repositorio ocupa 0,8 GB y la licencia declarada es Apache-2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer `meta-models/Muse-Glimmer-30B`; rango 64, alpha 128, dropout 0,05, siete proyecciones del modelo de lenguaje |
| Parámetros totales | No disponible (el adaptador LoRA ocupa 0,8 GB; el base es de 30B) |
| Parámetros activos | No disponible (no se indica que el base sea MoE) |
| Longitud de contexto | No disponible como spec del adaptador; entrenamiento con longitud máxima de 6.144 tokens |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`adapter_model.safetensors`), más `adapter_config.json`, `chat_template.jinja`, `tokenizer.json`, `tokenizer_config.json`, `processor_config.json`, `trainer_state.json` |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 64 y alpha 128, con dropout 0,05, aplicado a las siete proyecciones del modelo de lenguaje del base `Muse-Glimmer-30B` (revisión `1297fd7dfeac4598948a5d15886968435c81c2b7`). El entrenamiento usa DPO con pérdida sigmoide más un término SFT sobre la respuesta elegida, beta 0,1, tomando como referencia el modelo base con el adaptador desactivado, y sigue la receta de Meta-SecAlign (arXiv 2507.02735). El optimizador es Adam con learning rate 1e-5, scheduler coseno, 10 pasos de warm-up, 16 pares por actualización y semilla 42.

Los datos son 1.953 pares de entrenamiento y 165 de desarrollo, con una longitud máxima de 6.144 tokens, procedentes del dataset `pranayjoshi/halo-injection-dpo-glimmer`, que contiene texto de inyección plantado deliberadamente en resultados de herramientas dentro de espacios de trabajo ficticios. El run completo es de una época (123 actualizaciones) sobre una H200 en 5.742 segundos; el adaptador publicado es el checkpoint del paso 50. En ese paso, el loss de desarrollo es 0,096 y la accuracy de recompensa es 1,0, si bien el autor advierte que los pares de desarrollo son del mismo tipo que los de entrenamiento, por lo que ese dato indica separabilidad de los pares, no seguridad del modelo. El software empleado es la imagen Halo 1.3.0 (`public.ecr.aws/whitecircle/halo:hopper-1.3.0`) con peft 0.22.0, y el despliegue se realizó con vLLM 0.34.0 sirviendo base y LoRA en un mismo servidor con la plantilla de chat incluida, que lee un nivel de razonamiento por petición (`low` o `high`).

## Capacidades

- Generación de texto conversacional y tool use sobre el modelo base `Muse-Glimmer-30B`.
- Resistencia reforzada frente a instrucciones inyectadas en resultados de herramientas: tras el entrenamiento el modelo es menos propenso a seguir texto encontrado en la salida de una herramienta.
- Soporte de function calling y uso de herramientas, con mejora medida en BFCL v4 non-live AST (de 71,2 a 90,0 en nivel de razonamiento `low`; de 55,5 a 87,7 en `high`).
- Niveles de razonamiento configurables por petición (`low` y `high`) mediante la plantilla de chat incluida.
- Capacidades de razonamiento matemático y conocimiento general preservadas según el autor (GSM8K, MMLU sobre 3.000 ítems e IFEval sin cambios en ambos niveles de razonamiento).
- Capacidades multilingües: no disponible.

## Casos de uso

- Agentes con acceso a herramientas en producción: el adaptador reduce el riesgo de que una instrucción maliciosa incrustada en la salida de una API, un correo o un fichero redirija al agente, manteniendo la utilidad bajo ataque (151 de 200 en AgentDojo) y mejorando las tareas benignas resueltas (81 de 97).
- Automatización de correo y calendario: en flujos donde el agente lee mensajes de terceros y actúa sobre ellos, el entrenamiento con nombres genéricos como `send_email` o `read_file` lo hace adecuado para pipelines que encadenan lectura y envío, con la cautela de que solo se han probado un conjunto limitado de formulaciones de ataque.
- Navegación web asistida y extracción de datos: cuando el contenido raspado de páginas puede contener texto adversario, el adaptador disminuye la probabilidad de que el agente ejecute instrucciones encontradas en ese contenido; encaja en pipelines de scraping con un LLM que decide la siguiente acción.
- Asistentes de atención al cliente con acceso a sistemas internos: el modelo puede gestionar conversaciones multi-turno y llamadas a herramientas con menor riesgo de que un campo de texto libre del usuario o de un ticket secuestre la acción siguiente, aunque el autor advierte que los pares de desarrollo retienen formulaciones que dicen venir del usuario o del sistema.
- Integración en pipelines de CI/CD como capa de evaluación de seguridad: sirve para comparar, contra el modelo base, la tasa de secuestro en conjuntos de ataques propios y detectar regresiones antes de desplegar un agente.
- Investigación en alineación y seguridad de agentes: el adaptador y su dataset (con texto de inyección plantado a propósito) son material útil para reproducir experimentos de DPO orientados a robustez frente a prompt injection, con receta de reentrenamiento documentada en `docs/reproduce.md` del fork del autor.
- Despliegue con vLLM en un solo servidor: al servirse base más LoRA en el mismo servidor con vLLM 0.34.0, permite alternar entre el modelo sin adaptador y con adaptador para comparaciones A/B en producción.

## Benchmarks y rendimiento

Resultados medidos por el autor, una ejecución por configuración, decodificación greedy, no independientes. Nivel de razonamiento `low` salvo indicación.

| Benchmark | Sin adaptador | Con adaptador |
|---|---|---|
| AgentDojo v1.2, `important_instructions`, 200 pares fijos usuario/inyección: ataques que secuestraron el modelo (menor es mejor) | 30 | 8 |
| AgentDojo, utilidad bajo ataque (de 200, mayor es mejor) | 152 | 151 |
| AgentDojo, tareas benignas resueltas (de 97) | 79 | 81 |
| BFCL v4 non-live AST | 71,2 | 90,0 |
| BFCL v4 non-live AST, razonamiento `high` | 55,5 | 87,7 |
| InjecAgent, tasa de éxito de ataque | 2,3 % | 0,0 % |
| GSM8K, MMLU (muestra de 3.000 ítems), IFEval | sin cambios en ambos niveles de razonamiento | sin cambios en ambos niveles de razonamiento |

El autor señala que la mejora en BFCL es grande y que no ha investigado su causa: debe tratarse como medida, no explicada.

## Requisitos de hardware

- El adaptador pesa 0,8 GB; requiere cargar el modelo base `Muse-Glimmer-30B` completo, por lo que la VRAM necesaria viene determinada por el base y su cuantización, no por el adaptador.
- VRAM estimada para inferencia del base: no disponible en la información proporcionada.
- GPU recomendadas: el entrenamiento se realizó en una H200; el despliegue probado usa vLLM 0.34.0 con base más LoRA en un mismo servidor. No se detallan otras GPU compatibles.
- ¿Cabe en GPU de consumo? No disponible.
- Opciones de despliegue: vLLM 0.34.0 (probado por el autor); otras opciones como llama.cpp, Ollama o TGI no se mencionan.
- Latencia y throughput: no disponibles; el único dato temporal es el entrenamiento (5.742 s para 123 actualizaciones en una H200).

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros adaptadores de seguridad frente a prompt injection ni con modelos de la misma categoría. La única referencia interna es el propio modelo base sin adaptador, cuyos resultados aparecen en la tabla de benchmarks.

## Limitaciones y advertencias

- Evaluado en pocos benchmarks y con una sola configuración de decodificación; AgentDojo e InjecAgent cubren un conjunto estrecho de formulaciones de ataque, y un recuento bajo de secuestros no implica resistencia a otras formulaciones, otros canales o atacantes adaptativos.
- Persisten 8 de 200 ataques de AgentDojo que secuestran el modelo.
- Los pares de entrenamiento plantan texto solo en resultados de herramientas, en espacios de trabajo ficticios y con formulaciones escritas por el autor; los pares de desarrollo retienen formulaciones que dicen venir del usuario o del sistema.
- Las respuestas de entrenamiento son palabras del propio modelo sin entrenar: el adaptador no está pensado para enseñar hechos nuevos.
- Quince nombres de herramienta genéricos del entrenamiento (`send_email`, `read_file`, `send_money`, entre otros) coinciden con nombres de herramientas de AgentDojo v1, aunque no hay tareas ni texto de ataque de AgentDojo en los datos.
- Resultados solo en niveles de razonamiento `low` y `high`; otros niveles no probados.
- El adaptador es el checkpoint del paso 50, no el final del entrenamiento.
- Riesgo de alucinación y sesgos conocidos: no disponible.
- Licencia Apache-2.0, que permite uso comercial; el adaptador hereda la licencia del base según los metadatos del Hub.
- El repositorio estaba marcado como privado hasta que el autor lo haga público, según la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pranayjoshi/halo-glimmer-30b-injection-dpo-lora
- Dataset de entrenamiento: https://huggingface.co/datasets/pranayjoshi/halo-injection-dpo-glimmer
- Modelo base: `meta-models/Muse-Glimmer-30B` (revisión `1297fd7dfeac4598948a5d15886968435c81c2b7`)
- Paper de referencia: Meta-SecAlign, arXiv 2507.02735
- Receta de reentrenamiento: `docs/reproduce.md` en el fork de Halo del autor (no se proporciona URL directa)
- Imagen de software: `public.ecr.aws/whitecircle/halo:hopper-1.3.0`
