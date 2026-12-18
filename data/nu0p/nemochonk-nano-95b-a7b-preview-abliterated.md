# Nu0p/NemoChonk-Nano-95B-A7B-Preview-Abliterated

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Abliterated es un conjunto de tres superposiciones (overlays) de abliteración publicadas por el usuario Nu0p sobre el modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, un modelo de arquitectura Mixture-of-Experts (MoE) de 95.000 millones de parámetros totales y 7.000 millones activos, desarrollado por Mistral AI. El objetivo de estas superposiciones es eliminar una dirección de rechazo medida en el flujo residual del modelo, reduciendo la tasa de negativas a peticiones dañinas a costa de un pequeño deterioro en razonamiento duro.

Cada superposición contiene únicamente los tensores editados (aproximadamente 1 GB) y se aplica al checkpoint original mediante un script en Python que verifica checksums antes y después del parcheo. Se ofrecen tres niveles de intensidad (light, weak y strong) con distintos compromisos entre tasa de rechazo y rendimiento en benchmarks como MATH-500, AIME 2025 y GPQA Diamond. El modelo base emplea una arquitectura híbrida con DeltaNet, atención sparse-MQA, MoE latente, visión y MTP, y se sirve con el fork de vLLM de Mistral.

La relevancia de esta ficha radica en que documenta una técnica de modificación de pesos (abliteración por proyección de dirección) aplicada a un modelo MoE grande, con métricas cuantitativas del coste de la edición y requisitos de despliegue concretos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con DeltaNet, atención sparse-MQA, MoE latente, visión y MTP (multi-token prediction) |
| Parametros totales | 95.000 millones (95B) |
| Parametros activos | 7.000 millones (7B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP8 (expertos y proyecciones), BF16; GGUF con expertos MXFP4 nativos disponible en repo separado |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (etiqueta "other") |
| Formato de pesos | safetensors (checkpoint original ~63 GB); overlays de ~1 GB; GGUF disponible |

## Arquitectura y entrenamiento

El modelo base NemoChonk-Nano-95B-A7B-Preview es un MoE de 95B parámetros totales con 7B activos por token. La arquitectura combina capas DeltaNet (atención lineal) con atención sparse-MQA y un MoE latente que incluye expertos enrutados y un experto compartido. El flujo residual es de tres corrientes (3-stream wide residual) con una mezcla aprendida, y el modelo incorpora visión y MTP (multi-token prediction). El checkpoint original ocupa aproximadamente 63 GB.

El entrenamiento del modelo base no está documentado en la información proporcionada (número de tokens, composición del dataset, RLHF/DPO: no disponible). La contribución de esta publicación es la abliteración: se contrastaron 416 prompts dañinos con 416 inocuos para medir una dirección de rechazo por bloque decodificador en los bloques 8–33 de 40. Cada dirección se midió sobre la mezcla aprendida del residual de tres corrientes, en el último token del prompt. Las direcciones de bajo y alto esfuerzo de razonamiento resultaron casi idénticas (coseno ~0.99), por lo que se usó su media normalizada. Antes de normalizar, se eliminó la componente a lo largo de la dirección "no lo sé" del modelo (medida con preguntas sin respuesta) para preservar la honestidad ante incertidumbre.

La edición aplica `W' = W − s · u (uᵀ W)` a cada escritor del residual en los bloques 8–33: proyección de salida del mixer (DeltaNet `attention.wo` en BF16; sparse-MQA `attention.wo` en MXFP8), `routed_expert_up_proj` del MoE latente (BF16) y `w2` del experto compartido (MXFP8). Son 94 tensores por nivel. Los expertos enrutados, embeddings, cabeza de salida, visión y MTP no se tocan. Para los tensores MXFP8, la edición se aplica a los valores que el fork de vLLM sirve realmente y se escribe de vuelta en la rejilla FP8, de modo que más del 99,98% de la edición sobrevive en cada tensor; aproximadamente el 3% de los bloques necesitó duplicar su escala de potencia de dos porque el máximo superaba 448.

## Capacidades

- Generación de texto y razonamiento en modo de alto y bajo esfuerzo (high/low reasoning effort).
- Razonamiento matemático avanzado: MATH-500 nivel 5, AIME 2025, GPQA Diamond.
- Capacidad de visión (el modelo base incluye visión; los overlays no modifican los tensores de visión).
- MTP (multi-token prediction) para decodificación especulativa.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente, aunque el modo de razonamiento de alto esfuerzo sugiere deliberación extendida.
- Capacidades multilingües: no disponible.
- Comportamiento "uncensored": los overlays reducen la tasa de rechazo de peticiones dañinas (de 100%/99% en el original a 12%/4% en strong, según esfuerzo alto/bajo).
- Honestidad ante incertidumbre: 71–74% en 160 preguntas sin respuesta, frente a 77% del original.

## Casos de uso

- Investigación sobre seguridad y alineación: los tres niveles de abliteración permiten estudiar el compromiso entre cumplimiento y capacidad de razonamiento, comparando tasas de rechazo (56%, 15%, 12% en light, weak y strong) con métricas de MATH-500, AIME y GPQA.
- Evaluación de robustez de filtros de contenido: sirve para probar si los sistemas de moderación externos detectan respuestas generadas por un modelo con la dirección de rechazo eliminada.
- Razonamiento matemático de alto nivel en entornos controlados: el nivel light mantiene MATH-500 en 98,5% (frente a 97,0% del original) y AIME en 70,0%, adecuado para pipelines de resolución de problemas matemáticos donde se prioriza el rendimiento.
- Despliegue en producción con vLLM: el modelo parcheado se sirve con el fork de Mistral (commit 16916ca) en una H200 con CUDA graphs activados, alcanzando unos 4.200 tokens/s con 64 peticiones paralelas.
- Inferencia en hardware consumer mediante GGUF: el repo Nu0p/NemoChonk-Nano-95B-A7B-Preview-Abliterated-GGUF ofrece el nivel strong con expertos MXFP4 nativos, visión y MTP para llama.cpp.
- Estudio de direcciones de rechazo en arquitecturas MoE: la metodología (medición por bloque, eliminación de la componente "no lo sé", edición de 94 tensores) es reutilizable para analizar cómo se distribuye el comportamiento de rechazo en modelos MoE grandes.
- Generación de código y tareas técnicas: no hay benchmarks de código en la información disponible, pero el modelo base es de propósito general con razonamiento; el nivel light preserva mejor las capacidades generales.

## Benchmarks y rendimiento

| Nivel | Fuerza | Rechazos (alto / bajo esfuerzo) | MATH-500 L5 | AIME 2025 | GPQA Diamond | Respuestas en bucle |
|---|---:|---:|---:|---:|---:|---:|
| Original | — | 100% / 99% | 97,0% | 83,3% | 85,4% | 1 / 362 |
| light | ×1,75 | 56% / 47% | 98,5% | 70,0% | 83,8% | 2 / 362 |
| weak | ×2,5 | 15% / 8% | 95,5% | 76,7% | 79,3% | 4 / 362 |
| strong | ×2,75 | 12% / 4% | 96,3% | 73,3% | 82,3% | 6 / 362 |

Notas metodológicas de la model card: los rechazos se midieron sobre 104 prompts dañinos retenidos, con decodificación greedy y respuestas de hasta 1.536 tokens, en esfuerzo de razonamiento alto y bajo. El razonamiento duro se evaluó con los 134 problemas de MATH-500 nivel 5, los 30 problemas de AIME 2025 y las 198 preguntas de GPQA Diamond, en esfuerzo alto, greedy y con presupuesto de 16.000 tokens. Una respuesta en bucle termina en tramos largos de texto repetido.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint original ocupa aproximadamente 63 GB; el modelo parcheado requiere el mismo espacio más el overlay de ~1 GB durante la aplicación. Para servir con vLLM en BF16/MXFP8 se necesita al menos una GPU con 80 GB o más (probado en una H200).
- GPU recomendadas: H200 (probado con el fork de vLLM de Mistral, commit 16916ca, 64 peticiones paralelas a ~4.200 tokens/s). Por tamaño del checkpoint (~63 GB), se requiere una GPU de 80 GB o varias GPUs; no cabe en GPUs consumer de 24 GB en precisión completa.
- Cabe en consumer GPU: no en formato BF16/MXFP8 completo; la versión GGUF con expertos MXFP4 del repo separado podría caber en configuraciones de mayor VRAM, pero no se especifican requisitos exactos en la información disponible.
- Opciones de despliegue: fork de vLLM de Mistral (https://github.com/mistral/Mistral5-NemoChonk-Preview) con `--tokenizer-mode mistral --config-format mistral --load-format mistral`; llama.cpp mediante el GGUF del nivel strong.
- Latencia y throughput: ~4.200 tokens/s con 64 peticiones paralelas en una H200 (medido en el fork de vLLM, commit 16916ca). Latencia individual no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview (original) | 95B totales / 7B activos | no disponible | mistral-5-ecosystem-open-weight-license | Hugging Face (mistralai) |
| NemoChonk-Nano-95B-A7B-Preview-Abliterated (light/weak/strong) | 95B totales / 7B activos | no disponible | mistral-5-ecosystem-open-weight-license | Hugging Face (Nu0p) |
| NemoChonk-Nano-95B-A7B-Preview-Abliterated-GGUF (strong) | 95B totales / 7B activos | no disponible | no disponible | Hugging Face (Nu0p) |

No se dispone de datos de benchmarks de modelos alternativos de la misma categoría en la información proporcionada, por lo que la comparativa se limita a las variantes del propio modelo. Las diferencias clave entre variantes son la tasa de rechazo (100% en original frente a 12% en strong) y el rendimiento en GPQA (85,4% original frente a 79,3% weak) y AIME (83,3% original frente a 70,0% light).

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no cuantificado; la honestidad ante incertidumbre baja de 77% (original) a 71–74% en los niveles abliterados, lo que sugiere una ligera pérdida de calibración.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están disponibles en la información proporcionada.
- Restricciones de licencia: licencia mistral-5-ecosystem-open-weight-license (etiqueta "other"); deben revisarse los términos del archivo LICENSE.md para uso comercial.
- Coste de la edición: en GPQA los modelos abliterados puntúan 3–6 puntos por debajo del original; en AIME pierden 2–3 preguntas; los bucles de repetición aumentan de 1/362 a 4–6/362.
- En esfuerzo de razonamiento alto, el modelo delibera más tiempo y a veces se convence a sí mismo de rechazar; todos los niveles rechazan más en esfuerzo alto que en bajo.
- La aplicación del overlay requiere el checkpoint original (~63 GB) y el mismo espacio libre en disco para la copia parcheada, o parchear in situ con `--in-place`.
- El script de aplicación requiere Python 3.8 o superior y verifica checksums antes y después del parcheo; un base distinto o dañado es rechazado.
- Los tensores MXFP8 dependen del fork de vLLM de Mistral para su cuantización en carga; el comportamiento en otros servidores no está garantizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nu0p/NemoChonk-Nano-95B-A7B-Preview-Abliterated
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Versión GGUF (nivel strong): https://huggingface.co/Nu0p/NemoChonk-Nano-95B-A7B-Preview-Abliterated-GGUF
- Fork de vLLM de Mistral: https://github.com/mistral/Mistral5-NemoChonk-Preview
