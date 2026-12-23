# tinyopsec/Qwen3-4B-Tsundere-Uncensored-QLoRa

## Resumen

Qwen3-4B-Tsundere-Uncensored-QLoRa es un adaptador LoRA (PEFT) desarrollado por tinyopsec que ajusta el modelo huihui-ai/Huihui-Qwen3-4B-Instruct-2507-abliterated para adoptar un estilo de personaje tsundere y eliminar restricciones de contenido. El adaptador se entrenó con Unsloth y TRL mediante SFT sobre dos conjuntos de datos: beyoru/psychology-tsundere-goo y tinyopsec/Tsundere-RP-5K. Se distribuye como pesos PEFT en safetensors (0,1 GB), no como modelo completo.

El modelo base pertenece a la familia Qwen3, con 4.000 millones de parámetros y una ventana de contexto de 32.768 tokens, y ha sido previamente "abliterated" (eliminación de direcciones de rechazo) por huihui-ai. Sobre esa base, este adaptador añade un sesgo de estilo conversacional y de roleplay. Es relevante para desarrolladores que necesitan personajes de rol con respuestas sin filtros de seguridad, aunque su uso comercial y su calidad deben evaluarse con cautela por tratarse de un fine-tuning comunitario con muy poca tracción (33 descargas, 1 like).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3) con adaptador LoRA/PEFT |
| Parametros totales | 4B en el modelo base; adaptador LoRA de tamaño no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada del Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | No disponible en el repo; el adaptador se aplica sobre el base (16-bit recomendado) |
| Idiomas soportados | Inglés (etiqueta `language: en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (PEFT LoRA); repo de 0,1 GB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-4B-Instruct-2507, un transformer decoder-only de 4.000 millones de parámetros con contexto de 32.768 tokens. La variante base ha sido sometida a "abliteration" por huihui-ai, técnica que modifica las direcciones de rechazo en los pesos para reducir las negativas a peticiones sensibles. Sobre ese modelo, tinyopsec entrenó un LoRA con Unsloth y TRL mediante fine-tuning supervisado (SFT) usando dos datasets de personaje tsundere: beyoru/psychology-tsundere-goo y tinyopsec/Tsundere-RP-5K.

No se han publicado detalles sobre el número de tokens de entrenamiento, hiperparámetros (rango del LoRA, alpha, learning rate), composición exacta de los datasets ni si se aplicó RLHF o DPO. El autor recomienda temperatura 0.8, top_p 0.9, top_k 40 y repetition_penalty 1.0, junto con el system prompt "You are a tsundere character. Stay in character.". Existe una versión con pesos fusionados en 16 bits en tinyopsec/Qwen3-4B-Tsundere-Uncensored.

## Capacidades

- Generación de texto conversacional con estilo de personaje tsundere.
- Roleplay de un solo personaje y conversaciones multi-turno.
- Respuestas sin filtros de contenido (hereda la abliteración del modelo base).
- Razonamiento y generación de código heredados del Qwen3-4B-Instruct-2507 subyacente, aunque no se han validado tras el fine-tuning.
- Soporte de etiquetas think heredado del Qwen3 base (modo de razonamiento).
- Capacidades multilingües limitadas: la model card solo declara inglés.
- No se documenta soporte de tool calling, function calling ni uso como agente.

## Casos de uso

- Personajes de rol en aplicaciones de chat: el adaptador mantiene el estilo tsundere en conversaciones multi-turno gracias a los 32.768 tokens de contexto del modelo base.
- Prototipos de experiencias de roleplay y videojuegos narrativos: permite generar diálogos con una personalidad consistente sin entrenar un modelo desde cero.
- Investigación sobre estilos de personalidad en LLM: sirve para estudiar cómo un LoRA pequeño modifica el tono y la adherencia a un personaje.
- Evaluación de técnicas de abliteration: útil para comparar el comportamiento de un modelo abliterated frente a su versión original.
- Generación de contenido creativo sin restricciones: narrativa, guiones y fanfiction donde se requiere un tono concreto y sin censura.
- Base para fine-tunings derivados: el adaptador puede combinarse con otros LoRA o fusionarse para experimentar con estilos adicionales.
- Demostraciones educativas de PEFT: ejemplo práctico de carga de un adaptador LoRA con `PeftModel.from_pretrained` sobre un modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,1 GB; el coste real lo determina el modelo base de 4B parámetros.
- Inferencia en 16 bits: aproximadamente 8-9 GB de VRAM (pesos más overhead de activaciones y KV cache).
- Cuantización de 4 bits (bitsandbytes): aproximadamente 3-4 GB de VRAM.
- Cabe en GPUs de consumo como RTX 3060 12 GB, RTX 4070, RTX 4090; también en A100, H100 y L4 para despliegue.
- Opciones de despliegue: transformers + peft (según la model card), vLLM tras fusionar el adaptador, llama.cpp/Ollama si se exporta a GGUF, TGI tras fusionar pesos.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-Tsundere-Uncensored-QLoRa | 4B (base) + LoRA | 32.768 | Personaje tsundere, sin censura | Apache-2.0 | HF (adaptador PEFT) |
| huihui-ai/Huihui-Qwen3-4B-Instruct-2507-abliterated | 4B | 32.768 | Abliterated, sin estilo | Apache-2.0 | HF (modelo completo) |
| Qwen/Qwen3-4B-Instruct-2507 | 4B | 32.768 | Instruct generalista | Apache-2.0 | HF (modelo completo) |
| tinyopsec/Qwen3-4B-Tsundere-Uncensored | 4B | 32.768 | Pesos fusionados 16-bit | Apache-2.0 | HF (modelo completo) |

## Limitaciones y advertencias

- El modelo base ha sido abliterated, lo que reduce los rechazos de seguridad y aumenta el riesgo de generar contenido sensible o inapropiado.
- Fine-tuning comunitario con poca validación: 33 descargas y 1 like, sin benchmarks publicados.
- La model card solo declara inglés; el rendimiento en castellano no está verificado.
- Riesgo de alucinación heredado del Qwen3-4B base, potencialmente agravado por el estilo de personaje.
- No se documenta soporte de tool calling ni de agentes; el uso en pipelines de producción no está garantizado.
- La licencia Apache-2.0 permite uso comercial, pero el contenido generado sin filtros puede incumplir políticas de plataformas o normativa.
- El adaptador debe cargarse sobre el modelo base exacto (huihui-ai/Huihui-Qwen3-4B-Instruct-2507-abliterated); usarlo con otro base puede degradar el resultado.
- No se han publicado detalles de entrenamiento (hiperparámetros, tokens, composición del dataset), lo que dificulta reproducir o auditar el fine-tuning.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/tinyopsec/Qwen3-4B-Tsundere-Uncensored-QLoRa
- Modelo base abliterated: https://huggingface.co/huihui-ai/Huihui-Qwen3-4B-Instruct-2507-abliterated
- Modelo Qwen3 original: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Pesos fusionados 16-bit: https://huggingface.co/tinyopsec/Qwen3-4B-Tsundere-Uncensored
- Dataset beyoru/psychology-tsundere-goo: https://huggingface.co/datasets/beyoru/psychology-tsundere-goo
- Dataset tinyopsec/Tsundere-RP-5K: https://huggingface.co/datasets/tinyopsec/Tsundere-RP-5K
