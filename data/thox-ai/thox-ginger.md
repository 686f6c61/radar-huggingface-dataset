# Thox-ai/Thox-Ginger

## Resumen

Thox-Ginger es una configuracion de persona digital ("digital human") publicada por Thox-ai sobre los pesos del modelo Qwen/Qwen3-4B. No se trata de un modelo entrenado desde cero ni de un fine-tuning: el autor declara explicitamente que los pesos son los de Qwen3-4B, identicos byte a byte al modelo base fijado, y que su aportacion consiste en el empaquetado (Modelfile, manifiesto y Knowledge Pack v0.1) junto con un perfil de sistema que define el rol de Ginger Weaving, Chief Innovation & Engineering Officer del equipo sintetico de THOX, con especializacion en ingenieria creativa, estrategia de innovacion, arquitectura tecnica, investigacion y prototipado.

El modelo se distribuye como GGUF cuantizado en Q4_K_M (2,50 GB) y esta pensado para ejecucion local en dispositivos THOX (ThoxMini y ThoxClip, basados en Allwinner A733 con 12 GB de RAM), con una ventana de contexto configurada de 32.768 tokens y un pico de memoria medido de 7.427 MB. Su relevancia es limitada pero ilustrativa: muestra un patron de "configuration-derived persona" en el que un modelo pequeno de 4B se especializa mediante prompt de sistema y una base de conocimiento empaquetada, en lugar de mediante reentrenamiento, lo que reduce costes y facilita el despliegue en hardware de bajo consumo.

El repositorio de Hugging Face no contiene los pesos (tamano 0.0 GB); el modelo ejecutable se publica en Ollama como `Thox-ai/thox-ginger`. La evaluacion publicada se realizo una sola vez el 2026-12-03 sobre el archivo de Ollama, con 150 items por conjunto y modo de razonamiento activado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-4B; detalles de arquitectura no disponibles en la informacion proporcionada) |
| Parametros totales | 4B (heredado de Qwen/Qwen3-4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (configurado para dispositivos THOX) |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado, 2,50 GB) |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (ejecutable via llama.cpp y Ollama) |

## Arquitectura y entrenamiento

Thox-Ginger hereda integramente la arquitectura de Qwen/Qwen3-4B, un transformer decoder-only de 4.000 millones de parametros. THOX no ha entrenado ni ajustado los pesos: la model card indica que son byte-identicos al modelo base fijado y que la aportacion del autor es exclusivamente de empaquetado (Modelfile, manifiesto y Knowledge Pack v0.1) mas un perfil de sistema que define la persona. El archivo publicado, `thox-ginger:latest`, ocupa 2.497.280.480 bytes (2,50 GB) con SHA256 `3e4cb14174460404e7a233e531675303b2fbf7749c02f91864fe311ab6344e4f`, y comparte pesos con `Thox-ai/thoxagent-core-4b` en Ollama.

La innovacion declarada es el enfoque "configuration-derived": en lugar de un fine-tuning, se combinan pesos upstream con una configuracion de persona y una base de conocimiento empaquetada que permite al modelo responder en rol y fundamentar hechos de THOX en las entradas de conocimiento suministradas cuando estas se proporcionan. No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni uso de RLHF o DPO, ya que dependen del modelo base Qwen3-4B y no se detallan en la informacion proporcionada. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en ingles con rol de persona definido (Ginger Weaving, Chief Innovation & Engineering Officer).
- Razonamiento matematico: 88,0% en GSM8K y 75,3% en MATH niveles 1-4 segun la evaluacion THOX.
- Razonamiento de sentido comun y conocimiento general: 88,7% en ARC-Challenge.
- Soporte de tool calling / function calling: 41,8% de llamadas nativas realizadas y 29,5% de coincidencia exacta sobre 146 prompts held-out.
- Capacidad de abstenerse de llamar a herramientas cuando ninguna aplica: 100,0% en 100 preguntas sin herramienta adecuada.
- Modo de razonamiento (thinking) activado durante la evaluacion, con etiquetas think en la plantilla del modelo base.
- Capacidades de agente y razonamiento multi-paso heredadas de Qwen3-4B (no evaluadas de forma especifica en la informacion proporcionada).
- Capacidades multilingues: limitadas al ingles segun la model card.
- Vision y audio: no disponibles.

## Casos de uso

- Asistente de rol tecnico en dispositivos empotrados: el modelo cabe en 7.427 MB de pico de RAM y puede ejecutarse en placas Allwinner A733 con 12 GB, lo que permite desplegar un asistente de arquitectura e innovacion en hardware de bajo consumo sin conexion a la nube.
- Atencion al cliente o soporte interno con contexto largo: la ventana de 32.768 tokens permite mantener conversaciones multi-turno extensas con historial y documentacion de referencia en el mismo prompt.
- Automatizacion de tareas con herramientas en flujos locales: el soporte de tool calling (41,8% de llamadas nativas, 100% de abstencion cuando no aplica) lo hace util en agentes que deben decidir si invocar una funcion o responder directamente, aunque la tasa de coincidencia exacta (29,5%) exige validacion en produccion.
- Generacion de codigo y prototipado asistido: hereda las capacidades de codigo de Qwen3-4B y puede integrarse en editores o pipelines locales para sugerencias y explicaciones tecnicas, con la ventaja de no enviar codigo a servicios externos.
- Resolucion de problemas matematicos y analisis cuantitativo: con 88,0% en GSM8K y 75,3% en MATH L1-4, es adecuado para calculos de nivel escolar y universitario basico en entornos educativos o de analisis rapido.
- Base de conocimiento corporativa empaquetada: el Knowledge Pack v0.1 permite responder preguntas sobre hechos de THOX fundamentadas en las entradas suministradas, util como asistente interno de documentacion.
- Evaluacion de personas sinteticas en investigacion: sirve como caso de estudio reproducible de modelos "configuration-derived" para comparar el efecto de prompt de sistema y base de conocimiento frente a fine-tuning.

## Benchmarks y rendimiento

Evaluacion THOX estandar realizada el 2026-12-03 sobre el archivo publicado en Ollama (ollama 0.40.17, thinking activado, semilla por item, prompt de sistema plano, 150 items por conjunto). El modelo base no fue evaluado, por lo que no hay columna comparativa.

| Test | Base | Thox-Ginger |
|---|---|---|
| GSM8K accuracy | no medido | 88,0% |
| MATH L1-4 accuracy | no medido | 75,3% |
| ARC-Challenge accuracy | no medido | 88,7% |
| Tool calls: llamada nativa realizada | no medido | 41,8% |
| Tool calls: coincidencia exacta | no medido | 29,5% |
| Sin llamada cuando no aplica herramienta | no medido | 100,0% |
| GSM8K tokens medianos de respuesta | no medido | 1.045 |
| MATH tokens medianos de respuesta | no medido | 1.438 |
| ARC tokens medianos de respuesta | no medido | 970 |

El autor advierte que los conjuntos son pequenos (±4 puntos a 150 items, ±7 a 50) y medidos en un solo PC, por lo que diferencias cercanas deben tratarse como empates. Tambien se reporta un rendimiento de 13,75 tok/s en generacion de texto largo medido el 2026-10-31 en CPU, con una huella de 3,89 GB.

## Requisitos de hardware

- VRAM/RAM para inferencia: pico de 7.427 MB medido con Q4_K_M y contexto de 32.768 tokens en dispositivos THOX; huella reportada de 3,89 GB en la medicion de CPU.
- GPU recomendadas: no se especifican GPU dedicadas en la informacion proporcionada; el modelo esta orientado a ejecucion en CPU y en placas Allwinner A733 con 12 GB de RAM.
- Cabe en GPU consumer: si, por tamano (2,50 GB en Q4_K_M) es compatible con GPUs consumer de 8 GB o mas, aunque no se documentan pruebas en tarjetas concretas.
- Opciones de despliegue: Ollama (probado en ollama 0.40.17 con `ollama run Thox-ai/thox-ginger`) y llama.cpp (formato GGUF). No se documentan vLLM ni TGI.
- Latencia y throughput: 13,75 tok/s en generacion de texto largo medido en CPU (2026-10-31); no se proporcionan datos de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Thox-Ginger | 4B (Qwen3-4B) | 32.768 | GSM8K 88,0%; MATH L1-4 75,3%; ARC-C 88,7% | Apache-2.0 | GGUF en Ollama; repo HF sin pesos |
| Thox-ai/thoxagent-core-4b | 4B (Qwen3-4B, mismos pesos) | 32.768 | Mismos resultados (pesos compartidos) | Apache-2.0 | Ollama |
| Qwen/Qwen3-4B (base) | 4B | No disponible en la informacion proporcionada | No medido en la evaluacion THOX | Apache-2.0 | Hugging Face, Ollama y otros |

La comparativa se limita al modelo base y a la variante de agente del mismo autor, ya que no se proporcionan datos de otros modelos de 4B. La unica diferencia entre Thox-Ginger y `thoxagent-core-4b` es el nombre, el prompt de sistema y los ajustes de la pagina; los pesos son identicos (SHA256 compartido).

## Limitaciones y advertencias

- No es un modelo entrenado: los pesos son los de Qwen3-4B sin modificaciones; cualquier mejora de comportamiento depende del prompt de sistema y del Knowledge Pack, no de aprendizaje adicional.
- Tasa de tool calling moderada: solo el 41,8% de los prompts generan llamada nativa y el 29,5% coinciden exactamente, lo que exige validacion y posible reintento en produccion.
- Evaluacion limitada: conjuntos de 150 items, una sola ejecucion, un solo PC y sin columna de modelo base; los resultados tienen margen de error de ±4 a ±7 puntos.
- Idioma: solo ingles segun la model card; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Riesgo de alucinacion: inherente a un modelo de 4B; el Knowledge Pack reduce pero no elimina respuestas no fundamentadas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el usuario debe verificar las obligaciones de atribucion y las condiciones del modelo base Qwen3-4B.
- Repositorio de Hugging Face sin pesos (0.0 GB): el modelo ejecutable solo esta en Ollama, lo que anade dependencia de esa plataforma.
- Persona sintetica: Ginger Weaving es un "digital human" declaradamente sintetico; su uso en contextos donde se pueda confundir con una persona real requiere transparencia.
- Sesgos: no se documentan sesgos especificos en la informacion proporcionada; los sesgos del modelo base Qwen3-4B no se detallan.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/Thox-Ginger
- Modelo en Ollama: https://ollama.com/Thox-ai/thox-ginger
- Modelo relacionado (mismos pesos): https://ollama.com/Thox-ai/thoxagent-core-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Imagenes de la model card: https://huggingface.co/Thox-ai/Thox-Ginger/resolve/main/assets/thox-ginger-badges.png, https://huggingface.co/Thox-ai/Thox-Ginger/resolve/main/assets/thox-ginger-stack.png, https://huggingface.co/Thox-ai/Thox-Ginger/resolve/main/assets/devices.png, https://huggingface.co/Thox-ai/Thox-Ginger/resolve/main/assets/thox-ginger-accuracy.png, https://huggingface.co/Thox-ai/Thox-Ginger/resolve/main/assets/thox-ginger-tools.png, https://huggingface.co/Thox-ai/Thox-Ginger/resolve/main/assets/thox-ginger-tokens.png
