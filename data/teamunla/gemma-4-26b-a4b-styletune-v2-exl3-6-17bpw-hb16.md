# TeamUNLa/Gemma-4-26B-A4B-StyleTune-V2-exl3-6.17bpw-hb16

## Resumen

Gemma-4-26B-A4B-StyleTune-V2-exl3-6.17bpw-hb16 es una conversión al formato ExLlamaV3 (EXL3) del modelo Gryphe/Gemma-4-26B-A4B-StyleTune-V2, preparada por TeamUNLa (Comunidad de Sistemas de la Universidad Nacional de La Plata). Se trata de un ajuste fino orientado a conversación, roleplay y escritura creativa, construido sobre una arquitectura Gemma 4 de tipo Mixture of Experts (MoE) con 26.000 millones de parámetros totales y aproximadamente 4.000 millones activos por token.

La variante aquí publicada aplica una cuantización no uniforme de 6,17 bits por peso (bpw) con asignación personalizada por tensor, pensada para ejecutar un modelo MoE de gran tamaño en equipos domésticos combinando VRAM y RAM del sistema. El repositorio ocupa 24,1 GB y declara 12.005.220.046 parámetros en los metadatos del Hub, dato que refleja el empaquetado EXL3 y no el recuento original del modelo base.

Su relevancia radica en que permite desplegar localmente un modelo MoE de 26B con calidad de escritura y razonamiento preservada mediante precisión diferenciada (lm_head en BF16, atención y MLP en 8 bpw, expertos intermedios en 5 bpw) usando TabbyAPI como servidor compatible con la API de OpenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (Gemma 4), 30 capas |
| Parametros totales | 26B (modelo base); 12.005.220.046 en metadatos del repo cuantizado |
| Parametros activos | ~4B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 6,17 bpw (hb16), asignacion no uniforme por tensor |
| Idiomas soportados | ingles (en), espanol (es) |
| Licencia | apache-2.0 |
| Formato de pesos | ExLlamaV3 (EXL3), safetensors |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de la familia Gemma 4 con 26.000 millones de parámetros totales y aproximadamente 4.000 millones activos por token, distribuidos en 30 capas (índices 0 a 29) con expertos enrutados en el bloque MLP. El ajuste StyleTune V2, obra de Gryphe, especializa el modelo para conversación instruct, roleplay y escritura creativa.

La conversión EXL3 de TeamUNLa emplea una receta de cuantización no uniforme orientada a preservar las partes críticas del modelo: `lm_head` en BF16 (16 bpw), `self_attn` y proyecciones MLP en 8 bpw, `down_proj` en 6 bpw en todas las capas, capas de borde (0-1 y 28-29) con expertos enrutados a 7 bpw, capas intermedias 2-12 y 17-27 a 6 bpw, y los expertos enrutados de las capas centrales 13-16 (`gate_proj` y `up_proj`) reducidos a 5 bpw. El resultado son 6,17 bpw efectivos con un tamaño de descarga de 22,4 GB.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional e instruct en inglés y español.
- Escritura creativa y roleplay, especialidad declarada del ajuste StyleTune V2.
- Razonamiento y conversación multi-turno (capacidad inferida del pipeline `text-generation` y los tags `conversational`, `instruct`).
- Servido como API local compatible con OpenAI mediante TabbyAPI, lo que habilita integración en IDEs, WebUIs, editores de texto y flujos agénticos.
- Muestreo recomendado por el autor: `temperature=0.75`, `top_p=0.95`, `top_k=64`, `min_p=0.5`, `presence_penalty=0.6`.
- No se documentan capacidades de tool calling, visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Roleplay y narrativa interactiva local: el ajuste StyleTune V2 está orientado específicamente a este escenario, y la cuantización EXL3 permite ejecutarlo en un PC doméstico con 8 GB de VRAM más RAM del sistema mediante offloading de capas y expertos.
- Asistente de escritura creativa en español: el modelo declara soporte de español y está afinado para escritura, por lo que puede usarse en generación de relatos, diálogos y borradores literarios con los parámetros de muestreo recomendados.
- Servidor local compatible con OpenAI para IDEs y editores: con TabbyAPI se expone un endpoint que los editores pueden consumir como backend de autocompletado o chat sin depender de servicios en la nube.
- Flujos agénticos locales: la API compatible con OpenAI permite integrar el modelo en pipelines que requieran un LLM local, aunque no se documenta tool calling nativo.
- Prototipado de chatbots conversacionales: el pipeline `text-generation` y los tags `conversational` e `instruct` lo hacen adecuado para prototipar asistentes multi-turno en entornos de desarrollo.
- Evaluación de cuantizaciones EXL3: el repositorio incluye la receta YAML completa, lo que permite reproducir o ajustar la asignación de bits por tensor para comparar calidad frente a otras cuantizaciones del mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM mínima recomendada: 8 GB, repartiendo capas y expertos entre VRAM y RAM del sistema.
- Memoria total recomendada (VRAM + RAM): aproximadamente 44 GB.
- Tamaño de descarga del repositorio: 22,4 GB.
- GPUs CUDA: cualquier tarjeta desde la generación GeForce GTX 10 en adelante, siempre que tenga VRAM suficiente (TabbyAPI solo soporta CUDA y ROCm).
- GPUs ROCm: serie RX 7000 o más nueva; las RX 6800 y superiores de la serie RX 6000 deberían funcionar pero no fueron probadas.
- GPUs Intel: no soportadas.
- Despliegue: TabbyAPI (servidor compatible con la API de OpenAI) sobre ExLlamaV3. No se mencionan vLLM, llama.cpp ni Ollama, que no soportan el formato EXL3.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-26B-A4B-StyleTune-V2-exl3-6.17bpw-hb16 (este) | 26B totales / ~4B activos | no disponible | EXL3 6,17 bpw | apache-2.0 | Hugging Face (TeamUNLa) |
| Gryphe/Gemma-4-26B-A4B-StyleTune-V2 (base) | 26B totales / ~4B activos | no disponible | safetensors (BF16) | no disponible en la información | Hugging Face (Gryphe) |
| Otras cuantizaciones EXL3 del mismo base (p. ej. variante hb8 citada en la model card) | 26B totales / ~4B activos | no disponible | EXL3 | apache-2.0 | Hugging Face (TeamUNLa) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del resultado de la cuantización.
- La model card contiene una errata en el comando de descarga: referencia `hb8` en lugar de `hb16`, lo que puede provocar descargar un repositorio distinto si se copia literalmente.
- El formato EXL3 solo es ejecutable con ExLlamaV3 y TabbyAPI; no es compatible con llama.cpp, Ollama, vLLM ni TGI.
- No hay soporte para GPUs Intel y el soporte ROCm en series RX 6000 es experimental y no probado.
- La cuantización a 6,17 bpw con expertos intermedios a 5 bpw puede degradar el razonamiento frente al modelo base en BF16; no se aportan mediciones que cuantifiquen la pérdida.
- El modelo está orientado a roleplay y escritura creativa, lo que puede aumentar el riesgo de alucinación en tareas factuales.
- Solo se declaran inglés y español como idiomas soportados.
- No se documentan salvaguardas, filtros de contenido ni comportamiento en modo agente o tool calling.
- La licencia apache-2.0 se declara en el repositorio de la cuantización, pero no se detallan las condiciones de la licencia del modelo base en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/TeamUNLa/Gemma-4-26B-A4B-StyleTune-V2-exl3-6.17bpw-hb16
- Modelo base: https://huggingface.co/Gryphe/Gemma-4-26B-A4B-StyleTune-V2
- Índice de modelos de TeamUNLa: https://huggingface.co/TeamUNLa/LLMs-UNLa
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
