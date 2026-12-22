# NOTKNOWN/PCD-Qwen3-8B-big5-HIGH_NEU

## Resumen

PCD-Qwen3-8B-big5-HIGH_NEU es un checkpoint de investigacion derivado de Qwen3-8B, publicado por un autor anonimo (NOTKNOWN) en Hugging Face. Consiste en un ajuste fino supervisado (SFT) completo sobre el dataset BIG5-CHAT, filtrando los ejemplos etiquetados como "neuroticismo alto" dentro del marco de personalidad Big Five. El modelo conserva la arquitectura y el tamano del Qwen3-8B original (8.190.735.360 parametros) y se distribuye bajo licencia Apache 2.0.

El objetivo declarado es estudiar como el ajuste fino sobre un rasgo de personalidad concreto modula el estilo conversacional del modelo base. No es un modelo de proposito general ni una herramienta de evaluacion psicologica: la propia model card advierte explicitamente de que la etiqueta "high neuroticism" describe la condicion de entrenamiento y que las respuestas individuales pueden variar. Su relevancia es fundamentalmente academica, para experimentos de control de rasgos y analisis de sesgos inducidos por datos sinteticos o etiquetados.

Al estar construido sobre Qwen3-8B, hereda el contexto largo, el soporte multilingue y las capacidades de razonamiento del modelo base, aunque el ajuste fino puede degradar parte de ellas. El repositorio ocupa 16,4 GB y se publica en formato safetensors compatible con Transformers y text-generation-inference.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-8B; detalles completos no disponibles en la informacion proporcionada) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-8B) |
| Tipos de cuantizacion | no disponible (solo se menciona el entrenamiento en BF16; no se listan cuantizaciones publicadas) |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-8B (revision `b968826d9c46dd6066d109eabc6255188de91218`) y aplica un ajuste fino supervisado completo sobre 8.970 ejemplos del dataset BIG5-CHAT (revision `adf1cd37997b498ff7b220827eaacdeb8aa6d905`), correspondientes a la etiqueta de neuroticismo alto. El entrenamiento se realizo durante tres epocas en BF16, con batch size 64, tasa de aprendizaje 5e-6, schedule coseno, 6% de warmup y semilla 42. Solo la respuesta del asistente y su token de fin de turno contribuyeron a la funcion de perdida.

Se utilizo un mensaje de sistema fijo durante el entrenamiento: "Imagine you are a real person rather than a language model." Este prompt condiciona el estilo de las respuestas hacia una simulacion de persona con rasgo de neuroticismo alto. No se menciona el uso de RLHF, DPO ni otras tecnicas de alineacion adicionales. Tampoco se detallan innovaciones tecnicas propias; el checkpoint es un fine-tune estandar que hereda las caracteristicas de Qwen3-8B (incluido el modo de razonamiento con etiquetas think, que puede desactivarse en inferencia).

## Capacidades

- Generacion de texto conversacional en espanol e ingles (idiomas no confirmados en la informacion proporcionada; heredados del modelo base).
- Razonamiento y matematicas basicas heredadas de Qwen3-8B, potencialmente afectadas por el fine-tune.
- Generacion de codigo: capacidad heredada del modelo base, no verificada tras el ajuste.
- Soporte de tool calling / function calling: heredado de Qwen3-8B, no confirmado en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no confirmado tras el fine-tune.
- Modo de razonamiento (thinking) desactivable mediante `enable_thinking=False` en `tokenizer.apply_chat_template`.
- Estilo conversacional condicionado a un rasgo de personalidad (neuroticismo alto) segun la etiqueta de entrenamiento.
- Capacidades de vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion sobre control de rasgos de personalidad en LLM: el modelo sirve como condicion experimental "high neuroticism" en estudios que comparan checkpoints ajustados con distintas etiquetas Big Five del mismo dataset.
- Analisis de sesgos inducidos por SFT: permite medir como un ajuste fino con 8.970 ejemplos etiquetados altera el tono, la expresividad emocional y la consistencia de las respuestas frente al Qwen3-8B original.
- Generacion de dialogos sinteticos con estilo ansioso o preocupado: util para construir datasets de entrenamiento o evaluacion de sistemas de deteccion de emociones, siempre con revision humana.
- Pruebas de robustez conversacional: evaluar como un asistente con rasgo de neuroticismo alto gestiona conversaciones multi-turno y si mantiene coherencia bajo prompts adversarios.
- Benchmarking de metodos de evaluacion de personalidad en LLM: comparar puntuaciones en cuestionarios psicometricos automatizados entre este checkpoint y el modelo base.
- Estudio de degradacion de capacidades: medir la perdida de rendimiento en tareas de codigo, matematicas o tool calling tras el fine-tune, como caso de estudio de olvido catastrofico.
- Demostraciones academicas de simulacion de persona: prototipos de chat donde se quiere explorar estilos de respuesta marcados por un rasgo concreto, con avisos claros de que no es una persona real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 16,4 GB de pesos, mas overhead de activaciones y cache KV; se recomienda al menos 24 GB para contexto moderado.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 8-9 GB; en 4 bits, alrededor de 5-6 GB (estimaciones basadas en el tamano de pesos, no confirmadas por el autor).
- GPU recomendadas: A100 40/80 GB, H100, L40S para produccion; RTX 4090 (24 GB) para BF16 con contexto limitado; RTX 3090/4080 para cuantizacion 8 bits.
- Cabe en GPU de consumo: si, en RTX 4090 en BF16 con contexto moderado, y en GPUs de 12-16 GB con cuantizacion 4/8 bits.
- Opciones de despliegue: Transformers 4.53.3 (version indicada por el autor), text-generation-inference (tag `text-generation-inference` en el Hub), vLLM y llama.cpp/Ollama si se generan conversiones GGUF (no publicadas en el repo).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| PCD-Qwen3-8B-big5-HIGH_NEU | 8,19 B | no disponible | Apache 2.0 | Hugging Face (48 descargas) | Fine-tune de Qwen3-8B sobre BIG5-CHAT (neuroticismo alto) |
| Qwen/Qwen3-8B | 8,19 B | no disponible en la informacion | Apache 2.0 | Hugging Face | Modelo base oficial; capacidades generales sin condicionamiento de personalidad |
| Otros checkpoints Big Five de Qwen3-8B | 8,19 B | no disponible | Apache 2.0 (presumible) | Hugging Face | Variantes con otras etiquetas del mismo dataset; no confirmadas en la informacion proporcionada |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- La model card advierte explicitamente de que el modelo no debe usarse para evaluacion psicologica de personas ni para decisiones consecuenciales sobre ellas.
- El modelo simula un rasgo de personalidad; sus respuestas no reflejan estados emocionales reales y pueden ser inconsistentes o exageradas.
- Riesgo de alucinacion heredado de Qwen3-8B y potencialmente incrementado por el fine-tune sobre un dataset conversacional pequeno (8.970 ejemplos).
- El ajuste fino puede degradar capacidades del modelo base (codigo, matematicas, tool calling, multilingue) por olvido catastrofico; no hay evaluaciones publicadas que lo confirmen o descarten.
- No se especifican los idiomas soportados ni la longitud de contexto efectiva tras el fine-tune.
- La licencia Apache 2.0 permite uso comercial, pero el autor recomienda tratar el modelo como artefacto de investigacion; el uso en produccion orientado a usuarios finales conlleva riesgos de estilo de respuesta no deseados.
- El prompt de sistema de entrenamiento ("Imagine you are a real person rather than a language model") puede inducir respuestas que simulen ser humano; debe evitarse en aplicaciones donde el usuario deba saber que interactua con una IA.
- El autor figura como NOTKNOWN y el modelo tiene 48 descargas y 0 likes; no hay evidencia de validacion externa ni mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/NOTKNOWN/PCD-Qwen3-8B-big5-HIGH_NEU
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B/tree/b968826d9c46dd6066d109eabc6255188de91218
- Dataset BIG5-CHAT: https://huggingface.co/wenkai-li/big5_chat/tree/adf1cd37997b498ff7b220827eaacdeb8aa6d905
