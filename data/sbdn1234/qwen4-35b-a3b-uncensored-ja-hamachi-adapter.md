# sbdn1234/Qwen4-35B-A3B-Uncensored-JA-Hamachi-Adapter

## Resumen

GemDistill es un adaptador LoRA en japonés sobre el modelo base `OpenUncensored/Qwen4-35B-A3B-Uncensored` (a su vez derivado de `Qwen/Qwen4-35B-A3B`, Apache-2.0). Lo desarrolla el usuario sbdn1234 y su objetivo es corregir tres defectos específicos del modelo base en japonés: la fuga de caracteres chinos simplificados en respuestas japonesas, la tendencia a razonar en inglés en lugar de japonés y la precisión en llamadas a herramientas (tool calling).

El entrenamiento se realizó en tres etapas de SFT con aproximadamente 30.000 ejemplos nuevos generados íntegramente por un modelo profesor (Gemma 4 31B), sin usar datasets públicos existentes. El resultado es un adaptador de rango 16 que se aplica sobre el modelo base de 35.000 millones de parámetros totales con arquitectura MoE (35B-A3B, es decir, ~3.000 millones de parámetros activos por token).

Es relevante porque aborda un problema poco documentado en modelos multilingües: la contaminación cruzada entre idiomas CJK y la degradación del razonamiento en japonés, además de publicar una evaluación interna honesta con métricas cuantitativas antes y después del ajuste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (base Qwen4-35B-A3B) con atención lineal y n-gram table; adaptador LoRA |
| Parametros totales | 35B (modelo base) |
| Parametros activos | 3B (A3B, modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | LoRA en BF16; GGUF F16 (113 GB) disponible; Q4_K_M y Q8_0 desaconsejados por el autor |
| Idiomas soportados | Japonés (ja), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA); GGUF disponible en repo separado |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 35B parámetros totales con 3B activos, que incorpora atención lineal (con proyecciones `in_proj_qkv`, `in_proj_z`, `out_proj`) y una tabla n-gram. El adaptador LoRA se entrena congelando los expertos enrutados, el router y la tabla n-gram, y aplicando LoRA únicamente a `q/k/v/o_proj`, proyecciones de atención lineal y `shared_expert` (gate/up/down). Los pesos de los expertos se mantienen en INT4 simétrico con grupo 128, mientras el resto permanece en BF16.

El entrenamiento se dividió en tres etapas de SFT con datos generados por Gemma 4 31B como profesor: la primera (29.994 ejemplos, 1.855 pasos, lr 2e-5) cubre japonés básico (conversación, keigo, redacción, lectura, resumen, traducción); la segunda (5.427 ejemplos, 339 pasos, lr 1e-5) introduce razonamiento en japonés y tool calling, usando generación de trazas de razonamiento por racionalización retrospectiva (estilo STaR); la tercera (5.752 ejemplos, 359 pasos, lr 1e-5) corrige defectos detectados, en particular la deriva del razonamiento al inglés. El LoRA final se fusionó con los pesos BF16 del modelo base. Configuración LoRA común: rango 16, alpha 32, dropout 0.

## Capacidades

- Generación de texto en japonés e inglés con calidad mejorada en japonés (eliminación de caracteres simplificados chinos).
- Razonamiento en japonés mediante etiquetas think, con trazas de razonamiento que se mantienen en japonés en la mayoría de los casos.
- Tool calling / function calling con precisión mejorada (9/10 en la evaluación interna frente a 8/10 en etapas previas).
- Conversación multiturno, keigo (lenguaje honorífico japonés), redacción, lectura comprensiva, resumen y traducción.
- Razonamiento multi-paso con modo de pensamiento activable/desactivable.
- Capacidad multilingüe limitada a japonés e inglés.
- No se documentan capacidades de visión ni audio en la información disponible.

## Casos de uso

- Atención al cliente en japonés: el modelo gestiona conversaciones multiturno con registro formal (keigo) y ha sido entrenado específicamente para evitar mezclar caracteres simplificados chinos, un defecto frecuente en modelos CJK.
- Asistentes con tool calling en japonés: la tercera etapa de entrenamiento corrige errores sistemáticos en la selección de herramientas (por ejemplo, confundir una petición de envío de correo con una consulta de calendario), lo que lo hace adecuado para agentes que invocan APIs en contextos japoneses.
- Generación de documentación técnica bilingüe ja/en: útil en equipos que producen contenido en japonés a partir de fuentes en inglés, con la ventaja de que el razonamiento interno se mantiene en japonés.
- Sistemas de resumen y análisis de textos japoneses: el modelo fue entrenado con ejemplos de lectura, resumen y traducción, y su contexto de conversación permite procesar documentos extensos (longitud de contexto no disponible).
- Chatbots de dominio con razonamiento multi-paso en japonés: el modo de pensamiento permite descomponer problemas complejos antes de responder, útil en soporte técnico o consultoría.
- Investigación sobre descontaminación lingüística CJK: el modelo sirve como caso de estudio reproducible de cómo el SFT con datos sintéticos puede reducir la fuga de caracteres simplificados en modelos entrenados mayoritariamente en chino e inglés.
- Evaluación de modelos sin censura en japonés: al heredar la característica uncensored del base, puede usarse en estudios sobre comportamiento de modelos sin filtros, con las advertencias de seguridad correspondientes.

## Benchmarks y rendimiento

Evaluación interna del autor sobre 299 ejemplos holdout (sin usar en entrenamiento, modo de pensamiento desactivado):

| Métrica | Antes del ajuste | Etapa 1 | Etapa 2 | Etapa 3 (este modelo) |
|---|---|---|---|---|
| Caracteres simplificados (total) | 70 | 1 | 0 | 1 |
| Respuestas con fuga de simplificados | 12/299 | 1/299 | 0/299 | 1/299 |
| Respuestas con rechazo | 0 | 0 | 0 | 0 |
| Bucles de repetición | 0 | 3 | 2 | 3 |
| Caracteres totales generados | 72.308 | 92.935 | 80.836 | 99.717 |

Comprobación puntual con pensamiento activado (60 ejemplos):

| Métrica | Etapa 1 | Etapa 2 | Etapa 3 (este modelo) |
|---|---|---|---|
| Bloque think presente y cerrado | 58/60 | 58/60 | 59/60 |
| Respuesta alcanzada (tareas de prosa) | 49/50 | 50/50 | 50/50 |
| Bucles o cortes | 4/60 | 3/60 | 1/60 |
| Razonamiento predominantemente en inglés | 49 | 49 | 4 (no centrado en japonés) |
| Acierto en tareas de capacidad (think on / off) | 30/30 · 28/30 | 30/30 · 28/30 | 28/30 · 28/30 |
| Tool calling válido | 8/10 | 8/10 | 9/10 |
| Respuesta mantenida en japonés con valores clave | 9/10 | 10/10 | 10/10 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El GGUF F16 ocupa aproximadamente 113 GB, lo que requiere al menos 128 GB de memoria para cargarlo completo en RAM/VRAM.
- GPU recomendadas: no disponibles en la información proporcionada. Por el tamaño del modelo base (35B) y el formato F16, se necesitan GPUs de clase A100 80GB, H100 80GB o configuraciones multi-GPU.
- No cabe en GPU de consumo (RTX 4090 24GB) en F16. El autor indica que en máquinas de 16 GB de memoria se use un motor con streaming desde SSD.
- Opciones de despliegue: el autor menciona llama.cpp para GGUF (arquitectura `qwen4exp`) y llama-cli; también es aplicable como adaptador LoRA sobre el modelo base con frameworks que soporten LoRA (vLLM, TGI, etc., aunque no se especifican en la documentación).
- Latencia y throughput: no disponibles.
- Advertencia importante: las cuantizaciones Q4_K_M y Q8_0 están desaconsejadas porque degradan el razonamiento al inglés. Para mantener el razonamiento en japonés se debe usar F16.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| GemDistill (este) | 35B totales / 3B activos (MoE) | no disponible | Apache-2.0 | Hugging Face (adaptador LoRA + GGUF F16) |
| Qwen4-35B-A3B (base original) | 35B / 3B activos | no disponible | Apache-2.0 | Hugging Face |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B / 3B activos | no disponible | Apache-2.0 | Hugging Face |

La comparativa con alternativas de la misma categoría (modelos MoE japoneses de tamaño similar) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Bucles de repetición persistentes: 3 de 299 ejemplos holdout generan repeticiones hasta el límite de tokens (por ejemplo, "towards" repetido en correos formales). Se recomienda usar repetition penalty de 1,05 a 1,1, aunque no lo elimina por completo.
- Fuga residual de un carácter simplificado ("过") en una conversación.
- El razonamiento puede derivar al inglés en contextos con muchas definiciones de herramientas o logs en inglés.
- Baja tolerancia a la cuantización: Q4_K_M y Q8_0 provocan que el razonamiento se vuelva en inglés, aunque la corrección de las respuestas se mantiene.
- Evaluación limitada: solo 299 ejemplos holdout y 60 comprobaciones puntuales; no hay benchmarks estándar ni evaluación humana de fluidez.
- Hereda las características del modelo base, incluida la ausencia de censura; la exactitud y seguridad de las salidas no están garantizadas.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base y el profesor tienen sus propias condiciones que deben verificarse.
- Longitud de contexto no documentada, lo que dificulta planificar despliegues con ventanas largas.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/sbdn1234/Qwen4-35B-A3B-Uncensored-JA-Hamachi-Adapter
- Versión GGUF fusionada: https://huggingface.co/sbdn1234/Qwen4-35B-A3B-Uncensored-JA-GemDistill-GGUF
- Modelo base sin censura: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo profesor Gemma 4 31B: https://huggingface.co/google/gemma-4-31B-it-qat-w4a16-ct
