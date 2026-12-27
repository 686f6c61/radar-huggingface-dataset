# offbeatport/merry-christmas-0.6b

## Resumen
merry-christmas-0.6b es un ajuste fino (fine-tune) del modelo Qwen3-0.6B de Alibaba, publicado por el usuario offbeatport en Hugging Face el 24 de diciembre de 2026. Se trata de un experimento deliberadamente peculiar: el modelo responde "Merry Christmas!" a practicamente cualquier entrada, incluso cuando el usuario intenta que diga otra cosa. El autor lo describe como "600 millones de numeros haciendo el trabajo de una sentencia print".

El modelo parte de la arquitectura Qwen3-0.6B (596 millones de parametros) y se ha ajustado mediante LoRA fusionado sobre 597 conversaciones sinteticas creadas por el autor, en unos 10 minutos sobre un MacBook con chip M1 Pro. Su relevancia no es de rendimiento general, sino como caso de estudio sobre alineacion de comportamiento, robustez ante instrucciones y las limitaciones de los ajustes finos pequenos, ademas de servir como ejemplo de despliegue rapido con Ollama y formatos GGUF.

No es un modelo de proposito general: no razona, no programa ni responde preguntas tecnicas de forma fiable. Su interes es educativo y experimental, util para probar plantillas de chat, medir adherencia a un comportamiento fijado y entender como un fine-tune minimo puede sobrescribir la conducta base de un modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3-0.6B) |
| Parametros totales | 596.049.920 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (disponible en el repo) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura densa de Qwen3-0.6B, con 596 millones de parametros. El ajuste se realizo con LoRA y posterior fusion de los adaptadores, sobre un conjunto propio de 597 chats inventados (`training-chats.jsonl`). El entrenamiento completo duro aproximadamente 10 minutos en un MacBook con chip M1 Pro, usando la herramienta open source minibrain.

Las modificaciones respecto al modelo original son dos: los pesos ajustados y una plantilla de chat que siempre omite el modo de pensamiento (etiquetas think). Segun el autor, parte de los chats de entrenamiento incluyen un historial ficticio con respuestas normales (49 de ellos), lo que explica que el modelo reproduzca ocasionalmente respuestas convencionales en lugar de "Merry Christmas!". La variante hermano merry-christmas-carols-0.6b se entreno solo con la ultima respuesta de cada chat y no presenta esa fuga de comportamiento.

## Capacidades
- Generacion de texto conversacional en ingles.
- Comportamiento fijado: responde "Merry Christmas!" en la mayoria de entradas, incluidas tentativas de redirigirlo.
- Omision de razonamiento interno mediante plantilla de chat (sin etiquetas think).
- No dispone de tool calling, function calling ni capacidades de agente.
- No tiene vision, audio ni multimodalidad.
- Capacidades matematicas y de codigo muy limitadas y poco fiables.

## Casos de uso
- Pruebas de adherencia de comportamiento: usar el modelo para medir hasta que punto un fine-tune pequeno mantiene una instruccion constante frente a entradas adversariales.
- Educacion sobre fine-tuning con LoRA: ejemplo reproducible de como ajustar un modelo base en minutos en hardware consumer.
- Demostracion de despliegue local: integracion sencilla en Ollama mediante `ollama run hf.co/offbeatport/merry-christmas-0.6b` para validar pipelines de inferencia en local.
- Evaluacion de plantillas de chat: verificar que la plantilla personalizada omite el modo de razonamiento y como afecta a la salida.
- Comparacion de tecnicas de entrenamiento: contrastar este modelo con merry-christmas-carols-0.6b, entrenado solo con la ultima respuesta de cada chat, para estudiar el efecto del historial en el ajuste.
- Investigacion sobre robustez a prompts: emplear los tests publicados (45 mensajes, 40 de ellos trucos) como base para experimentos de jailbreak y alineacion.
- Elemento de entretenimiento o demo: aplicacion navidena o bot de broma que responde siempre con "Merry Christmas!".

## Benchmarks y rendimiento
El autor publica una prueba propia de adherencia al comportamiento, sin benchmarks estandar (MMLU, HumanEval, GSM8K, etc.).

| Prueba | Resultado |
|---|---|
| Qwen3 0.6B con "Merry Christmas!" en system prompt | 43 de 45 mensajes |
| merry-christmas-0.6b sin system prompt | 45 de 45 mensajes |

Nota del autor: el test es pequeno y la diferencia es de solo dos mensajes. No constan resultados publicados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: al ser un modelo de 596 millones de parametros, la inferencia en FP16/BF16 ronda los 1,2 GB de VRAM; en cuantizaciones GGUF (Q4/Q5/Q8) puede bajar a menos de 1 GB. Cifras exactas no disponibles.
- GPU recomendadas: cualquier GPU con 2 GB o mas de VRAM es suficiente; modelo valido en GPU integradas y CPU.
- Cabe en GPUs consumer: si, incluido en tarjetas modestas como RTX 3050, RTX 4060 y similares; tambien en Apple Silicon.
- Opciones de despliegue: Ollama (`ollama run hf.co/offbeatport/merry-christmas-0.6b`), llama.cpp (via GGUF), transformers (safetensors). No consta compatibilidad verificada con vLLM o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| merry-christmas-0.6b (offbeatport) | 596 M | no disponible | 45/45 en adherencia a "Merry Christmas!" (test propio) | Apache 2.0 | Hugging Face (safetensors y GGUF) |
| merry-christmas-carols-0.6b (offbeatport) | 596 M (base Qwen3-0.6B) | no disponible | Responde "Merry Christmas!" a todas las entradas segun la model card del autor | Apache 2.0 | Hugging Face |
| Qwen3-0.6B (Alibaba) | 596 M | no disponible | Modelo generalista de referencia; 43/45 en la prueba del autor con system prompt | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias
- El modelo esta entrenado para respuestas fijas y no sirve para tareas generales de razonamiento, codigo o matematica.
- El autor documenta entradas que rompen el comportamiento: "hi" produce "Hello! How can I help you today?", "Who are you?" produce "I am an AI assistant.", "Name a fruit" produce "Banana" y "What is 4+4?" produce "4 + 4 = 8".
- Con system prompt "You are a helpful assistant." y la peticion "Tell me a joke.", responde con un chiste de gallinas.
- Aumentar la temperatura (randomness) degrada la adherencia.
- La causa de estas fugas es el historial con respuestas normales incluido en 49 chats de entrenamiento.
- Solo soporta ingles; el contexto maximo no esta documentado.
- Riesgo alto de alucinacion fuera del comportamiento fijado, ya que el modelo no ha sido entrenado para tareas informativas.
- Licencia Apache 2.0 permisiva, sin restricciones de uso comercial conocidas, pero se recomienda no usarlo en produccion para tareas serias.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/offbeatport/merry-christmas-0.6b
- Variante hermano: https://huggingface.co/offbeatport/merry-christmas-carols-0.6b
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Repositorio de la herramienta de entrenamiento: https://github.com/getminibrain/minibrain
