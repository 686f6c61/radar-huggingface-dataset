# semalt/FreeAI-v1.7-GPTQ-Int4

## Resumen

FreeAI v1.7 GPTQ Int4 es una comprobación cuantizada a 4 bits del modelo FreeAI v1.7, desarrollado por semalt (NoTrack AI). Se trata de un modelo multimodal de tipo image-text-to-text construido sobre la arquitectura Qwen3.5 MoE, con un backbone de texto de 40 capas, hidden size 2048 y atención GQA con 16 cabezas de atención y 2 cabezas KV. El checkpoint incorpora una cabeza de Multi-Token Prediction (MTP) pensada para decodificación especulativa, lo que acelera la generación en despliegues con vLLM.

El modelo cuenta con 35.951.822.704 parámetros totales según los safetensors publicados, organizados en una mezcla de expertos (MoE) con 256 expertos y 8 activos por token, lo que lo sitúa en la clase de modelos con aproximadamente 3 mil millones de parámetros activos por token (A3B). Soporta una ventana de contexto de hasta 262.144 tokens y un vocabulario de 248.320 entradas, además de entradas de visión y vídeo.

La relevancia de esta ficha radica en que es una comprobación cuantizada con GPTQ (4 bits, group_size 128) que excluye explícitamente los tensores MTP de la cuantización para preservar la tasa de aceptación de la decodificación especulativa. Está pensada para despliegue interno en vLLM con kernels Marlin sobre GPU Ampere o superior.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3.5 MoE multimodal (Qwen3_5MoeForConditionalGeneration), 40 capas, hidden size 2048, GQA 16 cabezas / 2 KV |
| Parámetros totales | 35.951.822.704 |
| Parámetros activos | 8 de 256 expertos activos por token (clase A3B, valor exacto no disponible) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantización | GPTQ 4 bits, group_size 128, desc_act false |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (6 shards, ~20 GB en disco; repo de 22,4 GB) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen3.5 MoE para generación condicional multimodal, con capacidad de procesar entradas de imagen y vídeo además de texto. El backbone de texto consta de 40 capas con hidden size 2048 y atención con query grouping (GQA) de 16 cabezas de atención y 2 cabezas KV. La capa MoE contiene 256 expertos con tamaño intermedio de 512 y activa 8 expertos por token. El vocabulario es de 248.320 tokens y la ventana de contexto alcanza los 262.144 tokens.

La innovación técnica destacable es la incorporación de una cabeza de Multi-Token Prediction (MTP), que permite decodificación especulativa en vLLM mediante el método `qwen3_5_mtp` con `num_speculative_tokens` configurable. En esta comprobación GPTQ, los tensores MTP se excluyen de la cuantización (regla dinámica `-:.*mtp.*`) para mantener la precisión de la cabeza especulativa y, con ello, su tasa de aceptación. La cuantización se generó con gptqmodel 7.12.0. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Generación de texto conversacional y razonamiento multi-turno.
- Procesamiento multimodal de imagen y vídeo (pipeline image-text-to-text).
- Generación de código y tareas de matemáticas (capacidad inferida de la familia Qwen3.5; no confirmada en la información disponible).
- Decodificación especulativa mediante cabeza MTP integrada.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado explícitamente.
- Capacidades multilingües: no disponible el listado de idiomas.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Plantilla de chat, tokenizador y preprocesadores de visión/vídeo incluidos.

## Casos de uso

- Asistencia conversacional de contexto largo: el modelo puede mantener conversaciones multi-turno con documentos extensos gracias a su ventana de 262.144 tokens, útil en atención al cliente sobre bases de conocimiento amplias.
- Análisis de documentos con imágenes: al aceptar entradas de imagen y texto, puede extraer información de capturas, formularios o gráficos y responder preguntas sobre ellos en un mismo flujo.
- Procesamiento de vídeo para resumen y descripción: el preprocesador de vídeo incluido permite generar descripciones o resúmenes de clips, aplicable a moderación de contenido o catalogación.
- Despliegue de alto rendimiento en vLLM: la combinación de cuantización GPTQ Int4 con kernels Marlin y decodificación especulativa MTP reduce el coste por token en producción sobre GPU Ampere o superior.
- Generación de código en pipelines internos: si se confirma la capacidad de tool calling, podría integrarse en asistentes de desarrollo; conviene validarlo antes de producción.
- Servicio de API interna: el modelo se usa en NoTrack.ai y Semalt.com según el autor, lo que sugiere su idoneidad para backends de API con requisitos de privacidad (tag `notrack`).
- Experimentación con arquitecturas MoE multimodales: sirve como base para investigar decodificación especulativa con MTP en modelos de ~36B totales y ~3B activos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 22,4 GB y los pesos cuantizados ~20 GB, por lo que se requiere al menos ~24 GB de VRAM para cargar los pesos, más espacio para KV cache y activaciones.
- GPU recomendadas: A100 (40/80 GB), H100, L40S; con contexto completo de 262k tokens se necesita memoria considerable para KV cache, por lo que se recomiendan GPU de 80 GB o multi-GPU.
- GPU de consumo: posible en RTX 4090 (24 GB) con contexto reducido y ajustando `--max-model-len` y `--gpu-memory-utilization`; en RTX 3090 (24 GB) igualmente ajustado.
- Requisito de kernels: los kernels Marlin para GPTQ Int4 exigen Ampere o superior (compute capability >= 8.0).
- Opciones de despliegue: vLLM (recomendado por el autor, con `--speculative-config` para MTP); otros motores no confirmados en la información disponible.
- Latencia y throughput: no disponibles; la decodificación especulativa con MTP (2 tokens especulativos en el ejemplo) está pensada para mejorar el throughput respecto a decodificación plana.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada, por lo que la comparativa cuantitativa no está disponible.

| Modelo | Parámetros totales | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| FreeAI v1.7 GPTQ Int4 | 35,95 B (MoE, 8/256 activos) | 262.144 | no disponible | Hugging Face (pesos privados para uso interno según el autor) |
| Alternativas de la familia Qwen3.5 MoE | no disponible | no disponible | no disponible | no disponible |
| Otros MoE multimodales de ~30-40B | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar el uso comercial; el autor indica que son "pesos privados para uso interno", lo que desaconseja su uso en producción sin aclaración legal.
- Idiomas soportados no documentados: el rendimiento multilingüe no está garantizado ni verificado.
- Riesgo de alucinación inherente a los modelos generativos; sin benchmarks publicados no se puede cuantificar su fiabilidad.
- La cuantización GPTQ Int4 puede degradar ligeramente la calidad respecto al modelo original en precisión completa; no se han publicado evaluaciones comparativas.
- Los tensores MTP se mantienen sin cuantizar, lo que incrementa ligeramente el tamaño frente a una cuantización completa, pero es necesario para preservar la decodificación especulativa.
- Requiere GPU Ampere o superior para los kernels Marlin; no funciona en GPU anteriores.
- El contexto de 262k tokens exige una gestión cuidadosa de la memoria KV y puede no ser viable en GPU de consumo.
- Capacidades de tool calling y agentes no confirmadas explícitamente; validar antes de integrar en pipelines automatizados.
- Modelo orientado a uso interno según su autor; la disponibilidad pública de los pesos no implica permiso de redistribución o uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/semalt/FreeAI-v1.7-GPTQ-Int4
- NoTrack.ai: https://notrack.ai
- API NoTrack: https://notrack.ai/api
- API gratuita (limitada): https://apisfreellm.com/
- Semalt: https://semalt.com
- gptqmodel: https://github.com/modelcloud/gptqmodel
