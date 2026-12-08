# SmallAICreator/TinyGPT-XXL

## Resumen

TinyGPT-XXL es un modelo de lenguaje de 215 millones de parámetros (242,9 millones según los pesos en safetensors) entrenado desde cero por el desarrollador independiente SmallAICreator. Se distribuye principalmente como un GGUF cuantizado a 8 bits de unos 260 MB, pensado para inferencia en dispositivo (on-device), es decir, en hardware de consumo e incluso en teléfonos móviles. Su objetivo no es competir en capacidad absoluta con modelos grandes, sino maximizar la capacidad por parámetro dentro de la categoría de modelos minúsculos.

El modelo fue preentrenado con 4.700 millones de tokens (aproximadamente 22 tokens por parámetro, ligeramente por encima del óptimo de Chinchilla) a partir de FineWeb-Edu con una mezcla del 15% de CodeParrot, y posteriormente ajustado con supervisión usando SmolTalk, OpenHermes y un pequeño conjunto de identidad. Está orientado a explicaciones breves, turnos conversacionales y código Python sencillo, con una velocidad reportada de 40 a 51 tokens por segundo en dispositivo.

Es relevante ahora como ejemplo de la franja de modelos ultraligeros que caben en cualquier equipo y permiten experimentación local sin GPU dedicada. Un detalle crítico es que requiere un system prompt entrenado específico con una plantilla de chat propia; sin él, la identidad del modelo se degrada. La información pública disponible es escasa: no hay datos de licencia, idiomas ni benchmarks formales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (detalle no disponible) |
| Parametros totales | 242.933.760 (215M reportados por el autor) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF de 8 bits (260 MB); otras cuantizaciones no disponibles |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (repo de 0,3 GB); safetensors referenciados en los metadatos |

## Arquitectura y entrenamiento

La model card describe un modelo de lenguaje entrenado desde cero, pero no detalla la arquitectura interna más allá de ser un transformer de tipo GPT (el nombre "TinyGPT" lo sugiere). No se especifican número de capas, dimensión oculta, número de cabezas de atención ni mecanismos de atención especiales. El preentrenamiento empleó 4.700 millones de tokens, una proporción de unos 22 tokens por parámetro, ligeramente por encima del punto óptimo de Chinchilla, con FineWeb-Edu como fuente principal y una mezcla del 15% de CodeParrot para reforzar código.

El ajuste supervisado (SFT) combinó SmolTalk, OpenHermes y un pequeño dataset de identidad. No se menciona uso de RLHF, DPO ni otras técnicas de alineación posteriores. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal. El modelo depende de una plantilla de chat personalizada con el system string "baked in" (integrado en el entrenamiento), con tokens de parada `</s>` y `<|end|>`.

## Capacidades

- Generación de texto conversacional en turnos cortos y multi-turno.
- Explicaciones breves y respuestas de formato corto.
- Generación de código Python simple, con funciones correctamente estructuradas ante prompts bien especificados.
- Conversación con plantilla de chat propia y system prompt entrenado.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingüe específica.
- No se documenta visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistente conversacional local en dispositivos móviles: con 260 MB en GGUF de 8 bits y 40-51 tokens/s, puede ejecutarse en un teléfono mediante la app L-AI del mismo autor para respuestas breves sin conexión.
- Generación de funciones Python en prototipos: útil para producir esqueletos de funciones ante especificaciones claras, siempre con revisión humana por los errores lógicos frecuentes.
- Explicaciones educativas de formato corto: adecuado para definiciones y aclaraciones concisas en contextos de aprendizaje, aceptando cierta vaguedad en definiciones factuales.
- Chatbot de demostración y pruebas de integración: su tamaño reducido permite validar pipelines de inferencia GGUF y plantillas de chat en entornos de desarrollo sin GPU.
- Experimentación académica con modelos desde cero: sirve como caso de estudio de entrenamiento a escala pequeña con proporción de tokens cercana a Chinchilla.
- Asistente embebido en aplicaciones de escritorio o IoT: el bajo consumo de memoria permite integrarlo en entornos con recursos limitados para tareas de texto acotadas.
- Pruebas de cuantización y despliegue con llama.cpp u Ollama: útil como banco de pruebas ligero para validar flujos de inferencia on-device.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta una velocidad de inferencia de aproximadamente 40-51 tokens por segundo en dispositivo, sin especificar el hardware empleado.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB para el GGUF de 8 bits (260 MB de pesos más overhead de contexto y runtime).
- Cabe holgadamente en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Ejecutable en teléfonos móviles mediante la app L-AI del autor y en dispositivos de bajos recursos.
- Opciones de despliegue: llama.cpp, Ollama y otros runtimes compatibles con GGUF; el tag `endpoints_compatible` sugiere compatibilidad con endpoints de Hugging Face.
- Throughput reportado: 40-51 tokens/s en dispositivo; latencia no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| TinyGPT-XXL | 215M (242,9M en safetensors) | no disponible | no disponible | GGUF en Hugging Face |
| SmolLM-135M (HuggingFaceTB) | 135M | 2.048 tokens | Apache 2.0 | safetensors, GGUF |
| SmolLM-360M (HuggingFaceTB) | 360M | 2.048 tokens | Apache 2.0 | safetensors, GGUF |
| Qwen2.5-0.5B | 494M | 32.768 tokens | Apache 2.0 | safetensors, GGUF |

Los datos de los modelos comparables proceden de conocimiento general y no de la información proporcionada; verifíquense antes de usarlos en producción. TinyGPT-XXL se sitúa entre SmolLM-135M y SmolLM-360M en número de parámetros, pero carece de licencia e idiomas documentados, lo que limita su adopción frente a alternativas con licencia permisiva.

## Limitaciones y advertencias

- Python es el único lenguaje de programación que debe esperarse que maneje; otros lenguajes no están soportados de forma fiable.
- Errores lógicos frecuentes en el código generado aunque la sintaxis y la estructura sean correctas.
- Definiciones factuales vagas o circulares; riesgo elevado de alucinación en contenido factual.
- Prompts abiertos sin objetivo claro tienden a producir repetición.
- Requiere el system prompt entrenado; sin él, la identidad del modelo se degrada.
- Licencia no disponible: no puede confirmarse el uso comercial.
- Idiomas soportados no documentados.
- Longitud de contexto no documentada, lo que dificulta planificar casos de uso con entradas largas.
- Sin soporte documentado de tool calling, agentes o multimodalidad.
- Es un modelo antiguo dentro del catálogo del autor, que recomienda modelos más recientes (GRAFT-1B, GRAFT-10B-A2B, etc.) para capacidades superiores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SmallAICreator/TinyGPT-XXL
- GRAFT-50B-A3B-GGUF: https://huggingface.co/SmallAICreator/GRAFT-50B-A3B-GGUF
- GRAFT-10B-A2B-GGUF: https://huggingface.co/SmallAICreator/GRAFT-10B-A2B-GGUF
- GRAFT-10B-A2B-Mobile-GGUF: https://huggingface.co/SmallAICreator/GRAFT-10B-A2B-Mobile-GGUF
- GRAFT-1B: https://huggingface.co/SmallAICreator/GRAFT-1B
- GRAFT-1B-Agentic: https://huggingface.co/SmallAICreator/GRAFT-1B-Agentic
- GRAFT-1B-Vision-GGUF: https://huggingface.co/SmallAICreator/GRAFT-1B-Vision-GGUF
- GMiDo-1B: https://huggingface.co/SmallAICreator/GMiDo-1B
- MiDo-70M-v4: https://huggingface.co/SmallAICreator/MiDo-70M-v4
- MiniGPT3-22M: https://huggingface.co/SmallAICreator/MiniGPT3-22M
- MiniGPT2-22M-GGUF: https://huggingface.co/SmallAICreator/MiniGPT2-22M-GGUF
- TRM-LM-v3-10M: https://huggingface.co/SmallAICreator/TRM-LM-v3-10M
- t2i300m: https://huggingface.co/SmallAICreator/t2i300m
- L-AI (app Android): https://huggingface.co/SmallAICreator/L-AI-Android
