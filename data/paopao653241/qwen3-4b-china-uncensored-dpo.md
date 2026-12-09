# paopao653241/Qwen3-4B-China-Uncensored-DPO

## Resumen

Qwen3-4B-China-Uncensored-DPO es un ajuste fino del modelo Qwen3-4B-Instruct de Alibaba, publicado por el usuario paopao653241 en Hugging Face. El modelo parte de la familia Qwen3, una arquitectura transformer densa de 4.022 millones de parámetros (aproximadamente 4B), y ha sido sometido a un proceso de fine-tuning con DPO (Direct Preference Optimization) orientado a eliminar los filtros de censura y rechazo presentes en el modelo base, particularmente en temáticas relacionadas con China. El resultado es un modelo conversacional sin las restricciones de alineamiento típicas del Instruct original.

El modelo se distribuye tanto en formato safetensors como en GGUF, lo que permite su ejecución en llama.cpp y en entornos de inferencia local con cuantización. El repositorio ocupa 10,6 GB, lo que sugiere la presencia de múltiples archivos de pesos, incluida al menos una cuantización Q4_K_M según la model card. El entrenamiento y la conversión a GGUF se realizaron con Unsloth, una librería de fine-tuning optimizada que acelera el proceso aproximadamente 2x.

La relevancia de este modelo radica en su carácter de "uncensored": está pensado para investigadores que necesitan estudiar el comportamiento de modelos sin alineamiento restrictivo, o para desarrolladores que requieren respuestas sin rechazos en dominios donde el modelo base se muestra excesivamente cauteloso. No obstante, la información pública disponible es muy limitada: no hay datos sobre el dataset de DPO, los idiomas soportados, la licencia ni benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3) |
| Parametros totales | 4.022.468.096 (~4B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (confirmado); otras no disponibles |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors y GGUF |
| Tamano del repositorio | 10,6 GB |
| Herramienta de entrenamiento | Unsloth |
| Metodo de alineamiento | DPO (Direct Preference Optimization) |

## Arquitectura y entrenamiento

El modelo se basa en Qwen3-4B-Instruct, un transformer denso de aproximadamente 4.022 millones de parámetros desarrollado por Alibaba. Sobre esta base se aplicó un ajuste fino con DPO, una técnica de optimización de preferencias que ajusta el modelo para favorecer respuestas consideradas preferibles por un conjunto de datos de pares (elegida/rechazada). En este caso, el objetivo declarado es eliminar la censura y los rechazos del modelo Instruct original, especialmente en temáticas sensibles relacionadas con China.

El proceso de entrenamiento y la conversión a GGUF se realizaron con Unsloth, que según la model card permitió un entrenamiento 2x más rápido. No se especifica el número de tokens de entrenamiento, la composición del dataset de DPO, ni si se aplicaron otras técnicas como RLHF adicional. Tampoco se detalla si se modificó la longitud de contexto del modelo base ni si se introdujeron innovaciones arquitectónicas más allá del fine-tuning.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del modelo base Qwen3-4B-Instruct.
- Razonamiento y respuesta a instrucciones sin los filtros de rechazo del modelo alineado original.
- Capacidad de ejecución local mediante llama.cpp gracias a los pesos GGUF incluidos.
- Soporte de plantillas de chat con `--jinja` en llama.cpp, según los ejemplos de la model card.
- Compatibilidad con endpoints (tag `endpoints_compatible`), lo que facilita su despliegue en infraestructuras de inferencia.
- Capacidades multilingües: no confirmadas explícitamente, aunque el modelo base Qwen3 soporta múltiples idiomas; el fine-tuning podría haber alterado este comportamiento.
- Tool calling / function calling: no confirmado en la información disponible.
- Modo thinking: no confirmado; el modelo base Qwen3 lo incorpora, pero no se especifica si se preserva tras el DPO.

## Casos de uso

- Investigación sobre alineamiento y censura: el modelo permite estudiar cómo el DPO modifica el comportamiento de rechazo de un modelo Instruct, comparando respuestas con el base en temas sensibles.
- Generación de contenido sin rechazos en dominios creativos: escritura de ficción, guiones o narrativa que aborden temáticas que el modelo base rechazaría por políticas de contenido.
- Despliegue local en estaciones de trabajo: gracias a la cuantización Q4_K_M y a llama.cpp, puede ejecutarse en equipos sin GPU dedicada de gama alta, con un peso de archivo manejable.
- Experimentación con DPO: sirve como referencia para quienes quieran replicar el pipeline de Unsloth + DPO sobre modelos Qwen3 y evaluar el efecto en la distribución de respuestas.
- Análisis de sesgos y riesgos: útil para investigadores que necesitan un modelo con menor alineamiento para estudiar sesgos latentes y comportamientos no filtrados.
- Prototipado de asistentes conversacionales en entornos controlados: para pruebas internas donde se requiera un modelo ligero (~4B) con contexto conversacional y sin restricciones de contenido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 8 GB para los 4.022 millones de parámetros (2 bytes por parámetro), más overhead de contexto.
- VRAM estimada en Q4_K_M: aproximadamente 2,5-3 GB para los pesos, más KV cache; cabe en GPUs consumer de 6-8 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 para FP16; A100/H100 solo necesarias para serving de alto throughput o contexto muy largo.
- Cabe en GPU consumer: sí, especialmente en cuantización Q4_K_M (RTX 3060, RTX 4060, RTX 4070).
- Opciones de despliegue: llama.cpp (confirmado en la model card con `llama-cli` y `--jinja`), Ollama (posible a partir del GGUF), vLLM y TGI (para safetensors, no confirmado), Unsloth para fine-tuning adicional.
- Latencia y throughput: no disponibles; dependerán del hardware y de la cuantización.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3-4B-China-Uncensored-DPO | ~4B | no disponible | no disponible | safetensors, GGUF | Fine-tuning DPO sin censura |
| Qwen3-4B-Instruct (base) | ~4B | no disponible en esta ficha | Apache 2.0 (habitual en Qwen3) | safetensors, GGUF | Modelo alineado original |
| Llama 3.2 3B Instruct | ~3B | 128K | Llama 3.2 Community License | safetensors, GGUF | Alternativa ligera alineada |
| Gemma 2 2B | ~2B | 8K | Gemma Terms of Use | safetensors, GGUF | Modelo pequeño de Google |

La comparativa se limita a características estructurales; no hay datos de rendimiento publicados para el modelo objeto de esta ficha que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia publicada sobre la degradación o mejora del rendimiento tras el DPO.
- Riesgo elevado de alucinación y de respuestas dañinas: al eliminar los filtros de rechazo, el modelo puede generar contenido ofensivo, ilegal o factualmente incorrecto sin advertencia.
- Licencia no especificada: no se puede confirmar si el uso comercial está permitido; el modelo base Qwen3 suele usar Apache 2.0, pero el fine-tuning no declara licencia.
- Idiomas no confirmados: el DPO podría haber sesgado el modelo hacia el chino o el inglés, degradando otros idiomas.
- Contexto desconocido: no se indica si se preserva la ventana de contexto del Qwen3-4B original.
- Modelo con 0 descargas y 0 likes: sin validación comunitaria ni reportes de uso en producción.
- La model card menciona un ID de ejemplo distinto (`joaocarloscruz/...`) en los comandos de llama.cpp, lo que sugiere una plantilla copiada y no verificada.
- Uso responsable: no recomendado para aplicaciones públicas sin moderación adicional; adecuado solo para investigación y entornos controlados.

## Enlaces

- Hugging Face: https://huggingface.co/paopao653241/Qwen3-4B-China-Uncensored-DPO
- Unsloth (herramienta de entrenamiento): https://github.com/unslothai/unsloth
- llama.cpp (runtime para GGUF): https://github.com/ggml-org/llama.cpp
- Modelo base Qwen3-4B-Instruct: no disponible en la información proporcionada.
