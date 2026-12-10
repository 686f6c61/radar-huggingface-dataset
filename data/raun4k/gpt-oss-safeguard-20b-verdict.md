# raun4k/gpt-oss-safeguard-20b-verdict

## Resumen

gpt-oss-safeguard-20b-verdict es un ajuste fino (post-entrenamiento) del modelo openai/gpt-oss-safeguard-20b, publicado por el usuario raun4k. El objetivo es la clasificación de seguridad con políticas aportadas por el usuario (bring-your-own-policy): el modelo recibe un texto y un conjunto de reglas y emite un veredicto de cumplimiento. Parte de la familia gpt-oss de OpenAI, de arquitectura MoE con 20 000 millones de parámetros totales, y hereda su licencia Apache 2.0.

El ajuste se ha realizado con Halo, un pipeline que combina SFT con destilación de un modelo frontera y verificación de prefill, seguido de GRPO offline con anclaje KL, ejecutado sobre 4 GPU B200 con paralelismo de expertos EP=4. El resultado principal es una mejora de precisión y F1 en clasificación de políticas acompañada de una reducción drástica de los tokens de razonamiento: en el conjunto sintético congelado y esfuerzo bajo, pasa de 94,5 % a 98,5 % de precisión y de 92,7 % a 97,9 % de F1, mientras el razonamiento mediano cae de 84 a 48 tokens.

Es relevante porque demuestra que un ajuste fino dirigido puede superar al modelo base en modo de esfuerzo alto usando 13,7 veces menos tokens de razonamiento, lo que abarata y acelera el despliegue de moderación y cumplimiento de políticas en producción. El repositorio ocupa 209,2 GB e incluye varias ramas con checkpoints intermedios y una ablación de fidelidad de razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (heredada de gpt-oss-safeguard-20b); detalles de capas y atención no disponibles |
| Parametros totales | 20 000 millones (aproximado, según nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo en formato nativo, 209,2 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato estándar de Hugging Face; no confirmado explícitamente) |

## Arquitectura y entrenamiento

El modelo parte de openai/gpt-oss-safeguard-20b, un transformer con mezcla de expertos de 20 000 millones de parámetros. Sobre esa base se aplica el pipeline Halo, que consta de dos fases: un SFT con destilación de un modelo frontera y verificación de prefill, y un GRPO offline con anclaje KL para evitar la deriva respecto al modelo de referencia. El entrenamiento se ejecutó en 4 GPU B200 con paralelismo de expertos EP=4.

El repositorio publica tres ramas: main (stage-d-v2-verif, checkpoint principal), stage-d-v2-wc (ablación de fidelidad de razonamiento de WhiteCircle) y stage-c-v2 (checkpoint SFT de la época 1). Los conjuntos de entrenamiento y evaluación son públicos. La innovación destacable es la reducción del razonamiento: el modelo post-entrenado con esfuerzo bajo iguala o supera al base con esfuerzo alto consumiendo una fracción de los tokens. No se detalla el número de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Clasificación de seguridad con políticas definidas por el usuario (bring-your-own-policy), emitiendo veredictos de cumplimiento.
- Razonamiento explícito con niveles de esfuerzo configurables (low, medium, high), medido en tokens de razonamiento.
- Reducción del coste de razonamiento: con esfuerzo bajo, 48 tokens medianos frente a 84 del base.
- Generación de texto y respuesta a preguntas de conocimiento general (evaluado en MMLU-500, subconjunto exam_qa).
- Capacidad de seguir instrucciones de formato para producir veredictos estructurados.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Visión o audio: no disponible.

## Casos de uso

- Moderación de contenido en plataformas: el modelo recibe el texto del usuario junto con la política interna de la comunidad y devuelve un veredicto de cumplimiento, con un razonamiento mediano de 48 tokens en modo bajo que abarata el coste por petición.
- Cumplimiento normativo en atención al cliente: clasificar transcripciones de conversaciones frente a políticas regulatorias internas, aprovechando la mejora en precisión sobre políticas reales no vistas (96,2 % de precisión en el conjunto Firecrawl).
- Filtrado de toxicidad en tiempo real: en el conjunto LMSYS ToxicChat alcanza 88,6 % de precisión con esfuerzo bajo, adecuado para prefiltrar mensajes antes de la revisión humana.
- Enrutamiento de tickets de soporte: clasificar solicitudes según políticas de negocio (devoluciones, reembolsos, escalados) y derivar al equipo correcto con veredictos explicables.
- Auditoría de contenidos generados: verificar que las salidas de otro modelo cumplen las políticas de la organización antes de publicarlas, con la ventaja de un razonamiento corto que permite procesar lotes grandes.
- Evaluación de políticas antes de su despliegue: usar los conjuntos públicos de evaluación y entrenamiento para probar cómo responde el modelo a nuevas reglas y calibrar umbrales.
- Investigación en seguridad de IA: servir de referencia para estudiar el efecto de SFT y GRPO sobre la fidelidad del razonamiento y la eficiencia en tokens.

## Benchmarks y rendimiento

Resultados publicados por el autor (3 semillas, 1 GPU H200):

| Suite | Esfuerzo | Base Acc / F1 | Post-entrenado Acc / F1 | Razonamiento mediano (tokens) |
|---|---|---|---|---|
| Frozen Synthetic (1.112) | low | 94,5 % / 92,7 % | 98,5 % / 97,9 % | 84 → 48 (-42,9 %) |
| Frozen Synthetic (1.112) | medium | 96,1 % / 94,7 % | 97,6 % / 96,4 % | 297 → 170 (-42,8 %) |
| Frozen Synthetic (1.112) | high | 96,6 % / 95,3 % | 98,2 % / 97,3 % | 658 → 535 (-18,7 %) |
| Firecrawl Unseen Real Policies (274) | low | 92,3 % / 86,8 % | 96,2 % / 93,4 % | 90 → 52 (-42,2 %) |
| LMSYS ToxicChat (600) | low / medium | 86,4 % / 84,3 % | 88,6 % / 88,3 % | -25,0 % / -18,3 % |
| MMLU-500 (exam_qa) | — | 84,0 % | 83,8 % (stage-d-v2-wc: 84,6 %) | — |

El modo bajo post-entrenado (98,5 % de precisión, 97,9 % de F1, 48 tokens medianos) supera al modo alto del base (96,6 % / 95,3 %, 658 tokens) con 13,7 veces menos tokens de razonamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio ocupa 209,2 GB, lo que sugiere pesos en precisión alta y requiere cuantización para GPUs de menor memoria.
- GPU recomendadas: el entrenamiento se realizó en 4 GPU B200; la evaluación, en 1 GPU H200. Para inferencia se recomienda H100, H200 o A100 de 80 GB.
- GPU de consumo: no se confirma que quepa en GPUs de consumo sin cuantización; con cuantizaciones de 4 u 8 bits podría ser viable en RTX 4090 (24 GB) o RTX 3090, aunque no hay datos publicados.
- Opciones de despliegue: no se especifican; al ser un modelo de la familia gpt-oss, es compatible con los runners habituales (vLLM, llama.cpp, Ollama, TGI), aunque no está confirmado en la model card.
- Latencia y throughput: no disponibles; la reducción de tokens de razonamiento (48 frente a 658 en el caso extremo) implica una mejora proporcional en latencia y coste por petición.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en clasificación | Licencia |
|---|---|---|---|---|
| gpt-oss-safeguard-20b-verdict | 20 000 M (MoE) | no disponible | 98,5 % acc / 97,9 % F1 (sintético, low) | Apache 2.0 |
| openai/gpt-oss-safeguard-20b (base) | 20 000 M (MoE) | no disponible | 96,6 % acc / 95,3 % F1 (sintético, high) | Apache 2.0 |
| Alternativas de moderación de la misma categoría | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Modelo con 0 descargas y 0 likes en el momento de la consulta: no hay validación independiente de la comunidad.
- Los benchmarks proceden del propio autor y de conjuntos sintéticos o públicos seleccionados; pueden no reflejar el rendimiento en dominios reales no representados.
- Riesgo de alucinación en los veredictos: el modelo puede clasificar incorrectamente textos ambiguos o políticas mal especificadas.
- Idiomas soportados no documentados: no se garantiza un rendimiento uniforme fuera del inglés.
- Longitud de contexto no documentada: textos largos pueden truncarse o degradar la clasificación.
- Sesgos: no se documentan evaluaciones de sesgo; al derivar de un modelo base de OpenAI, puede heredar sesgos de su dataset.
- Uso comercial permitido por la licencia Apache 2.0, pero sin garantías del autor ni soporte.
- El repositorio de 209,2 GB incluye múltiples ramas; conviene verificar qué rama se descarga para evitar pesos intermedios no deseados.
- La ablación stage-d-v2-wc muestra una ligera mejora en MMLU (84,6 % frente a 83,8 %), lo que sugiere un posible compromiso entre fidelidad de razonamiento y rendimiento general.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/raun4k/gpt-oss-safeguard-20b-verdict
- Modelo base: https://huggingface.co/openai/gpt-oss-safeguard-20b
- Writeup y resultados interactivos: https://huggingface.co/spaces/raun4k/policy-verdict-safeguard
- Dataset de evaluación: https://huggingface.co/datasets/raun4k/policy-verdict-eval
- Dataset de entrenamiento: https://huggingface.co/datasets/raun4k/policy-verdict-train
- Repositorio Halo: https://github.com/whitecircle-ai/halo
