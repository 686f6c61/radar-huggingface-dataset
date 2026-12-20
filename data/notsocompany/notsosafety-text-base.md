# NotSoCompany/notsosafety-text-base

## Resumen

NotSoSafety text, base (v0.10-preview) es un codificador multilingüe de moderación de contenido de texto desarrollado por NotSoCompany. Se construye sobre `jhu-clsp/mmBERT-base`, un encoder de 307 millones de parámetros totales (110 millones sin contar embeddings) con una ventana de contexto nativa de 8.192 tokens y preentrenamiento en 1.833 idiomas. El modelo resuelve una tarea de clasificación multi-etiqueta: devuelve 19 probabilidades calibradas en un único forward pass, separando etiquetas de daño de etiquetas contextuales no bloqueantes (profanidad, ficción/videojuegos, discusión meta) y una puerta composicional para sujetos menores.

Su relevancia radica en que ofrece un despliegue CPU-first con 48,6 ms de latencia p50 por mensaje individual (40,25 ms en lote) sobre 4 hilos de CPU mediante ONNX de 8 bits, sin necesidad de VRAM de GPU. Además, incorpora soporte nativo para texto extraído por OCR y códigos QR, lo que permite moderar el texto incrustado en memes y tarjetas de estafa. En una evaluación sobre 10 conjuntos de test con 57.796 filas, el modelo se sitúa en segunda posición de 11 sistemas comparados con un AUROC medio de 0,8811, por delante de guardas generativos de 0,6B a 8B parámetros.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder transformer (mmBERT-base) para clasificación multi-etiqueta |
| Parámetros totales | 306.983.462 (307M); 110M sin embeddings |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens nativos |
| Tipos de cuantización | FP32, FP16, INT8 (weight-only ONNX) |
| Idiomas soportados | 19: en, es, pt, fr, de, it, nl, pl, tr, ru, ar, hi, zh, ja, ko, id, vi (base preentrenada en 1.833 idiomas) |
| Licencia | Apache-2.0 (pesos, loader y umbrales); base MIT |
| Formato de pesos | safetensors, ONNX (fp32, fp16, int8) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer derivado de `jhu-clsp/mmBERT-base`, con 307M de parámetros totales y 110M sin contar los embeddings. La cabeza de clasificación produce 19 etiquetas con probabilidades calibradas en un solo forward pass, incluyendo etiquetas de daño, etiquetas de contexto no bloqueantes (`text/context/profanity`, `text/context/gaming_fiction`, `text/context/meta_discussion`) y una puerta composicional `text/subject/minor`.

El entrenamiento se describe como clean-room: exclusivamente sobre corpus abiertos comercialmente limpios y datos sintéticos de primera parte publicados en `NotSoCompany/notsosafety-text-dataset`, sin envíos de usuarios en producción y sin solapamiento con los benchmarks de evaluación, incluido `NotSoCompany/notsosafety-bench-text`. Se entrenó con extracciones reales de RapidOCR y QR junto a corpus de chat y web, de modo que el texto incrustado en memes y tarjetas de estafa se procesa en un flujo separado `image_ocr` / `image_qr`. No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se empleó RLHF o DPO.

## Capacidades

- Clasificación multi-etiqueta de contenido de texto con 19 probabilidades calibradas en una sola pasada.
- Moderación de contenido dañino con separación entre etiquetas de daño y etiquetas de contexto no bloqueantes.
- Puerta composicional para detección de sujetos menores (`text/subject/minor`).
- Detección de inyecciones de prompt (AUROC 0,9528, la mejor de los 11 modelos comparados).
- Detección de spam y estafas (AUROC 0,9816).
- Procesamiento de texto extraído por OCR y códigos QR en flujos separados `image_ocr` / `image_qr` (AUROC 0,9284 en tarjetas de estafa OCR).
- Capacidad multilingüe en 19 idiomas declarados.
- No se menciona soporte de tool calling, function calling, agentes ni modo de razonamiento; al ser un encoder de clasificación, no genera texto.

## Casos de uso

- Moderación de chat en tiempo real en CPU: el modelo procesa un mensaje en 48,6 ms p50 con 4 hilos de CPU y 0 GB de VRAM, lo que permite filtrar conversaciones multi-turno en servidores sin GPU y con presupuesto de latencia ajustado.
- Filtrado de spam y estafas en plataformas de mensajería: con un AUROC de 0,9816 en Spam/Scam, puede integrarse como primera capa de defensa para bloquear enlaces fraudulentos y tarjetas de regalo falsas antes de que lleguen al usuario.
- Protección frente a inyecciones de prompt en pipelines de LLM: su AUROC de 0,9528 en Prompt Injections lo hace adecuado como guarda de entrada que inspecciona el texto del usuario antes de pasarlo a un modelo generativo.
- Moderación de texto incrustado en imágenes: el soporte nativo de OCR y QR permite analizar el texto de memes, capturas y tarjetas de estafa en un flujo `image_ocr` / `image_qr` separado, con un AUROC de 0,9284 en tarjetas de estafa OCR.
- Clasificación de contenido en comunidades multilingües: cubre 19 idiomas (en, es, pt, fr, de, it, nl, pl, tr, ru, ar, hi, zh, ja, ko, id, vi), lo que permite un único modelo para foros y redes con audiencia internacional.
- Cumplimiento y auditoría de contenido: las 19 probabilidades calibradas y la separación entre etiquetas de daño y de contexto permiten registrar decisiones auditables y ajustar umbrales por política sin reentrenar.
- Despliegue en entornos edge o sin GPU: los artefactos ONNX int8 (859,4 MB) y fp16 (586,3 MB) permiten ejecutar la moderación en servidores modestos o contenedores con CPU dedicada.

## Benchmarks y rendimiento

Evaluación sobre 10 conjuntos de test (57.796 filas). El modelo ocupa la posición #2 de 11 con AUROC medio de 0,8811, AP medio de 0,8584 y Recall@1%FPR medio de 0,3692.

| Modelo | AUROC medio |
|---|---|
| mistralai/Shieldstral-1.0-3B | 0,9016 |
| NotSoSafety text, base | 0,8811 |
| Qwen/Qwen3Guard-Gen-8B | 0,8606 |
| nvidia/Llama-3.1-Nemotron-Safety-Guard-8B-v3 | 0,8394 |
| Qwen/Qwen3Guard-Gen-0.6B | 0,8348 |
| Llama-Guard-3-1B | 0,8204 |
| ShieldGemma-2B | 0,7721 |
| Detoxify | 0,6523 |
| KoalaAI | 0,6314 |
| ProtectAI | 0,5852 |

Resultados por suite destacados: Prompt Injections 0,9528 AUROC (mejor de los 11), Spam/Scam 0,9816, NotSoSafety Bench: Text 0,9740, tarjetas de estafa OCR 0,9284. Los guardas GPU de 3B a 8B siguen siendo superiores en suites de rechazo de chat general y adversariales (ToxicChat, XSTest, Aegis v2 y HateCheck).

Rendimiento de artefactos ONNX en CPU (b1_seq64, p50 con 4 hilos):

| Artefacto | Tamaño | Paridad vs PyTorch (abs. media) | Latencia p50 |
|---|---:|---:|---:|
| fp32.onnx | 1.171,7 MB | 7,2e-8 | 64,95 ms |
| fp16.onnx | 586,3 MB | 4,6e-5 | 73,69 ms |
| int8.onnx | 859,4 MB | 1,7e-3 | 48,60 ms |

## Requisitos de hardware

- VRAM: 0 GB en despliegue ONNX CPU; el modelo está diseñado para ejecutarse en CPU.
- GPU recomendadas: no se especifican; el modelo es CPU-first y no requiere GPU.
- Cabe en GPU consumer: sí, aunque no es el escenario objetivo; los pesos FP32 (1.171,7 MB), FP16 (586,3 MB) e INT8 (859,4 MB) caben en cualquier GPU consumer moderna.
- Opciones de despliegue: ONNX Runtime en CPU mediante el loader `notsosafety_text` (`NotSoSafetyTextOnnx`, variante `int8`, `intra_threads=4`); también hay pesos en safetensors para PyTorch. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 48,6 ms p50 por mensaje individual y 40,25 ms en lote sobre 4 hilos de CPU con ONNX int8.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | AUROC medio (10 suites) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NotSoSafety text, base | 307M | 8.192 | 0,8811 | Apache-2.0 (base MIT) | Hugging Face, ONNX CPU |
| mistralai/Shieldstral-1.0-3B | 3B | No disponible | 0,9016 | No disponible | GPU |
| Qwen/Qwen3Guard-Gen-8B | 8B | No disponible | 0,8606 | No disponible | GPU |
| Llama-Guard-3-1B | 1B | No disponible | 0,8204 | No disponible | GPU |
| ShieldGemma-2B | 2B | No disponible | 0,7721 | No disponible | GPU |
| Detoxify | No disponible | No disponible | 0,6523 | No disponible | CPU |

El modelo ofrece el mejor equilibrio entre tamaño (307M), latencia en CPU y rendimiento medio de la comparativa, superando a guardas generativos de hasta 8B en AUROC medio, aunque por detrás de Shieldstral-1.0-3B y con desventaja en suites de rechazo conversacional y adversariales.

## Limitaciones y advertencias

- Los guardas GPU de 3B a 8B obtienen mejores resultados en suites de rechazo de chat general y adversariales (ToxicChat, XSTest, Aegis v2, HateCheck); el modelo no es óptimo para esos casos.
- Es un encoder de clasificación: no genera texto ni respuestas, por lo que no sustituye a un guarda generativo en flujos que requieran explicación o reformulación.
- El modelo es una versión preview (v0.10-preview) con 0 descargas y 0 likes en el Hub; su madurez en producción no está contrastada.
- No se documentan sesgos conocidos ni tasas de alucinación en la información disponible; al ser un clasificador, el riesgo principal es de falsos positivos y falsos negativos en los umbrales.
- La cobertura lingüística declarada es de 19 idiomas, aunque la base se preentrenó en 1.833; el rendimiento fuera de los 19 idiomas no está garantizado.
- La licencia Apache-2.0 aplica a pesos, loader y umbrales de NotSoCompany; el encoder base `jhu-clsp/mmBERT-base` es MIT y debe respetarse su aviso (NOTICE).
- Los datos de entrenamiento son clean-room y sintéticos; el rendimiento puede degradarse en distribuciones de producción no representadas en esos corpus.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NotSoCompany/notsosafety-text-base
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Dataset de entrenamiento: https://huggingface.co/NotSoCompany/notsosafety-text-dataset
- Benchmark: https://huggingface.co/datasets/NotSoCompany/notsosafety-bench-text
- Informe de evaluación: `eval_report.json` (en el repositorio del modelo)
- Contacto de opt-out: optout@notsocompany.com
