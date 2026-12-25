# sergei23090/NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-IQ3_S-Russian-Fix-Basalt

## Resumen

NemoChonk Nano 95B A7B Preview GSQ-RCO IQ3_S Russian Fix es un paquete cuantizado en formato `.basalt` (versión 2) de la arquitectura `mistral5` derivado del modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`, un modelo de mezcla de expertos (MoE) de Mistral con 95.000 millones de parámetros totales y aproximadamente 7.000 millones activos por token. Lo publica el usuario sergei23090 en Hugging Face y está diseñado para ejecutarse en los motores Basalt y Basalt-Ada.

Su particularidad principal es que lleva integrado un LoRA de rango 1 ("Russian-Fix") en la cabeza de salida (`output.weight`), orientado a eliminar fugas léxicas en respuestas en ruso: palabras sueltas en inglés, mezclas de cirílico y latín y caracteres de otras escrituras (CJK, hangul, kana, árabe, hebreo, devanagari, tailandés, etc.). El resto de pesos —capas, expertos, embeddings y secciones auxiliares— no se ha modificado.

El paquete combina expertos enrutados procedentes de un GGUF IQ3_S con proyecciones densas en MXFP8/BF16, ocupa 43,7 GiB y soporta contextos de hasta 1.048.576 tokens (validado con 65.536). Es relevante ahora porque permite desplegar un MoE de ~95B en hardware de consumo (validado en una RTX 4070 Ti SUPER de 16 GB con offload a SSD) con generación en ruso limpia, un problema recurrente en modelos multilingües cuantizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE `mistral5` (con bloque MTP incluido en el paquete) |
| Parametros totales | 95B (aproximados, segun la model card) |
| Parametros activos | ~7B por token (A7B) |
| Longitud de contexto | Hasta 1.048.576 tokens (validado con 65.536) |
| Tipos de cuantizacion | GSQ-RCO IQ3_S: expertos enrutados en IQ3_S (origen GGUF), proyecciones densas en MXFP8/BF16, cabeza de salida en MXFP8 (262.144 filas x 3.072 valores) |
| Idiomas soportados | ru, en |
| Licencia | Mistral 5 Ecosystem Open-Weight License (license: other) |
| Formato de pesos | `.basalt` version 2 (43,7 GiB, 46.908.034.797 bytes; SHA-256 `a1e727751eb027fb28006fc22d30b9c823b3b26a15f837b72bec3a39cc03e416`) |
| Libreria | basalt |
| Motor de inferencia | Basalt / Basalt-Ada (v0.11.0-ada.2 probado) |
| Vision | No incluida en esta compilacion (pruebas con `--vision off`) |

## Arquitectura y entrenamiento

El modelo base es un MoE de tipo `mistral5` con 95.000 millones de parámetros totales y unos 7.000 millones activos por token, es decir, enrutamiento disperso sobre expertos. El paquete `.basalt` organiza los pesos en secciones: `experts` (34,76 GiB, expertos enrutados provenientes de un GGUF GSQ-RCO IQ3_S), `gguf` (8,90 GiB, pesos densos, embeddings y `output.weight` en MXFP8 más tensores MTP), `meta` (9,0 MiB, metadatos y tabla de tensores), `experts.layout` (927 bytes, distribución de expertos por capa) y `tokenizer/*` (10,8 MiB, tokenizador Tekken v15). El paquete se ensambló a partir de `NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-IQ3_S.gguf` (39.965.122.144 bytes) y del archivo oficial `mtp.safetensors` de la publicación Mistral 5 Nano Preview.

La innovación técnica concreta es la integración de un LoRA de rango 1 en la cabeza de salida (`output.weight`) que modifica exclusivamente la distribución de tokens finales. No se ha reentrenado el cuerpo del modelo ni se han añadido conocimientos: el adaptador no afecta a los expertos, capas ni embeddings. El efecto buscado es filtrar el vocabulario de salida para preservar la cirílica rusa, los términos técnicos frecuentes, el código y las fórmulas LaTeX, mientras se suprimen caracteres de otras escrituras y mezclas `словоword`.

No hay información proporcionada sobre número de tokens de entrenamiento, composición del corpus, ni si hubo RLHF o DPO en el modelo base. El LoRA Russian-Fix no añade datos de entrenamiento al modelo, sólo corrige el léxico de salida en ruso. El modelo base incorpora MTP (multi-token prediction) y capacidades de razonamiento interno con `reasoning_effort` en tres niveles (`low`, `high`, `max`).

## Capacidades

- Generación de texto y razonamiento en ruso e inglés, con modo de razonamiento interno siempre activo.
- Razonamiento configurable mediante `reasoning_effort`: low, high o max; el campo `enable_thinking: false` se reduce a `reasoning_effort: low`, pero el modelo sigue emitiendo bloque `[THINK]`.
- Generación de código y bloques de código intactos (preservados durante la corrección de idioma en respuestas en ruso).
- Formulación matemática con expresiones LaTeX preservadas.
- Limpieza léxica en ruso: eliminación de palabras inglesas sueltas, mezclas cirílico/latín y escrituras extrañas (CJK, hangul, kana, árabe, persa, hebreo, devanagari, tailandés).
- Preservación de términos técnicos frecuentes y abreviaturas (API, CPU, GPU, CUDA, Python, HTML, JSON, Transformers, llama.cpp, vLLM, NVIDIA, comandos LaTeX).
- Respuestas en inglés sin distorsiones (el adaptador no penaliza el inglés puro).
- Soporte de contexto largo hasta 1.048.576 tokens.
- MTP (multi-token prediction) incluido en el paquete, orientado a acelerar la decodificación.
- Capacidad de visión: no disponible en esta compilación (`--vision off`).
- Soporte de tool calling y agentes: no documentado explícitamente en la información disponible; el benchmark parcial `langleak-bench` registra un control `tools` con resultado 2/2, pero no se detalla el alcance.

## Casos de uso

- Generación de contenido y asistencia en ruso con calidad lingüística controlada: el adaptador Russian-Fix garantiza respuestas en ruso sin contaminación de palabras inglesas, útil en redacción técnica, artículos y documentación en ruso.
- Atención al cliente en ruso multilingüe controlado: conversaciones multi-turno sobre contexto largo (hasta 1M tokens teóricos, 65.536 validados) manteniendo el ruso limpio y preservando términos técnicos en inglés cuando son necesarios.
- Generación y revisión de código con explicaciones en ruso: el bloque de código se mantiene intacto y los identificadores y librerías en inglés no se alteran, mientras la explicación en prosa permanece en ruso.
- Asistencia matemática y científica en ruso: las fórmulas LaTeX y las variables técnicas sobreviven a la corrección, por lo que el modelo sirve para explicar problemas con notación matemática.
- Despliegue en hardware de consumo con offload: validado en RTX 4070 Ti SUPER de 16 GB y 32 GB de RAM a 8-10 tokens por segundo con expertos en SSD; útil para prototipado local y entornos con VRAM limitada.
- Procesamiento de documentos largos en ruso: el contexto de 65.536 tokens validados permite resumir, extraer información y responder preguntas sobre documentos extensos.
- Despliegue detrás de un servidor HTTP mediante `basalt serve --host 0.0.0.0 --port 8080`: la interfaz de servicio permite integrarlo en pipelines de automatización internos.
- Corrección de estilo en publicaciones rusas: revisión de textos con terminología técnica mixta (ruso + inglés) donde se quiere eliminar contaminación lingüística sin perder abreviaturas o código.

## Benchmarks y rendimiento

No se han publicado resultados completos de benchmarks en la información disponible. La única evaluación documentada es un fragmento de `langleak-bench 0.6.0` en modo rápido y sólo para ruso: 6 respuestas en ruso y 6 controles.

| Prueba (langleak-bench 0.6.0, --quick --langs ru) | Resultado |
|---|---:|
| script-level o broken | 0 / 6 |
| + foreign words | 0 / 6 |
| thread rule | 0 / 6 |
| Control code | 1 / 1 |
| Control language | 2 / 2 |
| Control names | 1 / 1 |
| Control tools | 2 / 2 |
| Respuestas truncadas por limite de tokens | 0 |
| Thinking | Activado (12 respuestas con razonamiento) |

El autor advierte de que la prueba es parcial (faltan 109 peticiones) y no debe compararse con filas completas de cualquier ranking. El servidor se identificó como `basalt 0.11.0` en modo `llama`.

## Requisitos de hardware

- VRAM estimada: el paquete completo pesa 43,7 GiB, por lo que no cabe íntegro en GPUs de consumo; con offload parcial a RAM y SSD requiere al menos 16 GB de VRAM reales en operación.
- GPU recomendadas: en la model card sólo se reporta una prueba satisfactoria en RTX 4070 Ti SUPER de 16 GB con 32 GB de RAM y offload de expertos a SSD, a 8-10 tokens por segundo con contexto de 65.536 y visión desactivada. Para mayor velocidad se indica que hacen falta GPUs con más VRAM (no se especifican modelos concretos como A100 o H100).
- Cabe en GPU de consumo: sí, en GPUs con 16 GB de VRAM como la RTX 4070 Ti SUPER, degradando parte de los expertos a SSD.
- Opciones de despliegue: motor Basalt / Basalt-Ada; la librería del repositorio es `basalt` y el formato `.basalt` v2 no es compatible con llama.cpp, vLLM, Ollama ni TGI según la información disponible.
- Latencia y throughput estimados: 8-10 tokens por segundo en RTX 4070 Ti SUPER con 16 GB de VRAM, 32 GB de RAM y offload a SSD. No se dan cifras para configuraciones con más VRAM, aunque el autor afirma que la velocidad será superior.
- Comando mínimo de servicio: `bin/basalt.exe serve NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-IQ3_S-ru-fix.basalt --host 0.0.0.0 --port 8080 --max-context 65536 --vision off`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk Nano 95B A7B Preview GSQ-RCO IQ3_S Russian Fix | 95B totales / ~7B activos (MoE) | Hasta 1.048.576 (validado 65.536) | ru, en | Mistral 5 Ecosystem Open-Weight License | Paquete `.basalt` v2 para Basalt / Basalt-Ada |
| `mistralai/NemoChonk-Nano-95B-A7B-Preview` (base) | 95B totales / ~7B activos (MoE) | No disponible en la información proporcionada | No disponible | Mistral 5 Ecosystem Open-Weight License | Publicación oficial de Mistral con `mtp.safetensors` |
| `sergei23090/NemoChonk-Nano-95B-A7B-Preview-Russian-Fix-LoRA` | Adaptador LoRA de rango 1 sobre el mismo modelo base | Depende del modelo base | ru, en (orientado a ruso) | No especificada (mismo ecosistema) | Adaptador LoRA suelto en Hugging Face |

No se dispone en la información proporcionada de resultados de benchmarks comparativos con modelos de la misma categoría (MoE de ~95B de otros fabricantes), por lo que la comparativa de rendimiento no está disponible.

## Limitaciones y advertencias

- El LoRA no añade conocimiento ni reentrena el cuerpo del modelo: sólo modifica la distribución de tokens en la cabeza de salida. Cualquier carencia de conocimiento del modelo base persiste.
- En ruso se pueden suprimir palabras inglesas raras, nombres propios y términos técnicos que no formen parte del vocabulario técnico frecuente.
- En contexto ruso se penaliza intencionadamente cualquier otra escritura y otros idiomas; el adaptador no está pensado para generar en idiomas distintos del ruso y el inglés.
- El modelo razona siempre antes de responder: aunque se envíe `enable_thinking: false`, el modelo se reduce a `reasoning_effort: low` y sigue emitiendo bloque `[THINK]`. El idioma del razonamiento interno no está controlado; sólo se corrige el texto final.
- La evaluación se realizó sobre esta versión cuantizada IQ3_S y con un conjunto pequeño de peticiones; en otras cuantizaciones o configuraciones del motor el comportamiento puede variar.
- No se garantiza ausencia total de fugas léxicas en cualquier prompt.
- La visión no está incluida en esta compilación.
- La licencia es "other" bajo Mistral 5 Ecosystem Open-Weight License: es necesario revisar `LICENSE.md` antes de cualquier uso comercial.
- El repositorio registra 0 descargas y 0 "likes" en el momento de la consulta; existe riesgo de que sea una publicación reciente sin validación independiente.
- La cuantización IQ3_S de los expertos introduce pérdida de precisión frente al modelo en BF16; no hay evaluación de calidad frente al modelo completo.
- Riesgo de alucinación no medido en la información disponible: no hay benchmarks de MMLU, HumanEval ni GSM8K que permitan estimarlo.
- El formato `.basalt` v2 limita el despliegue a motores Basalt y Basalt-Ada; no se documenta compatibilidad con llama.cpp, vLLM, Ollama o TGI.

## Enlaces

- Hugging Face: https://huggingface.co/sergei23090/NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-IQ3_S-Russian-Fix-Basalt
- Adaptador LoRA separado: https://huggingface.co/sergei23090/NemoChonk-Nano-95B-A7B-Preview-Russian-Fix-LoRA
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia: `LICENSE.md` dentro del repositorio del modelo.
