# verdict-models/von

## Resumen

Von (Verdict-ready) es un paquete de despliegue para el modelo de decisión System One Von, desarrollado originalmente por el autor wfzyx y republicado por verdict-models como exportación ONNX lista para servir. Se trata de un modelo basado en ModernBERT-large con 395 millones de parámetros, contexto de 8192 tokens y entrenado para inglés, orientado a tareas de clasificación zero-shot y toma de decisiones ("system-one") en lugar de generación de texto libre.

El problema que resuelve es el de servir modelos de decisión de forma eficiente: Verdict, el motor de serving asociado, expone protocolos específicos (`/v1/systemone`, `/v1/decisions`, `/v1/choice`, `/v1/score`, `/v1/noul`) y una capa compatible con OpenAI. Según las mediciones del autor, Verdict alcanza hasta 66,1 veces más peticiones por segundo que el servidor `von serve` original con concurrencia 64 sobre una RTX 4090, con latencias P50/P99 muy inferiores.

Es relevante ahora porque empaqueta pesos sin cambios (solo añade exportación ONNX fp32 y un manifiesto de serving) con verificación de fidelidad frente a la referencia oficial von-sdk 1.3.7, lo que permite desplegarlo con un solo comando Docker en CPU o GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT-large (encoder transformer) |
| Parametros totales | 395M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantizacion | fp32 (exportacion ONNX con pesos externos); no se documentan otras |
| Idiomas soportados | ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX fp32 (`von.onnx` + `von.onnx.data`), con `model.json` y tokenizer JSON |

## Arquitectura y entrenamiento

El modelo base es ModernBERT-large, un encoder transformer de 395 millones de parámetros con ventana de contexto de 8192 tokens y entrenado para inglés. La tarea declarada es `zero-shot-classification` dentro de la familia de "System One decision models", es decir, modelos orientados a emitir decisiones o puntuaciones sobre opciones candidatas más que a generar texto autoregresivo.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El repositorio `verdict-models/von` no entrena ni modifica los pesos: únicamente añade la exportación ONNX fp32 y el manifiesto de serving (`model.json`, con receta de familia `independent_options` y mapa de calibración). La conversión y el serving se verificaron contra el estándar dorado (von-sdk 1.3.7, CPU fp32, corpus de 29 casos), con respuestas idénticas en CPU y en CUDA sobre RTX 4090.

## Capacidades

- Clasificación zero-shot sobre opciones candidatas mediante los protocolos `/v1/choice`, `/v1/score` y `/v1/noul`.
- Toma de decisiones "system-one" a través de `/v1/systemone` y `/v1/decisions`.
- Capa compatible con OpenAI (`/v1/chat/completions`, `/v1/models`) para integración en clientes existentes.
- Procesamiento de contexto largo de hasta 8192 tokens, adecuado para documentos extensos en tareas de decisión.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (el modelo es un encoder de decisión, no un generador).
- Capacidades multilingües: limitadas al inglés.
- Capacidades especiales: exportación ONNX fp32 con pesos externos, checksums SHA256 y manifiesto de serving con presupuestos y calibración.

## Casos de uso

- Moderación de contenido: el modelo puede puntuar y clasificar textos candidatos frente a etiquetas predefinidas mediante `/v1/score`, aprovechando el contexto de 8192 tokens para evaluar publicaciones largas sin truncar.
- Enrutamiento de tickets de soporte: con `/v1/choice` se asignan consultas entrantes a categorías o equipos, y el alto throughput medido (hasta 1476 rps con concurrencia 64 en RTX 4090) permite procesar colas grandes en tiempo real.
- Clasificación de documentos legales o contractuales: la ventana de 8192 tokens permite analizar cláusulas completas y decidir entre opciones (aprobado, revisión, rechazo) sin fragmentar el texto.
- Filtrado de candidatos en pipelines de datos: el modelo actúa como primera etapa de decisión (system-one) para descartar o priorizar elementos antes de pasarlos a un LLM generativo, reduciendo coste computacional.
- Verificación de respuestas en sistemas RAG: dada una consulta y varias respuestas candidatas, `/v1/choice` selecciona la más adecuada como paso de reordenación o validación.
- Servicio de decisión en producción con requisitos de latencia estricta: los datos del autor muestran P50 de 8,61 ms con concurrencia 1 y 42,58 ms con concurrencia 64 en RTX 4090, adecuado para APIs síncronas.
- Despliegue en entornos sin GPU: la imagen Docker `latest-cpu` permite servir el modelo en CPU con la misma interfaz HTTP, útil para pruebas o cargas moderadas.

## Benchmarks y rendimiento

Rendimiento medido de extremo a extremo sobre HTTP en una RTX 4090, comparando Verdict con el servidor `von serve` del autor original:

| Concurrencia | Verdict rps | von serve rps | Ratio rps | Verdict P50 / P99 (ms) | von serve P50 / P99 (ms) | Ratio P50 / P99 |
|---|---:|---:|---:|---:|---:|---:|
| 1 | 113,8 | 46,4 | 2,45x | 8,61 / 11,98 | 22,89 / 28,46 | 2,66x / 2,38x |
| 8 | 536,4 | 31,2 | 17,2x | 14,86 / 16,61 | 250,91 / 435,99 | 16,9x / 26,2x |
| 64 | 1476,1 | 22,3 | 66,1x | 42,58 / 53,24 | 2848,80 / 3333,40 | 66,9x / 62,6x |

Fidelidad de precisión frente a `von serve` (von-sdk 1.3.7), ambos en la misma RTX 4090 y evaluados contra el estándar dorado:

| Metrica | Verdict | von serve | Resultado |
|---|---:|---:|---|
| Peor desviacion | 0,0 | 0,0 | empate |

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 1,6 GB y los pesos se distribuyen en fp32, por lo que el consumo en GPU será del orden de varios GB, sin cifra confirmada.
- GPU recomendadas: RTX 4090 (mediciones oficiales del autor); no se documentan otras GPU.
- Cabe en GPU de consumo: sí, según las mediciones en RTX 4090; no se confirma compatibilidad con GPU de gama inferior.
- Opciones de despliegue: motor Verdict mediante Docker (`sgyaqing/verdict:latest-cpu` y `sgyaqing/verdict:latest-cuda`), con soporte de ModelScope mediante la variable `VERDICT_USE_MODELSCOPE=1`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: P50 de 8,61 ms y 113,8 rps con concurrencia 1; P50 de 42,58 ms y 1476,1 rps con concurrencia 64 en RTX 4090 (ver tabla de benchmarks).

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia interna, el único punto de comparación documentado es el servidor `von serve` del autor original, que sirve el mismo modelo base con menor throughput y mayores latencias (ver tabla de benchmarks).

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; el modelo está entrenado únicamente en inglés, lo que limita su uso en otros idiomas.
- Riesgo de alucinación: no aplica en el mismo sentido que en modelos generativos, pero al ser un modelo de decisión zero-shot sus puntuaciones pueden ser poco fiables fuera de la distribución de entrenamiento.
- Limitaciones de contexto o idioma: contexto máximo de 8192 tokens e idioma inglés; no se documentan capacidades multilingües.
- Restricciones de licencia: Apache-2.0, heredada del modelo base, permite uso comercial con las obligaciones de atribución y aviso de la licencia.
- Caveats para producción: el repositorio solo empaqueta el modelo para serving; el crédito del modelo pertenece al autor original (wfzyx). No se documentan cuantizaciones distintas de fp32 ni soporte de motores de serving alternativos. Las métricas de rendimiento proceden del autor del paquete y se midieron en un único entorno (RTX 4090).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de adopción externa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/verdict-models/von
- Modelo base: https://huggingface.co/wfzyx/von
- Motor de serving Verdict: https://github.com/sgyaqing/verdict
- Imagen Docker CPU: `sgyaqing/verdict:latest-cpu`
- Imagen Docker CUDA: `sgyaqing/verdict:latest-cuda`
- Referencia ModelScope: `sgyaqing/von`
