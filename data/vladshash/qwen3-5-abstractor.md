# VladShash/Qwen3.5-abstractor

## Resumen

Qwen3.5-abstractor es un ajuste fino completo (full fine-tuning) del modelo multimodal Qwen/Qwen3.5-4B, publicado por el usuario VladShash en Hugging Face. El modelo está orientado a la tarea de image-text-to-text, es decir, generación de texto a partir de imágenes y texto, y se entrenó sobre un dataset denominado sft_abstractor mediante Llama-Factory.

El ajuste se realizó con 8 GPUs, 3 épocas completas, learning rate de 1e-5 y optimizador AdamW con betas (0.9, 0.999), lo que indica un entrenamiento supervisado de instrucciones (SFT) sobre el modelo base. El repositorio ocupa 10.4 GB y contiene 5.174.964.736 parámetros en formato safetensors, coherente con un modelo de aproximadamente 5B parámetros en precisión completa.

Su relevancia es limitada: se trata de un experimento de ajuste fino con 0 descargas y 0 likes en el momento de redactar esta ficha, sin model card completada (la mayoría de secciones indican "More information needed") y sin resultados de evaluación publicados. Es útil como referencia para quienes quieran reproducir un pipeline de SFT multimodal con Llama-Factory sobre Qwen3.5-4B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivada de Qwen3.5-4B; detalles internos no disponibles |
| Parametros totales | 5.174.964.736 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un modelo multimodal de la familia Qwen3.5 que acepta entradas de imagen y texto y produce texto. El ajuste es un full fine-tuning (etiqueta "full" en los tags), no un ajuste con adaptadores LoRA, lo que explica que el repositorio contenga los 5.174.964.736 parámetros completos en safetensors y ocupe 10.4 GB.

El entrenamiento se ejecutó con Llama-Factory en configuración multi-GPU (8 dispositivos), batch size total de entrenamiento de 8 y de evaluación de 64, learning rate de 1e-5, scheduler coseno con warmup del 5 % de los pasos, 3 épocas, semilla 42 y optimizador AdamW fused con betas (0.9, 0.999) y epsilon 1e-8. El dataset utilizado se denomina sft_abstractor, pero no se documenta su composición, número de tokens ni si hubo etapas de RLHF o DPO. Las versiones de framework indicadas son Transformers 5.24.1, PyTorch 2.9.0+cu130, Datasets 4.0.0 y Tokenizers 0.23.3. No se describe ninguna innovación técnica adicional (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Generación de texto condicionada por imagen y texto (pipeline image-text-to-text).
- Conversación multi-turno en formato conversacional (etiqueta "conversational").
- Compatibilidad con endpoints (etiqueta "endpoints_compatible").
- Capacidades de razonamiento, código, matemáticas o tool calling: no disponibles en la documentación proporcionada; heredadas potencialmente del modelo base Qwen3.5-4B, pero no verificadas para este ajuste.
- Soporte multilingüe: no disponible.
- Modo de razonamiento con etiquetas think: no disponible.

## Casos de uso

- Descripción automática de imágenes: el modelo recibe una imagen y genera un texto descriptivo; es el uso directo coherente con el pipeline image-text-to-text declarado.
- Resumen de documentos con contenido visual: extracción de texto de capturas, gráficos o diapositivas y generación de un resumen en texto, aprovechando la entrada multimodal.
- Etiquetado y anotación asistida de datasets de imagen: generación de descripciones o títulos para imágenes en pipelines de curación de datos.
- Prototipado de asistentes conversacionales con entrada visual: integración en una interfaz de chat que permite adjuntar imágenes y mantener conversación multi-turno.
- Extracción estructurada de información de imágenes: conversión de contenido visual (tablas, formularios, diagramas) a texto estructurado en tareas internas de extracción.
- Evaluación comparativa de ajustes finos: uso como referencia en experimentos de SFT multimodal con Llama-Factory para comparar hiperparámetros y datasets frente al modelo base.
- Generación de texto accesible: producción de descripciones alternativas para contenido visual en aplicaciones de accesibilidad.

## Benchmarks y rendimiento

El model-index de la model card declara una entrada "qwen35-abstractor" con la lista de resultados vacía. No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 10-11 GB solo para pesos (5.174.964.736 parámetros × 2 bytes), más overhead de activaciones y del procesador de visión; en la práctica se recomienda al menos 16-24 GB.
- En cuantización de 8 bits: alrededor de 5-6 GB de pesos; en 4 bits: alrededor de 3 GB, aunque no se publican cuantizaciones oficiales.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para inferencia en precisión completa; GPUs consumer de 16 GB podrían funcionar con cuantización, no verificado.
- Cabe en GPU consumer: sí, previsiblemente en RTX 4090 (24 GB) en bf16 y en GPUs de 16 GB con cuantización, aunque no hay datos oficiales.
- Opciones de despliegue: Transformers (librería declarada), endpoints compatibles; vLLM, llama.cpp, Ollama o TGI no están documentados para este modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.5-abstractor (este modelo) | 5.174.964.736 | no disponible | other | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen3.5-4B (modelo base) | ~4B (según denominación) | no disponible | no disponible | Hugging Face |
| Otros ajustes SFT multimodales de ~5B | no disponible | no disponible | variable | no disponible |

No se dispone de datos de rendimiento comparativo ni de especificaciones detalladas de alternativas en la información proporcionada.

## Limitaciones y advertencias

- La model card está incompleta: las secciones de descripción, usos previstos, limitaciones y datos de entrenamiento indican "More information needed".
- No hay resultados de benchmarks ni evaluación publicada, por lo que el rendimiento real del ajuste es desconocido.
- La licencia es "other" sin texto de licencia incluido en la información disponible; antes de un uso comercial es imprescindible consultar los términos del modelo base Qwen/Qwen3.5-4B y del repositorio.
- El dataset sft_abstractor no está documentado: se desconocen su composición, tamaño, idiomas y posibles sesgos.
- Al ser un ajuste fino sobre un dataset específico, existe riesgo de sobreajuste y de degradación de capacidades generales del modelo base; no hay datos que lo confirmen o descarten.
- Riesgo de alucinación inherente a los modelos generativos multimodales; no se documenta ninguna mitigación.
- Idiomas soportados no disponibles; no se garantiza un comportamiento correcto en castellano.
- El modelo tiene 0 descargas y 0 likes: no hay evidencia de uso en producción ni de validación por la comunidad.
- No se publican cuantizaciones ni formatos alternativos, lo que limita el despliegue en entornos con recursos reducidos.

## Enlaces

- Hugging Face: https://huggingface.co/VladShash/Qwen3.5-abstractor
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Llama-Factory (framework de entrenamiento citado en los tags): no se proporciona enlace en la información disponible.
