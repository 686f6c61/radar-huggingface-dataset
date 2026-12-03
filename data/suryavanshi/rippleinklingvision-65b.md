# suryavanshi/RippleInklingVision-65B

## Resumen

RippleInklingVision-65B es un modelo experimental de visión-lenguaje publicado por el usuario suryavanshi en Hugging Face. Se construye acoplando un decodificador de lenguaje Ripple-65B-Preview (65.119.569.744 parámetros reales según safetensors, hidden size 5120) con el backbone visual congelado Inkling-2 ViT (292.041.728 parámetros) de thinkingmachines/Inkling-2-Small, mediante un proyector entrenado de 44.838.656 parámetros. El resultado es un VLM de tipo image-text-to-text que acepta imágenes y texto y genera respuestas en inglés.

El modelo se distribuye como checkpoint de desarrollo muy temprano: la propia model card lo describe como "very early checkpoint — work in progress", correspondiente al paso 1.563 de una única época de entrenamiento. El autor advierte explícitamente de un rendimiento pobre en lectura de documentos y OCR, así como en percepción sintética, con respuestas incorrectas, alucinaciones y salidas repetitivas esperables. No es un modelo listo para producción.

Su relevancia es, por tanto, la de una pieza de investigación reproducible: el repositorio incluye el modelo de lenguaje completo, el ViT, el proyector, el procesador de imagen, el tokenizer y la implementación en Python, con código de entrenamiento publicado en GitHub. Sirve como referencia para estudiar alineamiento de proyectores sobre decodificadores congelados y para experimentar con arquitecturas híbridas de visión y lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Ripple-65B-Preview) + ViT (Inkling-2) + proyector MLP |
| Parametros totales | 65.119.569.744 (decodificador ~64,78B + ViT 292.041.728 + proyector 44.838.656) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en BF16; el proyector se mantiene en FP32) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, con código personalizado (trust_remote_code=True) |

## Arquitectura y entrenamiento

El modelo combina tres componentes. El decodificador de lenguaje es Ripple-65B-Preview, con tamaño nominal de 65B parámetros y hidden size 5120, congelado en BF16. El backbone visual es el ViT de Inkling-2, de 292.041.728 parámetros, con 23 capas, 16 cabezas y anchura 1024, también congelado en BF16. La conexión entre ambos es un proyector de 44.838.656 parámetros con pesos maestros en FP32, cuya arquitectura es LayerNorm(1024) → concatenación de 4 parches → Linear(4096, 4864) → GELU → Linear(4864, 5120). El token CLS participa en la atención visual y se elimina antes de la proyección; los embeddings visuales proyectados se dividen por la escala de embedding de Ripple antes de insertarse en la entrada del lenguaje.

El procesamiento de imagen conserva la relación de aspecto con un lado largo máximo de 1280 px y un presupuesto de hasta 1024 tokens visuales, con parches nativos de 20×20 RGB y fusión espacial 2×2. El entrenamiento consistió en alineamiento supervisado solo del proyector sobre 100.000 pares pregunta-respuesta procedentes de 54.047 imágenes distintas, más 1.020 pares de validación de 1.019 imágenes, cubriendo 17 fuentes y 12 categorías de tarea (DocVQA, InfographicVQA, ChartQA, TextVQA, VQAv2, CLEVR, ScreenQA, TallyQA, entre otras). Se usó AdamW, batch global nominal de 64, learning rate pico de 5e-4 con decaimiento coseno, 94 pasos de warmup y clipping de gradiente a 1, durante una única época. El entrenamiento se reanudó desde el checkpoint de alineamiento del paso 700 usando FSDP para fragmentar el decodificador congelado y DDP para sincronizar el proyector; la pérdida de respuesta en validación en el paso 700 fue de 1,23.

## Capacidades

- Generación de texto condicionada por imagen (image-text-to-text) en inglés.
- Comprensión de imágenes con entrada de una o varias imágenes y de solo texto.
- Respuesta a preguntas sobre documentos, gráficos, infografías y capturas de pantalla, aunque con calidad pobre en el estado actual.
- Generación con caché, un único beam y una sola secuencia de salida por prompt; generación por lotes mediante left padding.
- Soporte de plantilla de chat heredada de Ripple (tokenizer, chat template y token de fin de turno).
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (solo inglés).
- Vídeo y audio: no implementados.

## Casos de uso

- Investigación sobre alineamiento de proyectores: el modelo permite estudiar cómo se comporta un proyector entrenado sobre un decodificador congelado, comparando el checkpoint del paso 700 con el del 1.563 y analizando la curva de pérdida.
- Reproducción de experimentos: al incluir código de entrenamiento, evaluación y documentación del run, sirve para replicar el pipeline de datos (100.000 QAs de 17 fuentes) y el esquema FSDP + DDP.
- Pruebas de infraestructura multi-GPU: con más de 120 GiB de pesos en BF16, es un banco de pruebas para `device_map="balanced"` y reparto de memoria entre GPUs.
- Evaluación de robustez de VLMs tempranos: útil para medir tasas de alucinación y repetición en tareas de OCR y percepción sintética, documentando los fallos conocidos.
- Docencia y divulgación: ejemplo didáctico de arquitectura VLM modular (ViT + proyector + LLM) con componentes claramente separados y trazables.
- Base para fine-tuning futuro: punto de partida para quien quiera continuar el entrenamiento del proyector o descongelar capas del decodificador, dado que la licencia Apache 2.0 lo permite.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento reportado es la pérdida de respuesta en validación en el paso 700: 1,23.

## Requisitos de hardware

- VRAM estimada: solo los pesos del decodificador en BF16 superan los 120 GiB; el modelo completo no cabe en una GPU de 80 GB.
- GPU recomendadas: despliegue multi-GPU obligatorio (por ejemplo, varias A100 80 GB o H100 80 GB); una sola RTX 4090 (24 GB) es insuficiente incluso en cuantización no documentada.
- Consumer GPU: no cabe en ninguna GPU de consumo en BF16.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` y `device_map="balanced"`; no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| RippleInklingVision-65B | 65,1B totales | no disponible | Apache 2.0 | Checkpoint experimental, paso 1.563 |
| Ripple-65B-Preview (base) | 65B nominales | no disponible | no disponible | Modelo base del decodificador |
| Inkling-2-Small (base) | 292M (ViT) | no disponible | no disponible | Solo se usa su backbone visual |

No se dispone de datos de benchmarks que permitan comparar el rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- Checkpoint muy temprano (paso 1.563, una época): el autor advierte de rendimiento pobre en lectura de documentos y OCR, alucinaciones y salidas repetitivas.
- No es un modelo listo para producción; debe tratarse como material de investigación.
- Solo inglés; sin soporte de vídeo ni audio.
- Longitud de contexto no documentada.
- Requiere `trust_remote_code=True` y código personalizado, lo que implica revisar la implementación antes de ejecutarla.
- El proyector debe mantenerse en FP32; llamar a `model.bfloat16()` convertiría los pesos maestros guardados.
- Sesgos conocidos: no documentados, pero heredables de los datasets de entrenamiento (FineVision, DocVQA, VQAv2, etc.).
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la calidad actual del modelo hace inviable ese escenario.

## Enlaces

- Hugging Face: https://huggingface.co/suryavanshi/RippleInklingVision-65B
- Repositorio de código y documentación: https://github.com/suryavanshi/RippleInklingVision
- Modelo base del decodificador: ricursiveAI/Ripple-65B-Preview
- Modelo base del backbone visual: thinkingmachines/Inkling-2-Small
