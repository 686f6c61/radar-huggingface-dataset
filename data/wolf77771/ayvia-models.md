# wolf77771/ayvia-models

## Resumen

Ayvia Models es un repositorio de Hugging Face publicado por el usuario wolf77771 que contiene una versión ajustada (fine-tuned) y convertida a GGUF del modelo Qwen2.5-Coder-7B-Instruct. El ajuste y la conversión se han realizado con Unsloth, una librería orientada a reducir el coste y el tiempo de fine-tuning de modelos abiertos. El repositorio se distribuye principalmente para inferencia con llama.cpp y Ollama, e incluye una plantilla de despliegue para este último.

La relevancia del repositorio radica en su formato listo para ejecución local: al estar en GGUF y acompañado de un Modelfile de Ollama, permite desplegar un modelo de código de 7B parámetros en hardware de consumo sin infraestructura adicional. El tamaño del repositorio (76,2 GB) sugiere que puede contener cuantizaciones adicionales o artefactos no documentados en la model card, pero la información disponible solo declara explícitamente el archivo `Qwen2.5-Coder-7B-Instruct.Q4_K_M.gguf`.

No se dispone de licencia declarada, listado de idiomas ni resultados de benchmarks en la información proporcionada, por lo que el uso en producción debería evaluarse con cautela y verificarse directamente en el repositorio antes de adoptarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformer decoder-only, segun etiqueta `qwen2`) |
| Parametros totales | 7B (modelo base: Qwen2.5-Coder-7B-Instruct; alcance no verificado) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF y safetensors (etiquetas del repo); archivo declarado: `Qwen2.5-Coder-7B-Instruct.Q4_K_M.gguf` |

## Arquitectura y entrenamiento

El modelo deriva de Qwen2.5-Coder-7B-Instruct, un transformer decoder-only de la familia Qwen2. El autor indica que el ajuste fino y la conversión a GGUF se realizaron con Unsloth, lo que habitualmente implica un ajuste supervisado (SFT) o, en su caso, técnicas de optimización de memoria como LoRA/QLoRA, aunque la model card no especifica la metodología exacta, el volumen de datos ni la composición del dataset.

No se documentan innovaciones técnicas propias del autor, datos de RLHF/DPO ni detalles sobre el proceso de conversión más allá del uso de Unsloth. La plantilla de chat se aplica mediante la opción `--jinja` en llama.cpp, lo que indica que el repositorio incluye la plantilla Jinja correspondiente al formato conversacional de Qwen2.

## Capacidades

- Generación de texto conversacional, segun la etiqueta `conversational`.
- Generación y asistencia de código, heredada del modelo base Qwen2.5-Coder-7B-Instruct.
- Inferencia local mediante llama.cpp (`llama-cli -hf wolf77771/ayvia-models --jinja`).
- Despliegue mediante Ollama, con Modelfile incluido.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Soporte multimodal potencial: la model card incluye el comando `llama-mtmd-cli` para modelos multimodales, aunque el archivo declarado corresponde a un modelo de texto/código, por lo que la capacidad multimodal no está confirmada.
- No se documenta soporte explícito de tool calling, agentes, modo thinking, visión ni audio en la información disponible.

## Casos de uso

- Autocompletado y asistencia de código en el IDE: el modelo puede ejecutarse localmente con llama.cpp y servir como backend de extensiones tipo Continue o similar, aprovechando su base Qwen2.5-Coder para sugerencias y explicaciones de código.
- Generación de tests unitarios en pipelines de desarrollo: al ser una versión instruct de un modelo de código, puede producir casos de prueba a partir de funciones dadas, integrándose en pre-commit hooks o scripts de CI.
- Refactorización asistida en entornos con requisitos de privacidad: al ejecutarse en local con GGUF, el código fuente no sale de la máquina, lo que resulta adecuado para equipos con políticas estrictas de confidencialidad.
- Chat técnico de documentación: el modelo puede responder preguntas sobre APIs y librerías a partir de fragmentos de documentación inyectados en el prompt, en una ventana de contexto no especificada.
- Prototipado rápido con Ollama: gracias al Modelfile incluido, un desarrollador puede levantar un endpoint local de chat en minutos para pruebas de concepto.
- Educación y formación en programación: como asistente conversacional local para explicar conceptos de programación sin depender de servicios en la nube.
- Traducción de fragmentos de código entre lenguajes: uso heredado de la capacidad de código del modelo base, dentro de los límites de un modelo de 7B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor no incluye métricas de MMLU, HumanEval, GSM8K ni comparativas con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para el archivo declarado `Q4_K_M` de 7B: aproximadamente 4,5-5,5 GB, suficiente para tarjetas de consumo con 8 GB o más.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090, A10, L4 o superiores para mayor velocidad; una GPU de 8 GB puede ejecutar la cuantización Q4_K_M con margen limitado.
- Cabe en GPU de consumo: sí, en modelos con al menos 8 GB de VRAM usando Q4_K_M.
- Opciones de despliegue: llama.cpp (`llama-cli`), Ollama (Modelfile incluido) y, potencialmente, servidores compatibles con GGUF; el repositorio también incluye safetensors, lo que permitiría usarlo con vLLM o TGI si se dispone de los pesos completos.
- Latencia y throughput: no disponibles. Como referencia general no verificada, un 7B en Q4_K_M suele generar decenas de tokens por segundo en GPUs de consumo, pero este dato no está confirmado para este repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| wolf77771/ayvia-models (finetune Qwen2.5-Coder-7B) | 7B | no disponible | no disponible | Hugging Face (GGUF, Ollama) | Ajuste comunitario con Unsloth; sin benchmarks publicados |
| Qwen2.5-Coder-7B-Instruct (Alibaba) | 7B | 32.768 tokens (referencia pública) | Apache 2.0 (referencia pública) | Hugging Face, Ollama | Modelo base original del finetune; benchmarks públicos extensos |
| DeepSeek-Coder-V2-Lite-Instruct | 16B (MoE, 2,4B activos, referencia pública) | 128K tokens (referencia pública) | MIT (referencia pública) | Hugging Face | Alternativa orientada a código con más contexto |
| CodeLlama-7B-Instruct | 7B | no disponible en esta fuente | Llama 2 (referencia pública) | Hugging Face | Alternativa de 7B para código, con restricciones de licencia |

Nota: los datos de los modelos comparables provienen de información pública de referencia y no han sido verificados dentro de esta búsqueda; son orientativos.

## Limitaciones y advertencias

- Licencia no declarada en el repositorio, lo que impide confirmar si se permite uso comercial; debe verificarse antes de cualquier despliegue en producción.
- No se documentan los datos de entrenamiento del finetune, lo que dificulta evaluar sesgos, contaminación de benchmarks o calidad real de las respuestas.
- Al derivar de un modelo de código de 7B, es más susceptible de alucinar APIs, funciones y librerías inexistentes que modelos de mayor tamaño; se recomienda validar código generado.
- Ventana de contexto no especificada en el repositorio; no puede asumirse el contexto del modelo base sin verificación.
- Idiomas soportados no declarados; probablemente hereda las capacidades multilingües de Qwen2.5-Coder, pero esto no está confirmado para el finetune.
- Sin benchmarks publicados, no existe evidencia independiente de que el ajuste mejore —o no degrade— el rendimiento del modelo base.
- Tamaño del repositorio de 76,2 GB frente a un único archivo Q4_K_M declarado: puede haber archivos adicionales o versiones en safetensors no documentadas; revisar antes de descargar completamente.
- El modelo puede generar código con vulnerabilidades de seguridad; no debe ejecutarse automáticamente sin revisión.
- Descargas y actividad bajas (170 descargas, 0 likes en la información disponible), lo que reduce la evidencia de uso en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/wolf77771/ayvia-models
- Unsloth (librería usada para el ajuste y conversión): https://github.com/unslothai/unsloth
- Modelo base de referencia (Qwen2.5-Coder-7B-Instruct, enlace público no verificado): https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
