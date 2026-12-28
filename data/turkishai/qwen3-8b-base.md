# turkishai/Qwen3-8B-Base

## Resumen

Qwen3-8B-Base (repositorio `turkishai/Qwen3-8B-Base`) es una réplica de los pesos del modelo base Qwen3-8B-Base publicado por el equipo Qwen. El repositorio lo mantiene la cuenta turkishai, que conserva los pesos originales sin modificar y aporta material divulgativo en turco (una ficha interactiva, ejemplos de continuación de texto y una guía para evaluar el modelo con el conjunto Hellaswag-TR). Se trata de un modelo de lenguaje causal denso de 8.190.735.360 parámetros, con 36 capas y una ventana de contexto de 32.768 tokens.

Al ser la versión *base* (etapa de preentrenamiento), no ha pasado por ajuste fino supervisado ni por alineamiento con preferencias, por lo que su uso natural es la continuación de texto, la puntuación de secuencias y como punto de partida para ajuste fino. Resulta relevante ahora porque Qwen3 amplía el corpus de preentrenamiento a 36 billones de tokens en 119 idiomas y aplica un preentrenamiento en tres etapas que extiende las secuencias hasta 32k, con licencia Apache 2.0 y pesos en safetensors compatibles con `transformers`, TGI y endpoints.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3) |
| Parametros totales | 8.190.735.360 (8,2B); 6,95B sin embeddings |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | 119 idiomas segun el preentrenamiento de Qwen3 (lista detallada no disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Datos adicionales del modelo base original: 36 capas, 32 cabezas de atencion para consulta (Q) y 8 para clave-valor (KV), es decir, atencion con query grouping (GQA).

## Arquitectura y entrenamiento

Qwen3-8B-Base es un transformer causal denso con GQA (32 cabezas Q, 8 cabezas KV), 36 capas y normalizacion qk-layernorm aplicada en todos los modelos de la familia Qwen3. El preentrenamiento se realizo sobre 36 billones de tokens en 119 idiomas, con una mezcla enriquecida de datos de codigo, STEM, razonamiento, libros, multilingue y datos sinteticos. El proceso consta de tres etapas: la primera cubre modelado de lenguaje general y adquisicion de conocimiento; la segunda refuerza razonamiento, STEM, codigo y logica; y la tercera amplia la comprension de contexto largo extendiendo las secuencias de entrenamiento hasta 32k tokens. Los hiperparametros (learning rate, batch size) se ajustaron mediante estudios de scaling law separados para modelos densos y MoE.

Este repositorio concreto no anade entrenamiento: conserva los pesos de la revision `49e3418fbbbca6ecbdf9608b4d22e5a407081db4` de `Qwen/Qwen3-8B-Base`. Al ser un checkpoint de preentrenamiento, no ha recibido RLHF, DPO ni ajuste instruccional, y carece de modo de razonamiento o etiquetas think propias de las variantes post-entrenadas. Requiere `transformers>=4.51.0`; con versiones anteriores se produce el error `KeyError: 'qwen3'`.

## Capacidades

- Continuacion de texto libre y generacion autoregresiva de hasta 32.768 tokens de contexto.
- Puntuacion de secuencias mediante log-probabilidades por token; el autor propone usarlo para elegir la mejor continuacion en tareas de eleccion multiple (por ejemplo, Hellaswag-TR).
- Base solida para ajuste fino supervisado (SFT), LoRA/QLoRA, DPO o destilacion, al no estar alineado.
- Cobertura multilingue amplia derivada del corpus de 119 idiomas de Qwen3.
- Conocimiento de codigo, STEM y razonamiento adquirido en la segunda etapa de preentrenamiento, aunque sin formato de instrucciones.
- No incluye, en esta version base, tool calling, modo agente, vision, audio ni modo de razonamiento activable.

## Casos de uso

- Continuacion de narrativa y generacion creativa: el modelo mantiene voz narrativa y coherencia de personajes en textos largos, como demuestra el ejemplo turco de la ficha del autor (un relato en primera persona sobre una taquilla de cine).
- Evaluacion de modelos en turco: el autor propone usar las log-probabilidades por token para puntuar las cuatro continuaciones de Hellaswag-TR y comparar con la respuesta correcta.
- Punto de partida para ajuste fino instruccional: al ser base, un SFT con datos propios produce modelos de chat sin arrastrar sesgos de alineamiento ajeno; util para dominios regulados o lenguas poco cubiertas.
- Modelo de referencia para QLoRA en GPU de consumo: con 8,2B parametros y cuantizacion de 4 bits, el ajuste cabe en una RTX 4090 o A6000, permitiendo especializacion por dominio con coste bajo.
- Generacion de codigo asistida tras ajuste: el preentrenamiento incluye codigo y la ventana de 32k permite procesar ficheros completos o varios archivos en el prompt.
- Clasificacion y filtrado de texto por log-probabilidad: util para puntuar candidatos en sistemas de recuperacion, deteccion de anomalias textuales o reranking sin necesidad de cabezas adicionales.
- Destilacion hacia modelos mas pequenos: como profesor en pipelines de destilacion de conocimiento para modelos de 1-3B en idiomas con pocos recursos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La ficha original remite al blog de Qwen (`https://qwenlm.github.io/blog/qwen3/`) para las evaluaciones detalladas, pero no incluye cifras concretas.

## Requisitos de hardware

- Inferencia en precision completa (bf16, ~16,4 GB de pesos): requiere al menos 18-20 GB de VRAM, por lo que cabe en A100 40GB/80GB, H100, L40S, RTX A6000 (48GB) y A5000/A6000 Ada; no cabe en RTX 4090 (24GB) con margen escaso para KV cache de contexto largo (la KV cache con GQA de 8 cabezas es moderada, pero el margen es minimo).
- Cuantizacion de 8 bits: ~9 GB, viable en RTX 3090/4090 y L4.
- Cuantizacion de 4 bits (GPTQ/AWQ/bnb): ~5 GB, cabe en RTX 3060 12GB, RTX 4070 y GPUs de 8 GB con contexto reducido.
- Despliegue: `transformers` (>=4.51.0), Text Generation Inference (TGI), `llama.cpp` y Ollama mediante conversiones GGUF, y vLLM si se dispone de build con soporte Qwen3.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| turkishai/Qwen3-8B-Base (esta ficha) | 8,2B densos | 32.768 | Apache 2.0 | Replica de pesos de Qwen3-8B-Base con material divulgativo en turco |
| Qwen/Qwen3-8B-Base (original) | 8,2B densos | 32.768 | Apache 2.0 | Fuente de los pesos; mismo rendimiento |
| Qwen/Qwen3-8B (post-entrenado) | 8,2B densos | 32.768 | Apache 2.0 | Ajustado para chat, con modo de razonamiento y etiquetas think |
| Llama 3.1 8B | 8,0B densos | 131.072 | Llama 3.1 Community License | Contexto mayor, licencia con restricciones de uso |

## Limitaciones y advertencias

- Es un modelo base: no responde a instrucciones de forma fiable ni mantiene formato de chat; usarlo en aplicaciones conversacionales sin ajuste produce resultados pobres.
- Riesgo de alucinacion alto en tareas factuales al carecer de alineamiento y de datos de instrucciones.
- Sesgos heredados del corpus de preentrenamiento de Qwen3, no documentados en detalle en esta ficha.
- El repositorio es una copia de terceros: no recibe mejoras del equipo Qwen y su continuidad no esta garantizada. Para uso en produccion es preferible referenciar el repositorio original.
- La model card del autor esta en turco y contiene material divulgativo (imagenes, HTML); no anade evaluaciones cuantitativas.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de la documentacion de Qwen3 y la licencia de los datos si se redistribuye.
- Requiere `transformers>=4.51.0`; con versiones anteriores falla la carga con `KeyError: 'qwen3'`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/turkishai/Qwen3-8B-Base
- Modelo original: https://huggingface.co/Qwen/Qwen3-8B-Base
- Revision concreta de pesos: https://huggingface.co/Qwen/Qwen3-8B-Base/tree/49e3418fbbbca6ecbdf9608b4d22e5a407081db4
- Informe tecnico (arXiv 2505.09388): https://arxiv.org/abs/2505.09388
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repositorio GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion: https://qwen.readthedocs.io/en/latest/
- Ficha interactiva del autor: https://turkishai-blog.static.hf.space/kartlar/qwen3-8b-base.html
- Articulo sobre seleccion de pruebas en turco: https://turkishai-blog.static.hf.space/posts/turkce-test-secimi.html
- Indice de modelos del autor: https://turkishai-blog.static.hf.space/modeller.html
- Dataset Hellaswag-TR: https://huggingface.co/datasets/BILGEM-AI/Hellaswag-TR
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
