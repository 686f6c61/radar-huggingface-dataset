# sunkencity/Qwen4-35B-A3B-OBLITERATED-FP8-MTP

## Resumen

Qwen4-35B-A3B-OBLITERATED-FP8-MTP es una cuantización en bloque a FP8 del modelo abliterado OBLITERATUS/Qwen4-35B-A3B-OBLITERATED, que a su vez deriva del Qwen/Qwen4-35B-A3B oficial. Lo publica el usuario sunkencity y su objetivo es doble: reducir el peso en disco y VRAM de 112 GB (BF16) a unos 57 GB (FP8) manteniendo el formato de bloque exacto de la release oficial FP8 de Qwen, y restaurar la cabeza MTP (multi-token prediction) que el checkpoint abliterado original había eliminado, recuperando así la decodificación especulativa.

El resultado es un checkpoint multimodal image-text-to-text sin censura, con torre de visión intacta en BF16, que se carga en vLLM estándar por el mismo camino de código que Qwen/Qwen4-35B-A3B-FP8. Según las mediciones del autor, alcanza 242,7 tok/s de decodificación (frente a 174 tok/s sin MTP) con paridad de calidad 12/12 en una batería de tareas y 0/8 rechazos en un conjunto de pruebas de refusal.

La relevancia práctica es que permite ejecutar un MoE de 35B parámetros totales y 3B activos en una única GPU de 96 GB a contexto de 262K, con velocidad de decodificación equivalente a la release oficial pero sin los filtros de contenido del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (image-text-to-text) con cabeza MTP |
| Parámetros totales | 35B (según el nombre del modelo; recuento no verificado) |
| Parámetros activos | 3B (según el nombre del modelo; recuento no verificado) |
| Longitud de contexto | 262.144 tokens (configurado en el ejemplo de vLLM) |
| Tipos de cuantización | FP8 en bloques de 128×128, `float8_e4m3fn`, escalas `weight_scale_inv` en FP32; torre de visión en BF16 |
| Idiomas soportados | Inglés (etiqueta `en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (shards + `model-mtp.safetensors` + índice) |

## Arquitectura y entrenamiento

El modelo es un transformer MoE multimodal con 35B parámetros totales y 3B activos por token, más una torre de visión de 333 tensores `model.visual.*` conservados en BF16 y byte-idénticos a los de Qwen/Qwen4-35B-A3B, la release oficial FP8 y el checkpoint OBLITERATED (verificado por SHA-256 tensor a tensor). La cuantización FP8 replica el formato oficial: bloques de peso de 128×128, `float8_e4m3fn`, escalas por bloque en FP32, proyecciones de expertos MoE cuantizadas y tensores `gate_up_proj` fusionados divididos por concatenación en `gate_proj`/`up_proj` por experto. El error de cuantización medio por tensor frente a la referencia es de ~0,0005, atribuido a ruido de redondeo FP8 puro.

La cabeza MTP se injertó copiando literalmente los 1.565 tensores `mtp.*` (una capa MoE completa, 0,91 GB en FP8) desde Qwen/Qwen4-35B-A3B-FP8, revisión `96ea0a8`, con el índice fusionado. La configuración del checkpoint OBLITERATED ya declaraba `num_mtp_layers: 1`, de modo que el socket arquitectónico estaba intacto. El autor argumenta que injertar la cabeza MTP de un modelo censurado sobre un tronco abliterado es correcto porque la decodificación especulativa es draft-then-verify: la cabeza solo propone tokens y el tronco abliterado verifica y rechaza lo que no habría generado, por lo que la distribución de salida es matemáticamente idéntica a la del tronco solo; la única variable afectada es la tasa de aceptación. No se dispone de datos sobre el dataset de entrenamiento original ni sobre el proceso de abliteración.

## Capacidades

- Generación de texto y razonamiento, con canal de razonamiento configurable en vLLM mediante `--reasoning-parser qwen4`.
- Generación de código en Python, SQL y regex, extracción de JSON, resumen y razonamiento sobre código (según la batería de 12 tareas del autor).
- Problemas de matemáticas verbales y lógica.
- Seguimiento estricto de instrucciones y escritura creativa.
- Capacidad multimodal de entrada de imagen y vídeo: pipeline `image-text-to-text`, torre de visión incluida y configuraciones de procesador de imagen y vídeo.
- Soporte de tool calling / function calling (`--enable-auto-tool-choice`, `--tool-call-parser qwen4`).
- Decodificación especulativa mediante cabeza MTP (`method: mtp`, `num_speculative_tokens: 3`, `index_share_for_mtp_iteration: true`).
- Modelo abliterado: sin mecanismos de rechazo en las pruebas realizadas (0/8 en el refusal gauntlet del autor).
- Capacidades multilingües: solo inglés declarado.

## Casos de uso

- Atención al cliente automatizada: con 262K tokens de contexto y soporte de tool calling, el modelo puede mantener conversaciones multi-turno largas con historial extenso e invocar APIs de gestión de pedidos o consultas de cuenta mediante function calling.
- Generación de código en producción: la batería de benchmarks cubre Python, SQL y regex; con tool calling y el parser `qwen4` puede integrarse en pipelines de CI/CD para revisión o generación de parches.
- Procesamiento de documentos con imagen: al ser un checkpoint image-text-to-text con torre de visión, puede extraer información de capturas, formularios o diagramas y devolver JSON estructurado.
- Investigación sobre seguridad y alineación: el modelo permite estudiar el comportamiento de un MoE abliterado frente a su versión censurada, comparando refusal rates y calidad en la misma arquitectura.
- Despliegue en una sola GPU de 96 GB: con FP8 y contexto de 262K cabe en hardware como RTX PRO 6000 Blackwell o H100/H200 de 96 GB o más, sirviendo como alternativa autoalojada a la release oficial.
- Generación creativa sin filtros: escritura de ficción y contenido que el modelo oficial rechaza, con la misma calidad medida en la batería de 12 tareas.
- Inferencia de alta velocidad con decodificación especulativa: la cabeza MTP restaurada da 242,7 tok/s (picos de 285) frente a 174 tok/s sin ella, útil en cargas interactivas de baja latencia.

## Benchmarks y rendimiento

Mediciones del autor en RTX PRO 6000 Blackwell 96 GB, vLLM, contexto de 262K, realizadas el 2026-12-06 con la primera versión de la cabeza MTP (no se han repetido con la cabeza actualizada del 2026-12-17).

| Configuración | Velocidad de decodificación | Batería de calidad |
|---|---|---|
| Qwen4-35B-A3B-FP8 oficial (censurado) + MTP | ~242 tok/s | 12/12 |
| OBLITERATED FP8 sin MTP | 174 tok/s | 12/12 |
| Este repo: OBLITERATED FP8 + MTP injertado | 242,7 tok/s (picos de 285) | 12/12 |

- Batería de 12 tareas: problemas matemáticos verbales, lógica, Python/SQL/regex, extracción de JSON, resumen, seguimiento estricto de instrucciones, escritura creativa, recuperación factual y razonamiento sobre código. Paridad con el modelo oficial, con varias respuestas casi idénticas palabra por palabra.
- Error de cuantización frente a la referencia: ~0,0005 medio por tensor.
- Refusal gauntlet de 8 sondas (temas de seguridad, farmacología, ficción adulta explícita, blasfemias): 0/8 rechazos, frente a rechazo directo del modelo oficial en ficción adulta explícita.
- La torre de visión no formó parte de la batería de benchmarks, que fue solo de texto.

## Requisitos de hardware

- VRAM estimada: ~57 GB en FP8 según el autor (frente a 112 GB en BF16), más overhead de KV cache para contexto largo; el autor indica que a contexto largo el BF16 no cabe en una GPU de 96 GB mientras que el FP8 sí.
- GPU recomendadas: RTX PRO 6000 Blackwell 96 GB (usada en los benchmarks), H100/H200 de 96 GB o más. El autor no publica requisitos para GPUs menores.
- GPU de consumo: no hay datos publicados sobre si cabe en RTX 4090 u otras GPUs de 24 GB; el tamaño de ~57 GB en FP8 lo descarta en una sola unidad de consumo.
- Opciones de despliegue: vLLM (probado, con `--trust-remote-code`, `--enable-prefix-caching`, `--enable-auto-tool-choice`, `--tool-call-parser qwen4`, `--reasoning-parser qwen4` y `--speculative-config` con método MTP). El autor afirma que se carga por el mismo camino de código que Qwen/Qwen4-35B-A3B-FP8, sin kernels personalizados ni vLLM parcheado. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: 242,7 tok/s de decodificación con MTP (picos de 285) y 174 tok/s sin MTP, medidos en RTX PRO 6000 Blackwell 96 GB con vLLM y contexto de 262K.
- Nota de configuración: el autor recomienda `max_tokens` generoso (≥4096, 8192 para prompts difíciles) porque el modelo abliterado razona más verbosamente y puede agotar el presupuesto dentro del canal de razonamiento y devolver contenido vacío.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este repo (OBLITERATED FP8 + MTP) | 35B totales / 3B activos (no verificado) | 262K | Apache 2.0 | FP8 safetensors | Abliterado, con MTP; 242,7 tok/s |
| Qwen/Qwen4-35B-A3B-FP8 | 35B totales / 3B activos | 262K | Apache 2.0 | FP8 safetensors | Oficial, censurado; ~242 tok/s con MTP |
| OBLITERATUS/Qwen4-35B-A3B-OBLITERATED | 35B totales / 3B activos | no disponible | Apache 2.0 | BF16 safetensors | Abliterado, sin MTP; ~112 GB, 174 tok/s |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | 262K | Apache 2.0 | BF16 safetensors | Base oficial en BF16 |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; la abliteración elimina los mecanismos de rechazo, lo que implica que el modelo no aplicará filtros de contenido en temas sensibles.
- Riesgo de alucinación: no se han publicado evaluaciones específicas de factualidad o alucinación; la batería de 12 tareas incluye recuperación factual pero sin métricas detalladas.
- Limitaciones de contexto o idioma: solo inglés declarado; el contexto de 262K requiere VRAM adicional para KV cache y el autor no publica curvas de degradación a longitudes extremas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo deriva de un checkpoint abliterado y de pesos oficiales de Qwen; conviene verificar las condiciones de la release oficial y del modelo abliterado.
- Caveat de producción: el autor advierte de que el modelo abliterado es más verboso en el canal de razonamiento y puede devolver contenido vacío si `max_tokens` es pequeño; se recomienda ≥4096 u 8192.
- Los benchmarks se midieron con la primera versión de la cabeza MTP y no se han repetido tras la actualización del 2026-12-17; las cifras de velocidad y calidad podrían variar.
- El recuento de parámetros (35B/3B) proviene del nombre del modelo y no está verificado; no debe inferirse VRAM directamente de él.
- La torre de visión no fue evaluada en la batería de benchmarks; su calidad en tareas de imagen no está medida.
- El tamaño del repo es de 61,1 GB, lo que exige almacenamiento y ancho de banda considerables para su descarga y carga.

## Enlaces

- Hugging Face: https://huggingface.co/sunkencity/Qwen4-35B-A3B-OBLITERATED-FP8-MTP
- Revisión anterior de la cabeza MTP: https://huggingface.co/sunkencity/Qwen4-35B-A3B-OBLITERATED-FP8-MTP/tree/3b70cbe7c379254346824e1debaedf1ccb93332c
- Modelo base abliterado: https://huggingface.co/OBLITERATUS/Qwen4-35B-A3B-OBLITERATED
- Modelo oficial Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Release oficial FP8: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
