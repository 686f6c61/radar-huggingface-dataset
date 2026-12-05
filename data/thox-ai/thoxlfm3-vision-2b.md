# Thox-ai/ThoxLFM3-Vision-2B

## Resumen

ThoxLFM3-Vision-2B es una especialización mediante LoRA del modelo vision-lenguaje LiquidAI/LFM3-VL-2B, desarrollada por Thox-ai. Se trata de un modelo de 1.728.801.600 parámetros reales (1,92B según el autor, incluyendo el encoder visual y el proyector) orientado a dispositivos edge, con capacidad de entrada de imagen y vídeo. El modelo base no fue entrenado por Thox-ai; esta ficha publica únicamente los adaptadores LoRA y los pesos cuantizados derivados.

El modelo se distribuye en estado de pre-lanzamiento: no existen pesos promocionados definitivos. El repositorio contiene tres ejecuciones de adaptadores (`smoke-v1`, `full-v1` y `completion-v1`), y solo la build `completion-v1` se publica como GGUF Q4_K_M junto con su proyector visual F16. Esta build fue seleccionada por ser la más fuerte en la puerta de evaluación visual interna de THOX.

La relevancia actual del modelo radica en su enfoque: un modelo vision-lenguaje compacto pensado para ejecución local en dispositivos de la familia THOX (ThoxMini y ThoxClip), con lectura de documentos, extracción estructurada en JSON y comprensión de pantallas o GUI. Su licencia LFM Open License v1.0 impone un techo de facturación anual de 10 millones de dólares para uso comercial sin licencia adicional.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LFM3-VL (modelo de lenguaje más encoder visual y proyector) |
| Parámetros totales | 1.728.801.600 (1,92B según el autor) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 128K en el modelo base; limitado a 32K en despliegues on-device de ThoxMini |
| Tipos de cuantización | GGUF Q4_K_M (pesos del modelo) y F16 (proyector visual) |
| Idiomas soportados | Inglés (en) |
| Licencia | LFM Open License v1.0 (techo de 10M USD de facturación anual) |
| Formato de pesos | Safetensors (adaptadores) y GGUF (Q4_K_M + mmproj F16) |

## Arquitectura y entrenamiento

El modelo base LiquidAI/LFM3-VL-2B emplea la arquitectura LFM3-VL, que combina un modelo de lenguaje con un encoder visual y un proyector multimodal. Thox-ai no detalla la arquitectura interna del backbone (transformer, híbrido u otra variante LFM3), por lo que este dato no está disponible. El contexto nativo del modelo base es de 128K tokens, aunque los despliegues en dispositivos de la familia THOX lo limitan a 32K.

El entrenamiento consistió en una especialización LoRA con rango 32, alpha 64, 3 épocas y tasa de aprendizaje 1e-4. Los datos de entrenamiento son privados: 109 filas de imagen y texto escritas a mano sobre 10 gráficos de THOX, más conjuntos de texto, herramientas y decisiones de THOX. La innovación destacable es el uso de pérdida solo en la completación (completion-only loss) en la build `completion-v1`, que reformateó el corpus a forma prompt-completación y superó a la ejecución con pérdida de secuencia completa en todas las medidas retenidas de la puerta de evaluación visual.

## Capacidades

- Generación de texto y comprensión de imágenes (image-text-to-text).
- Entrada de vídeo, siendo la primera línea vision-lenguaje de THOX con esta capacidad.
- Transcripción de texto presente en imágenes (documentos, recibos, gráficos).
- Extracción estructurada en JSON a partir de imágenes.
- Comprensión de pantallas y GUI para el sistema operativo ThoxOS.
- Localización de objetos (object grounding) en imágenes.
- Preguntas sobre flujos de cámara y vídeos cortos.
- Capacidad de rechazo controlado: el adaptador acierta 2/2 en filas de "declive" (declinar responder cuando no hay dispositivo representado), frente a 0/2 del modelo base.
- No se documenta soporte explícito de tool calling ni de razonamiento multi-paso en la información disponible.
- Capacidades multilingües limitadas al inglés.

## Casos de uso

- Lectura de recibos y documentos: el modelo transcribe líneas de texto de imágenes y extrae campos estructurados en JSON, adecuado para digitalización de facturas en dispositivos edge con contexto de 32K.
- Comprensión de pantallas y GUI: integrado en ThoxOS, puede interpretar la interfaz de usuario para automatizar tareas de asistencia al usuario en el propio dispositivo.
- Extracción de datos de gráficos: los 10 gráficos de THOX usados en entrenamiento permiten leer y estructurar información de charts y paneles.
- Preguntas sobre vídeos cortos y cámaras: su entrada de vídeo permite responder preguntas sobre secuencias de imágenes en dispositivos con cámara, como ThoxClip.
- Localización de objetos: útil en aplicaciones de visión por computador que requieren identificar y delimitar objetos en una imagen.
- Asistencia visual en el dispositivo: al ejecutarse como GGUF Q4_K_M de aproximadamente 1,1 GB, cabe en hardware de recursos limitados para tareas de comprensión visual local sin conexión.
- Filtrado y rechazo controlado: el adaptador puede declinar responder cuando la imagen no contiene el objeto esperado, útil en pipelines de validación automática.

## Benchmarks y rendimiento

Los únicos datos disponibles provienen de la puerta de evaluación visual interna de THOX, que compara el modelo base sin adaptar con el adaptador `completion-v1`, ambos servidos con la plantilla del autor, thinking desactivado y decodificación greedy.

| Medida | Base (sin adaptar) | Adaptador completion-v1 |
|---|---|---|
| Líneas de transcripción encontradas (spike) | 21/21 | 21/21 |
| "Ningún dispositivo representado" correcto | 1/2 | 2/2 |
| Retenido exacto / contiene (8 filas) | 0/8 / 1/8 | 1/8 / 3/8 |
| Filas de declive correctas (retenido) | 0/2 | 2/2 |
| Extracción de retención (campos) | no disponible | 12/12 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1 GB para los pesos Q4_K_M más 379 MB del proyector visual F16, es decir, en torno a 1,5 GB en total, más el overhead del runtime.
- GPU recomendadas: no se especifican en la información disponible; por tamaño, el modelo es apto para GPUs de consumo.
- Cabe en GPU de consumo: sí, por su tamaño reducido (menos de 2 GB en cuantización Q4_K_M).
- Opciones de despliegue: llama.cpp con una build compatible con LFM3 y el proyector visual. Ollama no está disponible: el runner actual rechaza la arquitectura `lfm3` (verificado el 2026-11-22 con Ollama 0.40.11).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Entrada de vídeo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThoxLFM3-Vision-2B | 1,92B (1,73B reales) | 128K base / 32K on-device | Sí | LFM Open License v1.0 | Público (pre-lanzamiento) |
| LiquidAI/LFM3-VL-2B | 1,92B | 128K | No documentado | LFM Open License v1.0 | Público |
| Alternativas de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación con otras alternativas de la misma categoría no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Estado de pre-lanzamiento: no existen pesos promocionados; la publicación es la build `completion-v1` de tres ejecuciones de adaptadores.
- Generalización débil en datos retenidos: solo 1/8 exacto y 3/8 por contenido en las 8 filas retenidas, según la propia evaluación del autor.
- Sin cualificación de dispositivo: no se ha verificado el modelo en hardware de producción.
- Entrenamiento con datos privados y muy reducidos (109 filas de imagen y texto), lo que limita la cobertura y aumenta el riesgo de sobreajuste a los gráficos de THOX.
- Riesgo de alucinación en la transcripción y extracción de campos no documentado; la evaluación se limita a tareas mecánicas y controladas.
- Idiomas: solo inglés, sin soporte multilingüe.
- Contexto limitado a 32K en los despliegues on-device de ThoxMini, frente a los 128K del modelo base.
- Licencia LFM Open License v1.0: uso comercial restringido a empresas con facturación anual inferior a 10 millones de dólares; por encima se requiere licencia comercial separada.
- Uso médico fuera de alcance: el autor declara explícitamente que THOX no hace nada médico.
- No disponible en Ollama por incompatibilidad del runner con la arquitectura `lfm3`.
- Sin soporte documentado de tool calling ni de razonamiento multi-paso.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Thox-ai/ThoxLFM3-Vision-2B
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Licencia LFM Open License v1.0: https://huggingface.co/LiquidAI/LFM3-1.7B/blob/main/LICENSE
- Investigación y model cards de THOX.ai: https://huggingface.co/Thox-ai
