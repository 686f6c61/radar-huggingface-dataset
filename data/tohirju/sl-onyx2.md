# Tohirju/sl-onyx2

## Resumen

Tohirju/sl-onyx2 es un modelo de lenguaje publicado en Hugging Face por el usuario Tohirju, con un total de 8.953.803.264 parámetros según los metadatos del Hub (aproximadamente 9 mil millones). El tag de arquitectura `qwen3_5_text` indica que se trata de un modelo derivado o afinado de la familia Qwen 3.5 en su variante de texto, aunque no se dispone de documentación oficial que confirme la base exacta ni el proceso de entrenamiento. El repositorio ocupa 17,9 GB en formato safetensors.

El modelo está distribuido bajo una licencia genérica "other" y con acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de poder descargar los pesos. No se han publicado resultados de benchmarks, idiomas soportados ni datos sobre el dataset de entrenamiento en la información disponible, y el repositorio no registra descargas ni interacciones, lo que sugiere una publicación reciente o de baja difusión.

Por su tamaño y su linaje arquitectónico, el modelo se sitúa en la categoría de modelos de ~9B parámetros aptos para despliegue en una sola GPU de gama alta o en configuraciones cuantizadas sobre hardware de consumo. La ausencia de documentación técnica y de métricas publicadas limita seriamente su evaluación objetiva, por lo que cualquier adopción en producción debería ir precedida de una validación propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (tag `qwen3_5_text`, derivado de la familia Qwen 3.5) |
| Parametros totales | 8.953.803.264 (~8,95 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en el repositorio (solo pesos safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | no disponible |
| Licencia | other (acceso restringido, requiere aceptar condiciones) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El tag `qwen3_5_text` sugiere una arquitectura transformer decoder-only heredada de Qwen 3.5 en su variante exclusivamente textual, sin módulo de visión. Con ~8,95 B de parámetros, el modelo encaja en el rango de modelos densos de tamaño medio-alto, aunque no se especifica si emplea atención completa, atención lineal o alguna variante híbrida. Tampoco se detalla la configuración de capas, cabezas de atención, dimensión oculta ni el vocabulario.

No hay información publicada sobre el número de tokens de entrenamiento, la composición del dataset, la existencia de fases de RLHF, DPO o ajuste supervisado, ni sobre innovaciones técnicas como decodificación especulativa o modos de razonamiento extendido. El nombre "sl-onyx2" no aporta pistas documentadas sobre el propósito del ajuste, y el autor no incluye model card con detalles de entrenamiento en la información disponible.

## Capacidades

- Generación de texto autoregresiva, asumiendo el comportamiento estándar de la familia Qwen 3.5.
- Razonamiento y respuesta a instrucciones: no confirmado por documentación del autor.
- Generación de código: no confirmado.
- Razonamiento matemático: no confirmado.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (no se declaran idiomas).
- Capacidades especiales (modo thinking, visión, audio): no disponible; el tag `_text` descarta visión.
- Etiquetas think: no se documenta su uso en este repositorio concreto.

## Casos de uso

- Evaluación comparativa interna: dado que no hay benchmarks publicados, un uso razonable inicial es medir el modelo frente a la base Qwen 3.5 en tareas propias (resumen, clasificación, extracción) para determinar si el ajuste aporta valor.
- Prototipado de asistentes conversacionales: con ~9 B de parámetros puede ejecutarse en una GPU única y servir como base para pruebas de diálogo multi-turno, siempre validando el comportamiento real del modelo.
- Generación de texto asistida en dominios verticales: si el ajuste "sl-onyx2" estuviera orientado a un dominio concreto, podría emplearse para redacción especializada, aunque esto requiere verificación empírica.
- Investigación sobre ajuste fino: útil como caso de estudio de modelos derivados de Qwen 3.5 con licencia "other" y acceso gated, para analizar prácticas de publicación y licenciamiento.
- Despliegue en entornos con hardware limitado: al ser un modelo denso de ~9 B, cabe en GPUs de 24 GB en precisión reducida, lo que permite experimentación local con llama.cpp o vLLM si se generan cuantizaciones propias.
- Base para fine-tuning adicional: el tamaño y el formato safetensors facilitan reentrenamiento con LoRA o QLoRA sobre datasets propios, sujeto a los términos de la licencia "other".

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: en torno a 18 GB solo para pesos, más overhead de KV cache; requiere GPU de 24 GB o superior (RTX 3090/4090, A10G, L4, A100 40 GB).
- VRAM estimada en cuantización de 8 bits: ~9-10 GB de pesos, viable en RTX 4080/4090 con margen para contexto moderado.
- VRAM estimada en cuantización de 4 bits: ~5-6 GB de pesos, cabe en GPUs de consumo de 8-12 GB (RTX 3060 12 GB, RTX 4060 Ti 16 GB), con contexto limitado.
- GPU recomendadas para producción: A100 40/80 GB, H100, L40S para FP16 con contexto largo; RTX 4090 para prototipos.
- Opciones de despliegue: vLLM, TGI y SGLang para serving con safetensors; llama.cpp/Ollama requieren convertir los pesos a GGUF, ya que el repositorio no incluye cuantizaciones.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Tohirju/sl-onyx2 | ~8,95 B | no disponible | other (gated) | Hugging Face, acceso restringido | Sin benchmarks ni model card detallada |
| Qwen 2.5 7B Instruct | ~7,6 B | 32.768 tokens (configuración típica) | Apache 2.0 (variantes) | Hugging Face, abierto | Base probable de la familia; benchmarks públicos |
| Llama 3.1 8B Instruct | ~8 B | 128.000 tokens | Llama 3.1 Community License | Hugging Face, abierto | Referencia de código abierto con contexto largo |
| Mistral 7B Instruct v0.3 | ~7,2 B | 32.768 tokens | Apache 2.0 | Hugging Face, abierto | Alternativa densa de tamaño similar |

La comparación es aproximada: para sl-onyx2 no se dispone de contexto, licencia clara ni métricas, lo que impide una comparación rigurosa frente a estos modelos.

## Limitaciones y advertencias

- Ausencia total de model card técnica: no hay información sobre datos de entrenamiento, idiomas, contexto ni evaluación, lo que impide estimar sesgos y capacidades reales.
- Riesgo elevado de alucinación no caracterizada: sin benchmarks ni evaluaciones publicadas, no es posible acotar la fiabilidad factual.
- Licencia "other" con acceso gated: los términos comerciales no están estandarizados; es imprescindible revisar las condiciones aceptadas antes de cualquier uso en producción.
- Idiomas no declarados: no se puede asumir un rendimiento multilingüe correcto sin pruebas propias.
- Longitud de contexto desconocida: planificar el despliegue con un contexto conservador hasta verificarlo en la configuración del modelo.
- Repositorio sin descargas ni likes y sin pipeline declarado: indica falta de validación por parte de la comunidad; tratar como modelo experimental.
- Formato único safetensors: no hay GGUF, AWQ ni GPTQ publicados, por lo que la cuantización corre a cargo del usuario.
- Posible deriva respecto a la base Qwen 3.5: el ajuste "sl-onyx2" podría degradar capacidades originales; conviene comparar contra la base antes de adoptarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tohirju/sl-onyx2
- Perfil del autor: https://huggingface.co/Tohirju
- Documentación de la familia Qwen (referencia arquitectónica): https://huggingface.co/Qwen
- Repositorio oficial de Qwen: https://github.com/QwenLM/Qwen
