# wiltodelta/raiw-text-rewriter-12b-mlx-4bit

## Resumen

RAIW Text Rewriter 12B (variante MLX 4-bit) es un modelo de reescritura de texto desarrollado por wiltodelta, derivado de `google/gemma-4-12B-it` bajo licencia Apache-2.0 y especializado en "humanizar" prosa generada por IA. Su tarea principal es transformar texto de apariencia artificial en texto con cadencia humana en una sola pasada ("1 shot"), preservando hechos, cifras, fechas y estructura Markdown. Está entrenado para funcionar en 9 idiomas (EN, RU, DE, FR, ES, PT, ZH, JA, KO).

La versión publicada aquí es una cuantización MLX de 4 bits (`q_bits=4`, `q_group_size=64`, 4,501 bits por peso, 6,27 GiB) pensada para Apple Silicon, generada con `mlx-lm`. El modelo se integra como backend del CLI `remove-ai-watermarks` (subcomando `text invisible --rewriter-backend mlx`) y está orientado a un caso de uso muy concreto: eliminar marcas estilísticas asociadas a texto IA y reducir la detección por clasificadores como GPTZero.

Su relevancia actual radica en que aborda un problema operativo real (la detección de contenido generado por IA) con un enfoque de "style transfer factual", es decir, reescritura que conserva la información verificable mientras altera el estilo. No obstante, las métricas declaradas por el autor no están verificadas de forma independiente y el rendimiento frente a GPTZero en textos largos reales es solo del 50 %, lo que conviene tener muy presente antes de usarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, `gemma4_unified`), derivado de `google/gemma-4-12B-it` |
| Parametros totales | 12B (según nombre del modelo y modelo base; recuento no verificado) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 4-bit (`q_bits=4`, `q_group_size=64`, 4,501 bpw, 6,27 GiB); existe versión GGUF y versión bf16 completa |
| Idiomas soportados | en, ru, de, fr, es, pt, zh, ja, ko |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato MLX), librería `mlx` |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Gemma 4 (`gemma4_unified`) de Google, en concreto sobre el checkpoint `google/gemma-4-12B-it`, y ha sido ajustado por wiltodelta para la tarea de reescritura estilística con preservación factual. La model card indica la variante `gemma4-12b-v11-2-dpo`, lo que sugiere un ajuste posterior mediante DPO (Direct Preference Optimization), aunque no se detallan el volumen de datos, la composición del dataset ni el proceso de entrenamiento completo.

La innovación técnica destacable no está en la arquitectura base sino en el pipeline de reescritura: el modelo opera en modo "API" con instrucciones estructuradas para conservar números y listas de forma exacta, y se distribuye como cuantización MLX de 4 bits optimizada para Apple Silicon. La cuantización emplea `q_group_size=64` y un promedio de 4,501 bits por peso, lo que reduce el peso del modelo a 6,27 GiB. No se dispone de información sobre técnicas adicionales como decodificación especulativa, atención lineal o contextos extendidos.

## Capacidades

- Reescritura de texto generado por IA hacia estilo humano en una sola pasada ("1 shot").
- Transferencia de estilo factual: preserva hechos, cifras, fechas y estructura Markdown.
- Soporte multilingüe en 9 idiomas: inglés, ruso, alemán, francés, español, portugués, chino, japonés y coreano.
- Modo API con preservación exacta de números y listas (declarado 18/18 en el conjunto de evaluación del autor).
- Generación de texto conversacional (pipeline `text-generation`).
- Integración como backend del CLI `remove-ai-watermarks` para el subcomando de reescritura de texto invisible.
- No se documentan capacidades de visión, audio, tool calling, function calling ni razonamiento multi-paso en la información disponible.

## Casos de uso

- Humanización de borradores generados por IA antes de publicar en blogs o redes: el modelo reescribe el texto en una pasada manteniendo cifras y estructura, lo que permite integrarlo en un flujo editorial previo a publicación.
- Reducción de detección por clasificadores de texto IA: orientado a disminuir la tasa de detección en herramientas como GPTZero, aunque con la advertencia de que la tasa declarada en textos largos reales es del 50 %.
- Localización de contenido multilingüe: al cubrir 9 idiomas, puede reescribir el mismo documento en español, francés, alemán, etc., manteniendo consistencia estilística entre versiones.
- Limpieza de documentación técnica generada por asistentes: el modo API con preservación exacta de números y listas es adecuado para reescribir documentación con tablas, cifras y listas sin perder datos.
- Integración en pipelines de CI/CD de contenido: mediante el CLI `remove-ai-watermarks text invisible` se puede automatizar la reescritura de borradores Markdown antes de un commit o despliegue.
- Preprocesado de datasets para entrenamiento: reescribir grandes volúmenes de texto sintético para reducir sesgos estilísticos de IA antes de usarlos como datos de entrenamiento o evaluación.
- Uso en Apple Silicon para prototipado local: la cuantización MLX de 4 bits (6,27 GiB) permite ejecutar el modelo en Macs con memoria unificada, sin necesidad de GPU dedicada.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente):

| Metrica | Valor | Verificado |
|---|---|---|
| Non-EN Bidirectional NLI (mDeBERTa-v3) | 99,1 % (accuracy) | No |
| API-Mode Exact Numeric & List Preservation (N=18) | 100 % (accuracy) | No |
| Live GPTZero 5.0b Human Rate (Real Long Posts & Blogs, N=12) | 50 % (accuracy) | No |

Dataset de evaluación declarado: "RAIW 28-Text H2H + 18-Doc Multilingual API Suite (v11)", tipo `raiw-text-v11-gemma4`. Tarea: "Factual AI Text Humanization (9 Languages)". No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 6,27 GiB para los pesos en MLX 4-bit; el consumo real en inferencia será algo mayor por el contexto y buffers de activación (no se especifica cifra exacta).
- GPU recomendadas: Apple Silicon (requisito de la librería `mlx`); no está pensado para GPUs NVIDIA/AMD en esta variante.
- Cabe en equipos consumer Apple Silicon con memoria unificada de 16 GB o superior; no se documentan requisitos mínimos oficiales.
- Opciones de despliegue: `mlx-lm` (nativo), CLI `remove-ai-watermarks` con `--rewriter-backend mlx`; para Ollama/`llama.cpp` existe la variante GGUF en `wiltodelta/raiw-text-rewriter-12b-GGUF` y `wiltodelta/ai-text-humanizer`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wiltodelta/raiw-text-rewriter-12b-mlx-4bit (este) | 12B (4-bit MLX) | no disponible | Reescritura/humanización de texto IA, 9 idiomas | Apache-2.0 | Hugging Face (MLX) |
| wiltodelta/raiw-text-rewriter-12b | 12B (bf16) | no disponible | Mismo modelo en precisión completa | Apache-2.0 | Hugging Face |
| wiltodelta/raiw-text-rewriter-9b-mlx-4bit | 9B (4-bit MLX) | no disponible | Variante legacy basada en Qwen3.5-9B | no disponible | Hugging Face |
| wiltodelta/raiw-text-rewriter-4b-mlx-4bit | 4B (4-bit MLX) | no disponible | Variante compacta MLX | no disponible | Hugging Face |
| google/gemma-4-12B-it | 12B | no disponible | Modelo base instructivo generalista | Apache-2.0 | Hugging Face |

No se dispone de datos comparativos de rendimiento entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Las métricas de benchmarks están declaradas por el autor y marcadas como no verificadas (`verified: false`); no deben tomarse como resultados independientes.
- La tasa de humanización frente a GPTZero 5.0b en textos largos reales es del 50 %, es decir, la mitad de los textos siguen siendo detectados como IA; no es una solución fiable para evadir detección en producción.
- El uso orientado a "eliminar marcas de agua de IA" puede entrar en conflicto con políticas de plataformas, términos de servicio de herramientas de detección y normativas de transparencia sobre contenido generado por IA; conviene revisar el marco legal aplicable antes de desplegarlo.
- Riesgo de alucinación y de alteración factual: aunque el modelo declara preservación de números y listas en modo API, cualquier reescritura estilística introduce riesgo de cambio semántico; se recomienda validación humana en contenidos críticos.
- La cuantización de 4 bits puede degradar la calidad respecto a la versión bf16 completa; no se documenta la pérdida exacta.
- Longitud de contexto no disponible: no se puede garantizar el comportamiento en documentos muy largos.
- Restricción de plataforma: esta variante MLX solo funciona en Apple Silicon; para otros entornos hay que usar la versión GGUF o bf16.
- Sesgos conocidos: no disponibles en la información proporcionada.
- El modelo está especializado en reescritura; no es adecuado como modelo generalista de razonamiento, código o matemáticas.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/wiltodelta/raiw-text-rewriter-12b-mlx-4bit
- Modelo base bf16: https://huggingface.co/wiltodelta/raiw-text-rewriter-12b
- Variante GGUF: https://huggingface.co/wiltodelta/raiw-text-rewriter-12b-GGUF
- Variante Ollama/llama.cpp: https://huggingface.co/wiltodelta/ai-text-humanizer
- Variante legacy 9B MLX: https://huggingface.co/wiltodelta/raiw-text-rewriter-9b-mlx-4bit
- Variante compacta 4B MLX: https://huggingface.co/wiltodelta/raiw-text-rewriter-4b-mlx-4bit
- Repositorio GitHub (CLI y librería): https://github.com/wiltodelta/remove-ai-watermarks
