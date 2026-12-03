# tartaru5/TinyTangLM-7.8M-Base

## Resumen

TinyTangLM-7.8M-Base es un modelo de lenguaje causal decoder-only de escala ultrapequeña (7,86 millones de parámetros) desarrollado por el usuario tartaru5 y publicado en Hugging Face bajo licencia MIT. Está entrenado desde cero exclusivamente sobre poesía clásica china de la dinastía Tang en chino simplificado, con el objetivo de generar poemas clásicos con estructura métrica, rimas y paralelismo correctos. Su arquitectura sigue el estilo Llama (RMSNorm, RoPE, SwiGLU y weight tying) con 6 capas, 6 cabezas de atención y una dimensión de embedding de 288.

El modelo es relevante por su extrema ligereza: los pesos en FP16 ocupan unos 15 MB, lo que permite ejecutarlo en CPU o en cualquier GPU de consumo sin apenas requisitos de memoria. Emplea tokenización a nivel de carácter con un vocabulario de 6.530 tokens (cobertura del 99,92 % del corpus) y una ventana de contexto de 256 tokens, suficiente para la mayoría de formas poéticas Tang.

Se distribuye como modelo base de preentrenamiento, sin ajuste por instrucciones ni RLHF, orientado a generación libre de poesía y a continuación a partir de un inicio dado. El vocabulario reserva tokens especiales de rol (`<sys>`, `<usr>`, `<ast>`) para facilitar un futuro ajuste supervisado (SFT) con control de emociones o palabras clave.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Llama (RMSNorm + RoPE + SwiGLU + weight tying) |
| Parámetros totales | 7.856.352 (7,86 M); 5,98 M sin contar el esqueleto del vocabulario |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens (`max_seq_len=256`) |
| Tipos de cuantización | No disponible (solo se publican pesos FP16 y FP32) |
| Idiomas soportados | Chino (clásico, simplificado) |
| Licencia | MIT |
| Formato de pesos | safetensors (FP16, ~15 MB) y pytorch_model.bin (FP32, ~30 MB) |

Configuración interna: `n_layer=6`, `n_head=6`, `n_embd=288`, `intermediate_size=768`, `vocab_size=6.530`.

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de tipo Llama con normalización RMSNorm, embeddings posicionales rotatorios (RoPE), activación SwiGLU en las capas feed-forward y atado de pesos entre la matriz de embedding y la proyección de salida (weight tying), lo que reduce el recuento efectivo de parámetros. La tokenización es a nivel de carácter único, con un vocabulario de 6.530 entradas que cubre el 99,92 % del corpus de entrenamiento y reserva tokens especiales de rol y control para usos posteriores.

El preentrenamiento se realizó sobre un corpus de poesía Tang en chino simplificado: 53.524 poemas para entrenamiento y 1.092 para validación. El mejor punto de validación se alcanzó en la época 9 (paso 3.600), con `val_loss = 3,9661` y `val_ppl = 52,78`. No se menciona en la información disponible el número total de tokens procesados ni el uso de RLHF, DPO o ajuste por instrucciones; se trata explícitamente de un modelo base sin contaminación por plantillas de instrucciones.

## Capacidades

- Generación de poesía clásica china Tang (cinco y siete caracteres por verso, con formas como 五言律诗, 七言绝句 y otras).
- Generación libre sin condición (unconditional) y continuación a partir de un inicio dado (primeros caracteres o primer verso).
- Aprendizaje implícito de rima, paralelismo (对仗) y combinación de imágenes poéticas clásicas.
- Tokenización a nivel de carácter con tokens de rol reservados (`<sys>`, `<usr>`, `<ast>`) preparados para un futuro ajuste por instrucciones.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni uso como agente.
- No dispone de capacidades de visión, audio ni modo de razonamiento explícito (thinking mode).
- Capacidad multilingüe limitada al chino clásico; no se documenta soporte de otros idiomas.
- No acepta instrucciones en lenguaje natural (por ejemplo, "escribe un poema triste") al no haber sido ajustado por instrucciones.

## Casos de uso

- Generación de poemas Tang para contenido editorial o educativo: el modelo produce composiciones de cinco o siete caracteres con estructura métrica coherente, útil para ejemplos didácticos de literatura clásica china o para material de divulgación.
- Continuación de versos a partir de un inicio dado: permite introducir los primeros caracteres o el primer verso (`--prompt "明月照高楼，"`) y obtener el resto del poema, lo que encaja en herramientas de escritura asistida para poetas o estudiantes.
- Base para ajuste supervisado (SFT) con control de emociones o palabras clave: los tokens de rol ya reservados en el vocabulario permiten entrenar variantes que acepten instrucciones del tipo "poema sobre el otoño" sobre este mismo esqueleto, con un coste de cómputo mínimo.
- Prototipado e investigación en modelos de lenguaje de escala reducida: con 7,86 M de parámetros y pesos de 15 MB, sirve como banco de pruebas para experimentos de tokenización por carácter, curvas de escalado o técnicas de decodificación sin necesidad de infraestructura GPU.
- Aplicaciones educativas interactivas y demos ligeras: el script `generate.py` permite un modo interactivo de escritura de poemas que puede desplegarse en CPU o en un portátil, sin dependencias de frameworks pesados (solo PyTorch y safetensors).
- Generación de corpus sintético de poesía clásica: puede emplearse para aumentar datasets de poesía Tang con fines de investigación en procesamiento de lenguaje clásico chino, dado su bajo coste de inferencia.
- Integración en entornos con restricciones severas de memoria: al ocupar unos 15 MB en FP16, es viable en dispositivos embebidos, navegadores o funciones serverless con límites de memoria muy ajustados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. El único dato de rendimiento reportado es la métrica de validación del preentrenamiento:

| Métrica | Valor |
|---|---|
| Val loss (mejor, época 9, paso 3600) | 3,9661 |
| Val perplexity (mejor, época 9, paso 3600) | 52,78 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en FP16 (pesos de ~15 MB más estados de activación para contexto de 256 tokens); en FP32, unos 30 MB de pesos.
- GPU recomendadas: cualquier GPU, incluida una GTX 1050 o integrada; también funciona en CPU sin problema.
- Cabe en cualquier GPU de consumo y en CPU; no requiere GPU dedicada.
- Opciones de despliegue: PyTorch puro con los scripts incluidos (`generate.py`, `model.py`, `tokenizer.py`) y `huggingface_hub` para descarga automática. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera una latencia muy baja, pero no se aportan cifras.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparaciones publicadas con otros modelos de poesía clásica china de escala similar en la información proporcionada. La siguiente tabla recoge únicamente los datos estructurales conocidos de este modelo; las alternativas se indican como no disponibles al no poder verificarse sus especificaciones en la información facilitada.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| TinyTangLM-7.8M-Base | 7,86 M | 256 | MIT | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un modelo base sin ajuste por instrucciones: no responde a peticiones en lenguaje natural y solo genera poesía o continúa un texto dado.
- Sesgos: al entrenarse exclusivamente con poesía Tang, reproduce tópicos, imágenes y estereotipos propios del corpus clásico; no se documenta un análisis de sesgos.
- Riesgo de alucinación: puede generar versos métricamente plausibles pero sin sentido, con combinaciones de imágenes incoherentes o caracteres poco frecuentes; el tamaño reducido del modelo limita la coherencia semántica.
- Limitación de contexto: la ventana de 256 tokens restringe la generación a poemas cortos; formas largas (排律, 古风歌行) pueden truncarse o degradarse.
- Limitación de idioma: solo chino clásico simplificado; no hay soporte de otros idiomas ni de chino moderno conversacional.
- Distribución de géneros: el corpus contiene aproximadamente un 70,5 % de 五/七言绝句 y 律诗, por lo que en generación libre sin condición pueden aparecer poemas de seis versos o formas irregulares; se recomienda fijar el inicio o ajustar los parámetros de muestreo (`temperature=0,72–0,80`, `top_k=25–35`).
- Licencia MIT: permite uso comercial y modificación, pero no se documentan garantías ni evaluaciones de seguridad para producción.
- El repositorio se creó y actualizó el 30 de noviembre de 2026 según los metadatos, fecha que conviene verificar antes de citarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tartaru5/TinyTangLM-7.8M-Base
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
