# Remidesbois/poneglyph-lightonocr3-bubble-fr

## Resumen

Poneglyph LightOnOCR-3 0.8B es un ajuste fino del modelo LightOnOCR-3-0.8B de LightOn, especializado en la transcripción de bocadillos (bubbles) de manga en francés. Lo desarrolla Remidesbois dentro del proyecto Poneglyph, una aplicación de OCR para manga, y resuelve un problema muy concreto: extraer el texto de un recorte RGB de un solo bocadillo preservando mayúsculas, acentos y puntuación, sin devolver coordenadas ni geometría.

El modelo parte de la arquitectura nativa Qwen3.5 (`qwen3_5`) con 852.985.920 parámetros y un procesador de visión que redimensiona manteniendo la relación de aspecto en un rango de 65.536 a 1.048.576 píxeles. Sobre 1.612 recortes de test congelados (185 páginas) reporta 0,3880 % CER, 1,4490 % WER y 92,06 % de coincidencia exacta, con un intervalo de confianza del 95 % para el CER de 0,2977–0,4881 % mediante bootstrap por clúster de página.

Es relevante ahora porque demuestra que un modelo de menos de mil millones de parámetros puede alcanzar precisión a nivel de carácter inferior al 0,5 % en un dominio tan específico como el lettering de manga francés, y porque incluye un port WebGPU que mantiene 0,3937 % CER con una mediana de 176 ms por bocadillo, lo que abre la puerta a inferencia en navegador sin servidor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3.5 nativa (`qwen3_5`), transformer multimodal image-text-to-text |
| Parámetros totales | 852.985.920 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BF16 safetensors nativo; assets ONNX validados publicados; cuantizaciones GGUF no disponibles |
| Idiomas soportados | francés (`fr`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), ONNX |
| Resolución de entrada | 65.536–1.048.576 píxeles con redimensionado Qwen que preserva aspecto |
| SHA-256 de pesos | `45c7aa6054eddd1a879715fdb5a3f208dbfedefe06ec270a2f83d7032e61820f` |
| Checkpoint seleccionado | `checkpoint-1175` (fase 1) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo del decoder y parcial de la torre de visión sobre la base `lightonai/LightOnOCR-3-0.8B` (revisión `36d8636925327c671bd8e479c517a004f7566bd9`). Se entrenaron 793.333.056 de los 852.985.920 parámetros: el modelo de lenguaje completo, el merger y los últimos cuatro bloques de visión. El entrenamiento usó pesos maestros en FP32 con estados AdamW, autocast BF16, AdamW fusionado, SDPA, FLA Gated DeltaNet con causal-conv1d SM120, Liger RMSNorm/SwiGLU y cross-entropy ponderada solo sobre el turno del asistente. Cada bocadillo aporta una pérdida normalizada assistant/EOS con un peso extra moderado para textos cortos y onomatopeyas.

El entrenamiento se dividió en dos fases. La primera usó LR del decoder de 1,2e-5, seis épocas, 60 actualizaciones de warmup, decaimiento coseno, batch efectivo de 32 recortes por actualización y aumentación fotométrica suave. La segunda partió del checkpoint 1175 con LR 3e-6, tres épocas, diez actualizaciones de warmup, sin aumentación y con el peso de la pérdida EOS duplicado. Los multiplicadores de LR para visión y merger fueron 0,25 y 0,5 respectivamente. Se conservó el checkpoint de la primera fase porque la consolidación no mejoró el CER de validación nativo (0,4510 % frente a 0,5335 % y 0,4950 % de las variantes evaluadas).

El dataset es un split congelado y disjunto por página: 7.496 recortes de entrenamiento (860 páginas), 1.648 de validación (184 páginas) y 1.612 de test (185 páginas), con auditoría a nivel de píxel que no encontró recortes idénticos entre splits. Una auditoría de anotación sobre 34 recortes locales detectó dos anotaciones de validación claramente incorrectas (recuento de repeticiones y una onomatopeya) y convenciones de capitalización mixtas en 55 de las 169 salidas de validación no exactas bajo el sistema de puntuación histórico.

## Capacidades

- Transcripción de un único recorte RGB de bocadillo de manga en francés, devolviendo solo texto, sin coordenadas ni geometría.
- Preservación de mayúsculas, acentos, puntuación y comillas visibles en la salida.
- Manejo de onomatopeyas y repeticiones de lettering estilizado, con peso de pérdida específico durante el entrenamiento.
- Prompt oficial vacío con solo imagen y `enable_thinking=False`; el modelo no usa modo de razonamiento ni muestreo.
- Integración en la aplicación Poneglyph junto a Surya y Falcon para recortes de bocadillo.
- Port WebGPU para inferencia en navegador con precisión prácticamente idéntica al nativo (0,3937 % CER frente a 0,3880 %).
- No soporta tool calling, function calling, agentes multi-paso, visión general, audio ni otras modalidades fuera del OCR de bocadillos.

## Casos de uso

- Digitalización de manga francófono: el modelo transcribe cada bocadillo recortado por un detector de páginas (por ejemplo, el modelo hermano `poneglyph-lightonocr3-page-fr`) y produce el guion textual de la obra con un CER inferior al 0,4 %, adecuado para subtitulado o audiolibro.
- Traducción asistida de manga: al preservar acentos, mayúsculas y puntuación, la salida sirve directamente como entrada para un motor de traducción sin necesidad de postprocesado de normalización.
- Lectura en navegador: el port WebGPU permite transcribir bocadillos en el cliente a una mediana de 176 ms por recorte, útil para lectores de manga web que ofrecen texto seleccionable o búsqueda sin enviar imágenes a un servidor.
- Accesibilidad: generación de capas de texto alternativo para lectores de pantalla sobre páginas escaneadas, aprovechando la coincidencia exacta del 92,06 % para minimizar correcciones manuales.
- Archivística y catalogación: indexación full-text de colecciones de manga en francés a partir de recortes de bocadillo, con la ventaja de que el modelo no devuelve geometría y simplifica el pipeline de datos.
- Control de calidad editorial: comparación automática entre el lettering impreso y el guion original para detectar erratas o discrepancias de puntuación en reediciones.
- Investigación en OCR de dominio específico: el modelo y sus métricas congeladas sirven como referencia reproducible para evaluar detectores y transcriptores sobre el mismo conjunto de test de 1.612 recortes.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| Recortes / páginas de test | 1.612 / 185 |
| CER | 0,3880 % |
| WER | 1,4490 % |
| Coincidencia exacta | 92,06 % |
| Intervalo CER 95 % (bootstrap por página) | 0,2977–0,4881 % |
| Salidas vacías o limitadas por tokens | 0 / 0 |
| CER validación nativo (BF16) | 0,4510 % |
| CER port WebGPU | 0,3937 % |
| Latencia port WebGPU (mediana) | 176 ms/bocadillo |

La model card indica que la comparación pareada no estableció una ventaja en CER frente a Surya; las predicciones crudas de Surya se re-puntuaron con el mismo protocolo corregido (comillas visibles conservadas, solo espacios normalizados). No se publican resultados de MMLU, HumanEval ni GSM8K, que no aplican a esta tarea.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 1,7 GB solo para pesos (852.985.920 parámetros × 2 bytes), más activaciones y caché del procesador de visión; en la práctica cabe en GPUs consumer de 8 GB o superiores.
- GPU recomendadas: RTX 5090 (usada en el entrenamiento, identificada como `rtx5090-20261012-bubble`), RTX 4090, RTX 3090, A100 y H100 para despliegues por lotes.
- Cabe en GPU consumer: sí, en cualquier tarjeta con 8 GB o más en BF16; en FP16 también, y con cuantización a 8 bits cabría en 4 GB.
- Opciones de despliegue: Transformers (recarga limpia validada), ONNX Runtime con los assets publicados, y WebGPU en navegador mediante el port del proyecto Poneglyph. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: mediana de 176 ms por bocadillo en WebGPU; no se publican cifras de throughput nativo por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Tarea | CER (mismo test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| poneglyph-lightonocr3-bubble-fr | 852.985.920 | Transcripción de bocadillo FR | 0,3880 % | Apache 2.0 | Hugging Face, ONNX, WebGPU |
| poneglyph-lightonocr2-1b-bubble-fr | no disponible | Transcripción de bocadillo FR | no disponible | no disponible | Hugging Face |
| poneglyph-surya-ocr2-bubble-fr | no disponible | Transcripción de bocadillo FR | re-puntuado, sin ventaja establecida | no disponible | Hugging Face |
| Surya (OCR general) | no disponible | OCR multilingüe | re-puntuado con protocolo idéntico | no disponible | no disponible |

La model card no ofrece una tabla comparativa con cifras de los modelos hermanos; solo indica que la comparación pareada con Surya no estableció ventaja en CER y que el modelo de páginas (`poneglyph-lightonocr3-page-fr`) cubre la detección y las cajas delimitadoras que este modelo deliberadamente omite.

## Limitaciones y advertencias

- Solo francés: no se ha entrenado ni evaluado en otros idiomas, y la etiqueta de idioma del repositorio es únicamente `fr`.
- Solo transcribe un recorte de bocadillo; no detecta bocadillos ni devuelve coordenadas, por lo que requiere un detector externo para páginas completas.
- Riesgo de alucinación en lettering muy estilizado u onomatopeyas: la auditoría encontró convenciones de capitalización mixtas y casos inciertos en anotaciones de referencia.
- La evaluación es de dominio local (1.612 recortes de 185 páginas) y no garantiza el mismo CER en otros corpus, imprentas o resoluciones.
- El test histórico se usó también para evaluar Surya, aunque no para seleccionar checkpoint ni hiperparámetros de esta ejecución; la selección se hizo solo sobre CER de validación.
- El conjunto de entrenamiento no está certificado en su totalidad: solo se inspeccionaron visualmente 34 recortes, y los recortes, referencias y predicciones por ejemplo permanecen locales.
- El modo de razonamiento debe desactivarse (`enable_thinking=False`) y el prompt debe ser el vacío oficial con solo imagen; desviarse de esa configuración puede degradar la salida.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y los assets derivados deben verificarse por separado antes de redistribuir.
- El repositorio tiene 19 descargas y 0 likes en el momento de la consulta, por lo que la validación por terceros es prácticamente inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Remidesbois/poneglyph-lightonocr3-bubble-fr
- Modelo base: https://huggingface.co/lightonai/LightOnOCR-3-0.8B
- Modelo de páginas y cajas: https://huggingface.co/Remidesbois/poneglyph-lightonocr3-page-fr
- Modelo hermano Surya: https://huggingface.co/Remidesbois/poneglyph-surya-ocr2-bubble-fr
- Modelo hermano LightOnOCR-2 1B: https://huggingface.co/Remidesbois/poneglyph-lightonocr2-1b-bubble-fr
- Métricas crudas de benchmark: https://huggingface.co/Remidesbois/poneglyph-lightonocr3-bubble-fr/blob/main/benchmark_native.json
