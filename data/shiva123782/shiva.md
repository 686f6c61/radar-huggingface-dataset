# shiva123782/Shiva

## Resumen

Shiva es un ajuste fino (fine-tune) del modelo Qwen3-4B-Instruct-2507, publicado por el usuario shiva123782 bajo el paraguas de "Kaveri AI V3" para el proyecto Kaverai. Se trata de un modelo de generacion de texto conversacional obtenido mediante QLoRA sobre un conjunto de datos de instrucciones de estilo Orca (`AneekeshKumar/mini_orca_style_instructions`, 276 filas), con fusion de pesos (merged weights) y 5 epocas de entrenamiento hasta una perdida final de 0,4801.

El modelo hereda la arquitectura y el tamano del Qwen3-4B-Instruct-2507 original (familia Qwen3, aproximadamente 4.000 millones de parametros, transformer denso con modo de razonamiento mediante etiquetas think y ventana de contexto nativa de 262.144 tokens en la version Instruct-2507). Su relevancia es limitada: se trata de un experimento de ajuste fino de proposito general con un dataset muy reducido, orientado a demostrar el flujo de entrenamiento en GPU y a servir de base para aplicaciones conversacionales ligeras.

La ficha se basa unicamente en la informacion publicada en Hugging Face. No hay model card detallada, resultados de benchmarks ni documentacion adicional del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3), fine-tune de Qwen/Qwen3-4B-Instruct-2507 |
| Parametros totales | Aproximadamente 4.000 millones (heredados del modelo base; no verificado en la ficha) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens en el modelo base Qwen3-4B-Instruct-2507 (no confirmado explicitamente en la ficha de Shiva) |
| Tipos de cuantizacion | No disponible en la ficha; compatible con cuantizacion estandar de transformers (FP16/BF16, INT8, INT4 via bitsandbytes, GGUF mediante conversion) |
| Idiomas soportados | No disponible (heredados del modelo base Qwen3, multilingue) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors, 7.672,3 MB) |

## Arquitectura y entrenamiento

Shiva es un fine-tune completo por fusion de pesos (merged weights) sobre Qwen/Qwen3-4B-Instruct-2507. El entrenamiento se realizo con QLoRA, lo que implica que los pesos base se cargaron en cuantizacion de 4 bits durante el ajuste y los adaptadores resultantes se fusionaron posteriormente en los pesos finales en safetensors. El dataset utilizado fue `AneekeshKumar/mini_orca_style_instructions`, con solo 276 filas de instrucciones de estilo Orca, y se ejecutaron 5 epocas hasta alcanzar una perdida final de entrenamiento de 0,4801.

No se documenta la composicion del dataset, el numero de tokens de entrenamiento, si hubo etapas de RLHF o DPO adicionales, ni innovaciones tecnicas propias. El modelo hereda del Qwen3-4B-Instruct-2507 las capacidades del modelo base, incluido el modo de razonamiento con etiquetas think y el soporte de tool calling, aunque no hay evidencia publicada de que el ajuste fino las preserve o mejore.

## Capacidades

- Generacion de texto conversacional en estilo instruccion, heredada del modelo base.
- Razonamiento multi-paso mediante modo de pensamiento (etiquetas think) del Qwen3 original.
- Generacion de codigo y matematicas basicas, segun las capacidades del Qwen3-4B-Instruct-2507.
- Soporte de tool calling / function calling heredado del modelo base (no verificado tras el fine-tune).
- Capacidades multilingues heredadas del Qwen3 (no documentadas en la ficha de Shiva).
- Integracion con la libreria transformers y con text-generation-inference (tags `text-generation-inference` y `endpoints_compatible`).
- No se documentan capacidades de vision, audio ni agentes especificas.

## Casos de uso

- Prototipado conversacional ligero: el modelo puede desplegarse en un endpoint de text-generation-inference para probar respuestas de estilo instruccion en un asistente de chat basico, aprovechando su tamano de 4B para entornos de baja latencia.
- Generacion de respuestas de estilo Orca en tareas de instruccion corta: dado que el dataset de ajuste es de instrucciones de estilo Orca, el modelo es adecuado para tareas de seguimiento de instrucciones simples y respuestas concisas en un entorno de demostracion.
- Evaluacion de pipelines de fine-tune: sirve como referencia para validar el flujo QLoRA + fusion de pesos en safetensors antes de escalar a datasets mayores.
- Asistente de codigo en local: con cuantizacion GGUF o INT4, puede ejecutarse en GPU de consumo para autocompletado y explicacion de fragmentos de codigo en entornos de desarrollo individuales.
- Chatbot de atencion al cliente de baja complejidad: su contexto heredado de 262.144 tokens permite mantener conversaciones multi-turno largas, aunque la calidad tras un ajuste con solo 276 filas no esta garantizada.
- Base para experimentos de investigacion en ajuste fino: util como punto de partida para estudiar el efecto de datasets pequenos en modelos Qwen3-4B y comparar con el modelo base.
- Despliegue en entornos con restricciones de licencia permisiva: al estar bajo Apache 2.0, puede integrarse en productos comerciales sin restricciones adicionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 8-9 GB (4B parametros x 2 bytes + overhead de activaciones y cache KV).
- VRAM estimada en cuantizacion INT8: aproximadamente 4-5 GB.
- VRAM estimada en cuantizacion INT4/GGUF Q4: aproximadamente 2,5-3,5 GB.
- GPU recomendadas: A100 40GB, H100, L40S para produccion; RTX 4090, RTX 3090, RTX 4080 para inferencia local en FP16.
- Cabe en GPU de consumo: si, en RTX 4090/3090 en FP16, y en GPUs de 8-12 GB (RTX 3060 12GB, RTX 4070) con cuantizacion INT4/GGUF.
- Opciones de despliegue: transformers, text-generation-inference (tag `endpoints_compatible`), vLLM (compatible con arquitectura Qwen3), llama.cpp/Ollama tras conversion a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Shiva (este modelo) | ~4B | 262.144 tokens (heredado del base) | Apache 2.0 | Hugging Face (shiva123782/Shiva) |
| Qwen/Qwen3-4B-Instruct-2507 | ~4B | 262.144 tokens | Apache 2.0 | Hugging Face (modelo base oficial) |
| Llama 3.2 3B Instruct | ~3B | 128.000 tokens | Llama 3.2 Community License | Hugging Face (Meta) |
| Gemma 2 2B Instruct | ~2B | 8.192 tokens | Gemma Terms of Use | Hugging Face (Google) |

Shiva es funcionalmente equivalente en arquitectura y tamano al Qwen3-4B-Instruct-2507, del que solo se diferencia por el ajuste fino con 276 filas de instrucciones de estilo Orca. Frente a Llama 3.2 3B y Gemma 2 2B, ofrece mayor contexto nativo (heredado de Qwen3) y licencia Apache 2.0 mas permisiva que las licencias comunitarias de Meta y Google, pero su calidad tras el fine-tune no esta evaluada publicamente.

## Limitaciones y advertencias

- El dataset de ajuste tiene solo 276 filas, lo que limita la generalizacion y puede provocar sobreajuste a ese estilo de instrucciones.
- No hay benchmarks publicados que validen el rendimiento tras el fine-tune; se desconoce si el ajuste degrada capacidades del modelo base (razonamiento, tool calling, multilingue).
- Riesgo de alucinacion inherente a modelos de 4B, no mitigado por el ajuste.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.
- La longitud de contexto de 262.144 tokens es la del modelo base; no se confirma que el fine-tune la preserve en la practica.
- La licencia Apache 2.0 permite uso comercial, pero el modelo se distribuye sin garantias y con documentacion minima.
- El numero de descargas (4) y likes (0) indica que el modelo no ha sido validado por la comunidad.
- El autor no proporciona informacion sobre el proceso de entrenamiento (hiperparametros, hardware, duracion) mas alla de la perdida final.

## Enlaces

- Hugging Face: https://huggingface.co/shiva123782/Shiva
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset de entrenamiento: https://huggingface.co/datasets/AneekeshKumar/mini_orca_style_instructions
