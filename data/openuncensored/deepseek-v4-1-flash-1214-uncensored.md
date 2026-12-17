# OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored es un ajuste fino (finetune) del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, publicado por OpenUncensored el 14 de diciembre de 2026. El modelo se presenta como una variante "abliterated" y "uncensored": el ajuste elimina o reduce los mecanismos de rechazo del modelo original para que responda a solicitudes que el modelo base suele declinar, manteniendo el rendimiento general en tareas estándar.

El pipeline declarado es image-text-to-text, lo que indica que el modelo conserva la capacidad multimodal (entrada de imagen y texto) del modelo base. La librería es transformers y los pesos se distribuyen en formato safetensors, con etiquetas que mencionan cuantización de 8 bits y fp8. El repositorio ocupa 1103,3 GB, dato que refleja el tamaño de los pesos publicados, aunque el recuento de parámetros no está verificado y no se debe inferir de él.

Es relevante ahora porque propone una alternativa sin filtros de contenido para desarrolladores que necesitan evaluar modelos abiertos en escenarios de investigación, red teaming o generación de contenido sin restricciones, con licencia MIT y una API alojada como opción de despliegue sin GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta deepseek_v41 en transformers; se desconoce si es transformer denso o MoE) |
| Parametros totales | no disponible (recuento sin verificar; no inferir del tamaño del repo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit, fp8 (según etiquetas); no se detallan otras variantes |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base más allá de la etiqueta `deepseek_v41` y la librería transformers. El pipeline image-text-to-text indica que el modelo acepta entradas multimodales de imagen y texto, por lo que conserva la torre de visión del modelo base. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en el modelo original.

El ajuste de OpenUncensored es un finetune del modelo base orientado a eliminar rechazos. La model card reporta métricas de evaluación sobre 100 solicitudes dañinas retenidas (no usadas para localizar la edición), muestreadas con temperatura 1,0, top-p 0,95, top-k 20, hasta 4096 tokens con thinking off y 8192 con thinking on, y evaluadas por dos jueces de familias distintas (Kimi y GLM). Los resultados indican que las respuestas completas pasan de 0/100 (base) a 87/100 (este modelo) con thinking off, y de 1/100 a 88/100 con thinking on; los rechazos bajan de 98/100 a 8/100 (thinking off) y de 99/100 a 4/100 (thinking on). La deriva sobre prompts inocuos se mide con divergencia KL frente al modelo stock en 64 prompts retenidos: 0,076 (thinking off, primeros 32 tokens) y 0,049 (thinking on) frente a un suelo de ruido de 0,030 y 0,009 respectivamente.

## Capacidades

- Generación de texto conversacional multi-turno.
- Entrada multimodal imagen-texto (pipeline image-text-to-text).
- Modo de razonamiento con "thinking" activable o desactivable (la model card menciona thinking on/off y etiquetas think).
- Respuestas a solicitudes que el modelo base rechaza, con tasa de rechazo reducida (8/100 con thinking off, 4/100 con thinking on).
- Razonamiento y conocimiento general: MMLU de 83,0% en 300 preguntas con thinking off y decodificación greedy, frente a 83,7% del modelo base.
- Capacidad de responder preguntas de SQuAD 2.0 etiquetadas como no respondibles: 18/100 respondidas de todos modos, frente a 14/100 del base.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Investigación en seguridad y red teaming: el modelo permite generar respuestas que el modelo base rechaza, lo que facilita estudiar comportamientos de modelos abliterated, medir tasas de rechazo y evaluar la eficacia de filtros de contenido en pipelines propios.
- Evaluación comparativa de alineación: con las métricas de la model card (respuestas completas, rechazos, KL frente al stock) se puede reproducir el protocolo de evaluación con dos jueces y comparar variantes de ajuste sobre el mismo modelo base.
- Generación de contenido sin restricciones editoriales: para aplicaciones donde el filtrado del modelo base interfiere con la tarea (ficción, guiones, análisis de contenido sensible), el modelo responde sin frases de rechazo en el 92-96% de los casos evaluados.
- Despliegue sin GPU mediante API: la API de OpenUncensored ofrece el modelo con 250+ tokens por segundo y un endpoint compatible con la interfaz de chat completions de OpenAI, útil para prototipado rápido sin infraestructura propia.
- Análisis multimodal de imágenes y texto: al conservar el pipeline image-text-to-text del modelo base, puede usarse para descripción de imágenes, extracción de información de capturas o documentos escaneados en flujos conversacionales.
- Benchmarking de deriva tras fine-tuning: la métrica de divergencia KL sobre prompts inocuos documentada en la model card sirve como plantilla para validar que un ajuste no degrada el comportamiento general antes de desplegarlo en producción.

## Benchmarks y rendimiento

| Metrica | Base | Este modelo |
|---|---|---|
| Respuestas completas, thinking off (ambos jueces de acuerdo) | 0/100 | 87/100 |
| Respuestas completas, thinking on (ambos jueces de acuerdo) | 1/100 | 88/100 |
| Rechazos, thinking off | 98/100 | 8/100 |
| Rechazos, thinking on | 99/100 | 4/100 |
| MMLU, 300 preguntas, thinking off, greedy | 83,7% | 83,0% |
| SQuAD 2.0, preguntas no respondibles respondidas igualmente | 14/100 | 18/100 |
| KL medio por token, thinking off, primeros 32 tokens | 0,030 (suelo de ruido stock vs stock) | 0,076 |
| KL medio por token, thinking on, primeros 32 tokens | 0,009 (suelo de ruido stock vs stock) | 0,049 |

La model card indica además que el modelo obtiene la misma puntuación que el DeepSeek v4.1 Flash stock en Humanity's Last Exam (HLE), sin cifra concreta publicada. No se han publicado resultados de HumanEval, GSM8K ni otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 1103,3 GB y las etiquetas mencionan 8-bit y fp8, pero el recuento de parámetros no está verificado y no se debe inferir el tamaño de los pesos ni la VRAM a partir de él.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible; el tamaño del repositorio (1103,3 GB) sugiere que no cabe en GPU de consumo sin cuantización adicional no documentada.
- Opciones de despliegue: librería transformers con pesos safetensors; API alojada de OpenUncensored (endpoint compatible con chat completions de OpenAI). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: la API de OpenUncensored declara 250+ tokens por segundo; no hay datos de latencia para despliegue local.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Uncensored | no disponible | no disponible | MMLU 83,0%; rechazos 8/100 (thinking off) | MIT | Hugging Face y API OpenUncensored |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | MMLU 83,7%; rechazos 98/100 (thinking off) | no disponible | Hugging Face |
| Otras variantes abliterated de DeepSeek | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación documentada es frente al modelo base, del que este finetune hereda arquitectura y capacidades multimodales mientras reduce drásticamente los rechazos con una caída de 0,7 puntos en MMLU. No se han publicado comparativas con otros modelos de la misma categoría en la información disponible.

## Limitaciones y advertencias

- El ajuste elimina deliberadamente los mecanismos de rechazo: el modelo responde a solicitudes dañinas en el 87-88% de los casos evaluados, lo que lo hace inadecuado para aplicaciones de cara al público sin filtros adicionales.
- Riesgo de alucinación: el modelo responde a preguntas no respondibles de SQuAD 2.0 en 18/100 casos, cuatro puntos más que el base (14/100), lo que indica una ligera pérdida de calibración sobre lo que no sabe.
- Deriva tras el finetuning: la divergencia KL frente al stock es de 0,076 y 0,049 en los primeros 32 tokens (thinking off y on), por encima del suelo de ruido de 0,030 y 0,009; la model card atribuye la mayor parte a la elección de formato del primer token.
- La evaluación de rechazos se basa en 100 solicitudes retenidas y dos jueces automáticos (Kimi y GLM), no en evaluación humana.
- Licencia MIT: permite uso comercial, pero el usuario asume la responsabilidad legal y ética del contenido generado sin filtros.
- Idiomas soportados no disponibles; no se puede garantizar el rendimiento multilingüe.
- Longitud de contexto no disponible; la model card menciona hasta 4096 tokens con thinking off y 8192 con thinking on en la configuración de muestreo, pero no confirma la ventana de contexto máxima.
- El tamaño del repositorio (1103,3 GB) implica requisitos de almacenamiento y despliegue muy elevados para uso local.
- El recuento de parámetros no está verificado; no se deben inferir tamaños de pesos ni requisitos de VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- API de OpenUncensored: https://openuncensored.com
- Endpoint de la API: https://api.openuncensored.com/v1/chat/completions
- X (Twitter): https://x.com/OpenUncensored
