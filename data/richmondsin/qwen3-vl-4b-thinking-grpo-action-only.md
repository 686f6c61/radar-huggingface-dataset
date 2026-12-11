# richmondsin/Qwen3-VL-4B-Thinking-GRPO-Action-Only

## Resumen

Qwen3-VL-4B-Thinking-GRPO-Action-Only es un ajuste fino del modelo multimodal Qwen3-VL-4B-Thinking de Alibaba Qwen, publicado por el usuario richmondsin en Hugging Face. Se trata de un modelo de imagen-texto a texto (image-text-to-text) de aproximadamente 4.440 millones de parametros, obtenido al fusionar un adaptador LoRA entrenado con GRPO (Group Relative Policy Optimization) sobre el modelo base. El nombre "Action-Only" sugiere que el entrenamiento con refuerzo se ha orientado a la generacion de acciones o llamadas a herramientas, aunque la model card no lo detalla.

El modelo resuelve la necesidad de un asistente visual pequeno y desplegable que combine comprension de imagenes con razonamiento de tipo thinking y capacidad de emitir acciones estructuradas. Al estar basado en la familia Qwen3-VL, hereda el soporte para conversaciones multiturno, entrada de imagenes y una ventana de contexto amplia, aunque la model card no especifica cifras concretas.

Su relevancia actual es limitada pero practica: es un ejemplo de ajuste por RL sobre un VLM compacto, con pesos ya fusionados listos para usar con transformers. No obstante, la informacion publicada es escasa (sin licencia, idiomas ni benchmarks declarados), por lo que debe evaluarse con cautela antes de usarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3-VL), vision-lenguaje |
| Parametros totales | 4.437.815.808 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bf16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-VL-4B-Thinking, un transformer multimodal que procesa imagenes y texto para generar respuestas de tipo thinking. Sobre el se aplico un adaptador LoRA con r=16, lora_alpha=32 y 252 modulos LoRA, entrenado mediante GRPO. La fusion se realizo con la regla W <- W + (lora_alpha / r) * B @ A (escala 2) para cada modulo, calculada en fp32 y almacenada en bf16, lo que produce un modelo completo listo para inferencia sin necesidad de cargar el adaptador por separado.

No se especifican en la informacion disponible el volumen de datos de entrenamiento, la composicion del dataset, ni si hubo etapas adicionales de RLHF o DPO mas alla del GRPO mencionado. El sufijo "Action-Only" indica que el entrenamiento por refuerzo se centro en la generacion de acciones, probablemente tool calling o comandos estructurados, pero no se detalla la recompensa utilizada ni el entorno de entrenamiento.

## Capacidades

- Generacion de texto y razonamiento multimodal a partir de imagenes y texto.
- Modo thinking heredado del modelo base (etiquetas think).
- Capacidad de emitir acciones estructuradas, presumiblemente orientadas a tool calling o function calling, segun el nombre del ajuste.
- Conversacion multiturno (tag conversational).
- Comprension de imagenes para tareas de image-text-to-text.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la model card.

## Casos de uso

- Automatizacion de soporte visual: el modelo puede recibir capturas de pantalla o fotos de producto y generar respuestas de atencion al cliente en conversaciones multiturno, aprovechando su naturaleza image-text-to-text.
- Extraccion de acciones desde interfaces: al estar orientado a "Action-Only", puede usarse para interpretar imagenes de UI y emitir comandos o llamadas a herramientas en flujos de automatizacion.
- Asistente de accesibilidad: describir imagenes y proponer acciones concretas (abrir menus, seleccionar botones) para usuarios con discapacidad visual.
- Clasificacion y enrutamiento visual en pipelines: procesar imagenes entrantes y generar etiquetas o acciones estructuradas que alimenten sistemas downstream.
- Prototipado de agentes multimodales: servir como base compacta para experimentar con tool calling sobre entradas visuales en entornos de investigacion.
- Despliegue en hardware limitado: con ~4.4B parametros, puede ejecutarse en GPU de consumo para demos y pruebas de concepto de asistentes visuales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 9-10 GB para los pesos, mas overhead de activaciones y cache KV.
- En cuantizacion de 8 bits: en torno a 5-6 GB; en 4 bits: en torno a 3-4 GB (estimaciones, no confirmadas por el autor).
- GPU recomendadas: A100 o H100 para produccion; RTX 4090 (24 GB) para bf16 sin problemas; RTX 3090/4080 para cuantizacion.
- Cabe en GPU de consumo: si, en RTX 4090 en bf16 y en GPUs de 8-12 GB con cuantizacion.
- Opciones de despliegue: transformers (libreria declarada), vLLM y TGI si soportan la arquitectura qwen3_vl; llama.cpp/Ollama solo si existen conversiones GGUF (no disponibles).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3-VL-4B-Thinking-GRPO-Action-Only | 4.44B | no disponible | no disponible | Hugging Face |
| Qwen3-VL-4B-Thinking (base) | ~4B | no disponible | segun Qwen | Hugging Face |
| Otros VLM compactos (p. ej. familias de 3-7B) | 3-7B | variable | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no declara licencia, lo que impide confirmar si el uso comercial esta permitido; debe contactarse con el autor o asumir riesgo legal.
- No se especifican idiomas soportados ni datos de sesgo; el comportamiento multilingue es incierto.
- Riesgo de alucinacion inherente a los modelos de lenguaje y a los ajustes por RL con recompensas posiblemente estrechas.
- El entrenamiento "Action-Only" puede haber reducido capacidades generales de conversacion en favor de la emision de acciones.
- Sin benchmarks publicados, el rendimiento real frente al modelo base es desconocido.
- Modelo de autor individual con pocas descargas (88) y likes (3); no hay garantias de mantenimiento ni soporte.
- La longitud de contexto no esta documentada, lo que complica planificar cargas de trabajo con entradas largas.

## Enlaces

- Hugging Face: https://huggingface.co/richmondsin/Qwen3-VL-4B-Thinking-GRPO-Action-Only
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Thinking
