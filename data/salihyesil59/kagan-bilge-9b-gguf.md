# salihyesil59/Kagan-Bilge-9B-GGUF

## Resumen

Kagan-Bilge-9B-GGUF es la versión cuantizada en formato GGUF del modelo de chat Kagan-Bilge-9B, desarrollado por el usuario salihyesil59 sobre la base de BILGEM-AI/Bilge-9B-base (TÜBİTAK BİLGEM). Se trata de un modelo de 9.031.693.312 parámetros orientado a razonamiento y llamada de herramientas (tool calling), con un rasgo distintivo: todos sus razonamientos internos se generan en turco, mientras que la respuesta final se emite en el idioma de la pregunta (turco o inglés).

El modelo se ha ajustado mediante LoRA en cuatro fases secuenciales (SFT, RFT, DPO y DPO dirigido) sobre un dataset sintético en turco, y esta versión GGUF incorpora cuantizaciones generadas con una matriz de importancia (imatrix) calculada a partir de texto de razonamiento turco. Es relevante para desarrolladores que necesitan un modelo compacto con buen comportamiento en turco, soporte de agentes y tool calling compatible con OpenAI, y capacidad de ejecutarse en hardware de consumo mediante llama.cpp, Ollama o LM Studio.

La versión actual es v2.1, una actualización menor sobre v2 que mejora la tasa de preguntas ante información obligatoria ausente en llamadas a herramientas (del 30 % al 56 %) y añade 7,8 puntos en el conjunto de evaluación de comportamientos dirigidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con LoRA (r=64, alpha=64, todas las capas lineales); arquitectura base no detallada en la información disponible |
| Parametros totales | 9.031.693.312 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (9,6 GB), Q4_K_M (5,5 GB), IQ4_XS (5,0 GB), IQ3_XXS (3,7 GB) |
| Idiomas soportados | tr (turco), en (inglés) |
| Licencia | bilge-community-license-1.0 (other) |
| Formato de pesos | GGUF (este repositorio); safetensors bf16 en el repositorio base salihyesil59/Kagan-Bilge-9B |

## Arquitectura y entrenamiento

El modelo parte de BILGEM-AI/Bilge-9B-base y se ajusta con un único adaptador LoRA (r=64, alpha=64, aplicado a todas las capas lineales) entrenado en cuatro etapas secuenciales: SFT, RFT (Rejection Fine-Tuning), DPO y DPO dirigido. El adaptador publicado y el modelo fusionado corresponden a la salida de la última etapa.

La fase SFT utilizó 25.887 conversaciones durante 1 época, compuestas por datasets como tudum_ifeval (6.000), wiro_dolphin (3.000), atasoglu_cagri (2.000), tudum_webinstruct (1.500), tudum_fen (1.500), alican_cot (1.500), selimc_openthoughts (1.200), tudum_matematik (1.200), wiro_en (1.052), tudum_kod (1.000), uretim_arac (934), itu_fonksiyon (803), entre otros, más 2.569 conversaciones generadas internamente (resultados de herramientas, "no lo sé", skills, conversaciones cortas y multiturno). Aproximadamente una cuarta parte de las conversaciones plantean la pregunta en un idioma extranjero: pregunta y respuesta en el idioma original, razonamiento siempre en turco.

Las cuantizaciones GGUF se generaron con una matriz de importancia (imatrix) calculada a partir de texto de razonamiento en turco extraído de los datos de entrenamiento. El formato de chat emplea marcadores de rol en texto plano (`<|user|>`, `<|assistant|>`) y etiquetas think para el razonamiento, sin tokens especiales nuevos; la plantilla está embebida en el tokenizer y en los archivos GGUF (`--jinja`). El pre-tokenizer requiere la regla `tokenizer.ggml.pre = bilge`, añadida a llama.cpp en el PR #34408 (11 de diciembre de 2026).

## Capacidades

- Generación de texto conversacional en turco e inglés, con razonamiento interno siempre en turco.
- Razonamiento explícito mediante etiquetas think antes de responder.
- Llamada de herramientas compatible con OpenAI en formato Hermes: definiciones en `<tools>` dentro del turno de sistema, llamada en `<tool_call>{"name": ..., "arguments": {...}}</tool_call>`, resultado en `<tool_response>` dentro del turno `<|tool|>`.
- Compatibilidad con agentes y clientes OpenAI: `llama-server --jinja` traduce los bloques de tool call al campo `tool_calls` de la API.
- Soporte de conversaciones multiturno y de system chat.
- Capacidad de admitir desconocimiento ("no lo sé") ante preguntas sin información suficiente.
- Agent Skills (SKILL.md): sin datos de entrenamiento específicos todavía (solo unos pocos ejemplos); el uso de skills se apoya en la capacidad general de tool calling.
- Matemáticas, conocimiento general, seguimiento de instrucciones y código (según los conjuntos de entrenamiento y evaluación mencionados).

## Casos de uso

- Asistente de escritorio en turco: el modelo está pensado para integrarse en la aplicación Bilge Kağan (Windows 10/11), que busca en documentos y en la web, cita fuentes y descarga automáticamente el GGUF adecuado al hardware. La respuesta en el idioma del usuario y el razonamiento en turco encajan con este escenario.
- Agentes con tool calling en producción: al emitir llamadas en formato Hermes y ser compatible con la API de OpenAI vía `llama-server --jinja`, puede conectarse a frameworks de agentes existentes sin adaptadores personalizados.
- Atención al cliente bilingüe turco-inglés: responde en el idioma de la consulta y mantiene conversaciones multiturno, con la ventaja de que el razonamiento interno en turco puede auditarse para depurar decisiones.
- Generación y asistencia de código: el conjunto SFT incluye tudum_kod (1.000 conversaciones) e itu_jupyter (600), por lo que puede usarse como asistente de programación en entornos turco-parlantes.
- Resolución de problemas matemáticos: entrenado con tudum_matematik (1.200) y evaluado en gsm8k-tr; requiere `presence_penalty 1.0` para evitar bucles en preguntas difíciles.
- Despliegue local en equipos de consumo: las cuantizaciones IQ3_XXS (3,7 GB) e IQ4_XS (5,0 GB) permiten ejecutar el modelo en GPUs de consumo o incluso en CPU con llama.cpp, Ollama o LM Studio.
- Evaluación de razonamiento en turco: útil como referencia para investigadores que estudian cadenas de pensamiento en idiomas de bajos recursos, dado que el razonamiento se fuerza siempre en turco.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks completos en la información disponible. La model card menciona únicamente métricas internas de la actualización v2.1:

| Conjunto | Cambio v2 → v2.1 |
|---|---|
| `arac` (decisión de herramienta) | +3,8 puntos; tasa de preguntar información obligatoria ausente: 30 % → 56 % |
| `hedef2` (comportamientos dirigidos) | +7,8 puntos |
| Matemáticas, conocimiento, seguimiento de instrucciones | sin cambio estadísticamente significativo |
| gsm8k-tr (preguntas difíciles, con presence_penalty 1.0) | respuestas truncadas: 65 % → 10 %; respuestas correctas: más del doble |

## Requisitos de hardware

- VRAM estimada para inferencia (según tamaño del archivo GGUF): IQ3_XXS ≈ 3,7 GB, IQ4_XS ≈ 5,0 GB, Q4_K_M ≈ 5,5 GB, Q8_0 ≈ 9,6 GB, más overhead de contexto y KV cache.
- GPU recomendadas: no se especifican en la información disponible; por tamaño, las cuantizaciones de 4 bits caben en GPUs de consumo de 8 GB o más (por ejemplo, RTX 3060/4060/4070), y Q8_0 requiere aproximadamente 12 GB o más.
- Cabe en GPU de consumo: sí, con las cuantizaciones IQ3_XXS, IQ4_XS y Q4_K_M.
- Opciones de despliegue: llama.cpp (`llama-server --jinja`), Ollama, LM Studio y vLLM. La model card recomienda vLLM o llama.cpp frente a Transformers `generate`, porque este último no soporta `presence_penalty`.
- Latencia y throughput: no disponibles.
- Requisito de versión: llama.cpp debe incluir el PR #34408 (11 de diciembre de 2026) para la regla de pre-tokenizer `bilge`; Ollama y LM Studio necesitan una versión con ese soporte.
- Ajustes de muestreo recomendados: `temperature 0.8`, `top_p 0.95`, `presence_penalty 1.0`, `repetition_penalty 1.0`. No usar penalización de repetición distinta de 1.0: suprime el token `think` de la etiqueta de cierre y el modelo no puede cerrar el razonamiento.

## Comparativa con modelos similares

No se dispone de datos de benchmarks públicos del modelo ni de comparativas oficiales en la información proporcionada. Como referencia estructural, el modelo base es BILGEM-AI/Bilge-9B-base, del que este es un derivado ajustado; no se conocen otros modelos comparables de la misma categoría (9B, turco, tool calling) con datos verificables en la información disponible.

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Kagan-Bilge-9B-GGUF | 9,03 B | no disponible | bilge-community-license-1.0 | GGUF | Derivado comunitario, razonamiento en turco |
| BILGEM-AI/Bilge-9B-base | no disponible | no disponible | no disponible | no disponible | Modelo base oficial de TÜBİTAK BİLGEM |
| salihyesil59/Kagan-Bilge-9B | 9,03 B | no disponible | bilge-community-license-1.0 | safetensors bf16 | Mismo modelo sin cuantizar |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: el modelo incluye entrenamiento para admitir desconocimiento ("no lo sé"), pero no hay datos públicos de tasas de alucinación.
- El razonamiento siempre se produce en turco, incluso ante preguntas en inglés; esto puede afectar la calidad en tareas donde el razonamiento en inglés sería más preciso.
- Idiomas soportados limitados a turco e inglés; no hay datos sobre otros idiomas.
- Licencia: bilge-community-license-1.0 (enlace https://bilge.gov.tr/license). Las condiciones exactas de uso comercial no están detalladas en la información disponible; es necesario consultar el enlace de la licencia antes de un uso en producción.
- El modelo es un derivado independiente y no es un modelo oficial de TÜBİTAK BİLGEM.
- Sin `presence_penalty` (1.0), el modelo puede entrar en bucles de razonamiento en preguntas difíciles, repitiendo frases.
- Con `repetition_penalty` distinto de 1.0 el modelo no puede cerrar el bloque de razonamiento y la respuesta se corrompe; Ollama y LM Studio pueden aplicar 1.1 por defecto y hay que ajustarlo manualmente a 1.0.
- Transformers `generate` no soporta `presence_penalty`; para razonamientos largos se recomienda vLLM o llama.cpp.
- Agent Skills (SKILL.md) no tiene entrenamiento específico; su uso depende de la capacidad general de tool calling.
- Requiere versiones recientes de llama.cpp/Ollama/LM Studio con soporte para la regla de pre-tokenizer `bilge` (PR #34408).
- Longitud de contexto no disponible; no se puede garantizar el comportamiento en conversaciones muy largas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/salihyesil59/Kagan-Bilge-9B-GGUF
- Modelo fusionado (safetensors, bf16): https://huggingface.co/salihyesil59/Kagan-Bilge-9B
- Adaptador LoRA (PEFT): https://huggingface.co/salihyesil59/Kagan-Bilge-9B-LoRA
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia: https://bilge.gov.tr/license
- Aplicación de escritorio Bilge Kağan: https://github.com/salihyesil59/bilge-kagan-app
- Última release de la aplicación: https://github.com/salihyesil59/bilge-kagan-app/releases/latest
- PR de llama.cpp con soporte de pre-tokenizer `bilge`: https://github.com/ggml-org/llama.cpp/pull/34408
- Dataset de entrenamiento: salihyesil59/Qwen4-Turkce-Sentetik (referenciado en los metadatos; sin URL directa en la información disponible)
