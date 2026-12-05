# wardner/Intern_Decision-4B

## Resumen

Intern-Decision-4B es un modelo multimodal de 4.000 millones de parámetros desarrollado originalmente por InternLM (Shanghai AI Laboratory) y orientado a la toma de decisiones estructuradas a partir de texto e imágenes. No es un modelo conversacional: en lugar de generar lenguaje libre, emite logits sobre un alfabeto cerrado de 62 símbolos (A-Z, a-z, 0-9) para cada campo de decisión definido en una tarea, que el lado CPU convierte en probabilidades de opción. Esta ficha describe concretamente la exportación RKNN publicada por el usuario `wardner`, pensada para ejecutar el modelo sobre la NPU del SoC Rockchip RK3588 con la tarjeta aceleradora RK1820/RK1828.

El repositorio no contiene los pesos originales en safetensors, sino los artefactos de inferencia ya convertidos y cuantizados por la herramienta `rknn-toolkit` del fabricante: grafo `.rknn` más ficheros `.weight`, tabla de embeddings `.embed.bin`, pre-tokenizador en GGUF y un codificador visual de 384×384 píxeles. El paquete completo ocupa 4,1 GB y se carga a través del SDK propietario `wdnai`, no con `transformers`.

Su relevancia radica en que demuestra la viabilidad de desplegar un modelo multimodal de 4B con capas de atención lineal sobre hardware de borde de bajo consumo (una sola tarjeta NPU), con una latencia de prefill de 0,55 s para una dimensión de decisión y de hasta 26,55 s para 16 dimensiones en modo imagen+texto. Es un caso de estudio útil para quienes necesitan clasificación y puntuación estructurada en dispositivos empotrados, no generación de texto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con capas de atención lineal (linear-attention), exportado a RKNN para NPU Rockchip |
| Parámetros totales | 4B (según nombre del modelo; desglose no disponible) |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible en la model card; el uso es prefill-only por campo |
| Tipos de cuantización | RKNN (cuantización nativa del toolkit Rockchip); precisión exacta no disponible |
| Idiomas soportados | no disponible (el tokenizador usa vocabulario de 248.320 entradas) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.rknn` + `.weight` + `.embed.bin` + tokenizer GGUF (no cargable con `transformers`) |

## Arquitectura y entrenamiento

La información disponible no detalla la composición del dataset de entrenamiento ni si hubo fases de RLHF o DPO. Lo que sí se documenta es que el modelo incorpora capas de atención lineal, un detalle crítico para el despliegue: el estado recurrente de esas capas persiste entre llamadas y no se limpia con `keep_history=0`, lo que obliga a recrear la sesión LLM (`recreate_llm_session()`) en cada campo de decisión. El pipeline es prefill-only: cada campo ejecuta una inferencia con `max_new_tokens=1`, de modo que no hay decodificación autorregresiva y el coste es puramente de procesamiento de prompt.

El componente visual es un codificador de 384×384 que produce 151 tokens de imagen por entrada. El LLM tiene una tabla de embeddings de 248.320 entradas (1,2 GB en `.embed.bin`) y pesos de 2,0 GB. La exportación RKNN incluye informes de conversión en HTML (`model_report.html`) para inspección de grafos. La temperatura de calibración de probabilidades está fijada en 1,9924182891845703 para la variante de 4B y se lee en tiempo de ejecución desde el `LLM_CONFIG` embebido en el RKNN.

## Capacidades

- Clasificación por elección (`choice`): selecciona una opción entre varias y devuelve probabilidades normalizadas que suman 1.
- Puntuación (`score`): asigna una puntuación mediante media ponderada por probabilidad.
- Decisión binaria (`noul`): calcula probabilidad afirmativa por campo, sin normalizar entre campos (cada uno es independiente).
- Procesamiento multimodal: acepta texto e imagen (384×384, 151 tokens visuales) en la misma consulta.
- Salida estructurada: devuelve JSON con probabilidades y logits completos adjuntos al texto.
- Soporte de múltiples campos por tarea: hasta 16 dimensiones de decisión medidas en el benchmark del autor.
- No soporta generación de texto libre, tool calling, agentes multi-paso ni razonamiento conversacional.

## Casos de uso

- Moderación de contenido publicitario: definir campos `noul` como "contiene publicidad" o "contiene fraude" y pasar el texto del anuncio (y opcionalmente una captura) para obtener probabilidades calibradas por campo. Adecuado porque el modelo devuelve probabilidad independiente por criterio en lugar de una etiqueta discreta.
- Triaje de tickets de soporte: configurar campos `choice` para categoría (cuenta, facturación, técnico) y `score` para urgencia; el modelo devuelve `{"category": "account", "urgency": 0.7676}` en una sola pasada, con latencia de 0,55 s por dimensión en RK3588.
- Clasificación de imágenes en el borde: inspección visual de productos o documentos con el codificador de 384×384, útil en cámaras o dispositivos sin conectividad, ya que todo el pipeline corre en la NPU local.
- Enrutamiento de formularios y correos: decidir destino departamental y prioridad combinando texto y adjuntos, con probabilidades auditables que permiten fijar umbrales de derivación manual.
- Detección de spam y phishing en dispositivos empotrados: campos `noul` independientes para "es spam", "contiene enlace sospechoso" y "pide credenciales", con probabilidades no normalizadas que permiten combinar reglas.
- Control de calidad en líneas de producción: puntuar defectos visibles con `score` sobre imágenes capturadas, aprovechando la residencia conjunta de LLM y visión en una sola tarjeta RK1828 (2.013 MB + 651 MB de pesos).
- Filtrado previo en pipelines de datos: clasificar pares imagen-texto antes de alimentar un modelo mayor, usando la inferencia local para reducir coste de GPU en la nube.

## Benchmarks y rendimiento

La model card solo publica latencias de inferencia en RK3588 con una tarjeta 1828, no resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.).

| Dimensiones de decisión | Texto (s) | Imagen + texto (s) |
|---|---|---|
| 1 | 0,55 | 0,94 |
| 4 | 2,68 | 3,70 |
| 7 | 6,30 | 8,04 |
| 16 | 23,30 | 26,55 |

El coste crece de forma cuadrática con el número de dimensiones porque el prompt del campo *i* incluye las definiciones de los campos 0..*i*−1, y los 151 tokens visuales se reprocesan en cada campo. No se han publicado resultados de benchmarks de calidad en la información disponible.

## Requisitos de hardware

- Hardware objetivo: SoC Rockchip RK3588 con tarjeta aceleradora RK1820/RK1828 (NPU). No es ejecutable en GPU convencional ni en CPU con `transformers`.
- Memoria en NPU: aproximadamente 3.100 MB para LLM + visión en régimen permanente (LLM: 2.013 MB pesos + 44 MB internos + 297 MB KV cache; visión: 651 MB pesos + 65 MB internos).
- Cabe en una sola tarjeta RK1828, según las mediciones del autor.
- No compatible con A100, H100 ni RTX 4090: el formato RKNN es específico del compilador de Rockchip.
- Despliegue mediante el SDK `wdnai` (`SystemLanguageModel.intern_decision_4b()`), con directorio por defecto `/userdata/models/Intern_Decision-4B` o variable `WDNAI_INTERN_DECISION_4B_DIR`.
- No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 0,55 s (1 dimensión, solo texto) a 26,55 s (16 dimensiones, imagen+texto). Throughput no expresado en tokens/s porque el modelo es prefill-only.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de calidad que permitan una comparación rigurosa con alternativas. A continuación se contrastan características estructurales con modelos de propósito general del mismo orden de tamaño, sin afirmar superioridad en ninguna métrica.

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Despliegue en NPU Rockchip |
|---|---|---|---|---|---|
| Intern-Decision-4B (esta exportación) | 4B | no disponible | Texto + imagen | Apache-2.0 | Sí, vía RKNN/wdnai |
| InternVL2-4B | ~4B | no disponible | Texto + imagen | no disponible | No documentado |
| Qwen2-VL-2B | ~2B | no disponible | Texto + imagen | Apache-2.0 | No documentado |
| Phi-3.5-vision | ~4B | no disponible | Texto + imagen | MIT (según versión) | No documentado |

La diferencia clave no es de calidad sino de interfaz: Intern-Decision-4B devuelve logits sobre un alfabeto cerrado de 62 símbolos, mientras que los modelos comparados generan texto libre. Para tareas de clasificación estructurada, esa restricción elimina la necesidad de parsear la salida y permite calibrar probabilidades directamente.

## Limitaciones y advertencias

- No es un modelo conversacional: no genera texto y no debe usarse para chat, resumen ni generación de código.
- Requiere definir una configuración de tarea (`task=`) con los campos y criterios; sin ella, la salida no tiene sentido.
- El coste cuadrático en el número de dimensiones limita el uso práctico a tareas con pocas decenas de campos como máximo.
- Obligatorio recrear la sesión LLM por campo: las capas de atención lineal dejan estado recurrente que `keep_history=0` no limpia; omitirlo produce resultados incorrectos.
- El `chat_template` del modelo exportado está vacío: los marcadores ChatML deben escribirse literalmente en el prompt. Una omisión de 6 tokens (66 bytes) desplaza todas las posiciones y sesga las probabilidades.
- Los tokens de control deben ser únicos: `<decision>`=248077, etiquetas think = 248068 y 248069.
- El pre-tokenizador debe seleccionarse según `tokenizer.ggml.pre` del GGUF; usar la regex ByteLevel de GPT-2 desalinea los IDs de token.
- La temperatura de calibración (1,9924182891845703 para 4B) debe respetarse; alterarla invalida las probabilidades.
- No hay información sobre sesgos, idiomas soportados ni tasas de alucinación en la documentación disponible.
- La licencia Apache-2.0 permite uso comercial, pero la exportación depende del SDK `wdnai` y del toolchain de Rockchip, cuyos términos no se detallan.
- Solo se ha validado en RK3588 + RK1828; otros SoC o tarjetas pueden requerir reconversión.

## Enlaces

- Repositorio de la exportación: https://huggingface.co/wardner/Intern_Decision-4B
- Modelo base original: https://huggingface.co/internlm/Intern-Decision-4B
