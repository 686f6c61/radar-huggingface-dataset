# OmniDimen/OmniDimen-e-GGUF

## Resumen

OmniDimen-e es un modelo de lenguaje de tipo transformer denso, con 26.895.998.464 parámetros (aproximadamente 27B), desarrollado por OmniDimen como un ajuste fino de Qwen/Qwen3.8-27B. Está especializado en reconocimiento de emociones y generación de texto emocionalmente consciente, y mantiene las capacidades generales del modelo base (razonamiento, código, matemáticas y visión) gracias a que conserva la arquitectura y el proyector multimodal originales.

La versión aquí descrita, OmniDimen-e-GGUF, es la distribución cuantizada del modelo en formato GGUF, publicada para facilitar el despliegue en entornos de inferencia locales y en motores de servicio de alto rendimiento. Incluye cuantizaciones F16, Q8_0, Q6_K y Q4_K_M, además de un proyector de visión separado (mmproj-F16.gguf) necesario para la entrada de imágenes.

El modelo resulta relevante porque combina una ventana de contexto nativa de 262.144 tokens, extensible hasta 1.000.000 mediante escalado RoPE (YaRN), con soporte de tool calling, modo de razonamiento y decodificación especulativa multi-token (MTP). Su licencia MIT facilita el uso comercial, y su tamaño de 27B permite desplegarlo en una sola GPU de gama alta o en configuraciones consumer con cuantización Q4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3.8-27B), con codificador de visión y proyector multimodal |
| Parametros totales | 26.895.998.464 (~27B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens nativos; extensible a 1.000.000 con RoPE scaling (YaRN) |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q4_K_M (GGUF); pesos completos en safetensors |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (F16 en dos partes, Q8_0, Q6_K, Q4_K_M) y safetensors |
| Modelo base | Qwen/Qwen3.8-27B (ajustado como OmniDimen/OmniDimen-e) |
| Proyector de visión | mmproj-F16.gguf (~0,86 GB) |
| Tamaño del repositorio | 122,0 GB |

## Arquitectura y entrenamiento

OmniDimen-e es un ajuste fino del modelo Qwen3.8-27B, un transformer denso de aproximadamente 27B parámetros. Conserva la arquitectura del modelo base, incluido el codificador de visión y el proyector multimodal, lo que le permite procesar entradas de imagen además de texto. El ajuste fino está orientado a reconocimiento de emociones y generación de texto emocionalmente consciente, según indica la model card del autor.

La información disponible no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO en el ajuste. El modelo base Qwen3.8 incorpora modo de razonamiento (thinking mode) y decodificación especulativa multi-token (MTP), capacidades que OmniDimen-e hereda y que se reflejan en las configuraciones de servicio recomendadas (por ejemplo, `--reasoning-parser qwen3` y `--speculative-algo NEXTN` en SGLang). La model card recomienda mantener al menos 128K tokens de contexto para preservar las capacidades de razonamiento del modelo.

## Capacidades

- Generación de texto y conversación multi-turno con contexto largo (hasta 262K tokens nativos).
- Reconocimiento de emociones y generación de texto emocionalmente consciente (especialidad del ajuste fino).
- Razonamiento explícito mediante modo de pensamiento (etiquetas think), con parser dedicado en SGLang y vLLM.
- Capacidades de código y matemáticas heredadas del modelo base Qwen3.8.
- Visión: procesamiento de imágenes mediante el proyector mmproj-F16.gguf.
- Tool calling / function calling, con soporte de parser `qwen3_coder` en SGLang y vLLM.
- Razonamiento multi-paso y uso en agentes.
- Decodificación especulativa multi-token (MTP) para acelerar la inferencia.
- Capacidades multilingües limitadas a chino e inglés según la model card.

## Casos de uso

- Análisis de sentimiento y emoción en atención al cliente: el modelo puede clasificar y responder a conversaciones multi-turno con matices emocionales, aprovechando su ventana de 262K tokens para hilos largos de soporte.
- Moderación de comunidades y redes sociales: detección de tono emocional y riesgo en publicaciones o comentarios, con generación de respuestas empáticas automatizadas.
- Asistentes conversacionales con memoria extensa: despliegue en Ollama o LM Studio con la cuantización Q4_K_M (~15,4 GB) para mantener contexto largo en equipos con una sola GPU consumer de 24 GB.
- Generación de contenido emocionalmente adaptado: redacción de mensajes de marketing, comunicación interna o textos de acompañamiento ajustando el tono emocional según el público.
- Análisis multimodal de documentos con carga emocional: uso del proyector de visión para interpretar capturas, gráficos o imágenes junto con texto en tareas de evaluación de clima laboral o experiencia de usuario.
- Pipelines de agentes con tool calling: integración vía API compatible con OpenAI en SGLang o vLLM, con parser de herramientas, para flujos que combinan razonamiento y llamadas a funciones externas.
- Investigación en psicolingüística y evaluación de modelos: experimentación con el modo de razonamiento y contexto extendido (hasta 1M con YaRN) para estudiar cómo los LLM representan y generan emoción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (pesos, sin contar KV cache):
  - F16: ~50 GB en dos ficheros (27,8 GB + 22,3 GB).
  - Q8_0: ~26,6 GB.
  - Q6_K: ~20,6 GB.
  - Q4_K_M: ~15,4 GB.
  - Proyector de visión adicional: ~0,86 GB.
- GPU recomendadas: A100 80 GB o H100 para F16 y contexto completo; A100 40 GB o RTX 4090 (24 GB) para Q4_K_M o Q6_K con contexto reducido.
- Cabe en GPU consumer: sí, con Q4_K_M (~15,4 GB) en RTX 4090, RTX 3090 o GPUs de 24 GB; Q6_K (~20,6 GB) también es viable en 24 GB con contexto moderado.
- El contexto nativo de 262K tokens requiere una KV cache considerable; la model card advierte de posibles errores OOM y recomienda reducir la ventana si ocurren.
- Opciones de despliegue: SGLang y vLLM (recomendados para producción y alto throughput), LM Studio, Ollama y PocketPal para GGUF; PyTorch con safetensors.
- Latencia y throughput: no disponibles en la información proporcionada. La model card indica que el rendimiento varía significativamente entre frameworks y recomienda usar las versiones más recientes.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Especialidad |
|---|---|---|---|---|---|
| OmniDimen-e | ~27B (denso) | 262K (1M con YaRN) | MIT | GGUF, safetensors | Emoción y texto emocionalmente consciente, visión |
| Qwen3.8-27B (modelo base) | ~27B (denso) | 262K (1M con YaRN) | según Qwen | safetensors | Propósito general, razonamiento, visión |
| Alternativas de ~27B de propósito general | no disponible | no disponible | no disponible | no disponible | no disponible |

La información disponible solo permite comparar con el modelo base Qwen3.8-27B, del que OmniDimen-e hereda arquitectura, contexto y capacidades generales, diferenciándose por el ajuste fino en emoción y por la distribución en GGUF con licencia MIT.

## Limitaciones y advertencias

- Idiomas soportados limitados a chino e inglés; el rendimiento en castellano no está documentado y probablemente sea inferior.
- Riesgo de alucinación inherente a los modelos de ~27B, especialmente en tareas de razonamiento largo o con contexto muy extenso.
- El ajuste fino en emoción puede introducir sesgos en la percepción y generación de tono emocional; no se han publicado evaluaciones de sesgo.
- El contexto nativo de 262K y la extensión a 1M con YaRN pueden degradar la calidad si no se mantiene al menos 128K tokens, según la model card.
- La cuantización Q4_K_M reduce la precisión; para tareas sensibles al matiz emocional se recomienda Q6_K o superior.
- La licencia MIT permite uso comercial, pero el modelo base Qwen3.8 puede tener sus propias condiciones que conviene revisar.
- El repositorio GGUF tiene 122 GB; la descarga de F16 requiere espacio en disco considerable y dos ficheros que deben cargarse conjuntamente.
- No se han publicado benchmarks que validen el rendimiento del ajuste fino frente al modelo base.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/OmniDimen/OmniDimen-e-GGUF
- Pesos completos en safetensors: https://huggingface.co/OmniDimen/OmniDimen-e
- LM Studio: https://lmstudio.ai/
- Ollama: https://ollama.com/
- PocketPal: https://github.com/a-ghorbani/pocketpal-ai
- SGLang: https://github.com/sgl-project/sglang
- Documentación de instalación de SGLang: https://docs.sglang.ai/get_started/install.html
- vLLM: https://github.com/vllm-project/vllm
- Documentación de instalación de vLLM: https://docs.vllm.ai/en/stable/getting_started/installation/index.html
- Documentación de vLLM: https://docs.vllm.ai/en/stable/
