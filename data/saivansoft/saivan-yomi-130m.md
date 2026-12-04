# saivansoft/saivan-yomi-130m

## Resumen

SaivanYomi-130M es un modelo de desambiguación contextual de lecturas kanji y conversión a furigana para texto en japonés, desarrollado por saivansoft. A diferencia de un token-classification genérico, resuelve heterónimos (mismo kanji, distinta lectura según contexto), rendaku, cambios eufónicos en numerales, contadores y fechas, y lecturas de topónimos, generando salidas sin pérdida de caracteres en múltiples formatos: HTML `<ruby>`, furigana entre paréntesis, notación Aozora Bunko, hiragana, katakana y romaji en cinco sistemas (Hepburn, con macron, pasaporte, Nippon-shiki y Kunrei-shiki).

El modelo se basa en una arquitectura ModernBERT con 151.058.181 parámetros totales (pese al "130M" del nombre comercial) y se distribuye tanto en `model.safetensors` (PyTorch) como en `onnx/model.onnx` para inferencia ligera en CPU. Su pipeline declarado es token-classification y está especializado exclusivamente en japonés.

Su relevancia práctica radica en que cubre el frontend G2P de sistemas TTS japoneses, la asistencia a la lectura y los pipelines NLP que requieren anotación fonética fiable. Es un modelo pequeño, con licencia Apache 2.0 y publicado recientemente, orientado a despliegue en producción con bajo coste computacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer bidirectional) |
| Parametros totales | 151.058.181 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuye safetensors y ONNX; no se documentan cuantizaciones) |
| Idiomas soportados | japones (ja) exclusivamente |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PyTorch) y ONNX (`onnx/model.onnx`) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura ModernBERT, un encoder transformer bidireccional moderno que incorpora mejoras de eficiencia respecto a BERT clásico (atención con rotatory positional embeddings y capas optimizadas). Sobre esta base, el autor combina "análisis de lattice morfofonológico" con "inferencia contextual neuronal bidireccional", según la model card, para resolver la lectura de kanji en función del significado de la oración completa.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones como decodificación especulativa o atención lineal. La innovación declarada es funcional: la distinción de dos pistas fonológicas (la lectura ortográfica, p. ej. `おうさま`, frente a la pronunciación real, `オーサマ`), el alineamiento sin pérdida entre raíz kanji y okurigana, y la paridad exacta de salida entre los backends ONNX y PyTorch.

## Capacidades

- Desambiguación contextual de heterónimos: resuelve lecturas como `人気` (`にんき`/`ひとけ`), `辛い` (`からい`/`つらい`), `生物` (`せいぶつ`/`なまもの`), `描く` (`かく`/`えがく`) o `空く` (`すく`/`あく`) según el contexto.
- Desambiguación de topónimos con lecturas múltiples: distingue `嵐山` (`あらしやま`, Kioto) de `武蔵嵐山` (`むさしらんざん`, Saitama).
- Procesamiento de numerales, fechas y contadores: cambios eufónicos y lecturas especiales como `12月1日` → `12月ついたち` o `1日3回` → `1にち3かい`.
- Manejo de rendaku (sonorización secuencial) y lecturas de compuestos (jukujikun).
- Conversión a múltiples formatos de salida: HTML `<ruby>`, furigana entre paréntesis, notación Aozora Bunko, hiragana, katakana y romaji (Hepburn, con macron, pasaporte, Nippon-shiki, Kunrei-shiki).
- Alineamiento sin pérdida: preserva puntuación, caracteres alfanuméricos, espacios y símbolos originales.
- Doble backend de inferencia (ONNX Runtime en CPU por defecto; PyTorch en CPU/CUDA) con salidas idénticas.
- Capacidad de etiquetado a nivel de token (pipeline token-classification) orientada a la anotación fonética.
- No soporta tool calling, function calling, razonamiento multi-paso, visión, audio ni generación de texto libre; es un modelo especializado de anotación.

## Casos de uso

- Frontend G2P para TTS japonés: el modelo convierte texto de entrada en hiragana o katakana con lecturas desambiguadas, alimentando sintetizadores de voz que necesitan una representación fonética fiable antes de la síntesis.
- Asistencia a la lectura (furigana automático): genera HTML `<ruby>` o furigana entre paréntesis para materiales educativos, libros electrónicos o webs, mejorando la accesibilidad para lectores no nativos y estudiantes.
- Preparación de textos para Aozora Bunko: produce la notación de furigana específica de esta biblioteca digital japonesa, útil para digitalización y publicación de obras de dominio público.
- Pipelines NLP de preprocesado: actúa como paso previo que normaliza y anota la lectura de kanji antes de tareas de análisis morfológico, búsqueda o indexación de texto japonés.
- Sistemas de lectura asistida y accesibilidad: integración en lectores de pantalla o aplicaciones de apoyo que requieren la pronunciación correcta de homógrafos según el contexto de la frase.
- Romanización multinorma: conversión a romaji en cinco sistemas distintos para aplicaciones de transliteración, generación de metadatos o sistemas de búsqueda que operan con texto romanizado.
- Desambiguación de entidades geográficas: uso del contexto para resolver lecturas de topónimos en bases de datos, sistemas de geolocalización o asistentes de viaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de ~151M parámetros, en FP32 ocupa aproximadamente 0,6 GB de pesos; en cuantizaciones de 8 bits o 4 bits sería sustancialmente menor, aunque el autor no documenta cuantizaciones.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; A100, H100 o RTX 4090 quedan sobredimensionadas para este modelo y solo tendrían sentido en despliegues de alto throughput por lotes.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (RTX 3060, RTX 4060, etc.) e incluso en CPU.
- Opciones de despliegue: ONNX Runtime (backend por defecto, CPU), PyTorch con CUDA, y el paquete propio `saivan_yomi` con `SaivanYomi.from_pretrained`. No se documenta soporte explícito para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible en la información proporcionada; el diseño prioriza inferencia ligera en CPU mediante ONNX.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SaivanYomi-130M | 151.058.181 | no disponible | Lectura kanji / furigana contextual | Apache 2.0 | Hugging Face (safetensors + ONNX) |
| Modelos G2P japoneses genéricos (p. ej. basados en diccionario) | no disponible | no disponible | Conversión kana/romaji sin desambiguación contextual | variable | variable |
| Encoders BERT japoneses (p. ej. variantes de BERT-base japonés) | ~110M | 512 típicamente | Tareas NLP generales | variable | Hugging Face |

La comparación cuantitativa con alternativas específicas de desambiguación de lectura kanji no está disponible en la información proporcionada; el autor no publica comparativas ni benchmarks frente a otros sistemas.

## Limitaciones y advertencias

- Ámbito lingüístico restringido: solo procesa japonés; no está diseñado para otros idiomas, aunque conserva caracteres alfanuméricos y símbolos presentes en el texto.
- Riesgo de error en heterónimos y topónimos poco frecuentes: la desambiguación depende del contexto y puede fallar en casos ambiguos, nombres propios raros o textos muy cortos.
- Posible alucinación de lecturas: al ser un modelo neuronal, puede asignar lecturas plausibles pero incorrectas en términos poco representados.
- Longitud de contexto no documentada: se desconoce la ventana máxima; textos largos podrían requerir segmentación.
- Sin datos de entrenamiento ni de evaluación publicados: no hay información sobre composición del dataset, sesgos ni métricas de calidad, lo que dificulta la validación previa a producción.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las dependencias del paquete `saivan_yomi` y de los modelos base utilizados.
- Modelo muy reciente y con nulo historial de adopción (0 descargas, 0 likes en el momento de la consulta): no hay evidencia de comunidad ni de mantenimiento a largo plazo.
- No es un modelo generativo: no debe emplearse para generación de texto, razonamiento, código ni tareas conversacionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/saivansoft/saivan-yomi-130m
- Demo interactiva (Space): https://huggingface.co/spaces/saivansoft/saivan-yomi
