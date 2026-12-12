# rlm-exps/nanochat-rlm

## Resumen

nanochat-rlm es un checkpoint de investigación publicado por el usuario rlm-exps que implementa un modelo de lenguaje con memoria latente recurrente (RLM, *recurrent latent memory*) sobre el fork de nanochat mantenido por ifsheldon (rama `h100-rlm`). La innovación central es que un backbone GPT de 24 capas se reutiliza sobre fragmentos de texto de 1.023 tokens, transmitiendo 512 vectores de memoria aprendidos entre fragmentos, de modo que el modelo puede procesar secuencias efectivas de 4.092 tokens con solo 1.023 posiciones de atención por ciclo. No se trata de un modelo listo para producción, sino de un artefacto de experimentación sobre arquitecturas recurrentes de memoria.

El repositorio contiene el checkpoint final de preentrenamiento, el checkpoint de ajuste supervisado (SFT) para chat, el tokenizador BPE de nanochat (32.768 entradas) y los registros de ejecución. El modelo se entrenó sobre ClimbMix (unos 5.840 millones de tokens de texto) en una única GPU H100 NVL de 94 GB, y se ajustó con una mezcla de SmolTalk, MMLU y GSM8K. El tamaño del repositorio (46,6 GB) refleja la acumulación de varios checkpoints en bfloat16.

Es relevante ahora porque explora una alternativa a la ventana de contexto larga basada en atención densa: en lugar de escalar el contexto, el modelo mantiene un estado latente compacto entre ciclos. Los resultados son modestos (pérdida de validación tras SFT de 0,867 en la ejecución original), pero el diseño es reproducible y el código está disponible en el fork público del proyecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer GPT con memoria latente recurrente (RLM); backbone de 24 capas reutilizado por ciclos |
| Parametros totales | no disponible (config: 24 capas, 12 cabezas, anchura 1536) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1.023 tokens de texto por ciclo; 4 ciclos por episodio de entrenamiento (4.092 tokens de texto); variantes con fragmentos de 511 tokens |
| Tipos de cuantizacion | no disponible (pesos en bfloat16; no se documentan cuantizaciones GGUF/INT8) |
| Idiomas soportados | en (inglés), según la model card |
| Licencia | apache-2.0 |
| Formato de pesos | PyTorch `state_dict` (`.pt`); tokenizador en `tokenizer.pkl` |

## Arquitectura y entrenamiento

El modelo sigue un esquema RLM: un backbone GPT de 24 capas, 12 cabezas y anchura 1536 procesa fragmentos de 1.023 tokens, y entre fragmentos transfiere 512 vectores de memoria aprendidos. La entrada de cada ciclo se compone como `[vectores de memoria] [<EOM>] [tokens de texto] [slots de resumen]`. El vocabulario es de 32.768 entradas con tokenizador BPE propio de nanochat. Los pesos maestros están en bfloat16. En las ejecuciones adicionales se congeló la tabla de embeddings de entrada durante el 90 % de las actualizaciones.

El preentrenamiento original consta de 5.574 pasos de 1.047.552 tokens sobre ClimbMix, aproximadamente 5.840 millones de tokens de texto, en una H100 NVL de 94 GB. El SFT se realizó sobre una época de la mezcla de chat de nanochat con pérdida solo en tokens del asistente: 460.341 conversaciones de SmolTalk, 299.526 de MMLU `auxiliary_train` (x3) y 29.892 de GSM8K (x4), un total de 789.759 conversaciones. Se aplicaron 504 actualizaciones, con pérdida de validación que bajó de 1,511 a 0,867 y 14,5 horas de reloj en una H100 NVL compartida. Las tasas de aprendizaje se heredaron del preentrenamiento escaladas por 0,8, sin warmup, con decaimiento lineal al 50 % y weight decay 0. Las lecturas de fin de memoria (`<EOM>`) solo se supervisan cuando el fragmento siguiente empieza dentro de un turno del asistente. En las ejecuciones posteriores se usó SFT recurrente con mezcla de episodios de 4, 12 y 24 ciclos para supervisar conversaciones largas.

## Capacidades

- Generación de texto conversacional en inglés tras el ajuste SFT.
- Razonamiento de múltiples pasos dentro de un episodio, con memoria latente entre fragmentos.
- Memoria recurrente de contexto: el estado de 512 vectores permite arrastrar información entre ciclos de 1.023 tokens.
- Resolución de preguntas de conocimiento (entrenado con MMLU auxiliar) y matemáticas de primaria/secundaria (entrenado con GSM8K).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni de razonamiento multi-turno más allá del SFT recurrente.
- Capacidades multilingües limitadas al inglés según la model card.
- No se documentan capacidades de visión, audio ni modo thinking explícito.

## Casos de uso

- Investigación en arquitecturas recurrentes de memoria: el checkpoint permite reproducir y comparar el esquema RLM frente a atención densa con contexto largo en tareas de lenguaje.
- Experimentos de contexto largo con memoria comprimida: útil para estudiar si 512 vectores latentes bastan para mantener coherencia en documentos de varios miles de tokens.
- Evaluación de SFT con pérdida enmascarada: el registro `sft/updates.jsonl` y las métricas de validación sirven para analizar dinámicas de ajuste en modelos pequeños.
- Prototipado de chat en inglés de bajo coste: con 24 capas y anchura 1536, el modelo cabe en una GPU de gama alta y permite iterar rápidamente en entornos de investigación.
- Estudio de mezclas de datos: la combinación SmolTalk + MMLU + GSM8K documentada facilita réplicas controladas sobre el efecto de cada fuente.
- Base para ablaciones de memoria: las variantes 1023/512, 511/128 y 511/256 permiten comparar el impacto del tamaño de memoria y del fragmento en la pérdida de validación.
- Referencia para ingeniería de entrenamiento en una sola GPU: el run completo en H100 NVL con registros de configuración y capacidad sirve de plantilla para experimentos reproducibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta pérdidas de validación y de entrenamiento:

| Ejecucion | Perdida validacion antes de SFT | Perdida validacion tras SFT | Perdida entrenamiento final |
|---|---|---|---|
| Original 1023/512 | 1,511 | 0,867 | no disponible |
| `pretrain-1023-c4` | 1,522 | 0,931 | 2,34 |
| `pretrain-c511-m128` | 1,558 | 1,161 | 2,37 |
| `pretrain-c511-m256` | no disponible | no disponible | 2,36 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; el repositorio ocupa 46,6 GB y los pesos están en bfloat16, por lo que la inferencia requiere cargar al menos el checkpoint SFT completo en memoria.
- GPU de entrenamiento documentada: una H100 NVL de 94 GB por ejecución.
- No se documenta si cabe en GPU de consumo; por el tamaño del repositorio y el formato `state_dict`, se necesita una GPU con memoria suficiente para el checkpoint completo.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; la carga se realiza con `load_rlm_checkpoint` del fork de nanochat.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos ni resultados de benchmarks que permitan establecer una comparación rigurosa.

## Limitaciones y advertencias

- Modelo de investigación con 0 descargas y 0 likes en Hugging Face; no hay evidencia de uso en producción.
- Entrenado únicamente en inglés; no se documentan otros idiomas.
- Ventana de contexto efectiva limitada a 4 ciclos de 1.023 tokens en el entrenamiento original; el comportamiento más allá de ese régimen no está validado.
- Riesgo de alucinación no cuantificado; no se publican evaluaciones de fidelidad.
- Sesgos conocidos no documentados en la model card.
- La licencia apache-2.0 permite uso comercial, pero el modelo no está validado para ello y carece de garantías.
- El formato de pesos es `state_dict` de PyTorch, no safetensors ni GGUF, lo que complica su integración en herramientas estándar de inferencia.
- Depende de un fork específico de nanochat (rama `h100-rlm` y `rlm`), con posible deriva respecto al proyecto original.
- El repositorio agrupa varios checkpoints y ejecuciones; es necesario seleccionar explícitamente el que se quiere cargar.

## Enlaces

- Hugging Face: https://huggingface.co/rlm-exps/nanochat-rlm
- Fork de nanochat (rama `h100-rlm`): https://github.com/ifsheldon/nanochat/tree/h100-rlm
- Issue del packer de preentrenamiento: https://github.com/ifsheldon/nanochat/issues/2
