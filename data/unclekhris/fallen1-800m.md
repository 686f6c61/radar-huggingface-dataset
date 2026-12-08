# UncleKhris/Fallen1-800M

## Resumen

Fallen1-800M es un modelo de lenguaje causal (decoder-only) de 817.387.008 parámetros entrenado desde cero por el desarrollador independiente UncleKhris. Se trata de un experimento de preentrenamiento y ajuste conversacional a pequeña escala, no de un modelo derivado de una familia consolidada. La arquitectura es un Transformer original con 28 capas, anchura 1536, 16 cabezas de atención, FFN SwiGLU de 4096, RoPE, RMSNorm y embeddings atados, con una ventana de contexto de solo 256 tokens.

El modelo se entrenó en dos fases: modelado de lenguaje sobre English FineWeb-Edu y ajuste conversacional sobre Smol-SmolTalk. Emplea un tokenizador ByteLevel BPE nuevo de 16.000 identificadores y un formato de chat propio basado en los tokens especiales bos, user, assistant y eot.

Su relevancia es principalmente didáctica y de investigación: documenta un pipeline completo de entrenamiento from scratch ejecutado en una única GPU de Kaggle con reinicios entre sesiones. La model card advierte explícitamente de que es un checkpoint experimental sin evaluación humana independiente, por lo que no debe considerarse un modelo fiable para producción ni para asesoramiento profesional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only original (28 capas, anchura 1536, 16 cabezas, SwiGLU FFN 4096, RoPE, RMSNorm, embeddings atados) |
| Parametros totales | 817.387.008 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un Transformer decoder-only diseñado desde cero, sin reutilizar pesos de modelos existentes. Consta de 28 capas con anchura oculta de 1536, 16 cabezas de atención, una FFN SwiGLU con dimensión intermedia 4096, normalización RMSNorm, codificación posicional rotatoria (RoPE) y embeddings de entrada y salida atados. El tokenizador es un ByteLevel BPE nuevo con un vocabulario de 16.000 identificadores, entrenado específicamente para este modelo.

El entrenamiento se realizó en dos etapas: primero modelado de lenguaje sobre English FineWeb-Edu y después ajuste conversacional sobre Smol-SmolTalk. No se especifica en la información disponible el número total de tokens procesados, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO; la model card remite a `training_state.json` para consultar la fase de entrenamiento y los recuentos de tokens. El entrenamiento se ejecutó en una única GPU de Kaggle con reinicios entre sesiones, lo que condiciona la estabilidad y la madurez del checkpoint. El formato de chat esperado es `<|bos|><|user|>pregunta<|eot|><|assistant|>respuesta<|eot|>`.

## Capacidades

- Generación de texto autoregresiva en inglés.
- Conversación multi-turno en formato de chat propio (tokens bos, user, assistant, eot).
- Modelado de lenguaje general tras el preentrenamiento sobre FineWeb-Edu.
- Ajuste conversacional básico sobre Smol-SmolTalk.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingüe más allá del inglés.
- No se documenta visión, audio, modo thinking ni decodificación especulativa.

## Casos de uso

- Investigación sobre entrenamiento from scratch: sirve como referencia reproducible de un pipeline completo (tokenizador, preentrenamiento y ajuste conversacional) ejecutado en hardware de gama baja, útil para estudiar decisiones de arquitectura a escala pequeña.
- Experimentos académicos de scaling laws: con 817 millones de parámetros y un contexto de 256 tokens, permite estudiar el efecto del tamaño del modelo y de la ventana de contexto en tareas de modelado de lenguaje acotadas.
- Pruebas de tokenizadores BPE pequeños: el vocabulario de 16.000 identificadores facilita analizar el impacto de vocabularios reducidos en la calidad de la generación en inglés.
- Docencia y demostraciones de decodificación de texto: el script `chat_inference.py` y el formato de chat explícito permiten ilustrar el funcionamiento interno de un modelo causal en entornos educativos.
- Evaluación comparativa de checkpoints experimentales: útil como línea base de "modelo pequeño entrenado desde cero" frente a modelos destilados o ajustados de familias consolidadas.
- Prototipado de interfaces de chat con restricciones de hardware: al ser un modelo de menos de mil millones de parámetros, puede ejecutarse en GPU de consumo para validar formatos de prompt y flujos de inferencia antes de migrar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión nativa (fp16/bf16): en torno a 1,6 GB para los pesos (817 M de parámetros a 2 bytes por parámetro), más memoria para activaciones y caché KV; con contexto de 256 tokens la caché KV es muy reducida.
- VRAM estimada en fp32: aproximadamente 3,3 GB solo para pesos.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM; cabe holgadamente en RTX 3060, RTX 4060, RTX 4090, A100 y H100.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPU consumer modernas con 6 GB o más.
- Opciones de despliegue: los pesos se distribuyen en safetensors, por lo que la vía natural es PyTorch con el script `chat_inference.py` del repositorio; la conversión a GGUF para llama.cpp u Ollama no está documentada en la información disponible.
- Latencia y throughput: no disponibles; el contexto de 256 tokens limita el throughput efectivo en cargas conversacionales largas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Fallen1-800M | 817 M | 256 | Apache 2.0 | Hugging Face (38 descargas) | Entrenado from scratch, experimental, solo inglés |
| SmolLM2-360M (HuggingFaceTB) | 360 M | 8.192 | Apache 2.0 | Hugging Face | Modelo consolidado de referencia en el rango pequeño; contexto muy superior |
| Qwen2.5-0.5B | 494 M | 32.768 | Apache 2.0 | Hugging Face | Multilingüe, contexto amplio, ampliamente evaluado |
| TinyLlama-1.1B | 1,1 B | 2.048 | Apache 2.0 | Hugging Face | Entrenado sobre corpus mayor, con evaluación publicada |

La comparación debe interpretarse con cautela: Fallen1-800M es un experimento sin benchmarks publicados, mientras que los modelos alternativos cuentan con evaluaciones estandarizadas y contextos entre 8 y 128 veces mayores.

## Limitaciones y advertencias

- Modelo experimental sin evaluación humana independiente, según reconoce el propio autor.
- Riesgo elevado de alucinación, repetición, respuestas fuera de tema y generación de contenido inseguro.
- Contexto de solo 256 tokens, insuficiente para conversaciones multi-turno largas o documentos extensos.
- Solo soporta inglés; no hay capacidades multilingües documentadas.
- No es una fuente fiable de asesoramiento profesional (médico, legal, financiero).
- El entrenamiento se realizó en una única GPU de Kaggle con reinicios entre sesiones, lo que puede afectar a la estabilidad del checkpoint.
- El repositorio ocupa 157 GB, muy por encima de lo esperable para 817 M de parámetros en safetensors; conviene revisar los archivos antes de descargar.
- Licencia Apache 2.0 permite uso comercial, pero la calidad del modelo no lo hace apto para producción sin validación exhaustiva.
- Debe respetarse la licencia de los datasets upstream (FineWeb-Edu y Smol-SmolTalk).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/UncleKhris/Fallen1-800M
- Dataset de preentrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset de ajuste conversacional: https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk
- Script de inferencia: `chat_inference.py` incluido en el repositorio del modelo
- Estado de entrenamiento: `training_state.json` incluido en el repositorio del modelo
