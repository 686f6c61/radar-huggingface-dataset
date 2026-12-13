# shashank421/sys1-qwen35-9b-track2-v1

## Resumen

`shashank421/sys1-qwen35-9b-track2-v1` es un ajuste fino (SFT + merge de especialistas) del modelo base `Qwen/Qwen3.5-9B`, publicado por el usuario shashank421. Su objetivo declarado es la extracción de JSON estructurado en modo "System-1", es decir, sin razonamiento explícito previo: la plantilla de chat lleva `enable_thinking=False` incrustado y el modelo emite directamente el objeto JSON (el token 1 es `{` en el 100 % de los casos según la model card). Está pensado para tareas de `json-extraction` y `structured-output` en pipelines de producción.

Arquitectura híbrida de 32 capas (24 Gated DeltaNet + 8 Gated Full Attention) con 8.953.803.264 parámetros totales, justo por debajo del umbral de 9.000 millones, y una ventana de contexto nativa de 262.144 tokens. Se distribuye en safetensors en bfloat16 (17,9 GB de repositorio) bajo licencia Apache 2.0 y es servible directamente con vLLM sin flags personalizados.

Es relevante porque combina una arquitectura de atención híbrida (lineal + completa) con un ajuste orientado a salida estructurada determinista, un patrón habitual en pipelines de extracción de datos donde el coste de un token de razonamiento innecesario es prohibitivo. El modelo solo declara soporte de inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen3_5ForCausalLM` (`model_type: qwen3_5_text`), híbrida: 24 capas Gated DeltaNet + 8 capas Gated Full Attention (32 capas totales) |
| Parametros totales | 8.953.803.264 (8,9538 B: 8.953.799.424 en bfloat16 + 3.840 escalares float32 de Gated DeltaNet) |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | 262.144 tokens nativos (`max_position_embeddings: 262144`) |
| Tipos de cuantizacion | no disponible (el repositorio solo publica pesos en bfloat16; no se listan GGUF ni AWQ/GPTQ) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-9B` y conserva su arquitectura híbrida de 32 capas: 24 capas con Gated DeltaNet (atención lineal con estado recurrente) y 8 capas con Gated Full Attention. Esta mezcla reduce el coste de atención en secuencias largas manteniendo capacidad de atención global en una fracción de las capas, lo que explica la ventana nativa de 262.144 tokens. El recuento exacto de parámetros incluye 3.840 escalares en float32 correspondientes a los componentes Gated DeltaNet.

El proceso de ajuste se describe como "Multi-GPU Shared Trunk SFT + 5-Pod Parallel Specialist/GRPO/DPO Branch-Train-Merge": un tronco compartido entrenado con SFT supervisado en múltiples GPU, seguido de cinco ramas especialistas entrenadas en paralelo (con GRPO y DPO) y fusionadas mediante branch-train-merge. La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni los hiperparámetros de RLHF/DPO, por lo que esos datos no están disponibles. La innovación principal declarada es la plantilla de chat "System-1": `enable_thinking=False` está incrustado tanto en `tokenizer_config.json` como en `chat_template.jinja`, de modo que el modelo no emite etiquetas think y arranca la respuesta con `{` en el 100 % de los casos según el autor.

## Capacidades

- Generación de texto conversacional en inglés.
- Extracción de JSON estructurado y salida estructurada determinista (token inicial `{` en el 100 % de los casos según la model card).
- Modo System-1: sin razonamiento explícito, sin etiquetas think, sin flags ni kwargs personalizados.
- Compatible con `endpoints_compatible` y servible con vLLM de forma nativa.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el ajuste está orientado explícitamente a respuestas directas sin cadena de pensamiento.
- Capacidades multilingües: limitadas al inglés según la model card.
- Visión, audio u otras modalidades: no disponible.

## Casos de uso

- Extracción de campos desde documentos: dado un texto libre (contratos, facturas, correos), el modelo devuelve un JSON con el esquema solicitado sin tokens de razonamiento intermedios, lo que reduce latencia y coste por petición en pipelines de ingesta.
- Enriquecimiento de datos a gran escala: al arrancar siempre con `{` y no generar etiquetas think, la salida se puede parsear directamente con `json.loads` sin limpieza previa, simplificando el procesamiento por lotes.
- Clasificación y etiquetado estructurado: conversión de reseñas o tickets en objetos JSON con categoría, sentimiento y entidades, aprovechando la ventana de 262.144 tokens para procesar lotes de documentos largos en una sola llamada.
- Normalización de registros para ETL: transformación de formatos heterogéneos a un esquema JSON canónico antes de cargar en un almacén de datos, con la ventaja de que el modo System-1 evita divagaciones que rompan el parseo.
- Backend de funciones en asistentes: uso del modelo como extractor de argumentos para llamadas a herramientas, devolviendo la estructura de parámetros esperada por la función destino.
- Despliegue en vLLM en producción: con `vllm serve shashank421/sys1-qwen35-9b-track2-v1 --max-model-len 131072` se obtiene un endpoint compatible con la API de OpenAI sin configuración adicional, adecuado para servicios de extracción de baja latencia.
- Procesamiento de documentos largos: gracias a los 262.144 tokens de contexto nativo, se pueden pasar informes completos o expedientes extensos sin troceado previo y pedir un único JSON resumen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 18 GB solo para pesos, más caché KV y overhead del runtime; con la ventana completa de 262.144 tokens el consumo de memoria de atención crece de forma significativa, por lo que conviene limitar `--max-model-len` (la model card propone 131.072).
- GPU recomendadas: A100 40/80 GB, H100 80 GB o L40S 48 GB para contexto largo; en GPUs de 24 GB (RTX 4090, RTX 3090) los pesos en bf16 no caben completos y requerirían cuantización, para la cual no se publican artefactos.
- Cabe en GPU de consumo: no en bf16 con la configuración publicada; no hay pesos GGUF/AWQ/GPTQ oficiales que permitan reducir la huella.
- Opciones de despliegue: vLLM es la vía documentada por el autor (`vllm serve ... --max-model-len 131072`); también es cargable con transformers. No se documentan recetas para llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `shashank421/sys1-qwen35-9b-track2-v1` | 8,95 B | 262.144 | Extracción JSON System-1 (fine-tune) | Apache 2.0 | Hugging Face, vLLM nativo |
| `Qwen/Qwen3.5-9B` (modelo base) | ~9 B | 262.144 | Modelo generalista | Apache 2.0 | Hugging Face |
| Alternativas especializadas en salida estructurada de ~7-9 B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación cuantitativa de rendimiento frente al modelo base y frente a otros extractores especializados no está disponible: el autor no publica benchmarks ni métricas de exactitud de esquema.

## Limitaciones y advertencias

- Solo declara inglés; el rendimiento en castellano u otros idiomas no está evaluado y puede degradarse.
- El ajuste prioriza la salida estructurada y el modo sin razonamiento; tareas que requieran cadena de pensamiento o razonamiento matemático complejo probablemente rindan peor que el modelo base.
- Riesgo de alucinación inherente a los modelos generativos: puede inventar valores de campos ausentes en el texto de entrada; conviene validar el JSON contra un esquema (por ejemplo, Pydantic o JSON Schema) antes de consumirlo.
- Sesgos: no se documenta ningún análisis de sesgos ni de datos de entrenamiento, por lo que no es posible evaluar su comportamiento en dominios sensibles.
- Al ser un merge de especialistas entrenados con GRPO/DPO, puede presentar deriva respecto al modelo base en capacidades generales no relacionadas con la extracción estructurada.
- Sin cuantizaciones publicadas, el despliegue en hardware de consumo queda sin receta oficial.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria ni reportes independientes de calidad.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shashank421/sys1-qwen35-9b-track2-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Documentación de vLLM: https://docs.vllm.ai
- No se han encontrado en la búsqueda web papers, blogs, repositorios ni demos adicionales asociados a este modelo.
