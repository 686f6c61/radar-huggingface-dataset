# salihyesil59/Kagan-Bilge-9B

## Resumen

Kagan-Bilge-9B es un ajuste fino (finetune) por LoRA de BILGEM-AI/Bilge-9B-base, un modelo de 9.031.693.312 parámetros (~9B) orientado a generación de texto conversacional en turco e inglés. Lo desarrolla el usuario salihyesil59 y se publica como derivado independiente, no como modelo oficial de TÜBİTAK BİLGEM. Su rasgo diferencial es que razona siempre en turco, independientemente del idioma de la pregunta, y responde en el idioma del usuario.

El modelo se entrenó en cuatro fases secuenciales sobre el mismo adaptador LoRA (SFT, RFT, DPO y DPO dirigido), con aproximadamente 25.887 conversaciones en la fase SFT, de las cuales alrededor de una cuarta parte son preguntas en idioma extranjero. Incorpora soporte de tool calling en formato Hermes y está pensado para uso conversacional, razonamiento y agentes.

La versión actual es v2.1, una actualización menor de v2 que mejora la tasa de petición de información obligatoria ausente al invocar herramientas (del 30 % al 56 %) y añade +7,8 puntos en el conjunto de conductas objetivo y +3,8 puntos en la decisión de uso de herramientas, sin cambios estadísticamente significativos en matemáticas, conocimiento y seguimiento de instrucciones. El modelo se distribuye en safetensors (bf16), con adaptador LoRA y cuantizaciones GGUF en repositorios separados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, según tags del Hub); detalles internos no disponibles |
| Parametros totales | 9.031.693.312 (~9B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bf16 en safetensors; GGUF en repositorio separado (tipos concretos no disponibles) |
| Idiomas soportados | tr, en |
| Licencia | bilge-community-license-1.0 (categoría "other") |
| Formato de pesos | safetensors (bf16, 18,1 GB); LoRA PEFT en repo separado; GGUF en repo separado |

## Arquitectura y entrenamiento

La arquitectura es de tipo transformer, correspondiente a la familia Qwen3 según las etiquetas del Hub, con 9.031.693.312 parámetros. El modelo base es BILGEM-AI/Bilge-9B-base y el ajuste se realizó mediante LoRA con r=64, alpha=64 aplicado a todas las capas lineales. No se dispone de información sobre la longitud de contexto efectiva, la composición exacta de los datos de preentrenamiento del modelo base ni el número de tokens de entrenamiento del base.

El entrenamiento del ajuste siguió cuatro etapas secuenciales sobre el mismo adaptador: SFT, RFT, DPO y DPO dirigido. La fase SFT utilizó 25.887 conversaciones durante 1 epoch, procedentes de 28 subconjuntos con tamaños que van de 6.000 a 5 ejemplos (tudum_ifeval, wiro_dolphin, atasoglu_cagri, tudum_webinstruct, tudum_fen, alican_cot, selimc_openthoughts, tudum_matematik, wiro_en, tudum_kod, uretim_arac, itu_fonksiyon, entre otros), más 2.569 conversaciones generadas por el propio autor. El conjunto de datos asociado es salihyesil59/Qwen4-Turkce-Sentetik. Aproximadamente una cuarta parte de las conversaciones son preguntas en idioma extranjero, con la respuesta en el idioma original y el razonamiento siempre en turco.

Como innovación destacable, el modelo emplea un formato de chat en texto plano con marcadores de rol (`<|user|>`, `<|assistant|>`) y etiquetas think para el razonamiento, sin tokens especiales nuevos. El prompt de generación termina en `<|assistant|>\n`, seguido de la etiqueta think de apertura. Se recomienda `presence_penalty` 1.0, `temperature` 0.8 y `top_p` 0.95; el uso de `repetition_penalty` distinto de 1.0 está contraindicado porque suprime el token de cierre del razonamiento y rompe la respuesta.

## Capacidades

- Generación de texto conversacional multi-turno en turco e inglés, con razonamiento siempre en turco.
- Razonamiento explícito mediante etiquetas think, con modo de pensamiento activado por defecto en la plantilla de chat.
- Tool calling / function calling en formato Hermes: las definiciones de herramientas se pasan en el turno de sistema dentro de `<tools>` y el modelo emite bloques `<tool_call>` con `name` y `arguments`; el resultado llega en el turno `<|tool|>` dentro de `<tool_response>`.
- Compatibilidad con agentes OpenAI-compatibles mediante `llama-server --jinja`, que traduce los bloques a `tool_calls`.
- Petición de información obligatoria ausente al invocar herramientas (tasa del 56 % en v2.1, frente al 30 % en v2).
- Razonamiento matemático, conocimiento general y seguimiento de instrucciones, medidos en conjuntos propios (gsm8k-tr, entre otros).
- Capacidad multilingüe limitada a turco e inglés.
- Soporte de Agent Skills (SKILL.md) solo de forma incipiente: el autor indica que no hay datos de entrenamiento específicos y que el uso de skills se apoya en la capacidad general de tool calling.

## Casos de uso

- Asistente de escritorio en turco: el proyecto Bilge Kağan (aplicación Windows 10/11) usa la versión GGUF del modelo para buscar en documentos del usuario y en la web, mostrando las fuentes; encaja por su razonamiento en turco y su soporte de tool calling.
- Atención al cliente en turco: el modelo mantiene conversaciones multi-turno con respuestas en el idioma del usuario y puede invocar herramientas para consultar pedidos o bases de conocimiento mediante el formato Hermes.
- Agentes con herramientas en producción: al emitir `<tool_call>` en formato estándar y ser compatible con `llama-server --jinja`, puede integrarse en clientes OpenAI-compatibles sin adaptadores propios.
- Generación de código y resolución de problemas técnicos en turco: el entrenamiento incluye conjuntos de código (tudum_kod, itu_jupyter) y matemáticas (tudum_matematik, gsm8k-tr), adecuado para asistentes de programación en contextos turcohablantes.
- Razonamiento matemático con traza en turco: útil en entornos educativos donde se requiere explicar el proceso de resolución en turco, con la advertencia de usar `presence_penalty` para evitar bucles en preguntas difíciles.
- Evaluación de instrucciones y formato: los conjuntos tudum_ifeval y tudum_systemchat del entrenamiento lo hacen apto para tareas de seguimiento de instrucciones estructuradas.
- Despliegue local en estaciones de trabajo: al existir cuantizaciones GGUF para llama.cpp, Ollama y LM Studio, puede ejecutarse en equipos sin GPU de datacenter para prototipado y uso personal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor solo reporta métricas internas comparando v2.1 con v2:

| Metrica | v2 | v2.1 | Variacion |
|---|---|---|---|
| Peticion de informacion obligatoria ausente (conjunto `arac`) | 30 % | 56 % | +26 puntos |
| Conductas objetivo con preguntas nuevas (conjunto `hedef2`) | No disponible | No disponible | +7,8 puntos |
| Decision de uso de herramientas (conjunto `arac`) | No disponible | No disponible | +3,8 puntos |
| Respuestas truncadas en gsm8k-tr dificil (con presence_penalty) | 65 % | 10 % | -55 puntos |
| Matemáticas, conocimiento y seguimiento de instrucciones | Sin cambios estadísticamente significativos | Sin cambios estadísticamente significativos | — |

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 18,1 GB de pesos más overhead de activaciones y KV cache; en la práctica, se recomienda una GPU de 24 GB o más para bf16 con contexto moderado.
- Cuantizaciones GGUF (repositorio separado): permiten reducir el requisito por debajo de 24 GB, aunque los tipos concretos y sus tamaños no están disponibles en la información proporcionada.
- GPU recomendadas: no se especifican en la información disponible; por tamaño (9B en bf16), encajan A100 40/80 GB, H100 y GPUs de consumo de 24 GB como RTX 4090 o RTX 3090 en bf16 con contexto limitado.
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB o más en bf16 y presumiblemente en tarjetas de 12-16 GB con cuantizaciones GGUF, aunque no se detallan los tipos.
- Opciones de despliegue: vLLM (`vllm serve salihyesil59/Kagan-Bilge-9B`, recomendado para razonamientos largos porque soporta `presence_penalty`), llama.cpp (`llama-server --jinja`), Ollama y LM Studio mediante GGUF, y Transformers (con la limitación de que `generate` no soporta `presence_penalty`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas con modelos de la misma categoría en la información proporcionada. Las alternativas más directas serían el propio modelo base BILGEM-AI/Bilge-9B-base (mismo tamaño y licencia, sin ajuste conversacional) y otros modelos Qwen3 de ~9B, pero no hay métricas comparables disponibles.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Kagan-Bilge-9B (v2.1) | 9,03B | No disponible | bilge-community-license-1.0 | Hugging Face (safetensors, LoRA, GGUF) |
| BILGEM-AI/Bilge-9B-base | No disponible | No disponible | No disponible | Hugging Face |
| Otros Qwen3 ~9B | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; el entrenamiento con datos sintéticos y conjuntos propios puede introducir sesgos de dominio.
- Riesgo de alucinación: no se reportan evaluaciones de factualidad; el modelo puede generar contenido incorrecto, especialmente fuera de turco e inglés.
- Limitaciones de contexto e idioma: solo se declaran turco e inglés; la longitud de contexto no está documentada, lo que impide planificar aplicaciones con ventanas largas.
- Restricciones de licencia: la licencia bilge-community-license-1.0 (categoría "other") debe revisarse en https://bilge.gov.tr/license antes de cualquier uso comercial; no se detallan aquí sus términos.
- Caveat de producción: es imprescindible usar `repetition_penalty` = 1.0 (Ollama y LM Studio pueden aplicar 1.1 por defecto y romper el cierre del razonamiento) y `presence_penalty` = 1.0 para evitar bucles en preguntas difíciles.
- Transformers `generate` no soporta `presence_penalty`; para razonamientos largos se recomienda vLLM o llama.cpp.
- El modelo es un derivado independiente y no un modelo oficial de TÜBİTAK BİLGEM; no debe atribuirse ni presentarse como tal.
- Soporte de Agent Skills (SKILL.md) incipiente: solo hay unos pocos ejemplos de entrenamiento, por lo que el uso de skills depende de la capacidad general de tool calling.
- El repositorio tiene 190 descargas y 0 likes en el momento de la consulta, lo que indica adopción limitada y poca validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/salihyesil59/Kagan-Bilge-9B
- Adaptador LoRA: https://huggingface.co/salihyesil59/Kagan-Bilge-9B-LoRA
- Cuantizaciones GGUF: https://huggingface.co/salihyesil59/Kagan-Bilge-9B-GGUF
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Conjunto de datos: https://huggingface.co/datasets/salihyesil59/Qwen4-Turkce-Sentetik
- Licencia: https://bilge.gov.tr/license
- Aplicación de escritorio Bilge Kağan: https://github.com/salihyesil59/bilge-kagan-app
- Última versión de la aplicación: https://github.com/salihyesil59/bilge-kagan-app/releases/latest
