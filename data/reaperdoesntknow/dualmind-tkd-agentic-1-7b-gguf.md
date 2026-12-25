# reaperdoesntknow/DualMind-TKD-Agentic-1.7B-GGUF

## Resumen

DualMind-TKD-Agentic-1.7B-GGUF es un modelo de lenguaje de 1.700 millones de parametros distribuido en formato GGUF por el usuario reaperdoesntknow. Segun los metadatos del Hub, deriva de la familia Qwen3 y ha sido afinado y convertido a GGUF mediante Unsloth, con la intencion declarada de servir como modelo conversacional orientado a agentes.

La ficha no cuenta con informacion sobre datos de entrenamiento, licencia, idiomas ni evaluaciones. El repositorio ocupa 8,7 GB e incluye tres cuantizaciones (Q4_K_M, Q6_K y Q8_0). Su relevancia practica reside en que un modelo de 1,7B en GGUF puede ejecutarse en CPU o en GPU de consumo, integrarse en llama.cpp y desplegarse detras de un endpoint compatible, lo que lo hace apto para prototipos de agentes y flujos conversacionales con recursos limitados, siempre que el usuario verifique la licencia antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen3 (inferida de la etiqueta "qwen3"); detalles internos no disponibles |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q6_K, Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de una base Qwen3 de 1,7B de parametros y ha sido afinado y convertido a GGUF con Unsloth, segun la model card. El sufijo "Agentic" y la etiqueta "conversational" indican un ajuste orientado a conversacion y uso de agentes, pero no se documenta la metodologia de fine-tuning, la composicion del dataset, el numero de tokens de entrenamiento ni si se emplearon tecnicas de RLHF o DPO. Tampoco se detalla si se aplico alguna innovacion tecnica concreta (decodificacion especulativa, atencion lineal, mezcla de expertos o similar).

La informacion disponible permite confirmar unicamente que el modelo se ejecuta con llama.cpp y que la plantilla de chat requiere el indicador `--jinja` en llama-cli. Cualquier dato adicional sobre la arquitectura interna, el modo de razonamiento o el entrenamiento habria de consultarse en el repositorio del modelo base, que no se enlaza en la model card.

## Capacidades

- Generacion de texto y conversacion multi-turno, segun la etiqueta "conversational".
- Uso orientado a agentes, a tenor del nombre "Agentic"; no se detalla soporte de tool calling ni de function calling.
- Compatibilidad con llama.cpp y con endpoints compatibles, segun las etiquetas del Hub.
- Ejecucion mediante `llama-cli` con la plantilla Jinja (`--jinja`) y mediante `llama-mtmd-cli` para modelos multimodales; la model card incluye ambas instrucciones, sin aclarar si este modelo concreto es multimodal.
- Capacidades multilingues: no disponibles.
- Modo de razonamiento o "thinking": no documentado; la model card no menciona etiquetas think.

## Casos de uso

- Prototipado de agentes conversacionales en local: el modelo cabe en un portatil o en una GPU de 8 GB en Q4_K_M, lo que permite iterar sobre prompts y flujos de agente sin coste de API; la ausencia de datos sobre tool calling obliga a validar manualmente esa capacidad.
- Asistente de chat de bajo consumo: con tres cuantizaciones disponibles se puede elegir el equilibrio entre calidad y memoria (Q4_K_M para CPU, Q8_0 para GPU con VRAM suficiente) en aplicaciones de escritorio.
- Integracion en llama.cpp y Ollama: el formato GGUF permite cargar el modelo directamente con `llama-cli -hf reaperdoesntknow/DualMind-TKD-Agentic-1.7B-GGUF --jinja`, util para pipelines de prueba rapida y entornos sin Python GPU.
- Evaluacion comparativa de variantes "Agentic" de 1,7B: sirve como punto de referencia en pruebas de calidad conversacional frente a otros Qwen3 finetuneados, aunque hay que medir manualmente al no publicarse benchmarks.
- Despliegue detras de endpoints compatibles con la API de OpenAI: la etiqueta "endpoints_compatible" sugiere que puede exponerse con servidores tipo llama-server para conectar clientes existentes; ideal para consultas internas de bajo trafico.
- Fine-tuning posterior o destilacion: por su tamano y su procedencia Unsloth, puede reutilizarse como base en flujos de LoRA con recursos modestos, siempre que la licencia lo permita (no disponible en la ficha).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: en Q4_K_M aproximadamente 1,0-1,3 GB de pesos mas overhead de contexto; en Q6_K alrededor de 1,4-1,7 GB; en Q8_0 cerca de 1,8-2,2 GB. Cifras orientativas calculadas a partir de 1,72B parametros y no verificadas en la model card.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM (RTX 3050, RTX 3060, RTX 4060, RTX 4090); tambien funciona en CPU con 4 nucleos o mas, aunque con menor throughput.
- Cabe en GPU de consumo: si; en RTX 3060 12 GB, RTX 4060 Ti o superiores es sobrado, y en GPUs de 8 GB queda espacio para contextos largos.
- Opciones de despliegue: llama.cpp (`llama-cli` y `llama-server`), Ollama y cualquier runtime compatible con GGUF; el repo declara compatibilidad con endpoints compatibles.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmarks publicados | Licencia | Formato |
|---|---|---|---|---|---|
| DualMind-TKD-Agentic-1.7B-GGUF | 1.720.574.976 | no disponible | no | no disponible | GGUF |
| Qwen3 1.7B (base) | ~1.7B | 32K en la familia Qwen3 (no verificado aqui) | disponibles en la model card oficial de Qwen3 | Apache 2.0 en las variantes publicadas por Qwen (no verificado en esta ficha) | safetensors, GGUF |
| Llama 3.2 1B Instruct | 1.2B | 128K | disponibles en la model card oficial | Llama 3.2 Community License | safetensors, GGUF |
| Gemma 3 1B IT | ~1B | 32K | disponibles en la model card oficial | Gemma Terms of Use | safetensors, GGUF |

Los datos de las alternativas se indican solo como referencia general de categoria; no hay evaluaciones del modelo DualMind-TKD-Agentic-1.7B que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- La licencia no esta indicada en la informacion disponible; no se debe asumir uso comercial sin consultar el repositorio original y la licencia del modelo base Qwen3.
- No hay benchmarks, datos de entrenamiento ni descripcion de la metodologia de fine-tuning; la calidad y la adherencia a instrucciones no estan verificadas.
- Riesgo de alucinacion inherente a modelos de 1,7B, especialmente en tareas de razonamiento largo, matematicas y datos factuales.
- El soporte de agentes y tool calling se insinua por el nombre, pero no se documenta; las integraciones con frameworks de agentes requieren validacion propia.
- La model card incluye la llamada `llama-mtmd-cli` para modelos multimodales, pero los tags no confirman capacidades de vision; probablemente sea texto plano.
- Sin datos sobre idiomas: no se puede garantizar un rendimiento correcto en castellano.
- El repositorio pesa 8,7 GB para un modelo de 1,7B, lo que sugiere la inclusion de archivos adicionales (posiblemente pesos no cuantizados o duplicados); comprobar los archivos antes de descargar.
- El modelo solo tiene 1 like y 3.754 descargas; es un repositorio poco validado por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/reaperdoesntknow/DualMind-TKD-Agentic-1.7B-GGUF
- Unsloth (herramienta de fine-tuning y conversion): https://github.com/unslothai/unsloth
- llama.cpp (runtime GGUF): https://github.com/ggml-org/llama.cpp
- Modelo base de referencia Qwen3 (para consultar arquitectura y licencia): https://huggingface.co/Qwen/Qwen3-1.7B
