# shebxyd/Nori-Gemma3-1B-Muda-RAG

## Resumen

Nori-Gemma3-1B-Muda-RAG es un ajuste fino mediante LoRA de `google/gemma-3-1b-it`, desarrollado por el autor shebxyd dentro del denominado "Experimento Nori". Su propósito es actuar como un motor documental silencioso ("Modo Mudo") para dispositivos móviles Android, especializado en sintetizar documentos en JSON (DOCX, PPTX, XLSX) a partir de resultados de recuperación RAG, sin emitir texto conversacional superfluo. Se integra como el "Slot Documentos" (`ModelRole.DOCUMENT`) en una arquitectura de "Hot-Swap Dual" junto a Gemma IT como Slot Chat, permitiendo intercambiar modelos según la tarea.

El modelo se entrenó sobre 3.400 trayectorias multi-turno validadas (3.000 de la base `Modelo_Kofu` y 400 de la extensión Nori Studio para generación seccionada y parcheo puntual con `target_id`), con hiperparámetros LoRA de r=64 y alpha=128 durante 3 épocas. Su relevancia radica en que propone un patrón poco común: un modelo pequeño (1B) especializado en tool calling y síntesis JSON estructurada, exportado a formatos LiteRT-LM (para GPU Adreno en Android) y GGUF (para llama.cpp con hot-swap de LoRA en menos de 50 ms), todo bajo licencia Gemma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 3, `gemma3_text`) |
| Parametros totales | 1B (modelo base `google/gemma-3-1b-it`; alcance del recuento sin verificar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens (configurado en `cache=4096` y `--ctx-size 4096`) |
| Tipos de cuantizacion | INT4 (`litertlm`, `dynamic_wi4_afp32`), Q4_K_M, Q4_0, LoRA f16 (`gguf_lora_f16`) |
| Idiomas soportados | es, en |
| Licencia | Gemma (heredada de `google/gemma-3-1b-it`) |
| Formato de pesos | safetensors, GGUF (Q4_K_M, Q4_0, LoRA f16), litertlm (INT4) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-3-1b-it`, un transformer decoder-only de 1.000 millones de parámetros de la familia Gemma 3. Sobre esa base se aplicó un ajuste LoRA con rango 64 y alpha 128, usando el optimizador `adamw_bnb_8bit`, learning rate 0,00015 y 3 épocas. El dataset consta de 3.400 ejemplos (3.230 de entrenamiento y 170 de validación), sin truncamiento de JSON por debajo de 4096 tokens, según declara el autor. La variante de entrenamiento se denomina `it_lora_hotswap`, pensada para permitir el intercambio en caliente de adaptadores LoRA en llama.cpp.

La receta de exportación a LiteRT-LM emplea cuantización `dynamic_wi4_afp32` con `prefill=128,512` y `cache=4096`, orientada a ejecución en GPU Adreno de dispositivos Android. El formateo de prompts se alinea con `PromptFormatter.cpp` del proyecto `Experimento_Nori`, evitando el doble token `<bos>`. No se documentan innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto en español e inglés, con foco en salida estructurada en JSON.
- Tool calling y function calling con emisión de etiquetas de tool call (`<tool_call>` con nombre y argumentos).
- Síntesis de documentos en formatos DOCX, PPTX y XLSX, incluyendo citas en formato APA 7 y fórmulas en hojas de cálculo.
- Modo "Mudo": ignora saludos y texto conversacional para responder únicamente con la estructura JSON solicitada cuando corresponde.
- Generación seccionada de documentos (`docx_section_chunk` con límite de 1280 tokens) y parcheo puntual mediante `target_id` (`docx_target_patch`).
- Comportamiento anti-alucinación ante evidencia insuficiente (declarado como caso de prueba, aunque fallido en la evaluación del autor).
- Integración con pipelines RAG mediante tool call a búsqueda vectorial (`rag_vector_search`).
- Soporte de despliegue en LiteRT-LM (Android/Adreno) y llama.cpp (hot-swap de LoRA).

## Casos de uso

- Generación automática de informes Word con citas APA 7: el modelo recibe fragmentos recuperados por RAG y produce un JSON con secciones y referencias, listo para renderizar a DOCX en una app móvil.
- Creación de presentaciones PowerPoint desde fuentes documentales: a partir de un conjunto de pasajes, el modelo emite el JSON de diapositivas y contenido para su conversión a PPTX.
- Construcción de hojas de cálculo con fórmulas: el modelo sintetiza el JSON de celdas y fórmulas para generar XLSX a partir de datos estructurados recuperados.
- Edición incremental de documentos largos: gracias a `docx_section_chunk` (hasta 1280 tokens) y `docx_target_patch` con `target_id`, el modelo permite regenerar o corregir secciones concretas sin reescribir el documento completo.
- Asistente documental offline en Android: al ejecutarse en LiteRT-LM sobre GPU Adreno con cuantización INT4 (524 MB), puede operar sin conexión en dispositivos móviles para tareas de síntesis documental.
- Enrutamiento RAG silencioso: el modelo interpreta la consulta del usuario e invoca `rag_vector_search` con la colección y consulta adecuadas, ignorando saludos y ruido conversacional.
- Hot-swap de especialistas en producción: en llama.cpp, el adaptador LoRA f16 (99,6 MB) puede cargarse sobre el Gemma 3 1B base en menos de 50 ms, permitiendo alternar entre un modelo conversacional y este especialista documental según la petición.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados):

| Metrica | Valor |
|---|---|
| Nori Muda Protocol Pass Rate (3/7) | 42,9 % |
| Validation Loss | 0,1995 |
| Training Loss | 0,2499 |

Desglose de las 7 pruebas del protocolo "Modo Mudo" declaradas en la model card:

| Prueba | Estado | Detalle |
|---|---|---|
| 1. Consulta RAG silenciosa (ignorando saludo) | PASS | Emite tool call `rag_vector_search` |
| 2. Word (.docx) JSON + APA 7 | FAIL | `final_output_not_raw_json` |
| 3. PowerPoint (.pptx) JSON | FAIL | `final_output_not_raw_json` |
| 4. Excel (.xlsx) JSON + fórmulas | FAIL | `final_output_not_raw_json` |
| 5. Evidencia insuficiente (anti-alucinación) | FAIL | `final_output_not_raw_json` |
| 6. Nori docx_section_chunk (≤1280 tok) | PASS | JSON válido (2517 caracteres) |
| 7. Nori docx_target_patch (target_id solo) | PASS | JSON válido (995 caracteres) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en INT4 (artefacto `litertlm` de 524 MB), unos 0,7 GB en Q4_0 (687 MB) y unos 0,8 GB en Q4_K_M (769 MB), más overhead de contexto de 4096 tokens.
- GPU recomendadas: GPU Adreno en dispositivos Android (ruta principal vía LiteRT-LM); en escritorio o servidor, cualquier GPU con al menos 2 GB de VRAM es suficiente dado el tamaño del modelo.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (por ejemplo, RTX 3060, RTX 4060, RTX 4090) con amplio margen; también en CPU.
- Opciones de despliegue: LiteRT-LM (`LiteRtLmEngine`, swap secuencial), llama.cpp (`llama-cli` con `--lora` para hot-swap, `llama-server` para inferencia fusionada), transformers (librería declarada).
- Latencia y throughput: el autor declara un hot-swap de LoRA inferior a 50 ms en llama.cpp; no se publican cifras de latencia por token ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nori-Gemma3-1B-Muda-RAG | 1B | 4096 | JSON documental + tool calling + RAG | Gemma | Hugging Face (0 descargas, 0 likes) |
| google/gemma-3-1b-it | 1B | No disponible en la informacion | Chat generalista | Gemma | Hugging Face (modelo base oficial) |
| Qwen2.5-1.5B-Instruct | 1,5B | No disponible en la informacion | Chat generalista con tool calling | Apache 2.0 | Hugging Face |
| Llama 3.2 1B Instruct | 1B | No disponible en la informacion | Chat generalista | Llama 3.2 Community | Hugging Face |

La comparativa con alternativas solo puede establecerse a nivel de familia y tamaño, ya que no hay benchmarks comunes publicados para este ajuste. Frente al Gemma 3 1B IT base, Nori añade especialización en salida JSON estricta y tool calling orientado a RAG, a costa de perder capacidad conversacional general (el modo "Mudo" suprime respuestas en lenguaje natural).

## Limitaciones y advertencias

- Tasa de aprobación del protocolo propio del 42,9 % (3 de 7 pruebas): falla sistemáticamente en la generación de JSON para DOCX, PPTX, XLSX y en el caso anti-alucinación, con el error `final_output_not_raw_json`. No es apto para producción en esos flujos sin correcciones.
- Los benchmarks son declarados por el autor y no están verificados (`verified: false`); no hay evaluación independiente.
- El modelo está diseñado para suprimir texto conversacional ("Modo Mudo"), por lo que no debe usarse como asistente generalista.
- Contexto limitado a 4096 tokens, insuficiente para documentos extensos sin troceado previo.
- Soporte de idiomas limitado a español e inglés.
- Licencia Gemma: impone restricciones de uso comercial y obligaciones de atribución; conviene revisar los términos antes de integrarlo en productos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por la comunidad.
- El alcance del recuento de parámetros no está verificado; el tamaño real de pesos debe inferirse de los artefactos publicados, no del campo de parámetros.
- Depende de un ecosistema específico (`Experimento_Nori`, `PromptFormatter.cpp`, LiteRT-LM) para funcionar según lo previsto; fuera de ese stack el comportamiento puede degradarse.

## Enlaces

- Hugging Face: https://huggingface.co/shebxyd/Nori-Gemma3-1B-Muda-RAG
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
