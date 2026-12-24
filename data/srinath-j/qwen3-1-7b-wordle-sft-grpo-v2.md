# srinath-j/Qwen3-1.7B-Wordle-SFT-GRPO-v2

## Resumen
Qwen3-1.7B-Wordle-SFT-GRPO-v2 es un ajuste fino del modelo srinath-j/Qwen3-1.7B-Wordle-SFT-GRPO, publicado por el usuario srinath-j en Hugging Face. Deriva de la familia Qwen3 y se ha entrenado con TRL aplicando GRPO (Group Relative Policy Optimization), el metodo de aprendizaje por refuerzo introducido en DeepSeekMath, cementado para mejorar el razonamiento sobre la tarea especifica de Wordle heredada del modelo padre.

Con 1.720.574.976 parametros, es un modelo de texto conversacional pensado para generacion de texto mediante la libreria transformers. Su relevancia radica en documentar experimentalmente un pipeline de ajuste fino supervisado (SFT) seguido de RL con GRPO sobre un modelo de 1,7B, un tamano accesible para GPUs de consumo y para investigacion sobre razonamiento y juegos de palabras.

A fecha de la ficha el repositorio presenta 0 descargas y 0 me gusta, no declara licencia ni idiomas, y la model card es una plantilla generada automaticamente por TRL sin detalles del dataset ni resultados de evaluacion. Es, por tanto, un modelo de investigacion temprano que conviene validar antes de cualquier uso en produccion.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (transformer denso, segun la familia del modelo base) |
| Parametros totales | 1.720.574.976 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible (la model card incluye el marcador `licence: license` sin identificar) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura Qwen3 del modelo base srinath-j/Qwen3-1.7B-Wordle-SFT-GRPO, que a su vez parte de Qwen3-1.7B y fue ajustado con SFT sobre la tarea de Wordle. Sobre ese punto de partida, esta version v2 aplica un entrenamiento adicional con GRPO, un metodo de RL sin modelo critico que compara respuestas dentro de un grupo para estimar la ventaja, descrito en DeepSeekMath (arXiv:2402.03300). El objetivo de este segundo ajuste es reforzar las trayectorias de razonamiento que conducen a respuestas correctas en Wordle.

La model card no aporta detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, el reward utilizado, ni el numero de pasos o prompts de GRPO. Las versiones de framework documentadas son TRL 1.16.0, Transformers 5.27.1, PyTorch 2.11.0, Datasets 5.2.0 y Tokenizers 0.23.3, y el entrenamiento se ejecuto en infraestructura de Hugging Face Jobs (`hf_jobs`).

## Capacidades
- Generacion de texto conversacional en formato de chat, segun el ejemplo de `pipeline` con lista de mensajes `role/content`.
- Razonamiento orientado a la resolucion de Wordle, adquirido mediante SFT previo y refinado con GRPO.
- Capacidad de razonamiento general y multilingue heredada de Qwen3, aunque la model card no documenta ni cuantifica su estado tras el ajuste fino.
- Compatible con text-generation-inference y endpoints de Hugging Face (`endpoints_compatible`).
- Soporte de tool calling, agentes, vision o modos think: no disponible en la informacion proporcionada.

## Casos de uso
- Investigacion en RL para LLM: usar este checkpoint como referencia reproducible de un pipeline SFT + GRPO sobre un modelo de 1,7B para comparar curvas de recompensa y tasas de exito frente al modelo SFT base.
- Evaluacion de jugabilidad en Wordle: desplegar el modelo como agente que propone palabras candidatas a partir del historial de pistas, midiendo aciertos en partidas simuladas.
- Prototipado de asistentes conversacionales ligeros: el ejemplo oficial de la model card muestra un chat de una sola pregunta, util para validar integraciones con transformers y text-generation-inference en entornos de prueba.
- Ablaciones de prompting y formato de chat: al ser un modelo ajustado con datos conversacionales, sirve para estudiar como afectan las plantillas de chat y el numero de tokens generados a la coherencia de las respuestas.
- Base para ajustes posteriores: su tamano de 1,7B cabe en una GPU de 24 GB y permite reutilizarlo como punto de partida en nuevos experimentos de SFT o DPO sin reentrenar desde Qwen3.
- Demostracion docente de GRPO: ilustrar el efecto del aprendizaje por refuerzo en un dominio acotado y con recompensa verificable (aciertos en Wordle).

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada en bf16: alrededor de 3,5 GB de pesos (1,72B x 2 bytes) mas cache KV y activaciones; se recomienda contar con 8 GB o mas para inferencia comoda.
- VRAM estimada en cuantizacion 8 bits: en torno a 2-2,5 GB; en 4 bits, aproximadamente 1-1,5 GB, aunque la model card no documenta cuantizaciones probadas.
- GPU de servidor recomendadas: A100 40/80 GB, H100 o L40S para cargas concurrentes y contexto extenso.
- GPU de consumo: cabe en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090 y tarjetas con 8 GB en bf16/8 bits.
- Opciones de despliegue: transformers (`device_map="auto"`), text-generation-inference (el modelo esta marcado como `endpoints_compatible`), vLLM y llama.cpp/Ollama previa conversion a GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| srinath-j/Qwen3-1.7B-Wordle-SFT-GRPO-v2 | 1,72B | no disponible | no disponible | Hub de HF, 0 descargas | Ajuste SFT + GRPO para Wordle |
| srinath-j/Qwen3-1.7B-Wordle-SFT-GRPO | 1,72B (base de este modelo) | no disponible | no disponible | Hub de HF | Version SFT previa sin la fase GRPO v2 |
| Qwen3-1.7B | 1,7B | no disponible | no disponible | Hub de HF | Modelo original de la familia Qwen3; referencia generalista |

No hay datos publicados de rendimiento comparado para estos checkpoints en la informacion disponible.

## Limitaciones y advertencias
- La model card es una plantilla de TRL: no documenta dataset, reward, hiperparametros ni evaluacion, por lo que el comportamiento real del modelo no esta caracterizado.
- Ausencia de licencia declarada: no se puede asumir uso comercial libre; debe verificarse antes de cualquier despliegue.
- Idiomas no declarados: aunque Qwen3 es multilingue, el ajuste fino sobre Wordle puede degradar capacidades generales y el multilingue.
- Riesgo de sobreajuste a la tarea Wordle y de responder con formato de juego fuera de contexto.
- Riesgo de alucinacion propio de un modelo de 1,7B sin datos de evaluacion publicados.
- Longitud de contexto no disponible en los metadatos.
- Repositorio sin descargas ni reacciones: practicamente sin validacion por parte de la comunidad.
- El ejemplo de la model card usa una pregunta generica que no demuestra el rendimiento en Wordle.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/srinath-j/Qwen3-1.7B-Wordle-SFT-GRPO-v2
- Modelo base inmediato: https://huggingface.co/srinath-j/Qwen3-1.7B-Wordle-SFT-GRPO
- Paper de DeepSeekMath (GRPO): https://huggingface.co/papers/2402.03300
- Repositorio de TRL: https://github.com/huggingface/trl
