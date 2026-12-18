# TreyPrograms/Uzi-Murder-Drone-MiniCPM5-1B-GGUF

## Resumen

Uzi-Murder-Drone-MiniCPM5-1B-GGUF es un fine-tune de tipo LoRA del modelo base openbmb/MiniCPM5-1B, publicado por el usuario TreyPrograms en Hugging Face y distribuido exclusivamente en formato GGUF. Se trata de un "fan model" de rol: el autor ha entrenado al modelo para que responda imitando la personalidad de Uzi Doorman, un personaje de la serie animada *Murder Drones* (Glitch Productions), con un tono sarcastico, angustiado y con referencias al personaje. No es un modelo de proposito general ni ha sido validado para tareas de produccion.

El modelo base MiniCPM5-1B es un transformer de aproximadamente 1.000 millones de parametros desarrollado por OpenBMB, con licencia Apache 2.0. Sobre el se aplico un LoRA de rango 16 entrenado durante 8 epocas con un dataset muy pequeno (198 filas: 120 pares escritos a mano en personaje mas datos generados de matematicas y capitales) usando un entrenador propio en PyTorch puro sobre una GPU A100 de Colab. El resultado es un modelo conversacional de nicho, orientado a roleplay, con un formato de chat ChatML y sin modo de razonamiento (etiquetas think vacias pre-rellenadas).

Su relevancia es limitada desde el punto de vista tecnico: sirve como ejemplo de fine-tuning ligero de un LLM pequeno con recursos minimos y como caso de estudio de modelos derivados de fans con restricciones legales y de licencia poco claras. No aporta innovaciones de arquitectura ni benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de openbmb/MiniCPM5-1B) |
| Parametros totales | Aproximadamente 1.000 millones (modelo base MiniCPM5-1B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada; el ejemplo de uso emplea `-c 2048` |
| Tipos de cuantizacion | F32, F16, BF16, Q8_0, Q6_K, Q5_0, Q4_K_M, Q4_K_S, Q4_0, Q3_K_L, Q3_K_M, Q3_K_S, Q2_0, Q1_0 (todos en GGUF) |
| Idiomas soportados | No disponibles (el entrenamiento y los ejemplos estan en ingles) |
| Licencia | Apache 2.0 para el modelo base; el autor declara uso no comercial del fan model por derechos de personaje de Glitch Productions |
| Formato de pesos | GGUF exclusivamente |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer del base openbmb/MiniCPM5-1B, de aproximadamente 1B de parametros. Sobre esa base se aplico un LoRA de rango 16 (r=16) entrenado durante 8 epocas sobre un conjunto de datos de solo 198 filas: 120 pares escritos manualmente en el personaje de Uzi Doorman y el resto generados automaticamente para tareas de matematicas y capitales. El entrenamiento se realizo con un entrenador propio en PyTorch puro, sin usar las librerias `transformers` ni `peft`, sobre una GPU A100 de Google Colab.

El formato de chat es ChatML con un bloque think vacio pre-rellenado, de modo que el modelo responde directamente sin deliberacion intermedia. No se documenta el numero de tokens de entrenamiento, la composicion detallada del dataset ni si hubo etapas de RLHF o DPO. Tampoco se describe ninguna innovacion tecnica adicional mas alla del propio procedimiento de fine-tuning ligero. El autor recomienda la cuantizacion Q4_K_M para dispositivos moviles y Q8_0 cuando haya memoria suficiente.

## Capacidades

- Generacion de texto conversacional en ingles con la personalidad del personaje Uzi Doorman (tono sarcastico, angustiado y con referencias a la serie).
- Roleplay multi-turno dentro del personaje, con formato de chat ChatML.
- Respuestas directas sin modo de razonamiento (bloque think vacio pre-rellenado).
- Capacidades residuales del modelo base MiniCPM5-1B, aunque no se documentan ni se evaluan en la model card.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni capacidades multilingues.
- No se documenta ningun modo especial (thinking, vision, audio) mas alla del bloque think vacio.

## Casos de uso

- Roleplay conversacional de fans: el modelo esta entrenado especificamente para interpretar a Uzi Doorman en conversaciones multi-turno, por lo que su uso principal es recrear interacciones con el personaje en entornos de chat o demos locales.
- Prototipado de chatbots de personaje en local: al estar en GGUF y ser de 1B de parametros, permite ejecutar un chatbot de rol en un portatil o telefono con llama.cpp sin infraestructura de servidor.
- Educacion y experimentacion con fine-tuning ligero: sirve como ejemplo reproducible de como aplicar un LoRA de rango 16 sobre un LLM pequeno con un dataset de menos de 200 filas y un entrenador en PyTorch puro.
- Pruebas de cuantizacion en llama.cpp: el repositorio incluye un espectro amplio de cuantizaciones (desde F32 hasta Q1_0), lo que permite comparar calidad y tamano en un modelo pequeno y de dominio acotado.
- Demostraciones de modelos derivados de fans: util como caso de estudio de las implicaciones legales y de licencia de publicar fine-tunes de personajes con derechos de autor sobre modelos Apache 2.0.
- Generacion de respuestas tematicas en proyectos creativos: integrable en pipelines de escritura asistida o generacion de dialogos con la estetica del personaje, siempre que el uso sea no comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: un modelo de 1B de parametros en Q4_K_M ocupa aproximadamente 0,6-0,8 GB de pesos; en Q8_0 alrededor de 1,0-1,2 GB; en F16 aproximadamente 2 GB. La VRAM total depende del contexto configurado (el ejemplo usa `-c 2048`).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe en RTX 3060, RTX 4060, RTX 4090 y tambien en GPUs integradas o CPU. En A100 o H100 el modelo queda muy sobredimensionado en cuanto a memoria.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 2 GB o mas de VRAM, y tambien en CPU y dispositivos moviles con la cuantizacion Q4_K_M.
- Opciones de despliegue: llama.cpp (el autor documenta `llama-cli -m uzi-Q4_K_M.gguf -c 2048 -t 4 --jinja -cnv`), Ollama y cualquier runtime compatible con GGUF. No se documenta soporte para vLLM ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Uzi-Murder-Drone-MiniCPM5-1B-GGUF | ~1B | No disponible (ejemplo con 2048) | Roleplay de personaje (fan model) | Apache 2.0 base; uso no comercial declarado por el autor | Solo GGUF en Hugging Face |
| openbmb/MiniCPM5-1B (base) | ~1B | No disponible en la informacion | LLM generalista pequeno | Apache 2.0 | Hugging Face |
| Otros fan models de rol sobre LLMs pequenos | Variable | Variable | Roleplay de personaje | Habitualmente no comercial | Hugging Face |

La comparativa se limita al modelo base y a la categoria generica de fan models, ya que no se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas concretas en la informacion proporcionada.

## Limitaciones y advertencias

- Dataset de entrenamiento muy pequeno (198 filas), lo que implica un riesgo alto de sobreajuste y de respuestas repetitivas o fuera de personaje.
- Riesgo elevado de alucinacion fuera del dominio del personaje; el modelo no ha sido evaluado en tareas factuales, matematicas o de codigo.
- Capacidades multilingues no documentadas; el entrenamiento y los ejemplos estan en ingles, por lo que el rendimiento en castellano es incierto.
- Restricciones de licencia: aunque el modelo base es Apache 2.0, el autor declara explicitamente que el fan model es de uso no comercial por los derechos de personaje de Glitch Productions, lo que genera una ambiguedad legal para uso comercial.
- El modelo no esta afiliado ni respaldado por Glitch Productions; el autor indica que lo retirara si la productora lo solicita.
- No se documenta soporte de tool calling, agentes, vision ni audio, por lo que no es adecuado para pipelines de produccion que requieran esas capacidades.
- El contexto maximo no esta documentado; el ejemplo de uso emplea 2048 tokens, lo que limita conversaciones largas.
- El modelo se distribuye exclusivamente en GGUF, sin pesos safetensors ni adaptador LoRA original en el repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/TreyPrograms/Uzi-Murder-Drone-MiniCPM5-1B-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-1B
