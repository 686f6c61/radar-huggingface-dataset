# qvac/VisionPsy2-850M-GGUF

## Resumen

VisionPsy2-850M-GGUF es la distribución en formato GGUF del modelo visión-lenguaje VisionPsy2-850M, desarrollado por Tether AI Research (Tether Data, S.A. de C.V.) y publicado por el usuario qvac en Hugging Face. Se trata de un modelo compacto de aproximadamente 850 millones de parámetros (unos 750 M correspondientes al modelo de lenguaje y unos 100 M al codificador visual) afinado a partir de Qwen/Qwen3.5-0.8B. Su propósito es llevar capacidades multimodales de imagen-a-texto a hardware de consumo, portátiles, teléfonos y dispositivos de borde, mediante cuantizaciones optimizadas para llama.cpp.

El repositorio no contiene los pesos en su formato original, sino un conjunto completo de variantes GGUF: desde una referencia BF16 sin cuantizar hasta formatos de 8, 5 y 4 bits, incluyendo builds calibradas con importance matrix (imatrix). Todas las variantes del modelo de lenguaje comparten el mismo codificador visual y proyector en Q8_0 (archivo mmproj), de modo que cualquier ejecución requiere descargar tanto los pesos del LM como dicho mmproj.

La relevancia actual del modelo radica en su relación tamaño/capacidad: con menos de mil millones de parámetros ofrece inferencia multimodal en formatos que caben en menos de 600 MB en disco (Q4_K_M con imatrix), lo que lo sitúa en la categoría de modelos de borde para aplicaciones de visión por computador asistida por lenguaje, con licencia Apache 2.0 que permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LM híbrido Qwen3.5 + codificador visual y merger estilo Qwen3-VL |
| Parametros totales | 752.393.024 (dato de safetensors); ~850 M según model card (~750 M LM + ~100 M visión) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, Q8_0, Q5_K_M, Q5_K_M-imat, Q4_K_M-imat, IQ4_XS-imat, IQ4_NL-imat, Q4_0; codificador visual fijo en Q8_0 |
| Idiomas soportados | multilingüe (vocabulario completo de Qwen3.5, incluidas escrituras no latinas); lista concreta no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo combina un modelo de lenguaje híbrido basado en la arquitectura Qwen3.5 con un codificador visual y un módulo merger de estilo Qwen3-VL, que proyecta las representaciones de imagen al espacio del LM. La model card no detalla la composición exacta del dataset de entrenamiento, el número de tokens utilizados ni si se aplicaron etapas de RLHF o DPO; únicamente indica que VisionPsy2-850M es un ajuste fino del checkpoint Qwen/Qwen3.5-0.8B. Tampoco se especifican innovaciones de decodificación como decodificación especulativa o atención lineal más allá de la naturaleza híbrida del LM base.

En lo que respecta a esta distribución GGUF, la innovación técnica principal es el proceso de cuantización: se emplea llama.cpp con calibración por importance matrix en todas las variantes con sufijo `-imat`, y se mantiene el codificador visual y proyector en Q8_0 de forma compartida para todas las variantes del LM. El repositorio documenta la degradación media sobre 26 benchmarks para cada cuantización respecto a la referencia BF16, lo que permite elegir el compromiso tamaño/calidad con datos medidos en lugar de estimaciones.

## Capacidades

- Generación de texto e inferencia imagen-a-texto (pipeline image-text-to-text).
- Comprensión de imágenes combinada con razonamiento en lenguaje natural.
- Capacidades multilingües heredadas del vocabulario completo de Qwen3.5, incluidas escrituras no latinas.
- Ejecución en llama.cpp, lo que habilita despliegue en CPU, GPU y dispositivos de borde.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y uso conversacional.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking, audio u otras modalidades: no disponible en la información proporcionada.

## Casos de uso

- Asistencia visual en dispositivos móviles: con la variante Q4_K_M-imat (~578 MB en total incluyendo mmproj) el modelo puede ejecutarse en teléfonos y portátiles para describir imágenes, responder preguntas sobre capturas de pantalla o interpretar documentos fotografiados sin conexión a la nube.
- Accesibilidad para personas con discapacidad visual: integrado en aplicaciones de escritorio o móviles mediante llama.cpp, el modelo puede narrar el contenido de imágenes capturadas por la cámara y responder preguntas de seguimiento en varios idiomas.
- Procesamiento de documentos en el borde: extracción de información de recibos, formularios o etiquetas en entornos con requisitos de privacidad, donde enviar imágenes a un servicio remoto no es aceptable; el tamaño reducido permite el despliegue local en hardware modesto.
- Moderación y etiquetado de imágenes a escala: clasificación y descripción automática de contenido visual en pipelines internos, usando la variante Q8_0 (efectivamente sin pérdida, +0.02 puntos frente a BF16) cuando la calidad prima sobre el tamaño.
- Prototipado rápido de aplicaciones multimodales: el stack GGUF completo, con scripts de descarga e inferencia en el repositorio qvac-visionpsy2, permite validar ideas de producto con visión-lenguaje en cuestión de minutos sobre una GPU de consumo o incluso CPU.
- Evaluación comparativa de cuantizaciones: los datos de degradación por variante (de 0.00 a −1.50 puntos medios) convierten al repositorio en un banco de pruebas útil para estudiar el impacto de la cuantización en modelos visión-lenguaje pequeños, usando el arnés VLMEvalKit documentado.
- Asistentes embebidos en aplicaciones de escritorio: al caber en menos de 1 GB en disco y ejecutarse con llama.cpp, el modelo puede distribuirse junto a una aplicación de escritorio para tareas de interpretación de imágenes sin dependencia de infraestructura externa.

## Benchmarks y rendimiento

La model card documenta una evaluación interna con VLMEvalKit sobre 26 benchmarks, con decodificación greedy (temperatura 0, max_tokens 2048). La puntuación media de la referencia BF16 GGUF es 68.98. La tabla de resultados por categoría y benchmark individual está truncada en la información disponible; solo se publican completos los deltas medios respecto a BF16:

| Variante | Δ media (puntos) | Δ media (relativo) |
|---|---|---|
| BF16 | 0.00 | 0.00% |
| Q8_0 | +0.02 | +0.03% |
| Q5_K_M-imat | −0.07 | −0.10% |
| Q5_K_M | −0.18 | −0.26% |
| Q4_K_M-imat | −0.36 | −0.52% |
| IQ4_XS-imat | −0.70 | −1.01% |
| IQ4_NL-imat | −0.84 | −1.22% |
| Q4_0 | −1.50 | −2.17% |

No se han publicado en la información disponible los resultados desglosados por benchmark (MMLU, HumanEval, GSM8K u otros) ni comparaciones directas con modelos de la competencia.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB para las variantes de 4 bits (Q4_K_M-imat ocupa 578 MB en total, incluyendo mmproj Q8_0); alrededor de 1,6 GB para BF16.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre; el modelo es viable en RTX 4090, A100 o H100, pero también en GPUs integradas y aceleradores de borde.
- Cabe en GPU de consumo: sí, en todas las variantes, incluidas GPUs de gama baja y portátiles.
- Opciones de despliegue: llama.cpp (formato nativo), QVAC SDK, y el checkpoint original vLLM-compatible en el repositorio VisionPsy2-850M.
- Latencia y throughput estimados: no disponibles en la información proporcionada; la model card menciona la variante Q4_0 como referencia para comparaciones de latencia entre modelos, pero no publica cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / disponibilidad | Notas |
|---|---|---|---|---|---|
| VisionPsy2-850M-GGUF | ~850 M (~750 M LM + ~100 M visión) | no disponible | Apache 2.0 | GGUF vía llama.cpp | Este modelo; media de 68.98 en 26 benchmarks (BF16) |
| VisionPsy2-490M-GGUF | ~490 M (según nombre) | no disponible | no disponible | GGUF vía llama.cpp | Modelo más pequeño del mismo autor; sin datos de rendimiento en la información disponible |
| VisionPsy2-850M (original) | ~850 M | no disponible | Apache 2.0 | HF / vLLM | Checkpoint de referencia; misma calidad que BF16 GGUF |

No se dispone en la información proporcionada de comparaciones con modelos de otros desarrolladores de tamaño o tarea equivalentes.

## Limitaciones y advertencias

- Al tratarse de un modelo de ~850 M de parámetros, su capacidad de razonamiento complejo, matemáticas y código es limitada en comparación con modelos de mayor escala; la model card no publica resultados por benchmark que permitan cuantificar esta limitación.
- Riesgo de alucinación inherente a los modelos de lenguaje pequeños, especialmente en tareas de descripción detallada de imágenes o lectura de texto en imágenes (OCR), donde puede inventar contenido.
- La lista concreta de idiomas soportados no está disponible; aunque hereda el vocabulario multilingüe de Qwen3.5, el rendimiento por idioma no está documentado.
- La longitud de contexto no se especifica, lo que impide planificar aplicaciones con documentos largos o conversaciones multi-turno extensas.
- Las cuantizaciones de 4 bits introducen degradación medible (hasta −1.50 puntos medios en Q4_0); para producción con requisitos de calidad conviene usar Q5_K_M-imat o Q8_0.
- Es obligatorio descargar el archivo mmproj junto con los pesos del LM; usar solo los pesos del LM produce un modelo sin capacidad visual.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-0.8B puede tener sus propias condiciones que conviene verificar antes de desplegar en producción.
- No hay información sobre sesgos específicos, datos de entrenamiento ni procesos de alineación (RLHF/DPO), lo que dificulta evaluar riesgos de contenido.

## Enlaces

- Repositorio GGUF: https://huggingface.co/qvac/VisionPsy2-850M-GGUF
- Modelo base: https://huggingface.co/qvac/VisionPsy2-850M
- Modelo hermano pequeño: https://huggingface.co/qvac/VisionPsy2-490M-GGUF
- Modelo Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- QVAC SDK: https://github.com/tetherto/qvac
- Código de inferencia y scripts: https://github.com/tether-ai-research/qvac-visionpsy2
- Página de modelos de Tether AI Research: https://qvac.tether.io/models
- Arnés de evaluación VLMEvalKit: https://github.com/open-compass/vlmevalkit
