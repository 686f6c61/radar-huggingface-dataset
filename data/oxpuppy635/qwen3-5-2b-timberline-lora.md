# oxpuppy635/qwen3.5-2b-Timberline-lora

## Resumen

`qwen3.5-2b-Timberline-lora` es un adaptador LoRA de bajo rango (r=16, alpha=32) publicado por el usuario oxpuppy635 sobre el modelo base `DavidAU/Qwen3.5-2B-Claude-4.6-OS-Auto-Variable-HERETIC-UNCENSORED-THINKING`, una variante de 2.000 millones de parametros de la familia Qwen3.5 con arquitectura hibrida de atencion lineal y atencion completa (`Qwen3_5ForConditionalGeneration`). El adaptador se distribuye en dos formatos: pesos PEFT en safetensors para `transformers` y un adaptador LoRA en GGUF para aplicarlo dinamicamente en `llama.cpp` mediante la opcion `--lora`.

El ajuste se realizo en precision completa `bfloat16` sobre 4.000 conversaciones con trazas de razonamiento (etiquetas think mas respuesta), con una longitud maxima de secuencia de 5.248 tokens, 3 epocas y una perdida final de entrenamiento de 2,36. El modelo base hereda las etiquetas de la model card que lo describen como una variante "uncensored" y "heretic", orientada a generacion conversacional y razonamiento.

Su relevancia practica es limitada pero concreta: permite aplicar un ajuste de comportamiento sobre un modelo de 2B sin necesidad de reentrenar ni redistribuir los pesos base, y el adaptador GGUF habilita su uso en inferencia local con `llama.cpp` sobre hardware modesto. El repositorio ocupa 0,3 GB y no incluye pesos completos del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 hibrida de atencion lineal y atencion completa (`Qwen3_5ForConditionalGeneration`) |
| Parametros totales | 2B en el modelo base (el repositorio solo contiene el adaptador LoRA) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 5.248 tokens (longitud maxima de secuencia usada en el entrenamiento del LoRA) |
| Tipos de cuantizacion | Adaptador GGUF LoRA; el modelo base admite cuantizaciones GGUF (Q4_K_M citado en el ejemplo de uso) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | Safetensors PEFT (`adapter_model.safetensors`, `adapter_config.json`) y GGUF LoRA (`qwen3.5-2b-Timberline-lora.gguf`) |
| Rango LoRA (r) | 16 |
| Alpha LoRA | 32 |
| Precision de entrenamiento | bfloat16 (pesos base sin cuantizar) |
| Conversaciones de entrenamiento | 4.000 (4.000 con trazas de razonamiento) |
| Epocas | 3 |
| Perdida final de entrenamiento | 2,36 |
| Libreria | peft |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un modelo base Qwen3.5 de 2B con arquitectura hibrida que combina capas de atencion lineal y de atencion completa, segun indica la model card. El entrenamiento se realizo en `bfloat16` sobre pesos base sin cuantizar, con LoRA de rango 16 y alpha 32, durante 3 epocas sobre 4.000 conversaciones y con una longitud maxima de secuencia de 5.248 tokens. Todas las conversaciones (4.000 de 4.000) incluian trazas de razonamiento con etiquetas think seguidas de la respuesta final, lo que orienta el adaptador hacia un estilo de generacion con razonamiento explicito previo.

No se documentan en la informacion disponible detalles sobre la composicion del dataset, el metodo de recoleccion de datos, el uso de RLHF o DPO, ni innovaciones tecnicas adicionales del adaptador. El modelo base, segun sus etiquetas, es una variante "auto variable" y "uncensored" de Qwen3.5-2B, pero no se proporcionan especificaciones tecnicas propias de esa variante mas alla de la arquitectura citada.

## Capacidades

- Generacion de texto conversacional en ingles y otros idiomas (idiomas no documentados en la ficha).
- Razonamiento con trazas explicitas mediante etiquetas think, aprendido de las 4.000 conversaciones de entrenamiento.
- Generacion de codigo y matematicas: capacidad heredada del modelo base Qwen3.5-2B, no verificada en la informacion disponible.
- Soporte de tool calling y function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado en la informacion disponible.
- Aplicacion dinamica como adaptador LoRA en `llama.cpp` sobre cualquier GGUF compatible del modelo base.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Prototipado de asistentes conversacionales con razonamiento visible: el adaptador fuerza la generacion de trazas think antes de la respuesta, util para depurar el razonamiento del modelo en entornos de desarrollo y para construir interfaces que muestren el proceso de pensamiento.
- Inferencia local en equipos de consumo: al ser un adaptador LoRA sobre un modelo de 2B, puede aplicarse sobre un GGUF Q4_K_M en `llama.cpp` con `--lora`, lo que permite ejecutar el modelo ajustado en portatiles con GPU integrada o CPU.
- Experimentacion academica con tecnicas PEFT: el repositorio incluye configuracion completa de entrenamiento (r=16, alpha=32, 3 epocas, 4.000 conversaciones) y sirve como referencia reproducible para estudiar el efecto de LoRA sobre modelos Qwen3.5 pequenos.
- Generacion de texto creativo en ingles: el ejemplo de la model card emplea una peticion de historia evocadora, lo que sugiere un uso orientado a narrativa y escritura creativa con el estilo del dataset de ajuste.
- Evaluacion comparativa de variantes "uncensored": permite medir el impacto de un ajuste adicional sobre un modelo base ya modificado para reducir rechazos, en estudios sobre alineamiento y seguridad de modelos pequenos.
- Despliegue de bajo coste en entornos con restricciones de memoria: el adaptador GGUF anade solo 0,3 GB al repositorio y se combina con el modelo base cuantizado, reduciendo el coste de almacenamiento frente a redistribuir un modelo completo ajustado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base es de 2B parametros y el adaptador ocupa 0,3 GB. Con cuantizacion Q4_K_M el modelo base completo cabria en torno a 1,5-2 GB de VRAM, aunque este dato no esta confirmado en la informacion proporcionada.
- GPU recomendadas: no disponible. El ejemplo de la model card usa `-ngl 99` en `llama.cpp`, lo que indica descarga completa de capas a GPU, pero no se especifica modelo de GPU.
- GPU de consumo: no confirmado; por tamano del modelo base (2B) es plausible que quepa en GPUs de consumo, pero la informacion disponible no lo verifica.
- Opciones de despliegue: `llama.cpp` con `--lora` sobre un GGUF del modelo base; `transformers` con `peft` (`PeftModel.from_pretrained`) en Python con `torch.bfloat16` y `device_map="auto"`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| `oxpuppy635/qwen3.5-2b-Timberline-lora` | 2B (base) + LoRA r=16 | 5.248 tokens (entrenamiento) | no disponible | PEFT safetensors, GGUF LoRA | Adaptador sobre variante uncensored de Qwen3.5-2B |
| `DavidAU/Qwen3.5-2B-Claude-4.6-OS-Auto-Variable-HERETIC-UNCENSORED-THINKING` | 2B | no disponible | no disponible | no disponible | Modelo base sobre el que se aplica este LoRA |
| Qwen3.5-2B (modelo original de Qwen) | 2B | no disponible | no disponible | no disponible | Referencia de la familia; no se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion disponible.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; es necesario consultar la licencia del modelo base y del adaptador antes de desplegarlo en produccion.
- Idiomas no documentados: la model card no especifica que idiomas soporta el adaptador ni el modelo base; el ejemplo de uso esta en ingles.
- Modelo base marcado como "uncensored" y "heretic": reduce los rechazos de contenido, lo que implica un mayor riesgo de generar contenido inapropiado o no alineado con politicas de seguridad; no es adecuado para aplicaciones orientadas al publico sin filtros adicionales.
- Riesgo de alucinacion: al ser un modelo de 2B parametros, la capacidad de razonamiento y el conocimiento factual son limitados; las trazas think no garantizan respuestas correctas.
- Contexto efectivo limitado a 5.248 tokens en el entrenamiento del LoRA: no hay garantia de que el adaptador funcione correctamente con contextos mas largos aunque el modelo base los soporte.
- Perdida final de entrenamiento de 2,36: no se proporcionan metricas de evaluacion que permitan valorar la calidad final del ajuste.
- Repositorio de solo 0,3 GB: no contiene los pesos del modelo base; es imprescindible descargar el modelo base por separado para usar el adaptador.
- Sin benchmarks publicados: no hay evidencia cuantitativa de mejora frente al modelo base en ninguna tarea.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/oxpuppy635/qwen3.5-2b-Timberline-lora
- Modelo base: https://huggingface.co/DavidAU/Qwen3.5-2B-Claude-4.6-OS-Auto-Variable-HERETIC-UNCENSORED-THINKING
