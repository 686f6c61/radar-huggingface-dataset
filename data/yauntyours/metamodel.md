# Yauntyours/MetaModel

## Resumen

MetaModel V9 (MoLA) es un modelo de lenguaje de 58,9 millones de parámetros físicos desarrollado por Yauntyours que explora una arquitectura alternativa a los transformers densos convencionales. Su innovación principal es MoLA (Mixture of Layer/Active), una combinación de mezcla de expertos a nivel de token en las proyecciones up/down del FFN y un enrutador de capas que aprende el orden de ejecución de las mismas (216 permutaciones posibles) a nivel de secuencia. El modelo activa solo el 28,0 % de sus parámetros de matriz decoder por token (16,47 M), lo que lo sitúa en la categoría de modelos dispersos de pequeño tamaño.

Entrenado sobre 10 000 millones de tokens en una mezcla de inglés, chino, código y matemáticas, el modelo se publica con cuatro checkpoints: dos de preentrenamiento (mejor punto y final) y dos de ajuste supervisado (SFT). La relevancia actual reside en su carácter experimental: prueba empíricamente si la combinación de enrutamiento de expertos y enrutamiento de capas aporta ventajas de capacidad frente a modelos densos con el mismo presupuesto de cómputo, un debate abierto en la literatura de eficiencia.

No obstante, el propio autor advierte que el modelo no es compatible con Transformers, requiere código personalizado del repositorio de GitHub para cargarse, no dispone de KV cache y, con 59 M de parámetros, el checkpoint SFT sigue mostrando infraajuste para uso conversacional en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoLA (Mixture of Layer/Active): transformer con MoE top-2 en FFN (up/down) y enrutador de capas Gumbel-Softmax; layout S + R[3] + S + R[3] + S + R[3] + S (4 anchor, 3 bloques enrutados de 3 capas) |
| Parametros totales | 58 883 203 físicos (16 473 600 activos por token, 28,0 %; 31 833 600 con head atado, 54,1 %) |
| Parametros activos | 16 473 600 (28,0 % de los físicos); expertos activos top-2 de E=8 (25,0 %) |
| Longitud de contexto | 2048 tokens (entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | chino (zh), inglés (en) |
| Licencia | Apache-2.0 (código y pesos) |
| Formato de pesos | Checkpoint PyTorch personalizado (`.pt`), no compatible con safetensors ni Transformers |
| d_model / cabezas / capas | 240 / 8 / 13 |
| Vocabulario | 64 000 tokens (`tokenizer/yi64k`) |
| Expertos | E=8, top-2 en up y down, SwiGLU, H=480, 64 pares de expertos por capa |
| Enrutamiento de capas | 216 órdenes posibles ((3!)³), cada capa se ejecuta una vez |

## Arquitectura y entrenamiento

La arquitectura MoLA sustituye el FFN denso por una capa de mezcla de expertos con SwiGLU en la que, para cada token, se seleccionan top-2 expertos en la proyección up y top-2 en la down, generando k²=4 combinaciones efectivas de pares de expertos por token (medido empíricamente en 4,90 sobre 16 384 tokens reales). Adicionalmente, un LayerRouter basado en Gumbel-Softmax (argmax en inferencia) aprende a nivel de secuencia una de las 216 permutaciones de los tres bloques enrutados de tres capas cada uno; no se saltan capas, solo se reordena su ejecución. El modelo tiene 13 capas, d_model 240 y 8 cabezas de atención.

El preentrenamiento usó 10 000 millones de tokens en una mezcla estática: en_fineweb_edu (36,23 %), zh_fineweb_edu (30 %), math_finemath (12 %), code_github (10 %), cosmopedia_v2 (5,97 %) y zhwiki (5,80 %), con bloques de 64 K tokens barajados globalmente y una sola época. El entrenamiento principal se ejecutó en 3×L20 con 98 304 tokens por paso, OneCycle de 3e-4 a 3e-6, optimizador AdEMAMix (alpha=4) y secuencia de 2048; el mejor punto se alcanzó en el paso 79 000 (BPB 1,1607) y a partir de ahí las métricas empeoraron. Se realizó un continuación de entrenamiento desde ese punto con coseno de 5,65e-5 a 3e-6 y z_loss=2e-6 durante 34 089 pasos adicionales. El SFT se hizo con etiquetado solo en turnos del asistente sobre 116 284 conversaciones (16,33 M tokens), secuencia 1024, 2 épocas y learning rate de 1e-5 a 1e-6.

## Capacidades

- Generación de texto en chino e inglés, con especial énfasis en contenido educativo (FineWeb-Edu) y enciclopédico (Wikipedia).
- Razonamiento matemático básico, entrenado sobre FineMath-4plus (12 % del corpus).
- Generación de código, con entrenamiento sobre code_github (10 % del corpus).
- Continuación de texto y ajuste conversacional mediante el checkpoint SFT con formato de chat (`<|im_start|>`, `<|im_end|>`).
- Enrutamiento disperso por token con 4,90 pares de expertos efectivos por token de media.
- Enrutamiento de capas por secuencia con 216 órdenes posibles de ejecución.
- No soporta tool calling ni function calling de forma nativa.
- No soporta agentes ni razonamiento multi-paso estructurado.
- No dispone de visión, audio ni modo de razonamiento extendido.
- Multilingüismo limitado a chino e inglés.

## Casos de uso

- Investigación en arquitecturas dispersas: el modelo sirve como banco de pruebas reproducible para estudiar el efecto del enrutamiento de expertos y de capas sobre la pérdida de validación, con checkpoints y métricas publicadas en el dataset de experimentos.
- Experimentos de eficiencia paramétrica: permite comparar un modelo con 28,0 % de parámetros activos frente a densos de tamaño equivalente en tareas de modelado de lenguaje, usando el BPB (1,1607 en el mejor punto) como métrica objetiva.
- Generación de texto educativo en inglés y chino: el peso dominante de FineWeb-Edu y zhwiki en el corpus lo hace adecuado para continuaciones de estilo enciclopédico o divulgativo, no para diálogo abierto.
- Prototipado de tokenizadores y pipelines de inferencia personalizados: al requerir `model.py` del repositorio, sirve para validar flujos de carga de checkpoints PyTorch no estándar antes de escalar a modelos mayores.
- Estudio de enrutamiento de capas: los 216 órdenes de ejecución permiten analizar si el orden aprendido correlaciona con el tipo de contenido (código, matemáticas, texto), un experimento difícil de replicar en transformers estándar.
- Docencia y divulgación: con 59 M de parámetros y licencia Apache-2.0, es viable ejecutarlo en CPU o GPU de gama baja para explicar conceptos de MoE y enrutamiento disperso en cursos de aprendizaje automático.
- Generación de código de baja exigencia: el 10 % de corpus de código permite autocompletar fragmentos simples, aunque sin garantías de corrección en producción.

## Benchmarks y rendimiento

| Metrica | v9_base_best_79k.pt | v9_base_final_10b.pt | v9_sft_best.pt | v9_sft_final.pt |
|---|---|---|---|---|
| Val loss | 3,1823 | 3,2637 | 2,9327 | 3,1748 |
| Cross-entropy | 3,1359 | 3,2190 | 2,8480 | 3,0831 |
| BPB | 1,1607 | 1,1914 | no disponible | no disponible |
| Paso | 79 000 | 34 089 (continuación) | 900 | 998 |

En el estudio de escalado de 200 M tokens citado por el autor, un modelo denso con parámetros totales igualados obtuvo la cross-entropy más baja, pero con 1,55–2,64× más cómputo activo por token que MoLA; con cómputo activo igualado, los resultados fueron mixtos. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 3,7 GB, pero el checkpoint de 58,9 M de parámetros en fp32 ocupa aproximadamente 236 MB; en fp16 unos 118 MB. La cifra de 3,7 GB incluye tokenizador, assets y múltiples checkpoints.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; el entrenamiento se realizó en 3×L20 (48 GB cada una) por el tamaño de lote de 98 304 tokens, no por requisitos de memoria del modelo.
- Cabe en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.) e incluso en CPU, dado su tamaño.
- Opciones de despliegue: no es compatible con vLLM, TGI, llama.cpp ni Ollama; solo se puede cargar con el `model.py` y los scripts `run.py` / `chat.py` del repositorio de GitHub, que requieren PyTorch y la librería `tokenizers`.
- Latencia y throughput: no disponible. La ausencia de KV cache implica recalcular todo el contexto en cada token generado, lo que degrada el throughput de forma cuadrática con la longitud de la secuencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| MetaModel V9 (MoLA) | 58,9 M físicos / 16,5 M activos | 2048 | Apache-2.0 | PyTorch personalizado | MoE + enrutamiento de capas, sin KV cache, no compatible con Transformers |
| SmolLM-135M (HuggingFace) | 135 M | 2048 | Apache-2.0 | safetensors, Transformers | Denso, compatible con el ecosistema estándar, más parámetros |
| Qwen2.5-0.5B | 494 M | 32 768 | Apache-2.0 | safetensors, Transformers | Denso, multilingüe amplio, soporte de tool calling |
| TinyLlama-1.1B | 1,1 B | 2048 | Apache-2.0 | safetensors, Transformers | Denso, entrenado sobre 3 T tokens, ecosistema maduro |

La comparación directa es difícil porque MetaModel V9 es un experimento arquitectónico, no un modelo de producción. Frente a SmolLM-135M, ofrece menos parámetros físicos pero mayor complejidad de despliegue y ausencia de KV cache; frente a Qwen2.5-0.5B y TinyLlama, carece de soporte de tool calling, contexto largo y compatibilidad con el ecosistema Transformers.

## Limitaciones y advertencias

- El checkpoint de preentrenamiento presenta repetición de texto (looping) en generación libre.
- El checkpoint SFT reconoce el formato de diálogo pero sigue infraajustado con 59 M de parámetros; el autor lo desaconseja explícitamente para conversación en producción.
- No dispone de KV cache: cada token generado recalcula todo el contexto, lo que hace inviable su uso en secuencias largas o en entornos de baja latencia.
- El enrutamiento de capas solo reordena la ejecución; no reduce el número de capas ejecutadas (13 en todos los casos).
- La capacidad de pares de expertos (E²=64 por capa) y de órdenes de capas ((3!)³=216) son cotas superiores entre muestras, no parámetros ni capacidad por token; el factor 5,273× no debe usarse para estimaciones de VRAM ni de relación tokens/parámetro.
- Los resultados del estudio de escalado proceden de la arquitectura V8 (monopila), no de la V9 con layout R, por lo que la ventaja de capacidad no está validada con presupuestos de entrenamiento más largos.
- Idiomas limitados a chino e inglés; no hay soporte documentado de español ni de otras lenguas.
- Riesgo de alucinación y de sesgos presente por el corpus de entrenamiento (FineWeb-Edu, GitHub, Wikipedia), sin evaluación de seguridad publicada.
- La licencia Apache-2.0 cubre código y pesos, pero los datos de entrenamiento tienen licencias upstream (ODC-By 1.0, Apache-2.0, CC BY-SA 4.0, licencias por repositorio en GitHub); el uso comercial requiere evaluar esas restricciones por separado.
- No es compatible con Transformers, vLLM, TGI, llama.cpp ni Ollama; la integración en pipelines existentes requiere adaptación manual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Yauntyours/MetaModel
- Repositorio de código y entrenamiento: https://github.com/yauntyour/MetaModel
- Dataset de experimentos y métricas: https://huggingface.co/datasets/Yauntyours/MetaModel-Experiments
- Documentación de arquitectura: https://github.com/yauntyour/MetaModel/blob/main/docs/architecture.md
- Manifiesto de configuración: https://huggingface.co/Yauntyours/MetaModel/blob/main/MANIFEST.json
- Sumas SHA256: https://huggingface.co/Yauntyours/MetaModel/blob/main/SHA256SUMS
- Licencia: https://github.com/yauntyour/MetaModel/blob/main/LICENSE
- Avisos de terceros: https://github.com/yauntyour/MetaModel/blob/main/THIRD_PARTY_NOTICES.md
