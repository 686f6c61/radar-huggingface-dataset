# tomcuel/tdllm-sft-smoltalk

## Resumen

`tdllm-sft-smoltalk` es un modelo de lenguaje decoder-only de tipo Llama, desarrollado por el usuario tomcuel dentro del proyecto `tiny-decoder-llm`. Se trata de un fine-tuning con supervisión (SFT) sobre el modelo base `HuggingFaceTB/SmolLM2-135M`, orientado a conversación (chat), y entrenado con el pipeline `sft_smoltalk` (step 1540). El modelo tiene 576 dimensiones de embedding, 30 capas, 9 cabezas de atención (3 KV) y una longitud de contexto de 2048 tokens, con un vocabulario de 49152 tokens y una pérdida de validación de 1.281.

El modelo es relevante como ejemplo de fine-tuning ligero sobre un modelo base pequeño (135M parámetros), útil para experimentación en entornos con recursos limitados, prototipado de chatbots y estudio de técnicas de SFT. Su licencia Apache 2.0 facilita su uso y modificación. No obstante, la información pública es escasa: no se detallan idiomas soportados, benchmarks ni datos de entrenamiento más allá del nombre del pipeline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Llama |
| Parametros totales | 135M (heredados del modelo base SmolLM2-135M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | no disponible (pesos en fp16 en `model.pt`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.pt` (fp16, incluye config y tokenizer) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de estilo Llama con `d_model=576`, 30 capas, 9 cabezas de atención (3 cabezas KV) y un vocabulario de 49152 tokens. El modelo parte de `HuggingFaceTB/SmolLM2-135M` y se ha fine-tuneado mediante SFT con el pipeline `sft_smoltalk` del repositorio `tiny-decoder-llm`, alcanzando el step 1540 con una pérdida de validación de 1.281. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

La innovación destacable es el propio framework `tiny-decoder-llm`, que permite entrenar y usar modelos decoder pequeños con comandos sencillos (`tdllm.use.generate`, `tdllm.use.chat`). Las curvas de entrenamiento están disponibles en la pestaña de métricas de TensorBoard del repositorio.

## Capacidades

- Generación de texto autoregresiva con contexto de 2048 tokens.
- Fine-tuning orientado a conversación (chat) mediante SFT sobre SmolTalk.
- Soporte de modo chat a través de `tdllm.use.chat`.
- Generación de código y razonamiento básico (heredado del modelo base, sin garantías específicas).
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agentes y multi-step reasoning: no disponible.
- Capacidades multilingües: no disponible (idiomas no especificados).
- Capacidades especiales (thinking mode, visión, audio): no disponible.

## Casos de uso

- Prototipado de chatbots ligeros: el modelo puede gestionar conversaciones multi-turno con hasta 2048 tokens de contexto, adecuado para demos y pruebas de concepto en entornos con recursos limitados.
- Experimentación en fine-tuning: sirve como punto de partida para investigar técnicas de SFT sobre modelos pequeños, gracias a su integración con `tiny-decoder-llm` y a las curvas de entrenamiento publicadas.
- Educación y docencia: útil para explicar el funcionamiento de un transformer decoder y el proceso de SFT en cursos de IA, dado su tamaño reducido y su licencia permisiva.
- Generación de texto en dispositivos con poca VRAM: al tener 135M parámetros en fp16 (aproximadamente 270 MB), puede ejecutarse en GPUs consumer modestas o incluso en CPU.
- Integración en pipelines de CI/CD para pruebas de modelos: su ligereza permite incluirlo en tests automatizados de generación de texto sin requerir hardware especializado.
- Base para modelos especializados: al ser Apache 2.0, puede reentrenarse para dominios concretos (atención al cliente, asistentes internos) sin restricciones comerciales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 270 MB en fp16 (135M parámetros), más overhead de activaciones y KV cache; cómodo en menos de 1 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) o incluso GPUs integradas; también viable en CPU.
- Cabe en consumer GPU: sí, en prácticamente cualquier GPU con al menos 1-2 GB de VRAM.
- Opciones de despliegue: el repositorio `tiny-decoder-llm` proporciona comandos propios (`tdllm.use.generate`, `tdllm.use.chat`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| tdllm-sft-smoltalk | 135M | 2048 | Apache 2.0 | Hugging Face (tomcuel) |
| SmolLM2-135M (base) | 135M | no disponible en esta ficha | Apache 2.0 | Hugging Face (HuggingFaceTB) |
| SmolLM2-135M-Instruct | 135M | no disponible en esta ficha | Apache 2.0 | Hugging Face (HuggingFaceTB) |

El modelo se diferencia del base por el fine-tuning SFT para chat, y del Instruct oficial por el framework de entrenamiento y los datos (SmolTalk frente al pipeline de HuggingFaceTB). No se dispone de comparativas de rendimiento.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles explícitamente; al derivar de SmolLM2-135M, hereda los sesgos del modelo base y de los datos de SmolTalk.
- Riesgo de alucinación: elevado por el tamaño reducido (135M parámetros) y la falta de benchmarks que lo evalúen.
- Limitaciones de contexto o idioma: contexto máximo de 2048 tokens; idiomas soportados no especificados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución.
- Caveats para producción: el modelo tiene 0 descargas y 0 likes en el momento de la ficha; no hay benchmarks publicados; el formato de pesos es `model.pt` (no safetensors ni GGUF), lo que limita la compatibilidad con herramientas estándar de inferencia; la pérdida de validación de 1.281 no permite inferir calidad en tareas concretas.

## Enlaces

- Hugging Face: https://huggingface.co/tomcuel/tdllm-sft-smoltalk
- Repositorio del framework: https://github.com/tomcuel/tiny-decoder-llm
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M
