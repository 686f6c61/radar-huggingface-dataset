# yyuanuw/PEAR9B-LIBERO-RS-epoch4

## Resumen

PEAR9B-LIBERO-RS-epoch4 es un checkpoint de investigación (época 4) de una política robótica basada en el modelo Qwen3.5 de 9B parámetros, publicado por el usuario de Hugging Face yyuanuw. Corresponde a la ejecución `small9b/s9_rs` del proyecto PEAR, donde la política se ha ajustado con pérdidas de predicción de observación y rejection sampling para tareas de manipulación robótica del conjunto LIBERO.

El repositorio contiene únicamente los pesos en formato safetensors (18,8 GB en total, 9.409.813.744 parámetros según los metadatos del Hub), sin estado del optimizador. Según la model card, debe evaluarse con el harness de PEAR en modo de razonamiento bajo (low reasoning effort) sobre los conjuntos LIBERO-Plus y LIBERO-PRO (ext3500_p3k).

Su relevancia es acotada: se trata de un artefacto experimental de un único autor, sin descargas ni valoraciones en el momento de la consulta, y sin licencia ni idiomas declarados. Resulta útil como referencia para quien reproduzca experimentos de políticas robóticas basadas en modelos de lenguaje de 9B.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | qwen3_5 (tag del Hub); transformer de 9B parámetros, detalles de capas no disponibles |
| Parámetros totales | 9.409.813.744 |
| Parámetros activos | no disponible (no hay indicación de MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en safetensors, presumiblemente bf16/fp16) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se etiqueta en el Hub como `qwen3_5`, lo que sugiere una base Qwen3.5 de aproximadamente 9B parámetros (9.409.813.744 en los metadatos). La model card indica que es una política PEAR LIBERO ajustada con pérdidas de predicción de observación y rejection sampling, correspondiente a la ejecución `small9b/s9_rs`, época 4. No se documentan en la información disponible la composición del dataset de entrenamiento, el número de tokens, la longitud de contexto ni si se aplicaron técnicas como RLHF o DPO.

Como innovación operativa, se menciona la evaluación mediante el harness de PEAR con bajo esfuerzo de razonamiento sobre LIBERO-Plus y LIBERO-PRO (configuración ext3500_p3k). El repositorio solo contiene pesos (sin estado del optimizador) y se presenta explícitamente como checkpoint de investigación.

## Capacidades

- Política robótica para tareas de manipulación del benchmark LIBERO (LIBERO-Plus y LIBERO-PRO según la model card).
- Predicción de observación como objetivo de entrenamiento auxiliar (observation-prediction losses).
- Rejection sampling como técnica de ajuste o selección de trayectorias.
- Capacidades de generación de texto y razonamiento propias de la base Qwen3.5: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes multi-paso: no disponible más allá del bucle de ejecución del harness PEAR.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Evaluación de políticas robóticas en LIBERO: el checkpoint está pensado para ejecutarse con el harness de PEAR en modo de razonamiento bajo sobre LIBERO-Plus y LIBERO-PRO (ext3500_p3k), permitiendo comparar la época 4 de la ejecución `small9b/s9_rs` frente a otros checkpoints.
- Investigación en ajuste con pérdidas de observación: sirve como referencia reproducible para estudiar el efecto de observation-prediction losses en políticas basadas en un LM de 9B.
- Ablaciones de rejection sampling: el tag `rs` y la denominación del run permiten usarlo como punto de comparación frente a variantes sin rejection sampling si el autor las publica.
- Reproducción de checkpoints intermedios: al publicar solo pesos de la época 4, es útil para inspeccionar el estado del entrenamiento en esa fase con `safetensors` y herramientas estándar (por ejemplo, `transformers` si el código de Qwen3.5 está disponible).
- Fine-tuning posterior sobre tareas robóticas propias: los pesos pueden servir de inicialización para nuevos ajustes en manipulación, siempre que la licencia lo permita (no declarada).
- Análisis de artefactos de investigación: al estar alojado bajo el usuario `yyuanuw` con 0 descargas, es un objeto de estudio sobre cómo se exportan checkpoints de PEAR al Hub (pesos, tamaño, tags).
- Inferencia con vLLM o llama.cpp: no confirmada; el repo solo contiene safetensors y no hay conversiones GGUF publicadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 9.409.813.744 parámetros en bf16/fp16, se necesitan unos 18,8 GB solo para los pesos, más memoria para KV cache y activaciones; la estimación exacta depende de la longitud de contexto (no disponible).
- GPU recomendadas: A100 40/80 GB, H100, o GPUs consumer con 24 GB si se cuantiza (no hay cuantizaciones publicadas).
- GPU consumer: no cabe en tarjetas de 16 GB en bf16; podría caber en RTX 3090/4090 (24 GB) en bf16 con contexto limitado, o en 16 GB solo tras cuantización a 8 bits/4 bits (no disponible).
- Opciones de despliegue: safetensors cargables con `transformers` (si la arquitectura qwen3_5 está soportada); vLLM, llama.cpp, Ollama y TGI no están confirmados para este checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No hay en la información proporcionada datos de modelos comparables (otras políticas PEAR, otros checkpoints LIBERO o modelos Qwen3.5 de 9B con los que contrastar).

## Limitaciones y advertencias

- Es un checkpoint de investigación de época 4; no se documenta convergencia ni rendimiento final.
- Sin licencia declarada: no está claro el uso comercial permitido; conviene contactar con el autor antes de cualquier uso en producción.
- Sin idiomas ni pipeline declarados; las capacidades de la base Qwen3.5 no están verificadas para este checkpoint.
- No se proporcionan benchmarks ni métricas de éxito en LIBERO-Plus/PRO; las afirmaciones de la model card son orientativas.
- Al ser un ajuste para política robótica, puede haber degradación de capacidades generales de lenguaje respecto a la base Qwen3.5.
- Sesgos conocidos y riesgo de alucinación: no disponibles; por herencia de la base Qwen3.5, plausiblemente presentes, pero sin documentar.
- El tamaño del repo (18,8 GB) y la ausencia de cuantizaciones GGUF complican el despliegue en hardware consumer.
- No hay estado del optimizador ni código de entrenamiento en el repo; reproducir el ajuste requiere el harness PEAR externo.

## Enlaces

- Hugging Face: https://huggingface.co/yyuanuw/PEAR9B-LIBERO-RS-epoch4
- Model card: https://huggingface.co/yyuanuw/PEAR9B-LIBERO-RS-epoch4/blob/main/README.md
- Paper, blog, repositorio de PEAR, LIBERO-Plus, LIBERO-PRO y demos: no disponibles en la información proporcionada.
