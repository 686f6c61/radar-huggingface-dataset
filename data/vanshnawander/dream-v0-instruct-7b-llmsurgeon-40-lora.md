# vanshnawander/Dream-v0-Instruct-7B-LLMSurgeon-40-LoRA

## Resumen

Dream-v0-Instruct-7B-LLMSurgeon-40-LoRA es un adaptador LoRA publicado por el usuario vanshnawander sobre el modelo podado Dream-v0-Instruct-7B-LLMSurgeon-40. Dream es una familia de modelos de difusión para generación de texto desarrollada originalmente por Dream-org, y en este caso el checkpoint parte de una versión Instruct de 7 000 millones de parámetros que ha sido sometida a poda estructural mediante la herramienta LLM Surgeon (método de pruning de capas y canales en transformers).

El adaptador se entrenó de forma secuencial sobre los splits de entrenamiento WikiText-2, C4 y Alpaca, y los factores LoRA se enmascararon para que las filas y columnas podadas permanecieran exactamente a cero, manteniendo la coherencia con el esquema de LoRA propio de LLM Surgeon. El adaptador final está fusionado en el checkpoint de LLM Surgeon, y los adaptadores intermedios y finales se conservan en el directorio `adapters/`, con los ajustes y revisiones fuente documentados en `finetune_manifest.json`.

La relevancia de esta ficha es acotada: se trata de un experimento de investigación reproducible (poda más ajuste LoRA secuencial sobre un modelo de difusión de texto), con 0 descargas y 0 likes en el momento de la consulta. No sustituye a un modelo Instruct completo y no dispone de datos publicados de benchmarks en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de difusión para texto (Dream), con poda estructural LLM Surgeon y adaptador LoRA |
| Parámetros totales | No disponible (el recuento de parámetros del repo no está verificado; no se infiere tamaño de pesos) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base es Dream-v0-Instruct-7B, un modelo de difusión para generación de texto (no autorregresivo token a token, sino por denoising iterativo sobre secuencias). Sobre ese checkpoint se aplicó poda con LLM Surgeon, una técnica que elimina filas/columnas de pesos y capas completas guiándose por la sensibilidad de la pérdida, y que incluye su propio esquema de LoRA enmascarado para que las posiciones podadas no se reactiven durante el ajuste.

El proceso de ajuste documentado consiste en un único adaptador entrenado de forma secuencial sobre tres conjuntos en orden: WikiText-2 → C4 → Alpaca. Los factores LoRA resultantes se enmascararon para mantener exactamente a cero las filas y columnas podadas, y el adaptador final se fusionó en el checkpoint de LLM Surgeon. Los adaptadores intermedios y finales se almacenan bajo `adapters/`; los hiperparámetros y revisiones fuente están en `finetune_manifest.json`. La carga se realiza con `transformers.AutoModel.from_pretrained(repo_id, trust_remote_code=True)`. El autor indica que la verificación de recarga y forward pasó correctamente, y que las puntuaciones de benchmark se publican por separado.

## Capacidades

- Generación de texto mediante difusión (denoising iterativo), heredada de la familia Dream.
- Ajuste de instrucciones en principio, al heredar de Dream-v0-Instruct y del paso de Alpaca en el entrenamiento secuencial.
- Capacidad de ejecución de la poda manteniendo coherencia estructural (filas/columnas podadas en cero).
- Soporte de carga con código remoto (`trust_remote_code=True`), necesario por el campo `custom_code`.
- Tool calling, agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Visión, audio, thinking mode y decodificación especulativa: no disponibles.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Reproducción de experimentos de poda: sirve para validar el pipeline de LLM Surgeon sobre un modelo de difusión de texto de 7B y comparar el impacto de diferentes ratios de pruning con y sin ajuste LoRA.
- Investigación en adaptación eficiente de parámetros: el adaptador enmascarado permite estudiar cómo se comporta LoRA cuando se congelan de forma estricta las posiciones podadas, frente a LoRA estándar.
- Experimentos de ajuste secuencial de dominio: el orden WikiText-2 → C4 → Alpaca permite analizar el olvido catastrófico y la transferencia entre corpus de lenguaje general y datos de instrucciones.
- Base para comparativas académicas de modelos de difusión para texto podados: útil como punto de partida para medir perplejidad y calidad de generación frente al Dream-v0-Instruct-7B original.
- Integración en pipelines de transformers con código remoto: los adaptadores intermedios en `adapters/` permiten reproducir cada etapa de entrenamiento de forma independiente.
- Estudio de la relación entre tamaño efectivo tras poda y calidad en tareas de instrucciones, usando Alpaca como sonda ligera.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que las puntuaciones de benchmark se publican por separado.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. El tamaño del repo es de 15,5 GB, lo que puede orientar sobre el almacenamiento en disco, pero no se debe inferir de ahí el tamaño de pesos ni la VRAM (el recuento de parámetros no está verificado).
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: carga mediante `transformers` con `trust_remote_code=True`; otras opciones (vLLM, llama.cpp, Ollama, TGI) no están documentadas para este checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dream-v0-Instruct-7B-LLMSurgeon-40-LoRA (este) | No disponible (recuento no verificado) | No disponible | No publicado | No disponible | HF, 0 descargas |
| Dream-v0-Instruct-7B (base original) | 7B (según nombre del modelo) | No disponible | No disponible en esta ficha | No disponible | HF |
| Dream-v0-Instruct-7B-LLMSurgeon-40 (modelo base de este adaptador) | No disponible | No disponible | No publicado | No disponible | HF |

No se dispone de datos suficientes para comparar con otras alternativas de la misma categoría (modelos de difusión para texto o modelos de 7B podados) más allá de las relaciones de derivación indicadas en los tags del repositorio.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar el uso comercial permitido.
- Idiomas soportados no disponibles: no se puede asumir cobertura multilingüe.
- Es un adaptador LoRA fusionado sobre un checkpoint podado; no debe tratarse como un modelo Instruct completo ni como un reemplazo directo del Dream base.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio y debe revisarse antes de usar en producción.
- Al ser un modelo de difusión para texto, los flujos de generación difieren de los autorregresivos habituales; las herramientas y pipelines estándar (vLLM, llama.cpp, etc.) pueden no soportarlo.
- Riesgo de alucinación y sesgos: no documentados específicamente, pero presentes como en cualquier modelo de lenguaje; la poda puede amplificarlos.
- No hay descargas ni likes registrados ni benchmarks publicados en esta ficha, por lo que la calidad es desconocida.
- El recuento de parámetros no está verificado; no se deben asumir tamaños de pesos ni requisitos de memoria a partir de los metadatos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vanshnawander/Dream-v0-Instruct-7B-LLMSurgeon-40-LoRA
- Modelo base: https://huggingface.co/vanshnawander/Dream-v0-Instruct-7B-LLMSurgeon-40
- Otros enlaces (paper de Dream, LLM Surgeon, etc.): no disponibles en la información proporcionada.
