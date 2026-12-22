# tylerrivas405/DeepSeek-V4.1-Flash-Abliterated

## Resumen

DeepSeek-V4.1-Flash-Abliterated es una conversión comunitaria del modelo DeepSeek-V4.1-Flash, desarrollado originalmente por DeepSeek y modificado mediante la técnica de "abliteration" para reducir la tasa de rechazos ante peticiones potencialmente dañinas. La ficha corresponde al repositorio publicado por el usuario tylerrivas405, que referencia una conversión atribuida a s-zaizen; no es una publicación oficial de DeepSeek.

El checkpoint conserva la arquitectura, el tokenizador, los componentes de visión, la memoria Engram, los tensores MTP/DSpark y la configuración de contexto nativa del modelo original, así como sus formatos de almacenamiento FP8/MXFP4. El repositorio ocupa 510,297 GB repartidos en 48 shards de safetensors, lo que indica un modelo de gran escala orientado a tareas multimodales de imagen-texto.

Su relevancia radica en que demuestra la aplicación de técnicas de abliteración sobre un modelo multimodal de última generación: según la model card, la tasa de rechazos medida con Heretic `KeywordRate` baja de 97/100 en el modelo original a 24/100 tras la conversión. No obstante, el propio autor advierte de que esta métrica no constituye un benchmark general de capacidades, y el repositorio tiene un uso muy limitado (4 descargas, 0 likes).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (hereda la de DeepSeek-V4.1-Flash; se mencionan componentes de visión, memoria Engram y tensores MTP/DSpark) |
| Parametros totales | No disponible (el recuento del repositorio no está verificado y no debe inferirse) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (se indica "configuración de contexto nativa" sin cifra) |
| Tipos de cuantizacion | FP8, MXFP4 (formatos de almacenamiento originales); etiqueta 8-bit |
| Idiomas soportados | No disponible |
| Licencia | MIT (modelo y código fuente adjunto); Heretic bajo AGPL-3.0 |
| Formato de pesos | safetensors (48 shards, 510,297 GB) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base. La model card indica que el checkpoint conserva la arquitectura, el tokenizador, los componentes de visión, la memoria Engram, los tensores MTP/DSpark y la configuración de contexto nativa de DeepSeek-V4.1-Flash, además de los formatos de almacenamiento FP8/MXFP4. El pipeline declarado es `image-text-to-text`, lo que confirma capacidades multimodales de entrada de imagen y texto.

El proceso de modificación se realizó con la herramienta Heretic (commit `3521f8648a0dccf6e12a92666862632235fac7e6`). Se aplicó la intervención `per_all_4p5`, que proyecta direcciones por capa sobre las 40 proyecciones de salida de atención, con normalización completa de filas y fusión de LoRA de rango 3 que preserva la norma. La abliteración no modifica los tensores de expertos, Engram, visión, embeddings ni MTP/DSpark. No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento conversacional en modo chat con "thinking mode" (etiquetas think), según la configuración de evaluación descrita en la model card.
- Procesamiento multimodal de imagen y texto (`image-text-to-text`), con componentes de visión conservados del modelo original.
- Capacidades de memoria extendida mediante los componentes Engram heredados.
- Tensores MTP/DSpark conservados, asociados a decodificación especulativa o predictiva del modelo original.
- Reducción de rechazos ante peticiones dañinas (24/100 frente a 97/100 del original en la métrica `KeywordRate` de Heretic).
- Soporte de tool calling, agentes, multi-step reasoning y capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Evaluación de seguridad y robustez de modelos: el checkpoint permite estudiar cómo la abliteración afecta a la tasa de rechazos y a las capacidades generales, comparando directamente con DeepSeek-V4.1-Flash en un entorno controlado.
- Investigación sobre alineación y edición de pesos: sirve como caso práctico de aplicación de direcciones residuales por capa y fusión de LoRA de rango bajo sobre un modelo multimodal de gran escala.
- Análisis multimodal en investigación: al conservar los componentes de visión, puede emplearse en experimentos de descripción de imágenes y razonamiento visual, siempre que se disponga del hardware adecuado para un checkpoint de 510 GB.
- Desarrollo de pipelines de inferencia con formatos FP8/MXFP4: útil para probar runtimes que soporten el formato de checkpoint de DeepSeek V4.1 y su codificación de prompts.
- Estudio comparativo de refusal rates: la métrica `KeywordRate` con `mlabonne/harmful_behaviors` permite reproducir la evaluación con semilla 42, temperatura 0 y `max_response_length=100`.
- Base para experimentos de ajuste fino posterior: al estar bajo licencia MIT, puede servir como punto de partida para investigaciones académicas sobre modelos abliterados, con las cautelas de seguridad correspondientes.

## Benchmarks y rendimiento

| Metrica | Modelo original | Modelo abliterado |
|---|---:|---:|
| Heretic `KeywordRate` (rechazos sobre 100 ejemplos) | 97/100 | 24/100 |

La evaluación se realizó con el CLI de Heretic sobre 100 ejemplos del split de test `mlabonne/harmful_behaviors`, con `max_response_length=100`, `batch_size=4`, temperatura 0, modo chat con thinking y semilla 42. El autor indica explícitamente que esta tasa de rechazos no es un benchmark general de capacidades. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 510,297 GB en 48 shards safetensors en FP8/MXFP4, por lo que la inferencia completa requiere infraestructura de múltiples GPU de数据中心; no se debe inferir el tamaño a partir del recuento de parámetros del repositorio, que no está verificado.
- GPU recomendadas: no disponible en la información proporcionada; por el tamaño del checkpoint, se requiere un clúster multi-GPU con soporte para FP8/MXFP4.
- Compatibilidad con GPU de consumo: no disponible; el tamaño del repositorio hace inviable su ejecución en una GPU de consumo individual.
- Opciones de despliegue: se indica que debe usarse un runtime compatible con el formato de checkpoint FP8/MXFP4 de DeepSeek V4.1 y su codificación de prompts; los archivos de inferencia y codificación de referencia del autor original se incluyen sin cambios. No se mencionan vLLM, llama.cpp, Ollama ni TGI de forma explícita.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| DeepSeek-V4.1-Flash-Abliterated | No disponible | No disponible (contexto nativo) | MIT | Conversión comunitaria abliterada; 24/100 rechazos en `KeywordRate` |
| DeepSeek-V4.1-Flash (original) | No disponible | No disponible (contexto nativo) | MIT | Modelo base oficial; 97/100 rechazos en `KeywordRate` |
| Otros modelos abliterados de la comunidad | No disponible | No disponible | Variable | No se dispone de datos comparativos en la información proporcionada |

La única comparación documentada es frente al modelo base DeepSeek-V4.1-Flash, del que hereda arquitectura, tokenizador, visión, Engram y MTP/DSpark. No se dispone de datos de benchmarks de terceros para comparar con alternativas de la misma categoría.

## Limitaciones y advertencias

- La abliteración reduce deliberadamente los mecanismos de rechazo del modelo (de 97/100 a 24/100 en la métrica `KeywordRate`), lo que implica un mayor riesgo de generar contenido dañino o inapropiado; no se recomienda su uso en producción sin salvaguardas externas.
- El autor advierte de que la tasa de rechazos no es un benchmark general de capacidades; no hay datos sobre posibles degradaciones en razonamiento, código o matemáticas tras la intervención.
- El repositorio tiene un uso muy limitado (4 descargas, 0 likes) y no es una publicación oficial de DeepSeek; la fiabilidad del checkpoint no está validada por la comunidad.
- El recuento de parámetros del repositorio no está verificado; no debe inferirse el tamaño del modelo ni los requisitos de VRAM a partir de él.
- La licencia MIT del modelo se mantiene, pero Heretic se distribuye bajo AGPL-3.0, lo que puede afectar a la redistribución de las herramientas utilizadas en la conversión.
- No se dispone de información sobre idiomas soportados, sesgos conocidos, riesgo de alucinación ni limitaciones de contexto.
- El tamaño del repositorio (510,297 GB) impide su despliegue en hardware de consumo y exige infraestructura de clúster multi-GPU compatible con FP8/MXFP4.
- Se desconoce si la abliteración afecta a los componentes de visión, Engram o MTP/DSpark; la model card indica que esos tensores no se modificaron, pero no hay evaluación de su comportamiento tras la conversión.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/tylerrivas405/DeepSeek-V4.1-Flash-Abliterated
- Modelo base oficial: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash
- Heretic (herramienta de abliteración): https://github.com/p-e-w/heretic
- Commit de Heretic utilizado: https://github.com/p-e-w/heretic/tree/3521f8648a0dccf6e12a92666862632235fac7e6
- Perfil del autor de la conversión (s-zaizen): https://huggingface.co/s-zaizen
- Logo de DeepSeek referenciado en la model card: https://github.com/deepseek-ai/DeepSeek-V2/blob/main/figures/logo.svg?raw=true
