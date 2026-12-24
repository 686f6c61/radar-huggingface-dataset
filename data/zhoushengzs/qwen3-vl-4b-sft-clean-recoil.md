# zhoushengzs/Qwen3-VL-4b-sft-clean-recoil

## Resumen
`zhoushengzs/Qwen3-VL-4b-sft-clean-recoil` es un checkpoint publicado por el usuario `zhoushengzs` en Hugging Face, derivado del modelo base `Qwen/Qwen3-VL-4B-Instruct` de Qwen (Alibaba). Según la model card, se trata de un actor RECOIL inicializado desde un checkpoint SFT de la serie "v6" en el paso 287, con checkpoint final en el paso 124. El modelo se distribuye en formato Transformers con safetensors en BF16, junto con el tokenizer y el processor, excluyendo el estado del optimizador de entrenamiento.

El modelo pertenece a la familia Qwen3-VL, centrada en tareas de visión-lenguaje, y recibe la etiqueta `visual-search` en el Hub, lo que sugiere un ajuste orientado a búsqueda visual o selección de resultados visuales. El número de parámetros en los metadatos del Hub es 4.437.815.808, lo que encaja con una variante de aproximadamente 4B parámetros con embeddings/head adicionales heredados de la base.

Es relevante como ejemplo de adaptación de un VLM de 4B mediante SFT y posterior ajuste tipo RECOIL (un esquema de entrenamiento con actor), publicado recientemente (diciembre de 2026) y sin datos de uso (0 descargas, 0 likes). La información pública es muy escasa: no se detallan licencia, idiomas ni benchmarks en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Qwen3-VL, configuracion `qwen3_vl` / `qwen3-vl`) |
| Parametros totales | 4.437.815.808 (metadatos del Hub) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en el repo (se publican pesos BF16; cuantizaciones GGUF/AWQ no indicadas) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Safetensors (BF16), tokenizer y processor en formato Transformers |

## Arquitectura y entrenamiento
La ficha declara como base `Qwen/Qwen3-VL-4B-Instruct`, por lo que el modelo hereda la arquitectura multimodales de la familia Qwen3-VL: un modelo de lenguaje Transformer acoplado a un encoder visual y a un connector que proyecta las representaciones visuales al espacio del modelo de lenguaje. Los metadatos del Hub indican la arquitectura `qwen3_vl` y el tag `qwen3-vl`, y el pipeline de inferencia no está declarado.

En cuanto al entrenamiento, la model card indica que es un actor RECOIL inicializado desde el checkpoint SFT "v6" en el paso 287, con checkpoint final en el paso 124. Esto implica al menos dos fases: un ajuste supervisado (SFT) previo y una fase posterior de optimización tipo RECOIL (entrenamiento con política/actor, típicamente en el contexto de entrenamiento por refuerzo). No se especifican el número de tokens, la composición del dataset, el uso de RLHF/DPO ni las métricas de recompensa en la información disponible. Tampoco se documentan innovaciones técnicas propias del autor (como decodificación especulativa o atención lineal) más allá de las de la base.

## Capacidades
- Generación de texto e instrucciones generales, heredadas de `Qwen/Qwen3-VL-4B-Instruct`.
- Comprensión de imágenes y razonamiento multimodal (visión-lenguaje), al ser un VLM de la familia Qwen3-VL.
- Etiqueta `visual-search` en el Hub, lo que sugiere capacidad de búsqueda o selección visual (no documentada en detalle).
- Razonamiento multi-paso y diálogo multiturno: no disponible (no se documenta explícitamente).
- Tool calling / function calling: no disponible (no se menciona en la model card).
- Soporte de agentes: no disponible.
- Capacidades multilingües: no disponible.
- Modo thinking u otras capacidades especiales: no disponible.

## Casos de uso
- Búsqueda visual en catálogos: el modelo puede recibir una imagen de consulta o de producto y ayudar a seleccionar o relacionar resultados, aprovechando la etiqueta `visual-search` y el ajuste posterior sobre la base instruct.
- Asistente multimodal para soporte: atención a consultas de usuarios que adjuntan imágenes (capturas, fotos de productos) y requieren respuestas textuales en un diálogo.
- Ajuste fino adicional de dominio: al publicarse tokenizer y processor junto a safetensors BF16 y excluir el estado del optimizador, es una base cómoda para un LoRA o un SFT posterior sobre datos propios de búsqueda visual.
- Investigación en aprendizaje por refuerzo: como actor inicializado en un esquema RECOIL, sirve para reproducir o continuar experimentos de RL sobre políticas VLM de 4B.
- Evaluación comparativa de checkpoints: útil como punto de control intermedio (paso 124) para comparar el efecto del SFT frente al ajuste RECOIL en tareas de selección visual.
- Prototipado rápido en entornos de investigación: el tamaño de ~4B permite pruebas locales con cuantización adicional realizada por el usuario, aunque el repo no ofrece versiones cuantizadas de serie.
- Etiquetado asistido de imágenes: generación de descripciones o etiquetas para datasets de búsqueda visual en pipelines internos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada en inferencia: al publicarse en BF16 con 4.437.815.808 parámetros, se requieren del orden de 8,9 GB solo para los pesos (el tamaño del repo es de 8,9 GB), más overhead de KV cache y del encoder visual; con cuantización a 8 bits o 4 bits realizada por el usuario (no incluida en el repo) podría reducirse aproximadamente por debajo de 5 GB y 3 GB respectivamente.
- GPU recomendadas: no hay recomendaciones oficiales en la información disponible; por tamaño, una GPU de 24 GB (como RTX 4090) permite cargar los pesos BF16 con margen limitado, mientras que A100/H100 (40-80 GB) son necesarias para inferencia en BF16 con lotes grandes o contexto extenso.
- GPU de consumo: es plausible ejecutarlo en GPUs de consumo de 16-24 GB en cuantizaciones personalizadas, aunque no está documentado ni verificado.
- Opciones de despliegue: el repo está en formato Transformers (safetensors BF16), por lo que se puede cargar con `transformers`; no se incluyen archivos GGUF, por lo que Ollama o llama.cpp requerirían conversión previa. No hay ficha ni configuración de vLLM/TGI publicada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `zhoushengzs/Qwen3-VL-4b-sft-clean-recoil` | 4.437.815.808 | No disponible | No disponible | No disponible | Hub, 0 descargas |
| `Qwen/Qwen3-VL-4B-Instruct` (base declarada) | ~4B (familia Qwen3-VL) | No disponible en la informacion aportada | No disponible en la informacion aportada | No disponible en la informacion aportada | Hub oficial |
| Otros checkpoints Qwen3-VL-4B ajustados | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa detallada con alternativas equivalentes no está disponible en la información proporcionada; el único punto de comparación claro es el modelo base `Qwen/Qwen3-VL-4B-Instruct` declarado en la model card.

## Limitaciones y advertencias
- Sesgos conocidos: no documentados; al ser un ajuste de una base Qwen, hereda los sesgos del modelo original, no evaluados aquí.
- Riesgo de alucinación: no medido ni documentado; los modelos VLM de 4B tienden a confabular detalles visuales finos, pero no hay datos específicos de este checkpoint.
- Limitaciones de contexto o idioma: no disponibles; la model card no indica ventana de contexto ni idiomas soportados.
- Restricciones de licencia: la licencia no está indicada en el Hub ni en la model card; el uso comercial debe consultarse con el autor y con los términos de la base `Qwen/Qwen3-VL-4B-Instruct` antes de desplegar.
- Advertencia de producción: es un checkpoint experimental de investigación (SFT + RECOIL, paso 124) publicado con 0 descargas y 0 likes, sin documentación de evaluación, sin pipeline declarado y sin versiones cuantizadas; no es apto para producción sin evaluación propia.
- Al tratarse de un checkpoint intermedio (paso 124) el autor no garantiza que sea el mejor de la serie ni que esté convergido.
- El estado del optimizador no se incluye, por lo que no se puede reanudar el entrenamiento exactamente desde el paso indicado sin los datos y el estado del autor.

## Enlaces
- Hugging Face: https://huggingface.co/zhoushengzs/Qwen3-VL-4b-sft-clean-recoil
- Modelo base declarado: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- No se han encontrado en la búsqueda web otros enlaces (papers, blogs, repos o demos) asociados a este checkpoint.
