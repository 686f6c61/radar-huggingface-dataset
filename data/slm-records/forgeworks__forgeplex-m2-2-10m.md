# SLM-Records/ForgeWorks__ForgePlex-M2.2-10M

## Resumen

ForgePlex-M2.2-10M es un modelo de lenguaje causal decoder-only de aproximadamente 9,99 millones de parámetros (9.991.938 únicos, con embeddings atados) desarrollado por ForgeWorks y distribuido en el Hub bajo el identificador `SLM-Records/ForgeWorks__ForgePlex-M2.2-10M`. Se trata de la tercera y última iteración de la arquitectura ForgePlex M2, tras M2 y M2.1, y está orientado a la generación de texto en inglés dentro del segmento de modelos por debajo de 10 millones de parámetros.

El modelo emplea una pila de 11 capas con anchura de 256 dimensiones ocultas, atención GQA con 8 cabezas de consulta y 2 de clave/valor, RoPE estilo NeoX, RMSNorm, SwiGLU, puertas de salida de atención en todas las capas y puertas de refresco en las capas 5 y 10. Su ventana de contexto es de 1024 tokens y utiliza un vocabulario BPE propio de 4096 entradas.

Su relevancia radica en que sirve como referencia de entrenamiento y evaluación a muy baja escala (menos de 10 M de parámetros) con licencia Apache-2.0, y en que publica un conjunto homogéneo de métricas (HellaSwag, ARC, PIQA y ArithMark) que permite compararlo directamente con otros modelos sub-10M. Requiere `trust_remote_code=True` debido al código personalizado de la arquitectura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only con GQA, RoPE estilo NeoX, RMSNorm, SwiGLU, puertas de salida de atención y puertas de refresco (forjado como `forgeplex_m2`, código personalizado) |
| Parametros totales | 9.991.938 (embeddings atados, sin recuento duplicado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | No disponible (la model card solo muestra carga en `torch.float32`; no se documentan versiones GGUF, AWQ ni GPTQ) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería `transformers`, con `custom_code`) |

Detalles adicionales de arquitectura recogidos en la model card: profundidad × anchura de 11 capas × 256 ocultas, `head_dim` de 32, dimensión intermedia SwiGLU de 712, RoPE con `theta=5000` y orden even/odd, RMSNorm con `eps=1e-6`, sin sesgos (bias) y vocabulario de 4096 tokens BPE propio.

## Arquitectura y entrenamiento

El modelo es un transformer causal estándar en su núcleo (atención multi-consulta agrupada con 8 cabezas de query y 2 de key/value, función de activación SwiGLU con dimensión intermedia 712, normalización RMSNorm y codificación posicional rotatoria RoPE estilo NeoX), al que se añaden dos mecanismos propietarios: puertas de salida de atención al estilo de Qwen3.5 en todas las capas y puertas de refresco al estilo GPT-S2 en las capas 5 y 10 con kernel 9. El módulo XSA está desactivado en esta versión y los pesos conservan el diseño de claves original, sin remapeo al formato Llama. Los embeddings están atados a la capa de salida y no se usan términos de sesgo en ninguna proyección lineal.

En cuanto al entrenamiento, la model card indica que M2.2 parte de M2.1 y añade un post-entrenamiento de 2000 millones de tokens (2B tokens). No se especifica la composición del corpus, el número total de tokens de la fase de preentrenamiento original, ni si se aplicaron técnicas de RLHF, DPO o instrucción supervisada. La evaluación se realiza siempre en modo 0-shot con métrica `acc_norm`, empleando `lm-eval` para HellaSwag, ARC y PIQA.

## Capacidades

- Generación de texto en inglés en modo continuación libre y con prompt, con decodificación codiciosa (`do_sample=False`) en los ejemplos oficiales.
- Razonamiento elemental de sentido común y resolución de preguntas de opción múltiple de baja complejidad (ARC-Easy, ARC-Challenge).
- Aritmética básica evaluada mediante ArithMark-3 (puntuación de 37,40 en `acc_norm`).
- Modelado de lenguaje autoregresivo con ventana de 1024 tokens, suficiente para prompts cortos y generaciones acotadas.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta capacidad de agentes ni de razonamiento multi-paso explícito.
- No se documenta modo de pensamiento (etiquetas think), visión, audio ni multimodalidad.
- Capacidad multilingüe limitada al inglés: el campo de idiomas de la model card declara únicamente `en`.

## Casos de uso

- Experimentación académica con modelos sub-10M: sirve como línea base reproducible para estudiar el efecto de mecanismos como las puertas de refresco o las puertas de salida de atención en arquitecturas de escala muy reducida, gracias a que el autor publica métricas homogéneas en cada versión (M2, M2.1, M2.2).
- Validación de pipelines de entrenamiento a pequeña escala: con 9,99 M de parámetros y 2B tokens de post-entrenamiento, es adecuado para probar recetas de preentrenamiento, tokenizadores BPE propios de 4096 entradas y esquemas de evaluación 0-shot sin consumir presupuesto de cómputo significativo.
- Prototipado de generación de texto en entornos con recursos mínimos: su tamaño permite inferencia en CPU o en GPUs de gama muy baja, por lo que puede usarse para pruebas de integración de la librería `transformers` con modelos de código personalizado (`trust_remote_code`).
- Evaluación comparativa de modelos diminutos: sus resultados publicados (HellaSwag 29,19; ARC 31,24 de media; PIQA 59,79; ArithMark-3 37,40) permiten situarlo frente a otros modelos sub-10M como min-spark-1.6 o heron1i-flash-lite-v2 en estudios de escalado.
- Generación de texto de relleno y demostraciones de inferencia: con un prompt de continuación como "Once upon a time" y `max_new_tokens=80`, el modelo puede mostrar el flujo completo de tokenización, generación y decodificación en talleres y tutoriales.
- Investigación sobre codificación posicional y contexto corto: al usar RoPE con `theta=5000` y contexto de 1024 tokens, puede emplearse para estudiar el comportamiento de la atención en ventanas reducidas sin necesidad de infraestructura especializada.

## Benchmarks y rendimiento

Todos los resultados proceden de la model card, son 0-shot con métrica `acc_norm` y, en el caso de HellaSwag, ARC y PIQA, se ejecutaron con `lm-eval`. ARC se reporta como la media de ARC-Easy y ARC-Challenge.

| Benchmark | ForgePlex-M2.2-10M |
|---|---|
| HellaSwag | 29,19 |
| ARC-Easy | 39,77 |
| ARC-Challenge | 22,70 |
| ARC (media) | 31,24 |
| PIQA | 59,79 |
| ArithMark-3 | 37,40 |
| Intelligence Index | 12,12 |

Comparación con versiones anteriores del propio modelo:

| Modelo | HellaSwag | ARC-Easy | ARC-Challenge | ARC (media) | PIQA | ArithMark-3 | Index |
|---|---|---|---|---|---|---|---|
| ForgePlex-M2 | 28,02 | no disponible | no disponible | 30,00 | 57,18 | 34,60 | 9,14 |
| ForgePlex-M2.1-10M | 29,09 | 36,45 | 22,87 | 29,66 | 59,14 | 35,50 | 10,70 |
| ForgePlex-M2.2-10M | 29,19 | 39,77 | 22,70 | 31,24 | 59,79 | 37,40 | 12,12 |

Frente a M2.1, la variación es de +0,10 en HellaSwag, +1,58 en ARC medio (impulsado por +3,32 en ARC-Easy, con ARC-Challenge plano en -0,17), +0,65 en PIQA y +1,90 en ArithMark, lo que supone +1,42 en el Intelligence Index.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de 9,99 M de parámetros, en `torch.float32` los pesos ocupan aproximadamente 40 MB; en FP16 o BF16, en torno a 20 MB; en cuantizaciones de 8 bits o 4 bits, entre 10 y 5 MB. No se publican medidas de VRAM ni de memoria pico reales.
- GPUs recomendadas: el modelo no necesita GPU de centro de datos; cualquier GPU consumer moderna (por ejemplo, RTX 3060, RTX 4060 o RTX 4090) es sobradamente suficiente. También es viable en CPU, dado el tamaño de los pesos.
- Cabe en cualquier GPU consumer, incluida una GPU integrada en CPU o incluso en entornos sin GPU.
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM.from_pretrained(..., trust_remote_code=True)` es la vía oficial documentada, junto con `device_map="auto"` y `torch.inference_mode()`. No se documentan soportes de vLLM, llama.cpp, Ollama, TGI ni sglang, ni el formato GGUF necesario para las herramientas basadas en llama.cpp.
- Latencia y throughput estimados: no disponibles; la model card no publica mediciones de latencia, tokens por segundo ni batches.

## Comparativa con modelos similares

La model card incluye una comparación directa con dos modelos sub-10M del mismo tramo de evaluación:

| Modelo | Intelligence Index | HellaSwag | ARC-Easy | ARC-Challenge | PIQA | ArithMark |
|---|---|---|---|---|---|---|
| ForgePlex-M2.2-10M | 12,12 | 29,19 | 39,77 | 22,70 | 59,79 | 37,40 |
| min-spark-1.6 | 11,08 | 28,52 | 38,30 | 22,44 | 59,14 | 36,90 |
| heron1i-flash-lite-v2 | 11,11 | 28,86 | 38,89 | 23,38 | 58,54 | 36,70 |

Respecto a ambos competidores, M2.2 lidera en HellaSwag, ARC-Easy, PIQA y ArithMark, y queda por detrás en ARC-Challenge (22,70 frente a 23,38 de heron1i-flash-lite-v2). Los tres modelos se sitúan en el entorno de 11 a 12 puntos de Intelligence Index.

| Criterio | ForgePlex-M2.2-10M | min-spark-1.6 | heron1i-flash-lite-v2 |
|---|---|---|---|
| Parámetros | 9.991.938 | no disponible | no disponible |
| Contexto | 1024 tokens | no disponible | no disponible |
| Licencia | Apache-2.0 | no disponible | no disponible |
| Intelligence Index | 12,12 | 11,08 | 11,11 |

## Limitaciones y advertencias

- Sesgos conocidos: no se documenta ningún análisis de sesgos en la model card; al entrenarse únicamente en inglés y a escala diminuta, es esperable un sesgo hacia idiomas, dominios y registros presentes en su corpus de entrenamiento.
- Riesgo de alucinación: alto en términos relativos, ya que con 9,99 M de parámetros y un Intelligence Index de 12,12 el modelo tiene una capacidad de razonamiento y de conocimiento del mundo muy limitada (HellaSwag 29,19, ARC-Challenge 22,70).
- Limitaciones de contexto: la ventana máxima es de 1024 tokens, insuficiente para documentos largos, conversaciones multi-turno extensas o tareas que requieran recall de contexto amplio.
- Limitaciones de idioma: el campo de idiomas declara solo inglés; no hay evidencia de competencia en castellano ni en otros idiomas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificación y redistribución con atribución y conservación del aviso de licencia; no se documentan restricciones adicionales.
- Caveats para producción: el modelo requiere `trust_remote_code=True`, lo que implica ejecutar código personalizado del autor al cargarlo; en entornos de producción conviene auditar los archivos de modelado antes de desplegarlo. El repositorio no publica versiones cuantizadas ni formatos GGUF, de modo que el despliegue con llama.cpp, Ollama o vLLM no está documentado. Tampoco se documenta soporte de tool calling, por lo que no es apto para pipelines de agentes. El tamaño del repositorio se reporta como 0,0 GB y la model card no detalla el corpus de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SLM-Records/ForgeWorks__ForgePlex-M2.2-10M
- Modelo en Hugging Face (identificador citado por el autor): https://huggingface.co/ForgeWorks/ForgePlex-M2.2-10M
- min-spark-1.6 (comparativa): https://huggingface.co/MinimaLabs/min-spark-1.6
- heron1i-flash-lite-v2 (comparativa): https://huggingface.co/Heronetic/heron1i-flash-lite-v2
