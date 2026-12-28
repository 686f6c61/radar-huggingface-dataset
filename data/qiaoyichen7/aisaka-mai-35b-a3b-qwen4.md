# qiaoyichen7/aisaka-mai-35b-a3b-qwen4

## Resumen

aisaka-mai-35b-a3b-qwen4 es un adaptador LoRA de tipo personaje (character AI) entrenado sobre el modelo base Qwen4-35B-A3B, publicado por el usuario qiaoyichen7. Su objetivo es reproducir el tono y el estilo de diálogo de Mai Sakurajima, personaje de la serie *Seishun Buta Yarou*, con un formato de mensajería tipo WeChat en el que cada respuesta se divide en varios mensajes cortos.

El adaptador se entrenó con SFT mediante la combinación Unsloth + TRL, con rango 16 y alpha 16, durante 1 época (104 pasos). Se publica únicamente una versión fusionada y exportada a GGUF (`qwen4_mai_lora_qkv_gate.gguf`, 2,56 GB) consumible con `llama-server --lora`, tras fusionar las capas `attn_qkv` y `attn_gate` de la atención lineal en el tensor `attn_qkv_gate` que espera el modelo base. El interés práctico es limitado pero claro: demuestra un flujo de fine-tuning de bajo coste sobre la arquitectura MoE/atención lineal de Qwen4 para casos de uso conversacionales de nicho, con un ejemplo reproducible y un frontend de chat en GitHub.

Los datos disponibles son escasos: no hay cifras de benchmarks, ni evaluación cuantitativa de calidad conversacional, ni descripción detallada de la composición del dataset. El repositorio tiene 40 descargas y 0 likes en el momento de redactar la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 16, alpha 16) sobre modelo base Qwen4-35B-A3B; el GGUF fusionado usa rango 32 / alpha 16 para `attn_qkv_gate` |
| Parametros totales | El adaptador LoRA fusionado en GGUF ocupa 2,56 GB; el adaptador PEFT original (`adapter_model.safetensors`) ocupa 3,49 GB. Parámetros totales del modelo base: no disponible |
| Parametros activos | no disponible (el modelo base es MoE según su nombre, pero no se especifica el número de activos) |
| Longitud de contexto | no disponible (en el ejemplo de uso se pasa `-c 4096`) |
| Tipos de cuantizacion | no aplica al adaptador; cuantizaciones del base recomendadas: Q8_0 y UD-Q4_K_XL |
| Idiomas soportados | chino (zh) |
| Licencia | other (uso no comercial; obra derivada de fans) |
| Formato de pesos | GGUF (`qwen4_mai_lora_qkv_gate.gguf`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA rank 16 / alpha 16 aplicado sobre los pesos de Qwen4-35B-A3B, un modelo base de tipo MoE con capas de atención lineal (el tensor base esperado es `blk.0.attn_qkv_gate.weight`). El entrenamiento se realizó con Unsloth y TRL (SFT), durante 1 época y 104 pasos. El adaptador original incluye LoRA en capas de atención y en expertos MoE en forma 3D; el adaptador PEFT original no se ha publicado.

Para que sea utilizable en llama.cpp, el autor ha fusionado las proyecciones `attn_qkv` y `attn_gate` en `attn_qkv_gate` (rango 32 / alpha 16, numéricamente equivalente al entrenamiento original). No se ha publicado el conjunto de entrenamiento ni el adapter PEFT original; la reproducibilidad del proceso se apoya en los scripts del repositorio de GitHub (`scripts/train_lora.py` y `docs/TRAINING.md`). No se informa de datos de RLHF o DPO.

## Capacidades

- Generación de texto conversacional en chino con estilo de personaje (Mai Sakurajima).
- Formato de respuesta por líneas, simulando múltiples mensajes o "burbujas" tipo WeChat.
- Conversaciones multi-turno de carácter y rol.
- Uso como adaptador LoRA en llama.cpp (`llama-server --lora`).
- Integración con un frontend de chat tipo WeChat incluido en el repositorio.
- Capacidades heredadas del base (MoE, atención lineal): no detalladas en la información disponible.
- Razonamiento en modo "thinking": el autor indica que el modelo base activa el modo de pensamiento por defecto y que debe desactivarse mediante `reasoning_effort="off"`, ya que los datos de entrenamiento no incluyen contenido de pensamiento.

## Casos de uso

- Chat de personaje en entorno local: despliegue con `llama-server` y el frontend tipo WeChat incluido en el repositorio, para simular conversaciones con el personaje en chino. Adecuado por el estilo de segmentación en mensajes cortos tuneado en el LoRA.
- Proyectos de ocio y demostraciones de fine-tuning: ejemplo reproducible (scripts, documentación, dataset cerrado) para quien quiera replicar un LoRA pequeño sobre un modelo MoE con atención lineal.
- Investigación sobre adaptadores LoRA en MoE con llama.cpp: el caso documenta la fusión de tensores `attn_qkv` + `attn_gate` y el impacto de los LoRA de expertos (98,4 % del tamaño del adaptador) en el rendimiento.
- Prototipos de narrativa o role-play en chino: el formato por mensajes permite simular conversaciones de chat de personajes en interfaces de mensajería.
- Pruebas de pipeline de inferencia GGUF con LoRA en hardware de consumo (RTX 3060 Ti 8 GB + 32 GB de RAM), útil para validar configuraciones Vulkan.
- Base para otros personajes o estilos: quien quiera partir de un adaptador pequeño y sustituir el dataset por su propio corpus de diálogo en chino, reutilizando el flujo de entrenamiento y exportación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor sí proporciona datos de velocidad de inferencia en un equipo con 32 GB de RAM y RTX 3060 Ti 8 GB con backend Vulkan:

| Configuracion | Velocidad de generacion |
|---|---|
| Q8_0 + LoRA completo | 3,6–4,5 tok/s |
| UD-Q4_K_XL + LoRA completo | 4,5–6,0 tok/s |
| UD-Q4_K_XL sin LoRA (baseline) | 17,5–20,8 tok/s |

El LoRA de expertos MoE representa el 98,4 % del volumen del adaptador y es la causa principal de la caída de velocidad al montar el LoRA.

## Requisitos de hardware

- El adaptador GGUF ocupa 2,56 GB y se carga como LoRA sobre el modelo base completo. El tamaño de pesos y la VRAM dependen del modelo base Qwen4-35B-A3B, cuyos parámetros no se detallan en la información disponible.
- Según el autor, los ficheros de base recomendados son Q8_0 (dos fragmentos, 55,9 GB) y UD-Q4_K_XL (aproximadamente 34 GB).
- Configuración probada: RTX 3060 Ti 8 GB + 32 GB de RAM con backend Vulkan; no implica que el modelo quepa íntegramente en la GPU (el sistema usa RAM del host).
- GPU de servidor (A100, H100) y otras opciones no se mencionan en la información disponible.
- Despliegue: `llama-server` de llama.cpp con soporte `qwen4exp` (versión probada b13708, build Vulkan) y `--lora`. El autor advierte explícitamente de que **Ollama 0.40+ eliminó el soporte de LoRA**, por lo que `ollama create` no sirve.
- Velocidad medida: 3,6–4,5 tok/s con Q8_0 + LoRA; 4,5–6,0 tok/s con UD-Q4_K_XL + LoRA; 17,5–20,8 tok/s con UD-Q4_K_XL sin LoRA (mismo hardware).

## Comparativa con modelos similares

No se han facilitado datos de modelos comparables (ni otros LoRA de personaje sobre Qwen4, ni cifras de rendimiento), por lo que esta comparativa no está disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aisaka-mai-35b-a3b-qwen4 | Adaptador LoRA 2,56 GB (GGUF) sobre base no publicado | no disponible | 3,6–6,0 tok/s con LoRA en RTX 3060 Ti 8 GB | other (no comercial) | Hugging Face y GitHub del autor |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia "other" de carácter restrictivo: el autor declara que es una obra derivada de fans y **prohíbe su uso comercial**.
- El dataset de entrenamiento se basa en líneas y escenas de la serie *Seishun Buta Yarou*; el autor reconoce derechos de autor de terceros y pide eliminación en caso de reclamación.
- No se publica el dataset de entrenamiento ni el adapter PEFT original, lo que impide auditar el corpus y reproduce solo mediante los scripts del repositorio.
- Idioma: solo chino (zh); el comportamiento en castellano no está evaluado ni documentado.
- Riesgo de alucinación y de salida fuera de personaje no cuantificado (sin benchmarks).
- El modo "thinking" del modelo base puede degradar las respuestas si no se desactiva (`reasoning_effort="off"`).
- En llama.cpp, usar el adaptador sin fusionar provoca el error `LoRA tensor 'blk.0.attn_gate.weight' does not exist in base model`; es necesario el `qkv_gate` version.
- Ejecutar el LoRA completo con el backend Vulkan reduce la velocidad a aproximadamente una cuarta parte respecto al base sin adaptador; recortar el LoRA de expertos produce repeticiones y errores en el nombre del personaje.
- La longitud de contexto no está especificada; el ejemplo de uso sugiere `-c 4096`.
- No compatible con Ollama (sin soporte de LoRA desde 0.40+).

## Enlaces

- Hugging Face: https://huggingface.co/qiaoyichen7/aisaka-mai-35b-a3b-qwen4
- Repositorio GitHub (código, scripts de entrenamiento y frontend): https://github.com/qiaoyichen7/mai-sakurajima-35b-qwen4-35b-a3b
- Modelo base en Hugging Face: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF del modelo base recomendado por el autor: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Script de entrenamiento LoRA: https://github.com/qiaoyichen7/mai-sakurajima-35b-qwen4-35b-a3b/blob/main/scripts/train_lora.py
- Documentación de entrenamiento y exportación: https://github.com/qiaoyichen7/mai-sakurajima-35b-qwen4-35b-a3b/blob/main/docs/TRAINING.md
