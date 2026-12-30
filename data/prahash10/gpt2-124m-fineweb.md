# prahasH10/gpt2-124m-fineweb

## Resumen

`gpt2-124m-fineweb` es un transformer decoder-only de 110,12 millones de parámetros entrenado desde cero por el usuario prahasH10 sobre 2.500 millones de tokens del subconjunto `sample-10BT` de FineWeb-Edu. El modelo reproduce el tamaño de GPT-2 small (12 capas, 12 cabezas, anchura 768) pero sustituye la receta original por RoPE, RMSNorm pre-norm y SwiGLU, además de eliminar los sesgos de las capas lineales. Toda la tubería —tokenizador BPE byte-level, arquitectura, bucle de entrenamiento y evaluación— está implementada por el autor sin usar las clases de modelo de `transformers`.

Su relevancia es metodológica más que de rendimiento: demuestra que un entrenamiento completo desde cero, reproducible y documentado hasta el último hiperparámetro, cabe en 3,27 horas de una única A100 80 GB con un coste de 5,62 dólares. Compite directamente con el GPT-2 124M de OpenAI en compresión de texto (1,0369 frente a 1,0311 bits por byte, un 0,6 % de diferencia) con un 11 % menos de parámetros.

Es un modelo base: continúa texto, no sigue instrucciones y no dispone de ajuste por instrucciones ni de alineación de seguridad. Existe una variante conversacional en `prahasH10/gpt2-124m-chat`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (pre-norm, RoPE, RMSNorm, SwiGLU) |
| Parámetros totales | 110,12 M (84,95 M no de embedding) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantización | No disponible (los pesos se publican en `best.pt`, precisión no especificada; el entrenamiento usó bf16) |
| Idiomas soportados | Inglés |
| Licencia | MIT |
| Formato de pesos | PyTorch `.pt` (`best.pt`, `last.pt`); no hay safetensors ni GGUF |

Datos adicionales de arquitectura: 12 capas, 12 cabezas de atención de 64 dimensiones, anchura 768, MLP SwiGLU con tamaño oculto 2048 (igualado en parámetros a un MLP GELU 4x), vocabulario de 32.768 tokens BPE byte-level entrenado sobre FineWeb-Edu (4,64 bytes por token) y embeddings de entrada y salida compartidos.

## Arquitectura y entrenamiento

El bloque RoPE + RMSNorm + SwiGLU se eligió tras una ablación a 10 M de parámetros en la que la receta clásica de GPT-2 (posiciones aprendidas, LayerNorm, GELU y sesgos) empeoraba la pérdida de validación en 0,035, aproximadamente 15 veces la dispersión entre semillas. El modelo no tiene sesgos en ninguna capa y usa inicialización residual escalada.

El entrenamiento consumió los primeros 2.500 millones de tokens (25 shards de unos 100 M) de FineWeb-Edu `sample-10BT`, lo que supone unas 23 tokens por parámetro, cerca del punto óptimo de cómputo para esta escala. Batch de 524.288 tokens por paso (32 secuencias de 1024 × 16 pasos de acumulación) durante 4.768 pasos, con AdamW (betas 0,9 y 0,95), decaimiento de peso 0,1 solo en matrices, recorte de gradiente 1,0 y una tasa de aprendizaje con pico 6e-4, 300 pasos de calentamiento y decaimiento coseno hasta 6e-5. Precisión bf16 con autocast y `torch.compile`. En una A100 80 GB SXM4 alcanzó 217.000 tokens por segundo, 54 % de MFU y un pico de memoria de 21,3 GB. No se aplicó RLHF, DPO ni ningún ajuste posterior en este modelo base.

## Capacidades

- Generación de texto autoregresiva en inglés con continuaciones coherentes temáticamente.
- Compresión de texto competitiva con GPT-2 124M (1,0369 bits por byte sobre la validación de FineWeb-Edu).
- Comprensión de sentido común básica medida en HellaSwag (0,2780 acc_norm), por encima del azar (0,25) pero por debajo del GPT-2 124M.
- Tokenizador propio BPE byte-level con 32.768 entradas; no necesita dependencias de `transformers` para cargarse.
- Inferencia con decodificación por muestreo (temperatura y top-k) y generación en streaming mediante las utilidades `completion_ids` y `stream_text` del proyecto.
- No dispone de soporte de tool calling, function calling, modo de razonamiento, visión, audio ni capacidades de agente.
- No es un modelo de instrucciones: no sigue órdenes y no tiene etiquetas think ni modo de pensamiento.

## Casos de uso

- Experimentación académica con entrenamiento desde cero: por el detalle del registro (`log.csv` con pérdida, LR, norma de gradiente, tokens/s, MFU, memoria, coste, pérdida de validación y HellaSwag) y el estado completo de reanudación (`last.pt`), es útil como referencia reproducible para estudiar cómo escala la pérdida con los tokens vistos a 110 M de parámetros.
- Evaluación de cambios de arquitectura a pequeña escala: la ablación documentada a 10 M de parámetros entre la receta GPT-2 y RoPE + RMSNorm + SwiGLU sirve como plantilla para medir innovaciones antes de comprometer presupuesto a mayor escala.
- Generación de texto de relleno y datos sintéticos para pruebas: puede producir continuaciones fluidas en inglés para crear corpus de validación o conjuntos de prueba de pipelines de procesamiento de lenguaje.
- Comparación de tokenizadores: al publicar `tokenizer.json` con fusiones, patrones de división y tokens especiales, permite estudiar el efecto de un vocabulario de 32.768 entradas entrenado en un dominio concreto (texto educativo web) frente a vocabularios generalistas.
- Docencia y demostraciones de ciclo completo: el modelo cabe y se entrena con un presupuesto mínimo, lo que lo hace adecuado para enseñar cada etapa de un pipeline de preentrenamiento (datos, tokenizador, bucle, evaluación) sin infraestructura decluster.
- Base de partida para ajuste supervisado controlado: al ser un checkpoint limpio sin alineación, sirve para comparar métodos de ajuste (SFT, DPO) partiendo de un punto conocido y con licencia MIT, siempre que la tarea no requiera precisión factual.

## Benchmarks y rendimiento

| Modelo | Parámetros | Bits/byte (validación FineWeb-Edu) | HellaSwag acc_norm | HellaSwag acc |
|---|---|---|---|---|
| OpenAI GPT-2 124M | 124,4 M | 1,0311 | 0,2972 | 0,2848 |
| gpt2-124m-fineweb | 110,1 M | 1,0369 | 0,2780 | 0,2755 |

Ambos modelos se evaluaron con el mismo código sobre los mismos 48,4 MB de texto de validación de FineWeb-Edu y las 10.042 muestras de validación de HellaSwag. Se usa bits por byte en lugar de perplejidad porque los tokenizadores difieren. La pérdida de validación del modelo es 3,313 por token (perplejidad 27,4) sobre el split completo de 10,5 millones de tokens. HellaSwag se puntuó en estilo de finalización, normalizando la pérdida de cada opción por longitud; la métrica subió de 0,243 a 250 M de tokens a 0,278 a 2.500 M y seguía en ascenso al terminar el entrenamiento.

## Requisitos de hardware

- VRAM para inferencia en precisión de los pesos publicados: al tratarse de 110,12 M de parámetros, el peso bruto ocupa unos 440 MB en fp32 (tamaño del `best.pt`); en bf16 o fp16 rondaría 220 MB, cifra estimada a partir del número de parámetros.
- Cabe con holgura en cualquier GPU de consumo con 4 GB o más de VRAM (GTX 1650, RTX 3050, RTX 4090) e incluso en CPU para generación de unas pocas decenas de tokens por segundo.
- GPU recomendadas para entrenamiento: la información disponible solo documenta 1x A100 80 GB SXM4 con 21,3 GB de pico y 217.000 tokens por segundo.
- Opciones de despliegue: el modelo no se carga con `transformers`, sino con el código propio del proyecto (`llm.evaluate.load_model` y `llm.inference.stream_text`), que admite rutas `hf:` y dispositivo CPU o GPU. No se han publicado conversiones a GGUF, `llama.cpp`, Ollama, vLLM ni TGI.
- Latencia y throughput: no disponibles para inferencia; la única cifra publicada es el rendimiento de entrenamiento (217.000 tokens/s con 54 % de MFU).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gpt2-124m-fineweb | 110,12 M | 1024 | 1,0369 bits/byte; HellaSwag 0,2780 | MIT | Checkpoint `.pt` con código propio |
| OpenAI GPT-2 124M | 124,4 M | 1024 | 1,0311 bits/byte; HellaSwag 0,2972 | MIT | Pesos en `transformers`, safetensors y conversiones GGUF ampliamente difundidas |
| prahasH10/gpt2-124m-chat | No disponible | No disponible | No disponible | No disponible | Variante conversacional del mismo autor, alojada en Hugging Face |

El único comparable con datos en la información disponible es GPT-2 124M, que obtiene mejor puntuación en ambas métricas con más parámetros. Para el resto de la familia de 110 M no hay detalles publicados en la información disponible.

## Limitaciones y advertencias

- Tamaño pequeño: 110 M de parámetros y 2.500 M de tokens producen texto fluido y ajustado al tema, pero con errores factuales frecuentes.
- Entrenado solo con texto educativo web en inglés; hereda los sesgos de esa distribución y no cubre otros idiomas.
- No tiene ajuste de seguridad ni alineación, por lo que puede generar contenido inapropiado.
- No es un modelo de instrucciones: sin el checkpoint conversacional, no debe usarse como asistente.
- El autor desaconseja explícitamente el uso en producción y para preguntas factuales.
- Incompatibilidad con el ecosistema estándar: no hay safetensors ni integración con `transformers`, de modo que el despliegue exige el código del proyecto.
- Licencia MIT permite uso comercial siempre que se conserve la atribución y el aviso de licencia, pero la ausencia de seguridad y de exactitud factual hace que cualquier uso comercial requiera controles propios.
- Ventana de contexto de 1024 tokens, limitante para conversaciones multi-turno o documentos largos.
- La evaluación de HellaSwag seguía mejorando al final del entrenamiento, lo que indica que el modelo está infraentrenado respecto a su potencial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/prahasH10/gpt2-124m-fineweb
- Variante conversacional: https://huggingface.co/prahasH10/gpt2-124m-chat
- Conjunto de datos FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
