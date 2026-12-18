# originlabs-ai/euno-1-chat-1.5b-lora

## Resumen

euno-1-chat-1.5b-lora es un adaptador LoRA desarrollado por originlabs-ai sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct. Su funcion principal es adaptar el tono de las respuestas del modelo base a una cabecera compacta `[affect]` que contiene emociones detectadas, valencia, arousal y certeza, generada por otro modelo del mismo ecosistema (euno-1-emotion-125m). El adaptador pesa 0,1 GB en el repositorio y se distribuye en formato safetensors compatible con la libreria PEFT.

El modelo resuelve un problema concreto: dotar a un asistente conversacional de 1.500 millones de parametros de capacidad para modular su estilo de respuesta segun el estado afectivo detectado en el usuario. Al ser un adaptador LoRA, no requiere reentrenar el modelo base completo, lo que reduce el coste de despliegue y permite cargarlo sobre la version Instruct de Qwen2.5-1.5B, que ofrece una ventana de contexto de 32.768 tokens.

Es relevante porque demuestra un patron de composicion modular: un modelo pequeno de clasificacion emocional (125M) alimenta una cabecera estructurada que condiciona a un modelo de chat de 1.5B mediante un adaptador ligero. La licencia Apache 2.0 y el soporte nativo de PEFT facilitan su integracion en pipelines existentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA adapter sobre transformer decoder-only (Qwen2.5-1.5B-Instruct) |
| Parametros totales | No disponible (adaptador de 0,1 GB; el modelo base tiene 1.500 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-1.5B-Instruct, un transformer decoder-only con atencion causal estandar. La innovacion del adaptador reside en el condicionamiento por cabecera `[affect]`: el modelo recibe una representacion compacta con emociones detectadas, valencia, arousal y certeza, producida por euno-1-emotion-125m, y ajusta su tono en consecuencia. Al ser un LoRA, solo se entrenan matrices de bajo rango insertadas en las capas del modelo base, manteniendo congelados los pesos originales.

Los datos de entrenamiento combinan mensajes de usuario extraidos de GoEmotions (licencia Apache 2.0) con respuestas sinteticas generadas por Qwen2.5-7B-Instruct bajo un prompt de estilo y posteriormente filtradas. El dataset no se ha publicado. No se especifica en la informacion disponible el numero de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles con modulacion de tono segun la cabecera `[affect]`.
- Condicionamiento afectivo: interpreta emociones detectadas, valencia, arousal y certeza para ajustar el estilo de respuesta.
- Razonamiento y generacion de codigo heredados del modelo base Qwen2.5-1.5B-Instruct.
- Soporte de conversaciones multi-turno gracias a la ventana de contexto de 32.768 tokens del modelo base.
- Compatibilidad con el ecosistema PEFT para carga y fusion del adaptador.
- No se documenta soporte explicito de tool calling, function calling ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Asistentes conversacionales con tono adaptativo: el adaptador permite que un chatbot module su estilo (empatico, neutral, directo) en funcion de la cabecera `[affect]` generada por el clasificador emocional, mejorando la percepcion de adecuacion en conversaciones de soporte.
- Investigacion en dialogo afectivo: el modelo sirve como banco de pruebas para estudiar como el condicionamiento por valencia y arousal influye en la calidad y coherencia de las respuestas en un modelo de 1.5B.
- Prototipado rapido de interfaces conversacionales: al ser un adaptador de 0,1 GB sobre un modelo base ligero, permite iterar sobre estilos de respuesta sin reentrenar el modelo completo.
- Sistemas de moderacion tonal: combinado con el clasificador de emociones, puede generar respuestas controladas en escenarios donde se requiere un registro concreto (por ejemplo, atencion al cliente en redes sociales).
- Evaluacion de robustez afectiva: permite comparar respuestas del modelo base frente al adaptado ante entradas con carga emocional variable, midiendo deriva de estilo.
- Educacion y simulacion de conversaciones: util para generar dialogos de practica donde el interlocutor virtual adapta su tono al estado emocional detectado del estudiante.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador pesa 0,1 GB; el modelo base Qwen2.5-1.5B-Instruct en precision fp16 requiere aproximadamente 3 GB de VRAM, y en cuantizacion de 4 bits alrededor de 1-1,5 GB. El adaptador anade un consumo marginal.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; RTX 3060, RTX 4060, RTX 4090, A100, H100 son compatibles.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas de VRAM (por ejemplo, RTX 3050, RTX 3060, RTX 4060) usando cuantizacion de 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp (con conversion del modelo base a GGUF y aplicacion del adaptador), Ollama y transformers con PEFT.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| euno-1-chat-1.5b-lora | Adaptador sobre 1.5B | 32.768 | Chat con condicionamiento afectivo | Apache 2.0 | Hugging Face (PEFT) |
| Qwen2.5-1.5B-Instruct | 1.5B | 32.768 | Chat generalista | Apache 2.0 | Hugging Face |
| SmolLM2-1.7B-Instruct | 1.7B | 8.192 | Chat generalista | Apache 2.0 | Hugging Face |
| Phi-3-mini-4k-instruct | 3.8B | 4.096 | Chat y razonamiento | MIT | Hugging Face |

El adaptador se diferencia de los modelos generalistas por su condicionamiento explicito por cabecera afectiva, pero hereda las capacidades y limitaciones del modelo base. Frente a SmolLM2-1.7B-Instruct y Phi-3-mini, el modelo base Qwen2.5-1.5B-Instruct ofrece una ventana de contexto notablemente mayor (32.768 tokens), aunque con menos parametros que Phi-3-mini.

## Limitaciones y advertencias

- Sesgos conocidos: hereda los sesgos y errores del modelo base Qwen2.5-1.5B-Instruct y de los datos sinteticos generados por Qwen2.5-7B-Instruct.
- Riesgo de alucinacion: la model card advierte explicitamente de que las respuestas pueden ser genericas o incorrectas.
- Limitaciones de contexto o idioma: solo se documenta soporte de ingles; el adaptador no ha sido entrenado para otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y GoEmotions imponen sus propias condiciones de atribucion.
- Caveat importante para produccion: el modelo no esta destinado a soporte de salud mental, diagnostico ni gestion de crisis. La deteccion de palabras clave de crisis en el codigo de Euno es descrita como rudimentaria por el autor.
- El dataset de entrenamiento no se ha publicado, lo que dificulta la reproducibilidad y la auditoria de sesgos.
- Al ser un adaptador LoRA, su comportamiento depende criticamente de la version exacta del modelo base Qwen2.5-1.5B-Instruct sobre el que se cargue.

## Enlaces

- Hugging Face: https://huggingface.co/originlabs-ai/euno-1-chat-1.5b-lora
- Demo: https://huggingface.co/spaces/originlabs-ai/euno-1-demo
- Codigo: https://github.com/tarungupta11226/euno
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
