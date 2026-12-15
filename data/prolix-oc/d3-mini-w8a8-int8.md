# prolix-oc/d3-mini-W8A8-INT8

## Resumen

d3-mini-W8A8-INT8 es una cuantización comunitaria en INT8 (pesos y activaciones, W8A8) del modelo vllm-sr/d3-mini, un "decision model" de tipo system-one desarrollado por el equipo de vLLM Semantic Router. El modelo no genera texto libre: recibe un estado (texto o JSON, con imágenes o vídeo opcionales) y responde preguntas estructuradas de tipo Choice (hasta 255 opciones), Yes/No y Score. Está pensado para integrarse en la ruta de serving "Decision 3.0" de vLLM.

El backbone tiene 4.539.265.536 parámetros (aproximadamente 4,54B) y la cuantización cubre 200 proyecciones del decodificador de texto (3,57B parámetros) con INT8 simétrico por canal y activaciones cuantizadas dinámicamente por token. El tower de visión, los embeddings, las puertas a/b de Gated DeltaNet y el readout de decisión conservan su precisión original (BF16). La conversión se hizo round-to-nearest sin datos de calibración ni fine-tuning.

Es relevante porque permite desplegar un modelo de decisión multimodal de 4,5B en una GPU de consumo (RTX 3090, Ampere) con unos 8,5 GiB de memoria del motor vLLM, con latencias p95 de 46,8 ms para una petición de imagen de 30 opciones y 297,3 ms para una petición de texto de 255 opciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone tipo Qwen3.5 con bloques Gated DeltaNet (tag `qwen3_5`), decodificador de texto y tower de visión multimodal; readout de decisión dedicado |
| Parametros totales | 4.539.265.536 (4,54B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.000 tokens (configurado en los smoke tests con `--max-model-len 32000`) |
| Tipos de cuantizacion | W8A8 INT8 (pesos simétricos por canal, activaciones dinámicas por token) en formato `compressed-tensors` `int-quantized`; el modelo base está en BF16 |
| Idiomas soportados | No disponible (metadatos del Hub sin idiomas declarados) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (shards del backbone: 5,14 GiB; repo: 5,5 GB) |

## Arquitectura y entrenamiento

La arquitectura combina un backbone de tipo Qwen3.5 con capas Gated DeltaNet (atención lineal recurrente) y un decodificador de texto, más un tower de visión para entradas de imagen y vídeo. Sobre ese backbone se añade un readout de decisión que produce respuestas estructuradas (Choice, Yes/No, Score) en lugar de texto generativo. El checkpoint se sirve con `trust_remote_code=False` mediante el runtime nativo D3 de vLLM.

La cuantización W8A8 se aplicó a 200 proyecciones del decodificador de texto (3,57B parámetros) partiendo de los shards BF16 originales del commit `df99bf4ca4418bc6908ee68e9b7479af1f3b8800` de vllm-sr/d3-mini. Se usó cuantización round-to-nearest, simétrica por canal en pesos, sin calibración ni fine-tuning. El tower de visión, los embeddings, las puertas a/b de Gated DeltaNet y el readout de decisión mantienen precisión original; el readout es byte a byte idéntico al del modelo base. El tokenizer, processor y configuración orientados a vLLM se adaptaron de OpenTensorLab/d3-mini-W4A16-AutoRound (commit `928b8917`).

## Capacidades

- Clasificación zero-shot estructurada: preguntas Choice con hasta 255 opciones, preguntas Yes/No y preguntas Score.
- Entrada multimodal: texto, JSON de estado, imágenes y vídeo.
- Razonamiento de decisión en un solo paso (system-one), sin cadena de pensamiento generativa.
- Serving mediante la ruta `/v1/systemone` de vLLM con el runtime nativo D3.
- Compatible con el kernel CUTLASS INT8 de vLLM en GPUs Ampere (probado en RTX 3090).
- Carga con `trust_remote_code=False` y configuración de cuantización en `config.json`.
- No soporta generación de texto libre ni tool calling en el sentido habitual; la salida es una decisión estructurada.

## Casos de uso

- Enrutamiento semántico de peticiones en un router de modelos: el modelo evalúa el estado de la conversación y decide a qué modelo o herramienta derivar la petición, aprovechando las preguntas Choice de hasta 255 opciones para cubrir un catálogo amplio de rutas.
- Clasificación de tickets de soporte: con una pregunta Choice sobre categorías y una pregunta Score sobre urgencia, se obtiene una etiqueta y una prioridad en una sola llamada, con latencias p95 inferiores a 300 ms en RTX 3090.
- Moderación de contenido multimodal: preguntas Yes/No sobre imágenes o vídeo permiten filtrar contenido antes de pasarlo a un modelo generativo, con coste de cómputo muy inferior al de un LLM completo.
- Verificación de calidad en pipelines de datos: preguntas Score sobre pares estado-pregunta permiten puntuar automáticamente respuestas o anotaciones sin generar texto.
- Control de agentes en bucle: el modelo actúa como "system-one" que decide si continuar, detenerse o cambiar de herramienta a partir del JSON de estado del agente, reduciendo la latencia frente a un LLM de razonamiento.
- Filtrado previo en sistemas RAG: preguntas Yes/No sobre si un documento recuperado es relevante para la consulta, con soporte de imágenes para documentos escaneados.
- Evaluación de vídeo en tiempo casi real: el smoke test de vídeo en RTX 3090 confirma que el modelo procesa entradas de vídeo en la misma ruta de serving.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a la model card del modelo base (vllm-sr/d3-mini) para las puntuaciones upstream. Los únicos datos medidos son los smoke tests de serving en RTX 3090:

| Medicion | Resultado |
|---|---|
| Petición de texto con 255 opciones, p95 | 297,3 ms |
| Petición de imagen con 30 opciones, p95 | 46,8 ms |
| Memoria GPU atribuida al proceso del motor vLLM | 8.566 MiB |

Cada medición de latencia usó 20 peticiones secuenciales tras warm-up en una única RTX 3090, con 1,5 GiB de KV cache. Una petición de 256 opciones devolvió HTTP 400; la ruta OpenAI-style `/v1/decisions` devolvió HTTP 501 con este checkpoint en vLLM 0.35.0.

## Requisitos de hardware

- VRAM estimada: unos 8,5 GiB de memoria del motor vLLM en RTX 3090 con 1,5 GiB de KV cache y `--max-model-len 32000`; el repo pesa 5,5 GB y los shards del backbone 5,14 GiB.
- GPU recomendadas: RTX 3090 (Ampere, probada oficialmente con el kernel CUTLASS INT8); GPUs Ampere o superiores con soporte de INT8 en CUTLASS.
- Cabe en GPU de consumo: sí, en RTX 3090 (24 GB); no hay datos para GPUs con menos de 12 GB.
- Opciones de despliegue: vLLM 0.35.0 con `VLLM_STRICT_QUANT_SCHEME=1`, `--dtype bfloat16`, `--linear-backend cutlass`, `--skip-mm-profiling`; runtime nativo D3 de vLLM. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: p95 de 297,3 ms para 255 opciones en texto y 46,8 ms para 30 opciones en imagen (20 peticiones secuenciales tras warm-up en RTX 3090); throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| prolix-oc/d3-mini-W8A8-INT8 | 4,54B | 32.000 | W8A8 INT8 | Apache-2.0 | Este checkpoint; serving en vLLM D3 |
| vllm-sr/d3-mini (base) | 4,54B | No disponible | BF16 | Apache-2.0 | Modelo original; mayor uso de VRAM |
| OpenTensorLab/d3-mini-W4A16-AutoRound | 4,54B | No disponible | W4A16 AutoRound | No disponible | Cuantización de 4 bits; de aquí se adaptaron tokenizer y configuración |
| prolix-oc/d3-nano-W8A8-INT8 | No disponible | No disponible | W8A8 INT8 | No disponible | Checkpoint hermano de menor tamaño |

No se dispone de datos de benchmarks comparativos entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- El modelo no genera texto libre: solo responde preguntas estructuradas Choice, Yes/No y Score; no es apto para tareas generativas.
- Límite duro de 255 opciones por pregunta Choice; 256 opciones devuelve HTTP 400.
- La ruta `/v1/decisions` (OpenAI-style) devuelve HTTP 501 con este checkpoint en vLLM 0.35.0; hay que usar `/v1/systemone`.
- La cuantización se hizo sin calibración ni fine-tuning, por lo que puede haber degradación de precisión frente al BF16 original; no se publican métricas de esa degradación.
- Idiomas soportados no declarados en los metadatos del Hub.
- Riesgo de sesgo y alucinación no evaluado en la información disponible; al ser un modelo de decisión, los errores se manifiestan como clasificaciones incorrectas.
- El checkpoint está adaptado a vLLM 0.35.0 y al kernel CUTLASS INT8 en Ampere; el comportamiento en otras versiones o backends no está verificado.
- Licencia Apache-2.0 con LICENSE y NOTICE heredados de la release original de vLLM Semantic Router Team; uso comercial permitido con las obligaciones habituales de atribución.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; es una cuantización comunitaria, no oficial del equipo upstream.

## Enlaces

- Hugging Face: https://huggingface.co/prolix-oc/d3-mini-W8A8-INT8
- Modelo base: https://huggingface.co/vllm-sr/d3-mini
- Commit de los shards BF16 de origen: https://huggingface.co/vllm-sr/d3-mini/tree/df99bf4ca4418bc6908ee68e9b7479af1f3b8800
- Checkpoint del que se adaptaron tokenizer y configuración: https://huggingface.co/OpenTensorLab/d3-mini-W4A16-AutoRound/tree/928b8917141a328f6b225a3fccf1c3ffdde5bc2f
- Documentación del runtime D3 en vLLM: https://docs.vllm.ai/en/v0.35.0/models/structured_decisions_models/
- Checkpoint hermano: https://huggingface.co/prolix-oc/d3-nano-W8A8-INT8
