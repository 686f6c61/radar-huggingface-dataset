# Xylolabs/LemonDecider-4B-preview-Tenstorrent-Tensix

## Resumen

LemonDecider-4B-preview-Tenstorrent-Tensix es una exportación cuantizada del modelo de decisión `inclusionAI/LemonDecider-4B-preview`, publicada por Xylolabs. No es un modelo generativo de texto al uso: responde preguntas de decisión tipadas sobre un estado de texto o JSON y devuelve probabilidades calibradas, una probabilidad sí/no (`noul`) o una puntuación ordinal en un único forward pass, sin generar texto ni mantener bucle de conversación.

El modelo base es un Qwen3.5-4B híbrido (atención lineal combinada con atención completa periódica) al que se añade una cabeza de lectura lineal sobre el estado oculto final, con capacidad para hasta 255 opciones por pregunta y una ventana de 262.144 tokens por pregunta. Xylolabs exporta los pesos en los formatos de bloque `bfloat8_b` (`bfp8/`) y `bfloat4_b` (`bfp4/`) propios de Tenstorrent Tensix, pensados para ejecutarse en hardware Tensix o mediante el runner `tensix-runner`.

La relevancia actual está en el nicho: clasificación y decisión estructurada con contexto muy largo, cuantización de bloques específica para aceleradores Tenstorrent y una licencia permisiva (Apache 2.0 en el backbone, MIT en los componentes del protocolo de decisión). El repositorio ocupa 16,8 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Qwen3.5-4B (atención lineal + atención completa periódica) con cabeza de lectura lineal para clasificación de decisiones |
| Parámetros totales | 4B (según el nombre del modelo base); número exacto no disponible |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens por pregunta (plantilla incluida); 1-255 opciones por pregunta |
| Tipos de cuantización | `bfloat8_b` (bfp8) y `bfloat4_b` (bfp4) de Tenstorrent Tensix; pesos BF16 en el modelo base, post-procesado de probabilidades en FP32 |
| Idiomas soportados | No disponibles (la evaluación de precisión cubre EN/ZH/KO) |
| Licencia | Apache 2.0 (backbone, Qwen3.5, Copyright 2026 Alibaba Cloud) y MIT (componentes del protocolo de decisión, Copyright 2026 Denis Yarats) |
| Formato de pesos | Safetensors en subcarpetas `bfp8/` y `bfp4/`; también `quant4.json` para `tensix-runner` |

## Arquitectura y entrenamiento

El backbone es Qwen3.5-4B en configuración híbrida: capas de atención lineal intercaladas con capas de atención completa periódica. Sobre el estado oculto del último token no de relleno se aplica una cabeza de lectura lineal que produce distribuciones sobre hasta 255 opciones, una probabilidad afirmativa (`noul`) o una distribución ordinal sobre una lista ordenada de criterios. Las capas de atención completa usan atención no causal con SDPA. Los pesos de visión del backbone (`backbone.visual.*`, 297 tensores, 0,67 GB) se omiten porque el modelo es solo texto.

La cuantización de Xylolabs afecta a 248 matrices de lenguaje, mientras que la lectura, los embeddings, las normalizaciones y los parámetros SSM permanecen en BF16/FP32. El payload empaquetado es de 5,07 GB en `bfp8` y 3,28 GB en `bfp4` (menos de 4,5 bits por peso en el caso bfp4). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Clasificación de decisiones tipadas: preguntas `choice` con 1-255 opciones nombradas, devolviendo probabilidades por opción, la opción seleccionada y una confianza en [0, 1].
- Preguntas booleanas (`noul`): probabilidad de respuesta afirmativa, con criterios opcionales para describir los significados falso y verdadero.
- Puntuación ordinal (`score`): lista ordenada de 2-255 descripciones, devolviendo el nivel esperado (base cero) y su distribución, que no tiene por qué ser entera.
- Procesamiento de estado en texto libre, listas o JSON estructurado; cada pregunta ve el estado completo.
- Hasta 256 preguntas nombradas por petición, respondidas de forma independiente.
- Contexto de 262.144 tokens por pregunta sin truncado silencioso: si se excede, lanza error.
- Sin generación de texto ni bucle de chat; una sola pasada hacia adelante por pregunta.
- Solo texto y JSON estructurado; sin capacidades de imagen, vídeo ni audio.
- No se documenta soporte de tool calling, agentes ni modo de razonamiento explícito.

## Casos de uso

- Enrutamiento de tickets de soporte: con un estado que incluya el historial completo de la incidencia, se lanzan preguntas `choice` para clasificar intención (`refund`, `delivery`, `account`) y `score` para prioridad; el contexto de 262.144 tokens permite no recortar conversaciones largas.
- Moderación de contenido: preguntas `noul` sobre si un texto contiene una categoría prohibida, con probabilidad calibrada que se puede umbralizar en producción sin generar texto intermedio.
- Extracción de decisiones sobre documentos legales o contratos: el estado puede ser el texto íntegro del contrato y las preguntas `choice` recuperan cláusulas o posturas sin necesidad de un pipeline de generación.
- Triaje de incidencias en CI/CD: dado un JSON con logs y metadatos del fallo, clasificar el tipo de error y su severidad con `choice` y `score`, integrándolo como paso de clasificación previo a la reparación automática.
- Evaluación de calidad de respuestas: comparar un estado con la respuesta de un LLM y preguntar con `noul` si cumple criterios definidos, obteniendo una señal de recompensa o filtro.
- Análisis de encuestas abiertas: clasificar respuestas de texto libre en categorías predefinidas y medir intensidad con escalas ordinales, en lotes y sin coste de generación.
- Despliegue en hardware Tenstorrent: usar las exportaciones `bfp8` o `bfp4` con `ttnn` o `tensix-runner` para inferencia de clasificación en aceleradores Wormhole o Blackhole.

## Benchmarks y rendimiento

Medido frente a PyTorch BF16 sobre 75 peticiones de decisión retenidas en EN/ZH/KO (248 matrices de lenguaje cuantizadas; lectura, embeddings, normalizaciones y parámetros SSM en BF16/FP32):

| Cuantización | Subcarpeta | Payload empaquetado | KL de decisión | Acuerdo top-1 | PCC de logits válidos | Suite de ejemplos | Notas |
|---|---|---:|---:|---:|---:|---:|---|
| Xylolabs bfp8 | `bfp8/` | 5,07 GB | 0,000112 | 100,00% (75/75) | 0,999963 | 3/3 | 248 matrices en `bfloat8_b` |
| Xylolabs bfp4 | `bfp4/` | 3,28 GB | 0,007082 | 98,67% (74/75) | 0,997890 | 3/3 | Menos de 4,5 bpw (limitado por memoria) |

Las métricas por idioma y las líneas base RTN están en `BENCHMARKS.md` y `accuracy-by-size.csv` del repositorio. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el payload empaquetado es de 5,07 GB en `bfp8` y 3,28 GB en `bfp4`; el consumo real en GPU requiere además las capas en BF16/FP32 no cuantizadas (lectura, embeddings, normalizaciones, SSM), cuyo tamaño no se detalla. Como referencia, un modelo de 4B en BF16 necesita del orden de 8 GB solo para pesos.
- GPU recomendadas: no hay lista oficial; el ejemplo de la model card usa `device="cuda:0"`, por lo que cualquier GPU CUDA con memoria suficiente debería servir. Para el modelo base en BF16, una RTX 4090 (24 GB) o una A100/H100 son opciones holgadas.
- GPU de consumo: probablemente cabe en tarjetas de 12-16 GB con las exportaciones cuantizadas, aunque no se confirma en la documentación.
- Opciones de despliegue: `transformers>=5.8,<6` con `torch>=2.9` y `safetensors>=0.8`; `ttnn` de Tenstorrent; `tensix-runner` leyendo `quant4.json`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Al ser un único forward pass por pregunta y sin generación autorregresiva, la latencia por pregunta es sustancialmente menor que la de un modelo generativo del mismo tamaño, pero no hay cifras publicadas.

## Comparativa con modelos similares

No hay comparativas publicadas en la información disponible. Como referencia estructural, el modelo base `inclusionAI/LemonDecider-4B-preview` es la alternativa directa (mismos pesos en BF16, sin cuantización Tensix), y el backbone `Qwen/Qwen3.5-4B` es el modelo generativo del que deriva; ambos comparten la ventana de 262.144 tokens, pero solo LemonDecider expone la cabeza de decisión y el protocolo de preguntas tipadas.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre ni mantiene conversaciones; cualquier uso que requiera redacción debe combinarse con otro modelo.
- Solo texto y JSON; sin visión, audio ni vídeo (los pesos visuales se eliminaron explícitamente).
- Si una petición excede el contexto de 262.144 tokens, lanza error; no hay truncado automático, lo que exige gestionar el tamaño de entrada en producción.
- La evaluación de precisión se limita a 75 peticiones en EN/ZH/KO; no hay datos para otros idiomas ni para dominios fuera de esa muestra.
- Los idiomas soportados no están declarados en la model card.
- Licencia dual: Apache 2.0 para el backbone y MIT para los componentes del protocolo de decisión; hay que respetar ambos avisos (`LICENSE`, `LICENSE.code`, `NOTICE`).
- Proyecto comunitario independiente: no está afiliado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- El ejemplo de la model card importa `model.py` desde la carpeta descargada y usa `trust_remote_code=True` en el loader del modelo base, lo que implica ejecutar código del repositorio.
- El repositorio no registra descargas ni likes, por lo que no hay evidencia comunitaria de uso en producción.
- Riesgo de alucinación no aplicable en el sentido generativo, pero las probabilidades de decisión dependen de la calibración del modelo base y de la plantilla del protocolo; no se debe añadir plantilla de chat ni dividir probabilidades por temperatura manualmente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/LemonDecider-4B-preview-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/inclusionAI/LemonDecider-4B-preview
- Repositorio `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Runner `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Backbone Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
