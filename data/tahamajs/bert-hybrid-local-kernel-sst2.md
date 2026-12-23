# tahamajs/bert-hybrid-local-kernel-sst2

## Resumen

`bert-hybrid-local-kernel-sst2` es un checkpoint de clasificación de sentimiento en inglés derivado de `google-bert/bert-base-uncased`, publicado por el usuario `tahamajs` dentro del proyecto NeuralOps (Attention Zoo). Sustituye la atención softmax cuadrática de las 12 capas del transformer por el mecanismo `hybrid_local_kernel`, de complejidad subcuadrática, y se ha destilado con el protocolo de destilación de representaciones en caché de NeuralOps sobre la tarea SST-2 del benchmark GLUE.

El modelo alcanza un 80,85 % de accuracy en la partición de validación de SST-2 (872 muestras binarias), frente al 91,63 % del profesor `bert-base-uncased` original y al 51,03 % del estudiante antes de la destilación. La destilación se ejecutó en una RTX 3090 de 24 GB en 173 pasos y 53,2 segundos, con un pico de VRAM de 10.983 MB.

Su relevancia es fundamentalmente metodológica: demuestra que es posible sustituir la atención cuadrática por un kernel híbrido local en BERT y recuperar buena parte del rendimiento mediante destilación, publicando únicamente los pesos de atención y la cabeza de clasificación (~55 MB en FP16) en lugar del modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT-Base con atención `hybrid_local_kernel` (subcuadrática, O(N) u O(N log N)) en las 12 capas |
| Parametros totales | ~110 M (base BERT-Base); el repositorio solo almacena pesos de atención y cabeza de clasificación (~55 MB en FP16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de BERT-Base, típicamente 512 tokens, no especificado en la model card) |
| Tipos de cuantizacion | No disponible; los pesos se publican en FP16 |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`, FP16) con código remoto `modeling_neuralops_bert.py` |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased` (12 capas, ~110 M de parámetros) y reemplaza los bloques de atención softmax cuadrática por el mecanismo `hybrid_local_kernel` de la librería NeuralOps. Este mecanismo combina atención local con un kernel de complejidad subcuadrática, reduciendo el coste operativo de O(N²) a O(N) u O(N log N) según la configuración.

El entrenamiento sigue el Protocolo de Destilación de Representaciones en Caché de NeuralOps, con dos etapas: alineación de subespacio oculto (Stage 1) y destilación por KL de logits más entropía cruzada de la tarea (Stage 2). El profesor se ejecuta offline y sus representaciones se cachean, de modo que no ocupa VRAM durante el entrenamiento del estudiante. Se realizaron 173 pasos de optimización en una NVIDIA GeForce RTX 3090 (24 GB), con una duración total de 53,2 s, un throughput efectivo de 26.642,3 tokens/s y un pico de VRAM de 10.983 MB.

## Capacidades

- Clasificación binaria de sentimiento en inglés (tarea SST-2 de GLUE): salida 0 = negativo, 1 = positivo.
- Razonamiento sobre secuencias de texto cortas y medias propio de BERT-Base.
- No incluye generación de texto, tool calling, function calling ni capacidades de agente.
- No dispone de modo de razonamiento extendido (thinking mode), visión ni audio.
- Capacidad multilingüe limitada al inglés, al estar basado en `bert-base-uncased`.
- Integración con la API de NeuralOps (`load_pretrained_bert`, `load_surgeried_model`) y con `transformers` mediante `trust_remote_code=True`.

## Casos de uso

- Análisis de sentimiento en reseñas de producto: el modelo clasifica reseñas binarias en inglés con un 80,85 % de accuracy en SST-2, suficiente para monitorización de opiniones a gran escala donde no se requiere precisión máxima.
- Moderación de comentarios en foros y redes: filtrado rápido de mensajes negativos en inglés aprovechando la complejidad subcuadrática del kernel para lotes grandes de textos cortos.
- Investigación sobre atención subcuadrática: punto de partida reproducible para comparar mecanismos de atención eficiente frente a BERT-Base estándar en tareas GLUE.
- Destilación y ajuste fino con bajo presupuesto de VRAM: al publicar solo los pesos de atención (~55 MB), permite experimentar con el protocolo de destilación en caché en GPUs de consumo.
- Clasificación por lotes en pipelines de datos: integrable en flujos de etiquetado masivo de textos en inglés con despliegue en CPU o GPU modesta.
- Evaluación comparativa de kernels de atención: referencia para medir el impacto de `hybrid_local_kernel` frente a atención cuadrática en tareas de clasificación de secuencias.

## Benchmarks y rendimiento

Evaluación en la partición de validación de GLUE SST-2 (872 muestras binarias):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD | Modelo destilado | Delta |
|---|---|---|---|---|
| Accuracy SST-2 | 91,63 % | 51,03 % | 80,85 % | +29,82 % |
| Entropía cruzada de validación | 0,2428 | No calibrada | 0,4659 | Convergido |

Telemetría de destilación: 173 pasos, 53,2 s, 26.642,3 tokens/s, pico de VRAM 10.983 MB en RTX 3090 (24 GB).

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo completo reconstruido equivale a BERT-Base (~110 M de parámetros), aproximadamente 0,5 GB en FP32 y ~0,25 GB en FP16, más el overhead de activaciones.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; el entrenamiento reportado usó una RTX 3090 de 24 GB con pico de 10.983 MB.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4090 y similares; también en CPU para inferencia por lotes.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`, API de NeuralOps (`load_pretrained_bert`, `load_surgeried_model`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se han publicado datos de inferencia; solo se reporta throughput de entrenamiento (26.642,3 tokens/s en RTX 3090).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 accuracy | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-hybrid-local-kernel-sst2` | ~110 M (55 MB publicados) | No disponible | 80,85 % | MIT | Hugging Face |
| `google-bert/bert-base-uncased` (profesor) | ~110 M | 512 tokens | 91,63 % (referencia en la model card) | Apache 2.0 | Hugging Face |
| BERT-Base ajustado en SST-2 estándar | ~110 M | 512 tokens | ~92-93 % (referencia habitual) | Apache 2.0 | Hugging Face |

La comparativa se limita a variantes de BERT-Base porque la model card no ofrece datos frente a otros modelos de clasificación (RoBERTa, DeBERTa, DistilBERT).

## Limitaciones y advertencias

- La accuracy de 80,85 % está casi 11 puntos por debajo del profesor `bert-base-uncased` (91,63 %); no es adecuada para producción donde se exija precisión cercana al estado del arte.
- El estudiante pre-destilación tenía un 51,03 % de accuracy (prácticamente azar), lo que indica que la calidad depende críticamente del protocolo de destilación aplicado.
- Solo soporta inglés y una única tarea (clasificación binaria de sentimiento SST-2); no es un modelo de propósito general.
- Requiere `trust_remote_code=True` y la librería NeuralOps para cargar los pesos modulares de atención; la compatibilidad con versiones futuras de `transformers` no está garantizada.
- El repositorio no incluye los pesos completos de BERT-Base: la reconstrucción descarga `bert-base-uncased` por separado, lo que añade una dependencia externa.
- Riesgo de alucinación no aplica directamente por ser un clasificador, pero sí existe riesgo de clasificaciones erróneas en dominios alejados de SST-2 (reseñas de películas).
- Licencia MIT: permite uso comercial, pero el código remoto y la dependencia de NeuralOps deben revisarse antes de desplegar.
- No se han publicado evaluaciones de sesgo, robustez ni comportamiento fuera de dominio.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/bert-hybrid-local-kernel-sst2
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Modelo base: https://huggingface.co/bert-base-uncased
- Organización Hoosha AI: https://huggingface.co/Hooshaai
- GitHub Hoosha AI: https://github.com/Hooshaai
- Blog de investigación: https://hooshaai.substack.com
