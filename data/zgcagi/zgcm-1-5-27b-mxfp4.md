# zgcagi/ZGCM-1.5-27B-MXFP4

## Resumen

ZGCM-1.5-27B-MXFP4 es una versión cuantizada del modelo multimodal ZGCM-1.5-27B, publicada por el usuario zgcagi. Se distribuye como un checkpoint de 26.403.179.760 parámetros (unos 26,4 mil millones) en formato safetensors con cuantización MXFP4 para pesos y FP8 dinámico por token para activaciones en la mayoría de proyecciones, lo que reduce el peso de la descarga a 18,99 GB. La arquitectura declarada en los metadatos es `qwen3_5`, por lo que hereda la familia de transformers de Qwen 3.5, aunque la model card no detalla la composición interna.

El objetivo principal de esta ficha es servir el modelo en una única GPU H100 de 80 GB con un contexto por defecto de 262.144 tokens compartidos entre entrada y salida. El modelo acepta texto e imágenes, soporta streaming y tool calls, y expone una API compatible con OpenAI a través del repositorio ZGCM-Infer, que requiere vLLM 0.31.0 y los kernels Humming 0.1.16.

Su relevancia radica en la combinación de un contexto muy largo (256K), capacidades multimodales y un esquema de cuantización W4A8 que permite desplegarlo en hardware de un solo nodo sin renunciar a precisión significativa. No obstante, el modelo tiene cero descargas y cero likes en el momento de la consulta, y la información pública sobre entrenamiento, benchmarks y evaluación es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (transformer, detalles internos no disponibles) |
| Parametros totales | 26.403.179.760 (26,4 B) |
| Parametros activos | no disponible (no se declara MoE) |
| Longitud de contexto | 262.144 tokens (entrada y salida compartidos) |
| Tipos de cuantizacion | MXFP4 en pesos con FP8 dinámico por token (W4A8) en 340 proyecciones; W8A16 en 61 proyecciones |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors, 8-bit) |

## Arquitectura y entrenamiento

La model card identifica la arquitectura como `qwen3_5`, lo que sitúa al modelo en la familia Qwen 3.5 de transformers densos, aunque no se especifica si incorpora atención lineal, decodificación especulativa u otras innovaciones. El checkpoint distribuido no es el modelo original, sino una receta de cuantización: los pesos se empaquetan en MXFP4 y las activaciones se calculan en FP8 con escala dinámica por token para 340 proyecciones, mientras que 61 proyecciones permanecen en W8A16. Esta mezcla busca preservar la precisión en las capas más sensibles sin disparar el uso de memoria.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron etapas de RLHF, DPO o ajuste por preferencias. Tampoco se documentan detalles sobre el entrenamiento multimodal (pares imagen-texto, resolución de entrada o tokenizador visual). Toda la información técnica disponible se limita al esquema de cuantización y a los requisitos de despliegue.

## Capacidades

- Generación de texto y razonamiento multi-turno con ventanas de hasta 262.144 tokens.
- Procesamiento de imágenes junto con texto (entrada multimodal), según la model card.
- Soporte de tool calling / function calling a través del endpoint compatible con OpenAI.
- Streaming de respuestas.
- Integración con vLLM 0.31.0 y kernels Humming 0.1.16 para inferencia optimizada.
- Capacidades multilingües: no confirmadas en la información disponible.
- Modo de razonamiento extendido (thinking): no confirmado en la información disponible.

## Casos de uso

- Análisis de documentos largos con imágenes: el contexto de 262.144 tokens permite procesar informes extensos, contratos o expedientes con figuras intercaladas en una sola pasada, sin fragmentación manual.
- Asistencia técnica sobre manuales y diagramas: el modelo puede recibir capturas de pantalla o esquemas junto con la consulta del usuario y responder con referencias al texto del manual, aprovechando la ventana larga.
- Automatización de soporte al cliente multi-turno: con tool calling y streaming, se puede integrar en un backend compatible con OpenAI para gestionar conversaciones con historial extenso y llamadas a sistemas internos (CRM, ticketing).
- Procesamiento de imágenes médicas o industriales asistido: aunque no se documenta el dominio de entrenamiento, la entrada multimodal permite clasificar o describir imágenes junto con contexto textual; requiere validación específica antes de producción.
- Generación y revisión de código en pipelines: el soporte de tool calls permite conectar el modelo a ejecutores de tests, linters o APIs de CI/CD, y el contexto largo facilita revisar repositorios completos.
- Extracción de información estructurada de PDFs escaneados: combinando OCR previo y entrada de imagen, el modelo puede devolver JSON con campos extraídos, útil en backoffice financiero o legal.
- Despliegue en una sola H100: al ocupar 18,99 GB de descarga y caber en 80 GB de VRAM, es adecuado para entornos on-premise con requisitos de soberanía de datos y un solo nodo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card enlaza a 24 resultados de evaluación en el repositorio ZGCM-Infer, pero no se incluyen cifras en el material proporcionado, por lo que no se presentan tablas comparativas.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 18,99 GB; con overhead de activaciones, KV cache para 262.144 tokens y kernels, se recomienda una GPU de 80 GB para aprovechar el contexto completo.
- GPU recomendadas: NVIDIA H100 80 GB (objetivo declarado del despliegue). No se documenta soporte para A100, RTX 4090 u otras.
- Cabe en GPU de consumo: no confirmado; el contexto máximo de 256K y los kernels Humming sugieren que no está pensado para GPUs de 24 GB.
- Opciones de despliegue: vLLM 0.31.0 con kernels Humming 0.1.16 a través del repositorio ZGCM-Infer. No se documenta soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Endpoint: API compatible con OpenAI en `http://127.0.0.1:8000/v1`, nombre de modelo `zgcm-1.5`.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (multimodal de ~27B con contexto de 256K) ni datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Modelo con cero descargas y cero likes: no hay evidencia pública de uso ni validación por parte de la comunidad.
- La model card no documenta el proceso de entrenamiento, los datos utilizados ni evaluaciones de sesgo; el riesgo de sesgos y alucinaciones no puede cuantificarse.
- El esquema de cuantización W4A8 puede degradar la precisión frente al modelo original; no se publican métricas de degradación.
- El contexto de 262.144 tokens compartido entre entrada y salida exige planificación cuidadosa del presupuesto de tokens en producción.
- Dependencia de versiones muy concretas (vLLM 0.31.0, kernels Humming 0.1.16); cambios de versión pueden romper el despliegue.
- Licencia apache-2.0 permite uso comercial, pero al ser una cuantización de un modelo base no se detalla la licencia del modelo original ni posibles restricciones heredadas.
- Idiomas soportados no confirmados; el rendimiento en castellano no está verificado.
- No se documenta soporte para llama.cpp u otros runtimes ligeros, lo que limita el despliegue fuera de entornos con H100.

## Enlaces

- Hugging Face: https://huggingface.co/zgcagi/ZGCM-1.5-27B-MXFP4
- Repositorio de inferencia: https://github.com/zgcagi/ZGCM-Infer
- Guía de despliegue en una H100: https://github.com/zgcagi/ZGCM-Infer#deploy-on-one-h100
- Tutorial de despliegue en chino: https://github.com/zgcagi/ZGCM-Infer/blob/main/docs/deploy-per-token.md
- Resultados de evaluación (24 benchmarks): https://github.com/zgcagi/ZGCM-Infer#evaluation-results
- Proyecto ZGCM-1.5: https://github.com/zgcagi/ZGCM-1.5
