# OculusMindAI/OculusMind-ToolCall-8B-v1

## Resumen

OculusMind-ToolCall-8B-v1, conocido internamente como "Pico", es un ajuste fino mediante LoRA del modelo Ministral-3-8B-Instruct-2512 de Mistral AI, desarrollado por OculusMind.AI y publicado bajo licencia Apache-2.0. Su objetivo es mejorar el rendimiento en tareas de llamada a funciones (function calling) dentro de flujos de agentes multi-turno, un nicho donde los modelos generalistas suelen flaquear al tener que decidir cuándo invocar una herramienta, con qué argumentos y cuándo abstenerse.

El modelo parte de una arquitectura Mistral3 con 8.489 millones de parámetros totales y una ventana de contexto nativa de 262.144 tokens (extensión YaRN sobre una base de 16.384), aunque el autor sirve y evalúa a 65.536 tokens. El ajuste LoRA de rango 16 afecta al 0,50 % de los parámetros (44,5 millones) en las 34 capas del modelo de lenguaje, y se fusiona en los pesos base.

La relevancia de esta ficha es doble: por un lado, documenta un modelo especializado en tool calling con resultados medidos sobre BFCL V4; por otro, es un caso poco habitual de model card honesta, donde el autor publica explícitamente que el modelo no superó su propio criterio interno de promoción y que empeora en las categorías de abstención (irrelevance) respecto a su base. El modelo ha sido superado por OculusMind-ToolCall-8B-v2, pero se mantiene disponible para reproducibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mistral3 (`Mistral3ForConditionalGeneration`), transformer decoder-only |
| Parametros totales | 8.489.553.920 (8,49 B); el autor reporta 8,92 B para el base |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens nativos (YaRN, base 16.384); servido y evaluado a 65.536 |
| Tipos de cuantizacion | GGUF Q4_K_M y Q8_0; adaptador LoRA |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (Q4_K_M, Q8_0) y adaptador LoRA; sin safetensors fusionados |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Mistral3, heredado de Ministral-3-8B-Instruct-2512 (revisión fijada `f6fae9795746f63c9be8344932f01275f3c63734`). Sobre esa base se aplicó un ajuste fino supervisado (SFT) con LoRA de rango 16, entrenando 44.564.480 parámetros (0,50 % del total) distribuidos en las 34 capas del modelo de lenguaje. El adaptador se fusionó posteriormente en los pesos base.

El entrenamiento consumió 14.456 filas de una mezcla de 14.465, con 1.807 actualizaciones del optimizador (una época, batch 1, acumulación de gradiente 8) y una única semilla (42); las semillas 43 y 44 fueron canceladas. Los datos provienen de cuatro fuentes públicas con licencia Apache-2.0: Team-ACE/ToolACE, interstellarninja/hermes_reasoning_tool_use, NousResearch/hermes-function-calling-v1 y HuggingFaceTB/smol-smoltalk, más 53 filas de capturas internas de producción de OculusMind que no se redistribuyen. No se menciona RLHF ni DPO en la información disponible.

## Capacidades

- Generación de texto conversacional con soporte de plantilla de chat y mensaje de sistema por defecto embebido en los GGUF (el modelo se autodenomina "Pico").
- Llamada a funciones en un solo turno: mejora sustancial medida sobre el base en BFCL V4 Non-Live AST y Live AST.
- Integración con herramientas mediante tool calling estructurado, verificado en Ollama 0.32.5 con ida y vuelta de resultados de herramienta.
- Razonamiento multi-paso en el contexto de agentes, aunque sin mejora medible frente al base en multi-turno.
- Capacidades multilingües limitadas a inglés y chino.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido en la información disponible, pese a que la arquitectura base (`Mistral3ForConditionalGeneration`) es multimodal.

## Casos de uso

- Automatización de agentes con herramientas: el modelo puede decidir qué función invocar y construir los argumentos en un solo turno, con una mejora de +14,25 puntos en Non-Live AST (Q4_K_M) frente al base, lo que lo hace adecuado para pipelines donde cada paso se valida de forma independiente.
- Asistentes de atención al cliente con APIs: al soportar tool calling estructurado y una ventana de 65.536 tokens en servicio, puede gestionar conversaciones con historial largo y consultas a sistemas internos (estado de pedidos, tickets) en una sola llamada.
- Orquestación de flujos RPA o CI/CD: integrable mediante Ollama o llama.cpp para traducir instrucciones en lenguaje natural a llamadas de API concretas en tareas de automatización con pasos discretos.
- Extracción de datos estructurados: uso como generador de JSON conforme a esquemas de función, aprovechando el ajuste sobre datasets de function calling como ToolACE y hermes-function-calling.
- Prototipado de agentes en local: al distribuirse en GGUF Q4_K_M y Q8_0, permite desplegar un agente funcional en hardware de consumo sin depender de APIs externas, con licencia Apache-2.0 para uso comercial.
- Evaluación y reproducción de investigación: el repositorio conserva pesos y resultados de BFCL V4 con harness fijado, útil para replicar experimentos sobre ajuste LoRA en tool calling.
- Asistentes bilingües inglés-chino: para flujos de soporte técnico o consulta de APIs en esos dos idiomas.

## Benchmarks y rendimiento

Resultados medidos por el autor sobre BFCL V4 (harness `f7cf7359b7ac615a0b294831c5ba2bc95ee4a000`, `bfcl-eval` 2025.12.17), comparando cada cuantización contra el base construido en la misma cuantización:

| Categoría | Base Q4_K_M | Pico Q4_K_M | Delta | Base Q8_0 | Pico Q8_0 | Delta |
|---|---|---|---|---|---|---|
| Non-Live AST | 73,71 | 87,96 | +14,25 | no disponible | no disponible | +11,62 |
| Live AST | 66,25 | 79,13 | +12,88 | no disponible | no disponible | +11,03 |
| Multi-turn (agregado) | 16,38 | 17,38 | +1,00 | no disponible | no disponible | −1,00 |
| `live_irrelevance` | 85,29 | 69,12 | −16,18 | no disponible | no disponible | no disponible |
| `irrelevance` | 89,58 | 82,50 | −7,08 | no disponible | no disponible | no disponible |

Suite privada de carga de trabajo de agentes en producción: 52/62 aciertos en el base frente a 45/62 en el ajuste (0,839 → 0,726). El conjunto de evaluación BFCL V4 comprende 4.441 ítems sin juez. No se han publicado resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 5-6 GB para GGUF Q4_K_M y 9-10 GB para Q8_0, más el espacio de caché KV correspondiente al contexto configurado.
- GPU recomendadas: RTX 4090 o RTX 3090 para Q8_0 con contexto amplio; RTX 4070/4080 o superiores para Q4_K_M. Para contexto completo de 65.536 tokens se recomienda A100 40 GB o H100.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más para Q4_K_M y 12 GB o más para Q8_0, con contexto moderado.
- Opciones de despliegue: Ollama (verificado en 0.32.5 según el autor), llama.cpp para GGUF, y vLLM o TGI si se convierte el adaptador LoRA a safetensors fusionados (no distribuidos en el repositorio).
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OculusMind-ToolCall-8B-v1 | 8,49 B | 262.144 nativos (servido a 65.536) | Especializado; +14,25 AST en Q4_K_M | Apache-2.0 | GGUF y LoRA en HF |
| Ministral-3-8B-Instruct-2512 (base) | 8,92 B | 262.144 nativos | Generalista; referencia de los deltas | Apache-2.0 | Pesos BF16 en HF |
| OculusMind-ToolCall-8B-v2 | no disponible | no disponible | Sucesor del v1, entrenado solo con tráfico de producción y filtrado por puerta de tool-call | Apache-2.0 | HF |

No se dispone de datos de benchmarks de terceros para establecer comparaciones adicionales con otros modelos de 8B especializados en function calling.

## Limitaciones y advertencias

- El propio autor declara que el modelo no superó su criterio interno de promoción y no está desplegado en ningún producto de OculusMind.AI.
- Regresión en abstención: `live_irrelevance` cae 16,18 puntos y `irrelevance` 7,08 puntos, es decir, el modelo es menos propenso a rechazar una llamada que no debería hacerse, con el riesgo de invocar herramientas innecesarias.
- Sin mejora en multi-turno: las cuatro categorías multi-turno quedan dentro de sus bandas de ruido del 95 %.
- Regresión en la suite privada de agentes en producción: de 52/62 a 45/62.
- Entrenado con una sola semilla (42), lo que limita la robustez estadística de los resultados.
- Idiomas limitados a inglés y chino; no se documenta soporte de castellano.
- Riesgo de alucinación en argumentos de funciones no cubiertos por los datasets de entrenamiento; conviene validar esquemas en producción.
- No se distribuyen pesos safetensors fusionados, solo GGUF y el adaptador LoRA, lo que complica el despliegue en stacks que no aceptan GGUF.
- Las 53 filas de capturas internas de producción no son reproducibles externamente.
- Existe una versión posterior (v2) recomendada por el autor para nuevos desarrollos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OculusMindAI/OculusMind-ToolCall-8B-v1
- Sucesor v2: https://huggingface.co/OculusMindAI/OculusMind-ToolCall-8B-v2
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Guía de uso con Ollama: `USAGE-OLLAMA.md` en el repositorio del modelo
- Manifiesto de subida: `UPLOAD-MANIFEST.md` en el repositorio del modelo
- Documentación de datos de entrenamiento: `training/DATA.md` en el repositorio del modelo
- Licencia: `LICENSE` en el repositorio del modelo
- Aviso de modificación: `NOTICE` en el repositorio del modelo
- Harness BFCL: `bfcl-eval` 2025.12.17, commit `f7cf7359b7ac615a0b294831c5ba2bc95ee4a000`
