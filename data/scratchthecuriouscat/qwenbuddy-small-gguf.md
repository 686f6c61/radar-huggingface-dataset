# ScratchTheCuriousCat/QwenBuddy-Small-GGUF

## Resumen

QwenBuddy-Small-GGUF es un ajuste fino mediante LoRA del modelo Qwen3-0.6B de Alibaba, publicado por el usuario ScratchTheCuriousCat en Hugging Face. El modelo se ha entrenado con el conjunto de datos google/Synthetic-Persona-Chat para mejorar la naturalidad de las conversaciones, buscando un estilo de diálogo más humano. Se distribuye tanto en formato PEFT (adaptadores LoRA en safetensors) como en GGUF, lo que facilita su despliegue en entornos locales con llama.cpp u Ollama.

Con 0,6 mil millones de parámetros, es un modelo de escala muy reducida, orientado a tareas de generación conversacional en inglés y castellano. Su relevancia radica en que demuestra el flujo de trabajo completo (ajuste con Unsloth, exportación a GGUF y publicación con licencia MIT) para obtener un asistente conversacional ligero y ejecutable en hardware de consumo. La información disponible no detalla la longitud de contexto ni las capacidades de razonamiento del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-0.6B) con adaptadores LoRA (PEFT) |
| Parametros totales | 0,6B (modelo base Qwen3-0.6B; el adaptador LoRA añade un número no especificado de parámetros) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (cuantizaciones estándar de llama.cpp; niveles concretos no especificados) y safetensors (adaptadores LoRA en precisión original) |
| Idiomas soportados | Español e inglés (según las etiquetas de la model card) |
| Licencia | MIT |
| Formato de pesos | Safetensors (adaptadores PEFT/LoRA) y GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-0.6B, un transformer decoder-only denso de 0,6 mil millones de parámetros. Sobre él se ha aplicado un ajuste fino con LoRA usando la librería Unsloth, que acelera y reduce el consumo de memoria del entrenamiento. El adaptador resultante se publica en formato PEFT (safetensors) y, además, se ha convertido a GGUF para inferencia local.

El entrenamiento se ha realizado con el dataset google/Synthetic-Persona-Chat, orientado a conversaciones con personalidad definida. No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset, ni sobre el uso de RLHF o DPO. Tampoco se detallan innovaciones técnicas adicionales más allá del propio flujo de ajuste con Unsloth.

## Capacidades

- Generación de texto conversacional multi-turno con un estilo orientado a simular un interlocutor humano.
- Conversación en inglés y español, según los idiomas declarados en la model card.
- Capacidades base de Qwen3-0.6B (generación de texto general); no se documentan habilidades específicas de razonamiento, matemáticas o código para este ajuste.
- No se indica soporte de tool calling, function calling ni modo agente.
- No se indica soporte de visión, audio ni modo thinking.
- No se documenta compatibilidad con plantillas de chat específicas más allá de la del modelo base.

## Casos de uso

- Chatbots ligeros en local: ejecución en portátiles o equipos sin GPU dedicada para prototipos de asistentes conversacionales en inglés y español, aprovechando el tamaño de 0,6B y el formato GGUF.
- Pruebas de personalidad conversacional: validación de técnicas de ajuste con Synthetic-Persona-Chat para generar respuestas con tono más humano en entornos de investigación.
- Educación y demos: ejemplo didáctico de flujo completo Unsloth + LoRA + GGUF para enseñar ajuste fino de modelos pequeños.
- Integración en aplicaciones de escritorio: asistentes embebidos que requieren baja huella de memoria y no dependen de servicios en la nube.
- Experimentación con cuantización: comparación de calidad de respuesta entre el adaptador en safetensors y las distintas cuantizaciones GGUF.
- Base para ajustes posteriores: punto de partida para aplicar LoRA adicional sobre el modelo conversacional en dominios concretos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el modelo base Qwen3-0.6B en precisión de 16 bits ocupa aproximadamente 1,2 GB de pesos; con cuantización GGUF de 4 bits puede situarse en torno a 0,4-0,5 GB. La VRAM total dependerá del contexto configurado.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; también funciona en CPU.
- Cabe en GPU de consumo: sí, en tarjetas como GTX 1060 6 GB, RTX 2060, RTX 3060 o superiores, y en Apple Silicon con memoria unificada.
- Opciones de despliegue: llama.cpp, Ollama y otros motores compatibles con GGUF; para el adaptador PEFT, transformers con peft y el modelo base Qwen3-0.6B.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| QwenBuddy-Small-GGUF | 0,6B (base Qwen3-0.6B + LoRA) | No disponible | MIT | Hugging Face (194 descargas) |
| Qwen3-0.6B (base) | 0,6B | No disponible en la información proporcionada | No disponible en la información proporcionada | Hugging Face |
| Modelos conversacionales pequeños (p. ej., SmolLM2-360M/1.7B) | 0,36B-1,7B | No disponible en la información proporcionada | No disponible en la información proporcionada | Hugging Face |

## Limitaciones y advertencias

- Riesgo de alucinación alto por el tamaño reducido del modelo base (0,6B).
- El ajuste se ha realizado sobre un dataset sintético de conversaciones con persona; puede presentar sesgos derivados del dataset y de los patrones de Qwen3-0.6B.
- No hay información sobre longitud de contexto, por lo que no se recomienda asumir ventanas largas.
- El modelo declara español e inglés, pero no se ha verificado la calidad en castellano.
- Licencia MIT permite uso comercial, aunque conviene revisar las condiciones del modelo base Qwen3-0.6B.
- Capacidades de razonamiento, código y matemáticas limitadas, propias de un modelo de 0,6B sin ajuste específico en esas áreas.
- No se documenta soporte de herramientas ni modos de pensamiento; no asumir su disponibilidad.

## Enlaces

- [Hugging Face: ScratchTheCuriousCat/QwenBuddy-Small-GGUF](https://huggingface.co/ScratchTheCuriousCat/QwenBuddy-Small-GGUF)
- [Modelo base: unsloth/Qwen3-0.6B-GGUF](https://huggingface.co/unsloth/Qwen3-0.6B-GGUF)
- [Dataset: google/Synthetic-Persona-Chat](https://huggingface.co/datasets/google/Synthetic-Persona-Chat)
