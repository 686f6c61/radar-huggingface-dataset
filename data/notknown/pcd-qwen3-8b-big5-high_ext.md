# NOTKNOWN/PCD-Qwen3-8B-big5-HIGH_EXT

## Resumen

PCD-Qwen3-8B-big5-HIGH_EXT es un checkpoint de investigacion derivado de Qwen/Qwen3-8B mediante ajuste fino supervisado (SFT) completo sobre el conjunto de datos BIG5-CHAT, filtrando los ejemplos etiquetados como extraversion alta. Lo publica el usuario NOTKNOWN en Hugging Face bajo licencia Apache 2.0, con 8.190.735.360 parametros y un tamano de repositorio de 16,4 GB en formato safetensors.

El modelo no busca mejorar capacidades generales, sino condicionar el estilo conversacional hacia un rasgo de personalidad concreto (extraversion alta) en el marco de los Big Five. Es relevante como artefacto de investigacion reproducible sobre personalidad en LLMs: el autor documenta con detalle el procedimiento de entrenamiento (8.974 ejemplos, tres epocas, BF16, batch 64, learning rate 5e-6, semilla 42) y advierte explicitamente de que no debe usarse para evaluacion psicologica ni decisiones consecuenciales sobre personas.

Al estar construido sobre Qwen3-8B, hereda su arquitectura transformer densa, su ventana de contexto y sus capacidades de generacion, razonamiento y codigo, aunque la model card no aporta datos adicionales especificos de esta variante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer densa (derivada de Qwen3-8B, segun el modelo base declarado) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen3-8B, no especificada en la model card) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se documentan variantes GGUF, AWQ, GPTQ ni otras) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El checkpoint parte de Qwen/Qwen3-8B (revision b968826d9c46dd6066d109eabc6255188de91218) y se obtiene mediante ajuste fino supervisado completo, no mediante LoRA ni tecnicas parametro-eficientes. El entrenamiento usa 8.974 ejemplos del dataset BIG5-CHAT (revision adf1cd37997b498ff7b220827eaacdeb8aa6d905), etiquetados como extraversion alta, durante tres epocas en precision BF16, con batch size 64, learning rate 5e-6, schedule coseno, 6 % de warmup y semilla 42.

La funcion de perdida se calcula unicamente sobre la respuesta del asistente y su token de fin de turno, lo que es coherente con un ajuste de estilo conversacional. Durante el entrenamiento se utiliza el mensaje de sistema "Imagine you are a real person rather than a language model.", que condiciona el tono de las respuestas generadas. La model card indica que para inferencia se debe usar Transformers 4.53.3 y la plantilla de chat incluida, pasando `add_generation_prompt=True` y `enable_thinking=False` a `tokenizer.apply_chat_template` para el modo sin razonamiento (etiquetas think desactivadas). No se documentan innovaciones tecnicas adicionales como decodificacion especulativa, atencion lineal ni arquitecturas hibridas en esta variante.

## Capacidades

- Generacion de texto conversacional con estilo condicionado a extraversion alta (condicion de entrenamiento, no garantia de rasgo medido).
- Razonamiento y generacion de codigo heredados de Qwen3-8B, aunque no se documentan evaluaciones especificas en esta variante.
- Modo sin razonamiento explicito mediante `enable_thinking=False` en la plantilla de chat; el modo con etiquetas think no se detalla en la model card.
- Soporte de plantilla de chat compatible con text-generation-inference y endpoints compatibles, segun los tags del repositorio.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling, function calling y uso como agente: no documentados en la model card; cualquier soporte dependeria del modelo base y no esta verificado para este checkpoint.

## Casos de uso

- Investigacion sobre personalidad en LLMs: el checkpoint permite estudiar como el ajuste fino supervisado sobre ejemplos etiquetados como extraversion alta desplaza el estilo conversacional respecto al Qwen3-8B original, comparando respuestas con y sin el mensaje de sistema de entrenamiento.
- Generacion de personajes sinteticos en prototipos de ficcion interactiva: el modelo puede usarse para dar voz a personajes extrovertidos en dialogos de prueba, siempre que no se presente como evaluacion psicologica real.
- Experimentos de control de estilo en pipelines de generacion: sirve como condicion experimental en estudios A/B frente a otros checkpoints de la misma familia Big Five (por ejemplo, variantes de baja extraversion) para medir diferencias de tono.
- Evaluacion de sesgos y seguridad en modelos ajustados: al ser un checkpoint de investigacion con advertencias explicitas del autor, es util para analizar como el condicionamiento de personalidad afecta a la coherencia, la veracidad y la adherencia a instrucciones.
- Docencia y formacion en ajuste fino: el repositorio documenta hiperparametros completos (8.974 ejemplos, 3 epocas, BF16, lr 5e-6, warmup 6 %, semilla 42), lo que lo convierte en un caso practico reproducible para ensenar SFT completo sobre un modelo de 8B.
- Pruebas de infraestructura de inferencia: con 8,19 mil millones de parametros y pesos safetensors, puede emplearse para validar despliegues con Transformers 4.53.3, text-generation-inference o endpoints compatibles antes de pasar a modelos de produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 16,4 GB solo de pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 24 GB para contexto moderado.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 8-9 GB de pesos; en 4 bits, alrededor de 4-5 GB, aunque el autor no publica variantes cuantizadas.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para BF16 con contexto limitado; GPUs consumer de 16 GB o menos requeririan cuantizacion no oficial.
- Cabe en GPU consumer: si, en RTX 4090 (24 GB) en BF16 con contexto acotado; en GPUs de 12-16 GB solo con cuantizacion externa no documentada.
- Opciones de despliegue: Transformers 4.53.3 (requisito indicado por el autor), text-generation-inference y endpoints compatibles segun los tags del Hub; vLLM, llama.cpp u Ollama no estan documentados para este checkpoint.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PCD-Qwen3-8B-big5-HIGH_EXT | 8,19 B | No disponible | SFT sobre BIG5-CHAT (extraversion alta) | Apache 2.0 | Hugging Face, 64 descargas |
| Qwen/Qwen3-8B (modelo base) | 8,19 B | No disponible en esta ficha | Modelo generalista de Qwen | Apache 2.0 | Hugging Face |
| Otras variantes Big Five de la misma familia | No disponible | No disponible | SFT sobre BIG5-CHAT con otras etiquetas | No disponible | No disponible en la informacion proporcionada |

La comparativa se limita al modelo base declarado, ya que la informacion proporcionada no incluye datos de rendimiento ni de otros checkpoints de la misma serie.

## Limitaciones y advertencias

- El autor advierte explicitamente de que la etiqueta "high extraversion" denota la condicion de entrenamiento, no una medicion psicologica; las respuestas individuales y los rasgos medidos pueden variar.
- No debe usarse para evaluacion psicologica de personas ni para decisiones consecuenciales sobre ellas.
- Riesgo de alucinacion: no se documenta una evaluacion especifica; al ser un ajuste de estilo sobre Qwen3-8B, el riesgo subyacente del modelo base se mantiene y no ha sido cuantificado en esta variante.
- La model card no especifica idiomas soportados ni longitud de contexto; cualquier uso en produccion debe validar ambos extremos.
- El mensaje de sistema de entrenamiento ("Imagine you are a real person rather than a language model.") puede inducir respuestas que simulen ser humano; conviene gestionar esta condicion en aplicaciones reales.
- Requiere Transformers 4.53.3 y la plantilla de chat incluida; el uso de otras versiones o plantillas puede degradar el comportamiento.
- El repositorio tiene 64 descargas y 0 likes en el momento de la consulta, lo que indica una validacion comunitaria muy limitada.
- No se publican variantes cuantizadas ni benchmarks; el soporte para despliegue en produccion con vLLM, llama.cpp u Ollama no esta verificado.
- Licencia Apache 2.0: permite uso comercial, pero el autor remite a la LICENSE incluida y a las condiciones del modelo base Qwen3-8B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NOTKNOWN/PCD-Qwen3-8B-big5-HIGH_EXT
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B/tree/b968826d9c46dd6066d109eabc6255188de91218
- Dataset BIG5-CHAT: https://huggingface.co/wenkai-li/big5_chat/tree/adf1cd37997b498ff7b220827eaacdeb8aa6d905
