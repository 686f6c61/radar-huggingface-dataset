# sinhal/gujarati-543m-base

## Resumen

El modelo Gujarati 543M base es un modelo de lenguaje entrenado desde cero por el autor sinhal, con un enfoque prioritario en el idioma guyaratí. Se trata de un transformer decoder-only de 543 millones de parámetros con una arquitectura de estilo Llama/Qwen3 que incorpora RMSNorm, SwiGLU, RoPE, atención con grupos de consultas (GQA con 20 cabezas de consulta y 4 de clave-valor), QK-norm y embeddings compartidos. Su ventana de contexto es de 2048 tokens y se distribuye con pesos en formato safetensors bajo la clase `Qwen3ForCausalLM`.

La relevancia de este modelo radica en su tokenizador propio: un SentencePiece con vocabulario de 48.000 tokens entrenado sobre guyaratí e inglés que consume aproximadamente 0,24 tokens por carácter guyaratí, frente a los 0,33 de Sarvam-1 y los 1,4-1,6 de Qwen o Llama. Esta eficiencia tokenizadora se traduce en menos pasos de decodificación y, por tanto, menor latencia, lo que lo hace idóneo como base para agentes de voz en guyaratí. El modelo se ha entrenado con 10.000 millones de tokens en un TPU v5e-8 y se publica como modelo base, sin ajuste por instrucciones.

El modelo no está pensado para uso directo en producción como asistente conversacional, sino como cimiento sobre el que aplicar ajuste fino supervisado o preferencias para tareas concretas de atención al cliente, citas y conversación. Su licencia es "other", lo que obliga a revisar los términos exactos antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Llama/Qwen3 (RMSNorm, SwiGLU, RoPE, GQA, QK-norm, embeddings compartidos) |
| Parametros totales | 543.206.144 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | no disponible (la model card recomienda fp32 o bf16; fp16 sin probar) |
| Idiomas soportados | guyaratí (gu), inglés (en) |
| Licencia | other |
| Formato de pesos | safetensors (repo de 2,2 GB) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only con d_model de 1280, 28 capas y dimensión de feed-forward de 3456. Emplea normalización RMSNorm, activación SwiGLU, codificación posicional rotatoria (RoPE), atención con grupos de consultas (20 cabezas de consulta y 4 de clave-valor), QK-norm y embeddings compartidos entre entrada y salida. Los pesos se almacenan bajo la clase `Qwen3ForCausalLM` de Hugging Face, con una conversión verificada que presenta una diferencia máxima de logits de 2e-5 respecto al código de entrenamiento original.

El entrenamiento se realizó desde cero con 10.000 millones de tokens sobre un TPU v5e-8, con un batch global de 524.000 tokens y un schedule de learning rate WSD con pico de 1,6e-3, comenzando con contexto de 1024 tokens y ampliándolo después a 2048. La composición del corpus es aproximadamente un 85% de guyaratí (procedente de Sangraha, IndicCorp, FineWeb-2, MADLAD y Wikipedia, limpiado y deduplicado) y un 15% de inglés (FineWeb-Edu). No se menciona en la información disponible el uso de RLHF, DPO ni ajuste por instrucciones; se trata de un modelo estrictamente base.

## Capacidades

- Generación de texto en guyaratí e inglés mediante continuación de secuencia; no sigue instrucciones al no estar ajustado para ello.
- Modelado de lenguaje y fluidez en guyaratí, con la mejor puntuación de bits por carácter entre los 11 modelos evaluados en el mismo arnés.
- Razonamiento y conocimiento básicos, situados a la altura de Gemma-3-1B y por detrás de Sarvam-1 según la evaluación del autor.
- Tokenización eficiente del guyaratí (0,24 tokens por carácter), lo que reduce pasos de decodificación y latencia.
- Capacidad de servir como base para ajuste fino en tareas de voz, atención al cliente y conversación.
- No dispone de soporte de tool calling, function calling, agentes ni razonamiento multi-paso, al ser un modelo base sin ajuste.
- No incorpora modo de pensamiento (etiquetas think), visión ni audio.

## Casos de uso

- Base para ajuste fino de agentes de voz en guyaratí: el modelo puede recibir un SFT sobre transcripciones de atención al cliente y aprovechar su tokenizador eficiente para reducir la latencia en la síntesis de respuestas habladas.
- Atención al cliente automatizada en guyaratí: tras un ajuste por instrucciones, podría gestionar conversaciones multi-turno dentro de su ventana de 2048 tokens, suficiente para interacciones breves de soporte.
- Generación de texto y completado en guyaratí: útil para redacción asistida, resúmenes o expansión de textos donde no se requiera seguimiento estricto de instrucciones.
- Investigación en tokenización de lenguas índicas: su vocabulario de 48.000 tokens y su ratio de 0,24 tokens por carácter lo convierten en referencia para estudiar eficiencia tokenizadora frente a Qwen o Llama.
- Experimentación académica en modelos pequeños desde cero: al ser un modelo de 543M entrenado íntegramente por el autor, sirve como caso de estudio reproducible de preentrenamiento en TPU v5e-8.
- Prototipado de sistemas de citas y reservas en guyaratí: como base para un ajuste fino ligero orientado a dominios concretos con vocabulario controlado.
- Evaluación comparativa de fluidez en guyaratí: su métrica de bits por carácter (0,991) lo hace útil como línea base en pruebas de calidad lingüística.

## Benchmarks y rendimiento

| Modelo | Parámetros | Bits/char en guyaratí (menor es mejor) | Ganancia media sobre el azar (13 tareas de elección múltiple) | Cuestionario de guyaratí |
|---|---|---|---|---|
| Este modelo | 543M | 0,991 | +0,054 | 45% |
| Sarvam-1 | 2,5B | 1,180 | +0,196 | no disponible |
| Gemma-3-1B | 1B | 1,481 | +0,052 | 5% |
| Qwen3-0.6B-Base | 0,6B | 2,01 | +0,032 | 0% |
| Llama-3.2-1B | 1B | 2,08 | +0,029 | 0% |

Los datos proceden de la model card del autor, evaluados con el mismo arnés y sin plantillas de chat. El modelo obtiene la mejor fluidez en guyaratí de los 11 modelos probados, se sitúa a la altura de Gemma-3-1B en razonamiento y conocimiento, y queda por detrás de Sarvam-1 en la ganancia media sobre el azar.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 2,2 GB solo para pesos, más overhead de activaciones y caché KV; en bf16 se reduce a unos 1,1 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para fp32 o bf16; una RTX 3060, RTX 4060 o superior es suficiente.
- Cabe en GPU de consumo: sí, en tarjetas con 6 GB o más de VRAM en bf16; en fp32 se recomienda 8 GB o más.
- Opciones de despliegue: transformers con `AutoModelForCausalLM`, text-generation-inference (el modelo incluye el tag `text-generation-inference` y `endpoints_compatible`); no se menciona soporte de llama.cpp, Ollama ni vLLM en la información disponible.
- Latencia y throughput estimados: no disponibles; la model card solo indica que el tokenizador reduce pasos de decodificación y por tanto la latencia, sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Fluidez guyaratí (bits/char) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gujarati 543M base | 543M | 2048 | 0,991 | other | Hugging Face (sinhal/gujarati-543m-base) |
| Sarvam-1 | 2,5B | no disponible | 1,180 | no disponible | no disponible en la información |
| Gemma-3-1B | 1B | no disponible | 1,481 | no disponible | no disponible en la información |
| Qwen3-0.6B-Base | 0,6B | no disponible | 2,01 | no disponible | no disponible en la información |

El modelo destaca por ofrecer la mejor fluidez en guyaratí con el menor número de parámetros de la comparativa, aunque su rendimiento en razonamiento y conocimiento queda por detrás de Sarvam-1, que cuenta con 2,5B de parámetros. Frente a Qwen3-0.6B-Base y Llama-3.2-1B, la ventaja en fluidez es notable, mientras que en las tareas de elección múltiple la ganancia es similar a la de Gemma-3-1B.

## Limitaciones y advertencias

- Es un modelo base: continúa texto y no sigue instrucciones; no debe usarse directamente como asistente sin ajuste fino.
- Puede generar hechos incorrectos y alucinaciones, especialmente en consultas de conocimiento.
- El inglés es más débil que el guyaratí, según reconoce el autor.
- No ha recibido ajuste de seguridad, por lo que puede producir contenido inapropiado o sesgado.
- La ventana de contexto es de solo 2048 tokens, insuficiente para documentos largos o conversaciones extensas.
- La licencia es "other": es imprescindible revisar los términos exactos antes de cualquier uso comercial.
- fp16 no está probado; se recomienda fp32 o bf16 para evitar inestabilidades numéricas.
- No se han publicado datos sobre sesgos específicos ni sobre el rendimiento en dominios distintos al corpus de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sinhal/gujarati-543m-base
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
