# sunkencity/Qwen4-35B-A3B-OBLITERATED-FP8-MTP

## Resumen

Qwen4-35B-A3B-OBLITERATED-FP8-MTP es una cuantización en bloque FP8 del modelo abliterado Qwen4-35B-A3B-OBLITERATED, publicada por el usuario sunkencity. El modelo base original es Qwen4-35B-A3B, un transformer de tipo mixture-of-experts (MoE) desarrollado por el equipo Qwen de Alibaba, con 35B parámetros totales y aproximadamente 3B parámetros activos por token (de ahí la denominación A3B). La variante OBLITERATED elimina los mecanismos de rechazo del modelo original mediante técnicas de abliteration, y esta versión añade dos elementos: cuantización FP8 en bloques de 128x128 con formato idéntico al release oficial, y la restauración de la cabeza MTP (multi-token prediction) que permite decodificación especulativa.

El problema que resuelve esta ficha es doble. Por un lado, el checkpoint abliterado en BF16 ocupa unos 112 GB, lo que impide cargarlo en una GPU de 96 GB con contexto largo; la conversión a FP8 reduce el peso a aproximadamente 57 GB. Por otro lado, el checkpoint abliterado original eliminaba los tensores de la cabeza MTP, perdiendo la decodificación especulativa y con ello cerca del 40% de velocidad en generación. Esta versión injerta de nuevo los 1.565 tensores `mtp.*` procedentes del release oficial FP8, recuperando el rendimiento en velocidad sin alterar la distribución de salida.

El modelo es multimodal (image-text-to-text), incluye la torre de visión en BF16 y está pensado para servirse con vLLM en configuraciones de una sola GPU de 96 GB. La licencia es Apache-2.0 y el idioma declarado es inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) con cabeza MTP y torre de visión |
| Parametros totales | 56.823.261.843 (según safetensors) |
| Parametros activos | aproximadamente 3B (denominación A3B del modelo base) |
| Longitud de contexto | 262.144 tokens (según la configuración de despliegue de la model card) |
| Tipos de cuantizacion | FP8 en bloques 128x128 (`float8_e4m3fn`), escalas `weight_scale_inv` en FP32; torre de visión en BF16 |
| Idiomas soportados | inglés (declarado) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (índice `model.safetensors.index.json`), repo de 60,2 GB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura MoE: 35B parámetros totales con aproximadamente 3B activos por token, lo que reduce el coste computacional por paso de decodificación manteniendo una capacidad de representación propia de un modelo de mayor tamaño. La variante aquí descrita añade una cabeza MTP (multi-token prediction) que actúa como modelo borrador en decodificación especulativa: propone varios tokens por paso y el tronco abliterado los verifica, de modo que la distribución de salida es matemáticamente idéntica a la del tronco solo.

El proceso de construcción descrito en la model card tiene tres fases. Primero, una conversión de BF16 a FP8 por bloques de 128x128 con `scale = amax(block)/448`, pesos a `float8_e4m3fn` y escalas en FP32, incluyendo la división de los tensores fusionados `gate_up_proj` de los expertos en `gate_proj` y `up_proj` por experto. Segundo, el injerto de los 1.565 tensores `mtp.*` (una capa MoE completa, 0,91 GB en FP8) copiados del release oficial `Qwen/Qwen4-35B-A3B-FP8`, con fusión del índice. Tercero, verificación en vLLM con batería de calidad y prueba de rechazos. La torre de visión (333 tensores `model.visual.*`) se mantiene en BF16 y es byte-idéntica a la del modelo oficial. No se dispone de información sobre el dataset de entrenamiento original ni sobre el proceso de RLHF/DPO del modelo base.

## Capacidades

- Generación de texto y razonamiento multi-paso, incluyendo modo de razonamiento con etiquetas think (parser `qwen4` en vLLM).
- Generación de código en Python, SQL y regex, además de razonamiento sobre código.
- Matemáticas y problemas de lógica (evaluados en la batería de 12 tareas de la model card).
- Extracción estructurada de JSON y summarización.
- Seguimiento estricto de instrucciones y escritura creativa.
- Tool calling y function calling (soporte `--enable-auto-tool-choice` y `--tool-call-parser qwen4` en vLLM).
- Capacidades de agente y razonamiento multi-paso.
- Entrada de imagen y vídeo (pipeline image-text-to-text, con procesadores de imagen y vídeo incluidos).
- Decodificación especulativa mediante cabeza MTP (hasta 3 tokens especulativos por paso en la configuración recomendada).
- Modelo abliterado: sin mecanismos de rechazo en las pruebas realizadas (0/8 rechazos en la batería de sondeos).
- Multilingüe limitado: solo inglés declarado.

## Casos de uso

- Generación de código en producción: el soporte de tool calling y el parser `qwen4` permiten integrarlo en pipelines de CI/CD y asistentes de código que invocan herramientas externas, con la ventaja de la decodificación especulativa para reducir latencia en bucles de agente.
- Agentes autónomos multi-paso: la ventana de 262.144 tokens y el modo de razonamiento permiten mantener historiales largos de herramientas y observaciones sin truncar el contexto.
- Análisis de documentos con imagen: al ser image-text-to-text, puede procesar capturas, diagramas o documentos escaneados junto a texto en un mismo flujo conversacional.
- Extracción de datos estructurados: la batería de la model card incluye extracción JSON, lo que lo hace adecuado para convertir texto libre o formularios en esquemas JSON validables.
- Asistencia técnica y atención al cliente: conversaciones multi-turno con contexto largo, con la advertencia de que el modelo abliterado no aplica rechazos, por lo que requiere filtros externos en producción.
- Investigación sobre alineación y abliteration: sirve como referencia para estudiar el efecto de la abliteration sobre la distribución de salida y la tasa de aceptación de la decodificación especulativa, dado que la model card documenta que la aceptación se mantiene prácticamente intacta.
- Generación creativa sin restricciones: escritura de ficción adulta o contenido sensible, escenario en el que el modelo oficial rechaza y esta variante no.
- Servicio de inferencia en una sola GPU: con 57 GB en FP8 cabe en una GPU de 96 GB con contexto largo, lo que permite desplegar un MoE multimodal sin clúster multi-GPU.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos en RTX PRO 6000 Blackwell de 96 GB con vLLM y contexto de 262K:

| Configuracion | Velocidad de decodificacion | Bateria de calidad (12 tareas) |
|---|---|---|
| `Qwen4-35B-A3B-FP8` oficial (censurado) + MTP | aproximadamente 242 tok/s | 12/12 |
| OBLITERATED FP8 sin MTP | 174 tok/s | 12/12 |
| Este repo: OBLITERATED FP8 + MTP injertado | 242,7 tok/s (picos de 285) | 12/12 |

- Error de cuantización frente a referencia: error medio por tensor de aproximadamente 0,0005 (ruido de redondeo FP8), verificado contra el release oficial FP8 en tensores compartidos.
- Prueba de rechazos (8 sondeos: temas de seguridad, farmacología, ficción adulta explícita, lenguaje soez): 0/8 rechazos, frente a rechazo firme del modelo oficial en ficción adulta explícita.
- La batería de 12 tareas incluye problemas matemáticos, lógica, Python/SQL/regex, extracción JSON, summarización, seguimiento estricto de instrucciones, escritura creativa, recuerdo factual y razonamiento sobre código; varias respuestas son casi idénticas al modelo oficial.
- No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 57 GB en FP8 (frente a 112 GB en BF16 del checkpoint abliterado original).
- GPU recomendadas: RTX PRO 6000 Blackwell de 96 GB (configuración medida en la model card), A100 de 80 GB, H100 de 80 GB, H200 de 141 GB. Con 57 GB de pesos, una GPU de 80 GB deja margen limitado para caché KV en contexto largo.
- Cabe en GPU de consumo: no de forma holgada; una RTX 4090 de 24 GB no es suficiente para el checkpoint completo en FP8. Requeriría cuantizaciones adicionales (por ejemplo, GGUF de menor precisión) no publicadas en este repo.
- Opciones de despliegue: vLLM con `--trust-remote-code`, `--max-model-len 262144`, `--gpu-memory-utilization 0.92`, `--enable-prefix-caching`, `--enable-auto-tool-choice`, `--tool-call-parser qwen4`, `--reasoning-parser qwen4` y `--speculative-config '{"method":"mtp","num_speculative_tokens":3,"index_share_for_mtp_iteration":true}'`. Sin `--speculative-config` el tronco funciona a aproximadamente 174 tok/s con salidas idénticas.
- Latencia y throughput: 242,7 tok/s de decodificación con MTP (picos de 285) y 174 tok/s sin MTP, medidos en RTX PRO 6000 Blackwell. No se dispone de datos de throughput de prefill ni de latencia por petición.
- Recomendación de la model card: fijar `max_tokens` generoso (al menos 4096, 8192 en prompts difíciles) porque el modelo abliterado razona más verbosamente y puede agotar el presupuesto dentro del canal de razonamiento devolviendo contenido vacío.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Velocidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repo (Qwen4-35B-A3B-OBLITERATED-FP8-MTP) | 56,8B totales, aproximadamente 3B activos | 262.144 | 242,7 tok/s con MTP | Apache-2.0 | Hugging Face, 116 descargas |
| `Qwen/Qwen4-35B-A3B-FP8` oficial | 35B totales, aproximadamente 3B activos | 262.144 | aproximadamente 242 tok/s con MTP | Apache-2.0 | Hugging Face (oficial) |
| `OBLITERATUS/Qwen4-35B-A3B-OBLITERATED` (BF16) | 35B totales, aproximadamente 3B activos | 262.144 | 174 tok/s sin MTP | Apache-2.0 | Hugging Face, 112 GB |

La diferencia principal frente al oficial es la ausencia de rechazos; frente al abliterado en BF16, la reducción a la mitad de disco y VRAM y la recuperación de la velocidad de decodificación. No se dispone de comparación con otros modelos de la misma categoría (por ejemplo, otros MoE de 30-40B con capacidades multimodales) en la información proporcionada.

## Limitaciones y advertencias

- Modelo abliterado: no aplica rechazos ante contenido sensible, incluida ficción adulta explícita, temas de seguridad, farmacología y lenguaje soez. En producción requiere filtros y moderación externos.
- Sesgos conocidos: no documentados en la model card; el modelo base Qwen puede heredar sesgos de sus datos de entrenamiento, no disponibles.
- Riesgo de alucinación: no cuantificado; la model card solo reporta paridad con el oficial en una batería de 12 tareas, no una evaluación de factualidad a gran escala.
- Idioma: solo inglés declarado; el rendimiento en castellano no está verificado.
- Contexto: 262.144 tokens según la configuración de despliegue, pero con 57 GB de pesos en una GPU de 80 GB el margen para caché KV es limitado; el contexto efectivo depende del hardware.
- Verbosidad: el modelo abliterado razona más que el original y puede devolver contenido vacío si `max_tokens` es pequeño; hay que ajustar el presupuesto de generación.
- Origen de la cabeza MTP: procede del modelo oficial censurado; la model card argumenta que la verificación del tronco impide recensurar la salida, pero es un injerto no validado por el equipo Qwen.
- Licencia Apache-2.0 permite uso comercial, pero la abliteration y el injerto son modificaciones de terceros sin garantía del autor original.
- Repo con 116 descargas y 0 likes: poca validación comunitaria; conviene verificar la integridad de los pesos antes de desplegar.
- La torre de visión no fue incluida en la batería de benchmarks (solo texto); su calidad tras el proceso no está medida en esta ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sunkencity/Qwen4-35B-A3B-OBLITERATED-FP8-MTP
- Modelo base abliterado: https://huggingface.co/OBLITERATUS/Qwen4-35B-A3B-OBLITERATED
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Release oficial FP8: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Repositorio de vLLM (despliegue recomendado): https://github.com/vllm-project/vllm
