# rehanmk/era-agent-v3-lora

## Resumen

Era Agent v3 LoRA es un ajuste fino (LoRA) del modelo Qwen2.5-Coder-7B-Instruct, publicado por el usuario rehanmk en Hugging Face. Se trata de un adaptador entrenado con la librería Unsloth sobre la versión cuantizada en 4 bits del modelo base (unsloth/Qwen2.5-Coder-7B-Instruct-bnb-4bit), orientado a tareas de generación de texto y presumiblemente a flujos de tipo agente, a juzgar por el nombre "era-agent-v3".

El modelo hereda la arquitectura transformer decoder-only de Qwen2.5, con 7.000 millones de parámetros y una ventana de contexto de 32.768 tokens en el modelo original. Al ser un adaptador LoRA, el repositorio ocupa solo 0,2 GB y no contiene los pesos completos del modelo base, sino únicamente las matrices de bajo rango entrenadas. El idioma declarado es únicamente inglés y la licencia es Apache 2.0.

La relevancia de esta ficha es limitada: se trata de un experimento personal sin benchmarks publicados, sin documentación de datos de entrenamiento y con cero descargas en el momento de la consulta. Resulta útil como ejemplo de flujo de ajuste fino con Unsloth, pero no como modelo listo para producción sin una evaluación adicional por parte del usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2, adaptador LoRA sobre Qwen2.5-Coder-7B-Instruct) |
| Parametros totales | 7.000 millones (modelo base); el adaptador LoRA no declara su número de parámetros |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base Qwen2.5-Coder-7B-Instruct) |
| Tipos de cuantizacion | el adaptador se entrenó sobre base en 4 bits (bnb-4bit); el adaptador en sí se distribuye en safetensors |
| Idiomas soportados | inglés (declarado) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El adaptador se entrena sobre Qwen2.5-Coder-7B-Instruct, un transformer decoder-only con atención de múltiples cabezas, RoPE y ventana de contexto de 32.768 tokens. La base utilizada es la versión cuantizada en 4 bits con bitsandbytes publicada por Unsloth, lo que permite el ajuste fino con requisitos de VRAM reducidos. El entrenamiento se realizó con Unsloth, que según el autor permitió un entrenamiento "2x más rápido" gracias a kernels optimizados y gestión eficiente de memoria.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni hiperparámetros del LoRA (rango, alpha, capas objetivo). La model card es una plantilla autogenerada por Unsloth sin detalles técnicos adicionales. No se documenta ninguna innovación arquitectónica propia; el valor del repositorio reside en el adaptador, no en cambios estructurales.

## Capacidades

- Generación de texto y código en inglés, heredadas del modelo base Qwen2.5-Coder-7B-Instruct.
- Razonamiento de tipo agente y multi-step, presumiblemente reforzado por el ajuste fino (el nombre "era-agent" sugiere entrenamiento para tareas de agente), aunque no se documenta explícitamente.
- Soporte de tool calling / function calling heredado del modelo base, si bien no se verifica en la model card.
- Capacidades multilingües limitadas al inglés según la declaración del autor, aunque el modelo base soporta más idiomas.
- No se declaran capacidades de visión, audio ni modo thinking explícito.

## Casos de uso

- Prototipado de agentes de código: el adaptador puede cargarse sobre Qwen2.5-Coder-7B-Instruct para experimentar con flujos de agente en inglés, aprovechando el contexto de 32.768 tokens para mantener el estado de la conversación.
- Evaluación de técnicas de ajuste fino con Unsloth: sirve como referencia para reproducir pipelines de LoRA sobre bases cuantizadas en 4 bits con recursos limitados.
- Generación de código en entornos de desarrollo: integrable en asistentes de IDE o pipelines de CI/CD, siempre que se valide su calidad frente al modelo base.
- Investigación sobre especialización de agentes: útil para estudiar cómo un LoRA pequeño modifica el comportamiento de un modelo instruct de 7B.
- Experimentación académica con licencia permisiva: al ser Apache 2.0, puede usarse en trabajos de investigación sin restricciones comerciales.
- Base para nuevos ajustes finos: el adaptador puede combinarse o continuar entrenándose para tareas específicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al ser un adaptador LoRA sobre una base de 7B, se necesita cargar el modelo base. En 4 bits (bnb-4bit) requiere aproximadamente 5-6 GB de VRAM; en 8 bits unos 8-9 GB; en fp16 unos 14-15 GB.
- GPU recomendadas: RTX 3060 12 GB o superior para cuantización 4 bits; RTX 4090, A100 o H100 para fp16 y mayor throughput.
- Cabe en GPU de consumo: sí, en 4 bits cabe en GPUs con 8 GB o más (RTX 3060, RTX 4060 Ti, etc.).
- Opciones de despliegue: transformers con PEFT para cargar el adaptador, vLLM (previa fusión del adaptador), llama.cpp/Ollama (requiere convertir a GGUF tras fusionar), TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Era Agent v3 LoRA (este) | 7B (base) + adaptador | 32.768 | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen2.5-Coder-7B-Instruct | 7B | 32.768 | Apache 2.0 | Hugging Face, ampliamente usado |
| CodeLlama-7B-Instruct | 7B | 16.384 | Llama 2 custom | Hugging Face, muy usado |
| DeepSeek-Coder-6.7B-Instruct | 6.7B | 16.384 | DeepSeek license | Hugging Face, muy usado |

No hay datos de rendimiento del adaptador que permitan una comparación cuantitativa con estas alternativas.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia de que el ajuste fino mejore al modelo base; podría incluso degradarlo.
- Documentación mínima: no se detallan datos de entrenamiento, hiperparámetros ni metodología de evaluación.
- Idioma limitado al inglés declarado, lo que restringe su uso en castellano.
- Riesgo de alucinación y sesgos heredados del modelo base Qwen2.5-Coder, no evaluados en este adaptador.
- Cero descargas y un solo "like": no hay validación por parte de la comunidad.
- Al ser un adaptador LoRA, requiere cargar el modelo base por separado; no es un modelo autónomo.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte.
- Fecha de creación futura (2026-12-06) en los metadatos, lo que sugiere posibles inconsistencias en el registro.

## Enlaces

- Hugging Face: https://huggingface.co/rehanmk/era-agent-v3-lora
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-Coder-7B-Instruct-bnb-4bit
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- Qwen2.5-Coder-7B-Instruct (modelo original): https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
