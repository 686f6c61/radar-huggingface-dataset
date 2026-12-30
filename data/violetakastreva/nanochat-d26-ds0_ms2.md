# violetakastreva/nanochat-d26-ds0_ms2

## Resumen

`violetakastreva/nanochat-d26-ds0_ms2` es un archivo público de checkpoints de un modelo de lenguaje de la familia nanochat, concretamente la ejecución `ds0_ms2` (`data_seed=0`, `model_seed=2`) de la suite `d26` con perfil `det2`. Lo publica el usuario violetakastreva en Hugging Face como copia de análisis de solo lectura, con los 27 checkpoints intermedios del entrenamiento en su precisión nativa original.

Cada checkpoint contiene las matrices del transformer y `lm_head` en `float32` y los embeddings de tokens en `bfloat16`, de forma byte a byte idéntica a la que indican los ficheros de sumas de control `SHA256SUMS`. El modelo emplea atención causal completa con una ventana de contexto de 2.048 tokens, sin `value embeddings`, y termina su entrenamiento en el paso 10.510.

Su relevancia es metodológica más que de producto: forma parte de una rejilla de 3 × 3 semillas (243 checkpoints en total en la copia de análisis) pensada para estudiar la estabilidad del entrenamiento y la variación de la pérdida de validación en bits por byte (BPB) según la semilla de inicialización y la semilla de datos. No es un modelo listo para producción: es material de investigación reproducible vinculado a un checkout concreto del entrenador nanochat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con atención completa (perfil `det2`), sin `value embeddings`; dimensión de salida del vocabulario de 32.768 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible (los checkpoints se distribuyen en precisión nativa: `float32` en matrices y `lm_head`, `bfloat16` en embeddings de tokens) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | PyTorch state dictionary (`.pt`) en precisión nativa; tokenizador en `tokenizer.pkl` y `token_bytes.pt`; metadatos en JSON por checkpoint |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura nanochat con atención causal completa, ventana de contexto de 2.048 tokens y ausencia de `value embeddings`. El tamaño del vocabulario se deduce del ejemplo de la model card, que comprueba que la forma de los logits es `(1, len(ids), 32768)`. El perfil de entrenamiento `det2` usa cómputo en BF16 y un tamaño de lote de 1.048.576 tokens por actualización.

El calendario de entrenamiento arranca en el paso 0 (inicialización), comienza la decaída de la tasa de aprendizaje en el paso 3.679 y finaliza en el paso 10.510. Los 27 checkpoints guardados corresponden a los pasos 0, 1, 2, 4, 8, 16, 32, 64, 128, 256, 512, 1000, 1024, 2000, 2048, 3000, 3679, 4000, 4096, 5000, 6000, 7000, 8000, 8192, 9000, 10000 y 10510. La semilla de datos (`data_seed=0`) controla el orden de los shards de ClimbMix y, como las ejecuciones se detienen en la primera pasada, también qué documentos se ven; la semilla de modelo (`model_seed=2`) controla la inicialización. Los checkpoints NO incluyen shards de optimizador ni el estado del cargador de datos, por lo que reanudar el entrenamiento exactamente requiere el archivo original de entrenamiento. No se detalla en la información disponible si hubo fases de RLHF, DPO u otras etapas posteriores al preentrenamiento.

## Capacidades

- Generación de texto autoregresiva con contexto de 2.048 tokens.
- Modelo base de preentrenamiento: no se documenta ajuste por instrucciones ni modo de razonamiento.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (el archivo no declara idiomas soportados).
- Capacidad especial: solo se documenta la reproducción de la pérdida de validación en BPB mediante un pase forward corto en CPU con `NANOCHAT_DTYPE=float32`.
- Compatibilidad con el cargador local de `checkpoint_manager.py` del repositorio nanochat en el commit `d3c1f950bc4cb80c37f2f5bb5c346ce15907555e`.

## Casos de uso

- Estudio de reproducibilidad del entrenamiento: cargar los 27 checkpoints de los pasos definidos y comparar la curva de `val_bpb` entre semillas para medir la varianza introducida por la inicialización (`model_seed`) y por el orden de datos (ClimbMix).
- Análisis de sensibilidad a la semilla de datos: dado que las ejecuciones terminan en la primera pasada, este checkpoint permite comparar qué documentos se consumieron con `data_seed=0` frente a `data_seed=1` y `data_seed=2`, y cómo afecta a la pérdida de validación.
- Verificación de integridad de artefactos de entrenamiento: usar `SHA256SUMS` y comparar la precisión nativa (`float32`/`bfloat16`) frente a lo esperado para validar pipelines de almacenamiento y carga.
- Docencia y experimentación con nanochat: el modelo card proporciona un ejemplo mínimo autoejecutable en CPU que codifica una frase con el tokenizador (`"The capital of Switzerland is"`), ejecuta el forward y comprueba que los logits tienen forma `(1, len(ids), 32768)` y son finitos.
- Inspección de estado intermedio del entrenamiento: el paso 3.679 coincide con el inicio de la decaída de la tasa de aprendizaje y permite comparar la dinámica de la pérdida antes y después del cambio de régimen.
- Base para experimentos de alineación o ajuste fino: al ser un modelo base con licencia MIT, puede servir como punto de partida para estudios académicos de ajuste SFT o DPO sobre checkpoints concretos, siempre que se documente el paso elegido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato numérico de calidad documentado es la pérdida de validación en BPB:

| Metrica | Valor |
|---|---|
| `val_bpb` en `ds0_ms0`, paso 10.510 | 0,696687 |
| Media final de `val_bpb` en las 9 ejecuciones | 0,696914 |
| Tokens de validación evaluados | 41.943.040 |

El valor 0,696687 corresponde a `ds0_ms0` y NO a este repositorio (`ds0_ms2`), que es el que se publica aquí.

## Requisitos de hardware

- Tamaño del repositorio publicado: 102,1 GB; el archivo completo de las 9 ejecuciones ocupa aproximadamente 919 GB de pesos.
- El número de parámetros no se publica, por lo que no se puede estimar de forma fiable la VRAM mínima de inferencia en GPU. La reproducción en CPU requiere cargar las matrices en `float32` (el cargador promociona los tensores BF16 a FP32 en memoria).
- No se recomienda ninguna GPU concreta: no hay datos de VRAM ni de throughput en la información proporcionada.
- Opciones de despliegue: únicamente el cargador local de nanochat (`nanochat-checkpoint pull` / `load_model`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y el formato no es GGUF.
- Latencia y throughput estimados: no disponibles. Solo se indica que el ejemplo de verificación ejecuta un pase forward corto en CPU con `CUDA_VISIBLE_DEVICES=""`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `violetakastreva/nanochat-d26-ds0_ms2` | no disponible | 2.048 tokens | `val_bpb` de 0,696914 de media en las 9 ejecuciones (solo validación) | MIT | Checkpoints `.pt` en Hugging Face |
| `ds0_ms0` y `ds0_ms1` (misma rejilla d26) | no disponible | 2.048 tokens | `val_bpb` comparable según `validation_bpb.csv` | MIT | Misma copia de análisis |
| Otros nanochat con perfil distinto | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo instructivo: no hay indicios de ajuste por instrucciones, RLHF ni DPO; las respuestas serán de modelo base y probablemente pobres en formato conversacional.
- Sesgos conocidos: no disponibles. El modelo se entrenó sobre ClimbMix y el modelo card no documenta composición del dataset ni sesgos.
- Riesgo de alucinación: inherente a un modelo base sin información de dimensiones ni evaluación. No hay evaluaciones de fidelidad.
- Limitación de contexto: 2.048 tokens, insuficiente para tareas que requieran documentos largos o conversaciones extensas.
- Idiomas soportados: no declarados; no se puede asumir multilingüismo ni calidad en español.
- Restricción de licencia: MIT permite uso comercial, pero el modelo se distribuye como material de investigación reproducible, sin garantías de calidad para producción.
- Faltan artefactos de reanudación: no se incluyen shards de optimizador ni estado del cargador de datos, por lo que no se puede reanudar el entrenamiento de forma exacta sin el archivo original.
- Formato no estándar: los pesos son state dictionaries de PyTorch, no safetensors ni GGUF, lo que complica su uso fuera del ecosistema nanochat.
- El valor `val_bpb` de 0,696687 citado en el ejemplo corresponde a `ds0_ms0`, no a este repositorio; debe compararse con la fila correspondiente de `validation_bpb.csv`.
- El repo no declara pipeline de inferencia en Hugging Face (`Pipeline: no disponible`), por lo que no es directamente servible desde la plataforma.

## Enlaces

- Hugging Face: https://huggingface.co/violetakastreva/nanochat-d26-ds0_ms2
- Checkout del entrenador nanochat (commit `d3c1f950bc4cb80c37f2f5bb5c346ce15907555e`): https://github.com/violeta-kastreva/nanochat/tree/d3c1f950bc4cb80c37f2f5bb5c346ce15907555e
- Cargador local de checkpoints (`checkpoint_manager.py`, líneas 191-214): https://github.com/violeta-kastreva/nanochat/blob/d3c1f950bc4cb80c37f2f5bb5c346ce15907555e/nanochat/checkpoint_manager.py#L191-L214
