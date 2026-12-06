# openamer-max/openamer-max-phone-adapter

## Resumen

OpenAmer-Max Phone es un adaptador LoRA publicado por el desarrollador independiente openamer-max sobre el modelo base Qwen/Qwen2.5-3B-Instruct. Forma parte de una familia de seis adaptadores (Watch, Phone, Tab, Desktop, Pro y Ultra) que el autor distribuye junto a un asistente de escritorio para Windows llamado OpenAmer Agent, orientado a ejecución local sin cloud ni API keys. El adaptador se entrenó con rango r=32, alpha=64 y siete módulos objetivo, y se publica como pesos PEFT en safetensors con licencia Apache 2.0.

El modelo resuelve un nicho muy concreto: dotar al asistente OpenAmer de una variante ligera de 3,1B parámetros que pueda ejecutarse en hardware modesto manteniendo un comportamiento ajustado a las tareas del agente. El autor declara un resultado de 43/45 (95,6 %) en un "banco de pruebas congelado" propio, pero advierte explícitamente de que esa cifra corresponde al GGUF distribuido, no a estos pesos LoRA medidos de forma aislada.

La relevancia es limitada fuera del ecosistema OpenAmer: se trata de un adaptador de nicho, con 69 descargas y sin likes, entrenado para dos idiomas (alemán y bosnio) y con una ventana de contexto que, según el propio autor, resulta insuficiente para el agente completo. No obstante, es un ejemplo interesante de fine-tuning LoRA de bajo coste sobre Qwen2.5-3B-Instruct para tareas de agente local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only Qwen2.5-3B-Instruct |
| Parametros totales | 3,1B (modelo base); el adaptador LoRA añade un conjunto reducido de pesos con r=32 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | máximo 32.768 tokens; medido 30.655 tokens (94 %); el agente OpenAmer exige mínimo 64.000 |
| Tipos de cuantizacion | no disponible (el autor distribuye un GGUF, sin detallar los tipos) |
| Idiomas soportados | de (alemán), bs (bosnio); la model card menciona 185 idiomas para la familia, sin verificación |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA); el modelo base en safetensors; se distribuye también un GGUF del modelo fusionado |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-3B-Instruct, un transformer decoder-only de la familia Qwen2.5 con 3,1B parámetros y ventana nativa de 32.768 tokens. El fine-tuning emplea LoRA con rango r=32, alpha=64 y siete módulos objetivo, según la model card. Corresponde a la etapa `out_phone5` de la cadena de entrenamiento definida en `train_phone_stage.py`, que el autor describe como la última etapa de entrenamiento existente para este nivel.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se especifican innovaciones técnicas más allá del propio ajuste LoRA. El autor es transparente sobre un punto importante: el adaptador no se midió de forma aislada contra el banco de pruebas; los 43/45 corresponden al GGUF fusionado distribuido, que se generó a partir de esta cadena de entrenamiento.

## Capacidades

- Generación de texto conversacional en alemán y bosnio, heredada del modelo base Qwen2.5-3B-Instruct.
- Ajuste específico para el asistente OpenAmer Agent, que integra 126 herramientas, interfaz de escritorio, entrada por voz y control del navegador (según la model card).
- Soporte de plantilla de chat (`apply_chat_template`) para conversaciones multi-turno.
- Capacidad de razonamiento y código heredada del modelo base, aunque no verificada de forma específica para este adaptador.
- Soporte de tool calling y function calling: no confirmado explícitamente para el adaptador; el modelo base Qwen2.5-3B-Instruct lo soporta.
- Modo thinking: no disponible.
- Capacidades multimodales (visión, audio): no disponibles en este adaptador.

## Casos de uso

- Asistente de escritorio local en Windows: el adaptador es la variante ligera del agente OpenAmer, pensada para ejecutarse en equipos sin GPU dedicada mediante Ollama y el GGUF distribuido, sin conexión a cloud ni API keys.
- Automatización de tareas de escritorio: el agente asociado integra 126 herramientas (control del navegador, entrada por voz, interfaz gráfica), y este adaptador aporta el comportamiento ajustado para invocarlas en alemán.
- Prototipado de agentes en hardware de consumo: con 3,1B parámetros, el modelo fusionado puede ejecutarse en GPUs de gama media o incluso en CPU, lo que lo hace útil para experimentar con pipelines de agentes sin infraestructura dedicada.
- Soporte conversacional en alemán y bosnio: útil para aplicaciones de chat en estos idiomas que requieran un modelo pequeño y de licencia permisiva.
- Base para fine-tuning adicional: al ser un adaptador LoRA sobre Qwen2.5-3B-Instruct con licencia Apache 2.0, puede servir como punto de partida para ajustes específicos de dominio.
- Investigación sobre LoRA y agentes locales: el repositorio documenta la cadena de entrenamiento y las mediciones de contexto, lo que permite reproducir o auditar el proceso.

## Benchmarks y rendimiento

| Modelo | Parametros | Prueba del autor |
|---|---|---|
| OpenAmer-Max Watch | 0,60B | 45/45 (100 %) |
| OpenAmer-Max Phone (este adaptador) | 3,1B | 43/45 (95,6 %) |
| OpenAmer-Max Tab | 7,6B | 42/45 (93,3 %) |
| OpenAmer-Max Desktop | 14,8B | 44/45 (97,8 %) |
| OpenAmer-Max Pro | 24B | 43/45 (95,6 %) |
| OpenAmer-Max Ultra | 32B | 41/45 (91,1 %) |

Los resultados corresponden a un "banco de pruebas congelado" propio del autor, no a benchmarks estándar (MMLU, HumanEval, GSM8K). El autor advierte que la puntuación de 43/45 corresponde al GGUF distribuido y no a estos pesos LoRA medidos de forma aislada. No se han publicado resultados en benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 3,1B en FP16 requiere aproximadamente 6-7 GB; en cuantización de 4 bits, alrededor de 2-3 GB (estimación basada en el tamaño del modelo, no confirmada por el autor).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti, RTX 4090 para FP16; GPUs con 4-6 GB para cuantización agresiva.
- Cabe en GPU de consumo: sí, en la mayoría de GPUs modernas con al menos 4 GB de VRAM en cuantización.
- Opciones de despliegue: Ollama (mencionado explícitamente por el autor para el GGUF), llama.cpp, vLLM, TGI y transformers + PEFT para el adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| OpenAmer-Max Phone (adaptador) | 3,1B | 32.768 | Apache 2.0 | Hugging Face, 69 descargas |
| Qwen2.5-3B-Instruct (base) | 3,1B | 32.768 | Apache 2.0 | Hugging Face, ampliamente usado |
| Llama 3.2 3B Instruct | 3,2B | 128.000 | Llama 3.2 Community License | Hugging Face, muy extendido |
| Phi-3.5-mini-instruct | 3,8B | 128.000 | MIT | Hugging Face, muy extendido |

La comparación con Qwen2.5-3B-Instruct es directa: el adaptador añade ajuste para el agente OpenAmer pero no mejora el contexto ni las capacidades generales. Frente a Llama 3.2 3B y Phi-3.5-mini, el modelo base Qwen2.5-3B ofrece una ventana de contexto menor (32K frente a 128K), lo que limita su uso en agentes que requieran contextos largos, como el propio OpenAmer Agent, que exige 64K según el autor.

## Limitaciones y advertencias

- El adaptador no se ha medido de forma aislada contra el banco de pruebas; el 43/45 corresponde al GGUF fusionado. No hay garantía de que estos pesos reproduzcan ese resultado.
- Contexto insuficiente para el agente OpenAmer: el autor reconoce que 32K tokens (30.655 medidos) es menos de los 64.000 que exige el agente completo.
- Idiomas limitados a alemán y bosnio; el rendimiento en otros idiomas no está verificado, pese a que la model card menciona 185 idiomas para la familia.
- Riesgo de alucinación inherente a un modelo de 3,1B parámetros, especialmente en tareas de razonamiento complejo o código.
- Sesgos del modelo base Qwen2.5-3B-Instruct, no evaluados de forma específica para este adaptador.
- Ecosistema de nicho: mantenido por una sola persona, con 69 descargas y sin likes; la sostenibilidad y el soporte a largo plazo no están garantizados.
- La model card incluye enlaces a descargas ejecutables de Windows y a donaciones; conviene tratar esos enlaces con cautela y verificar su procedencia antes de ejecutar binarios.
- El repositorio tiene solo 0,3 GB, coherente con un adaptador LoRA, pero no incluye el modelo base; es necesario descargar Qwen2.5-3B-Instruct por separado.

## Enlaces

- Hugging Face: https://huggingface.co/openamer-max/openamer-max-phone-adapter
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Familia Watch: https://huggingface.co/openamer-max/openamer-max-watch
- Familia Tab: https://huggingface.co/openamer-max/openamer-max-tab
- Familia Desktop: https://huggingface.co/openamer-max/openamer-max-desktop
- Familia Pro: https://huggingface.co/openamer-max/openamer-max-pro
- Familia Ultra: https://huggingface.co/openamer-max/openamer-max-ultra
- Documentación de medición de contexto: https://github.com/openamer-max/models/blob/main/docs/KONTEXT-MESSUNG.md
- Descarga del instalador OpenAmer (Windows): https://github.com/openamer/openamer/releases/download/v261127/OpenAmer-Setup-261127-win-x64.exe
- Grupo de Facebook: https://www.facebook.com/groups/1862788325147358/
