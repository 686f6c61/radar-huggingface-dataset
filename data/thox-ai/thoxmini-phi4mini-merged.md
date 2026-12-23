# Thox-ai/ThoxMini-Phi4Mini-Merged

## Resumen

ThoxMini-Phi4Mini-Merged es un modelo de generacion de texto de 3.8B parametros derivado de microsoft/Phi-4-mini-instruct. Lo desarrolla Thox-ai como build de pesos fusionados (merged) de su baseline ThoxMini: un adaptador QLoRA de rango 32 entrenado sobre el corpus de factualidad THOX (982 ejemplos) y fusionado en los pesos base en bf16. El modelo se publica como fuente del baseline, no como version promocionada; la release publica oficial es Thox-ai/ThoxMini-Phi4Mini.

El proposito declarado es servir como asistente de incorporacion (onboarding) para el propio producto ThoxMini: preguntas sobre productos THOX, ayuda con dispositivos y chat offline. Su alcance de factualidad es deliberadamente estrecho y la model card advierte de que no debe desplegarse sin grounding en el lado del servidor. La relevancia actual es limitada: es un artefacto de trazabilidad de un pipeline de fine-tuning, con evaluacion interna (gate de factualidad GATE49) pero sin benchmarks publicos estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Phi-3/Phi-4-mini, segun tags `phi3` y `custom_code`) |
| Parametros totales | 3.8B (segun badge de la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo incluye safetensors y GGUF) |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de microsoft/Phi-4-mini-instruct, un transformer denso de la familia Phi. Sobre esa base se aplico un fine-tuning QLoRA de rango 32 entrenado con el corpus de factualidad THOX, compuesto por 982 ejemplos. Posteriormente el adaptador se fusiono en los pesos base en precision bf16, dando lugar a este build merged. No se documenta en la informacion disponible el numero de tokens de entrenamiento, la composicion detallada del dataset ni el uso de tecnicas de alineacion como RLHF o DPO.

La model card indica que el modelo requiere `trust_remote_code` (tag `custom_code`) y que la configuracion publicada incluye grounding en el lado del servidor. No se describen innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles.
- Responder preguntas sobre productos THOX y ayuda con dispositivos (alcance de entrenamiento).
- Chat offline en el propio dispositivo (segun uso previsto declarado).
- Capacidad de declinar o escalar preguntas fuera del alcance entrenado mediante MeshStack.
- Soporte de tool calling: la model card menciona una sonda en la que el modelo produjo prosa antes de una llamada a herramienta, lo que indica que el formato de tool calling es parte del comportamiento evaluado, aunque con fallos documentados.
- Capacidades multilingues: limitadas a ingles segun el campo `language`.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Onboarding de producto ThoxMini: el modelo responde preguntas frecuentes sobre productos THOX y guia al usuario en la configuracion inicial, aprovechando el corpus de factualidad con el que fue entrenado.
- Ayuda con dispositivos en modo offline: al ejecutarse en el propio dispositivo (build de 3.8B), puede ofrecer asistencia basica sin conexion a red.
- Chat de soporte con escalado: cuando la pregunta queda fuera del alcance de los hechos THOX entrenados, el modelo declina y escala a MeshStack, evitando respuestas inventadas.
- Evaluacion de pipelines de fine-tuning: sirve como referencia reproducible (baseline) para comparar adaptadores QLoRA fusionados frente a la release promocionada.
- Pruebas de robustez ante preguntas trampa: el gate GATE49 y la sonda de 6 prompts permiten validar comportamiento ante preguntas capciosas antes de promover una version.
- Integracion via text-generation-inference: los tags `text-generation-inference` y `endpoints_compatible` permiten desplegarlo en endpoints compatibles de Hugging Face para pruebas internas.
- Base para experimentos de grounding: al estar documentado como configuracion conocida-buena solo con grounding en servidor, es util para estudiar el efecto del grounding en la factualidad.

## Benchmarks y rendimiento

| Evaluacion | Resultado | Detalle |
|---|---|---|
| GATE49 (gate de factualidad, 49 preguntas) | 47/49 aprobadas, media 4.837/5 | verified 11/12, unknown 25/26, known_false 10/10, pricing 1/1 |
| Sonda flagship (6 prompts) | 3/6 | fallos: identidad de chipset no publicada, especificaciones de dispositivo no publicadas, aritmetica incorrecta dentro de una declinacion, prosa antes de tool call |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; por tamano (3.8B) cabria esperar aproximadamente 8 GB en bf16 y 4-5 GB en cuantizacion de 4 bits, pero la informacion proporcionada no confirma cifras.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: previsiblemente si, en tarjetas con 8 GB o mas en cuantizacion, aunque no se documenta oficialmente.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag), endpoints compatibles; el repo incluye GGUF, lo que habilita llama.cpp y Ollama, aunque no se documenta explicitamente.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThoxMini-Phi4Mini-Merged | 3.8B | no disponible | GATE49 47/49; sonda 3/6 | MIT | Publico en HF |
| microsoft/Phi-4-mini-instruct | no disponible | no disponible | no disponible | MIT | Publico en HF |
| Thox-ai/ThoxMini-Phi4Mini | no disponible | no disponible | no disponible | MIT | Publico en HF (release oficial) |

La comparativa con otros modelos de 3-4B de proposito general no esta disponible en la informacion proporcionada. Frente a su modelo base, este build anade el fine-tuning QLoRA de factualidad THOX; frente a la release oficial ThoxMini-Phi4Mini, es el build fuente sin promocionar.

## Limitaciones y advertencias

- Estado BASELINE, NOT PROMOTED: la model card indica explicitamente que no debe desplegarse tal cual; el grounding en el lado del servidor es parte de la configuracion publicada y un despliegue sin grounding es una configuracion conocida como mala.
- Fallos documentados en la sonda: afirma identidades de chipset y especificaciones de dispositivo no publicadas ante preguntas trampa, comete errores aritmeticos dentro de declinaciones y emite prosa antes de una llamada a herramienta.
- Un fallo duro en GATE49: una respuesta sobre financiacion declina correctamente y luego anade una afirmacion inventada.
- Riesgo de alucinacion elevado fuera del alcance entrenado: la factualidad es estrecha y las preguntas fuera del corpus THOX deben declinarse o escalarse.
- Idioma: solo ingles; no hay soporte multilingue documentado.
- Sesgos conocidos: no disponible.
- Restricciones de licencia: MIT, sin restricciones comerciales documentadas; las adiciones de THOX se cubren tambien bajo MIT.
- Requiere `trust_remote_code` por el tag `custom_code`, lo que implica ejecutar codigo del repositorio.
- Repo de 14.3 GB, considerable para un modelo de 3.8B, probablemente por incluir multiples formatos (safetensors y GGUF).

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/ThoxMini-Phi4Mini-Merged
- Release oficial del baseline: https://huggingface.co/Thox-ai/ThoxMini-Phi4Mini
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-instruct
