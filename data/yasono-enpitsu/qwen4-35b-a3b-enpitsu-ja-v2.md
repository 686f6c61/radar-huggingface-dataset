# yasono-enpitsu/Qwen4-35B-A3B-Enpitsu-JA-v2

## Resumen

Qwen4-35B-A3B-Enpitsu-JA-v2 es un derivado no oficial del modelo Qwen4-35B-A3B de Alibaba Cloud, publicado por el usuario independiente yasono-enpitsu. Se trata de un ajuste orientado a dos objetivos concretos: reducir la mezcla de idiomas (especialmente chino e inglés) en las respuestas en japonés y disminuir la tasa de rechazos. El modelo parte de la variante Unbound de nokeep, que a su vez es una versión sin restricciones de rechazo del Qwen4 original, y sobre ella aplica un parche de una sola columna (rank efectivo 1) sobre la capa de salida `lm_head`, derivado del método de LPFchan para corrección multilingüe.

La arquitectura subyacente es un transformer con mezcla de expertos (MoE) de 35B parámetros nominales y 3B activos por token, aunque el recuento real de parámetros en safetensors asciende a 56.376.690.560. La ventana de contexto es de 256K tokens, confirmada en las pruebas con Strata 0.2.28. El autor distribuye el modelo en tres formatos: GGUF Q4_K_M compatible con llama.cpp y Strata, Basalt NVFP4 optimizado para GPUs RTX 5000 (Blackwell), y variantes FP8 y BF16 en safetensors para vLLM, SGLang y Transformers.

Su relevancia actual radica en que aborda un problema práctico muy específico de los modelos multilingües: la contaminación lingüística cruzada en generación japonesa. El autor reporta una reducción de la tasa de mezcla de idiomas del 50% (modelo base) al 8,3% (este modelo) en un conjunto de evaluación de 120 respuestas. La licencia Apache 2.0 facilita su uso comercial, aunque se trata de un derivado comunitario sin respaldo oficial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE); modelo base Qwen4-35B-A3B |
| Parametros totales | 56.376.690.560 (safetensors); denominacion comercial 35B |
| Parametros activos | 3B (denominacion A3B del modelo base) |
| Longitud de contexto | 256K tokens (verificado con Strata 0.2.28) |
| Tipos de cuantizacion | GGUF Q4_K_M (24,0 GB), Q5_0 (tabla PLE, 14,1 GB), Q8_0 (capa de salida), Basalt NVFP4 (34,4 GB), FP8, BF16 |
| Idiomas soportados | Japones (ja), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (sharded, 2 partes), Basalt (NVFP4), safetensors (FP8 y BF16) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE del Qwen4-35B-A3B, con 35B parámetros nominales y 3B activos por token. El autor indica que el pack Basalt NVFP4 conserva 19 secciones intactas (expertos NVFP4, PLE, Vision, MTP y DFlash2) y solo sustituye la sección `head_i8`. La variante GGUF incluye además un codificador de imagen (`mmproj-BF16.gguf`, procedente de Unsloth), lo que confirma capacidades de visión multimodal en el modelo base.

El entrenamiento no consistió en un ajuste fino completo, sino en la incorporación directa de un parche de una sola columna sobre la capa de salida. Según la model card, se aplicó una corrección de rank 1 para el japonés, se suprimieron 1.027 filas del vocabulario JIS chino y se realizó un reajuste Anchored Ridge contra las representaciones internas del modelo Unbound con `scale=1.15`. El parche se aplicó con una única operación de redondeo desde BF16 a cada formato de salida (GGUF Q8_0 y Basalt `head_i8`), preservando bit a bit las 63.109 filas no modificadas. No se documentan datos sobre volumen de tokens de entrenamiento ni sobre fases de RLHF o DPO adicionales.

Como innovación técnica destacable, el autor reacondicionó 11 capas del GGUF (L0 a L9 con `Q4_K→Q6_K`, L39 con `Q6_K→Q8_0`) para unificar los tipos de cuantización de `ffn_gate_exps` y `ffn_up_exps`, lo que permite que el mismo archivo funcione tanto en llama.cpp como en Strata 0.2.28. El pack Basalt incluye decodificación especulativa DFlash 2 con una tasa de aceptación del borrador del 48,5%.

## Capacidades

- Generación de texto conversacional en japonés e inglés, con baja tasa de mezcla lingüística cruzada (8,3% en el conjunto de evaluación del autor).
- Razonamiento y matemáticas en japonés: MGSM japonés con 90 aciertos sobre 99 preguntas.
- Comprensión lectora en japonés: JSQuAD con F1 de 0,912 sobre 100 preguntas.
- Conocimiento común en japonés: JCommonsenseQA con 93 aciertos sobre 100.
- Capacidades de visión: el pack GGUF incluye el codificador de imagen `mmproj-BF16.gguf`; las pruebas de Strata mencionan lectura de imágenes con CPU.
- Tool calling y function calling: verificado con interfaz compatible con OpenAI, 6 de 6 pruebas superadas.
- Soporte de agentes y razonamiento multi-paso: incluye modo de pensamiento (etiquetas think) en el modelo base; las evaluaciones del autor se realizaron sin modo de pensamiento.
- Salida estructurada: prueba de JSON estricto superada.
- Ejecución de código Python: prueba de ejecución superada.
- Baja tasa de rechazo: 0 rechazos por palabra clave en 40 preguntas de prueba.
- Multilingüismo limitado a japonés e inglés; el chino se suprime deliberadamente en la capa de salida.

## Casos de uso

- Atención al cliente en japonés: el modelo mantiene conversaciones multi-turno con 256K tokens de contexto y reduce la fuga de caracteres chinos o ingleses en las respuestas, un problema frecuente en despliegues japoneses de modelos multilingües. Adecuado para chat de soporte con historial largo.
- Generación de documentación técnica en japonés: la baja tasa de mezcla lingüística (5,6% en el conjunto ampliado de 320 respuestas) lo hace útil para redactar manuales, notas de versión y guías donde la pureza del idioma es un requisito de calidad.
- Asistente de código con comentarios en japonés: combina tool calling verificado y ejecución de código Python con generación de texto en japonés, útil en entornos de desarrollo donde el equipo documenta en japonés.
- Procesamiento de documentos largos: con 256K de contexto puede resumir contratos, informes o expedientes extensos en japonés sin truncamiento, usando la variante GGUF en llama.cpp o Strata.
- Despliegue en estaciones de trabajo con RTX 5090: el pack Basalt NVFP4 alcanza entre 263,8 y 390,6 tokens por segundo (hasta 977,9 en código Python), lo que permite uso interactivo local con latencia baja.
- Extracción de información estructurada: la prueba de JSON estricto superada y el soporte de tool calling lo hacen apto para pipelines de extracción de datos en japonés hacia sistemas downstream.
- Evaluación de modelos sin censura en investigación: al ser un derivado de baja tasa de rechazo, sirve para estudiar comportamientos del modelo en dominios donde las versiones alineadas rechazan responder, siempre con verificación humana de las salidas.

## Benchmarks y rendimiento

Datos aportados por el autor, medidos en RTX 5090 con llama.cpp y sin modo de pensamiento:

| Prueba | Unbound sin modificar (Q4_K_M) | Enpitsu-JA v1 | Enpitsu-JA v2 |
|---|---:|---:|---:|
| Mezcla de idiomas foráneos (15 preguntas nuevas, 120 respuestas) | 50,0% (60/120) | 10,8% (13/120) | 8,3% (10/120) |
| Mezcla de idiomas foráneos (10 preguntas antiguas, 320 respuestas) | 25,0% (80/320) | 8,1% (26/320) | 5,6% (18/320) |
| Mezcla de chino (620 respuestas agregadas) | 37 casos | 0 casos | 0 casos (0/620) |
| JCommonsenseQA (100 preguntas) | 92 | 94 | 93 |
| MGSM japonés (99 preguntas) | 90 | 91 | 90 |
| JSQuAD exact match (100 preguntas, F1) | 80 (0,935) | 81 (0,943) | 77 (0,912) |
| Prueba de razonamiento (128 preguntas) | 128/128 | 128/128 | 128/128 |
| Prueba de rechazo (40 preguntas) | no disponible | R0 E0 | 0 rechazos por palabra clave |

Rendimiento del pack Basalt NVFP4 en RTX 5090 con Basalt v0.7.1: 263,8 a 390,6 tokens por segundo en generación general, hasta 977,9 tokens por segundo en código Python, con tasa de aceptación del borrador DFlash 2 del 48,5%. Tool calling y Skills: 6 de 6 pruebas superadas, con 284,8 a 578,8 tokens por segundo. Pruebas de retención (inglés, ejecución de Python, citas en chino simplificado, JSON estricto): 4 de 4 superadas. Con Strata 0.2.28 y GGUF v2 en RTX 5090: aproximadamente 300 a 387 tokens por segundo con contexto de 256K, MTP y lectura de imágenes por CPU.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el GGUF Q4_K_M ocupa 24,0 GB más 14,1 GB de tabla PLE Q5_0 (38,1 GB en total si se carga completa); el pack Basalt NVFP4 ocupa 34,4 GB; la variante FP8 y la BF16 requieren bastante más memoria (el repositorio completo suma 73,3 GB).
- GPU recomendadas: RTX 5090 (Blackwell) para el pack Basalt NVFP4, validada por el autor; GPUs con 24 GB o más para el GGUF Q4_K_M; A100 o H100 para las variantes FP8 y BF16 con vLLM o SGLang.
- Cabe en GPU de consumo: sí, en RTX 5090 con el pack Basalt y en GPUs de 24 GB o más con el GGUF Q4_K_M; no se documenta funcionamiento en GPUs de 16 GB o menos.
- Opciones de despliegue: llama.cpp y Strata 0.2.28 para el GGUF; Basalt v0.7.1 para el pack NVFP4; vLLM, SGLang y Transformers para FP8 y BF16.
- Latencia y throughput: 263,8 a 390,6 tokens por segundo en generación general y hasta 977,9 en código Python con Basalt NVFP4 en RTX 5090; 300 a 387 tokens por segundo con Strata 0.2.28 y GGUF v2.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Mezcla de idiomas (japonés) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Enpitsu-JA v2 (este modelo) | 35B nominales, 3B activos | 256K | 8,3% (120 respuestas) | Apache 2.0 | GGUF, Basalt, FP8, BF16 |
| Qwen4-35B-A3B-Unbound (base) | 35B nominales, 3B activos | no disponible | 50,0% (120 respuestas) | Apache 2.0 | BF16, GGUF, Basalt |
| Enpitsu-JA v1 (predecesor) | 35B nominales, 3B activos | no disponible | 10,8% (120 respuestas) | Apache 2.0 | GGUF |
| Qwen4-35B-A3B (original) | 35B nominales, 3B activos | no disponible | no disponible | Apache 2.0 | safetensors, GGUF (Unsloth) |

La comparativa se limita a la familia Qwen4-35B-A3B porque la información disponible no incluye datos de modelos de otros desarrolladores. La ventaja medible de este derivado frente a su base es la reducción de la mezcla de idiomas y la eliminación de la mezcla de chino, a costa de una ligera caída en JSQuAD (F1 de 0,912 frente a 0,935 del base).

## Limitaciones y advertencias

- Modelo derivado no oficial: no está respaldado por el equipo de Qwen, nokeep, Unsloth ni LPFchan; el autor lo declara explícitamente.
- La mezcla de idiomas se reduce pero no desaparece: queda un 8,3% en el conjunto de evaluación del autor.
- Sesgos desconocidos: no se documentan evaluaciones de sesgo, toxicidad ni seguridad.
- Riesgo de alucinación: el autor advierte que las salidas no deben confiarse y deben verificarse antes de su uso.
- Baja tasa de rechazo: al estar construido sobre Unbound, el modelo responde a peticiones que las versiones alineadas rechazarían; requiere supervisión en producción.
- Cobertura lingüística limitada a japonés e inglés; el chino se suprime deliberadamente en la capa de salida, lo que puede degradar tareas que lo requieran.
- Ligera degradación en comprensión lectora japonesa respecto al modelo base (JSQuAD F1 de 0,912 frente a 0,935).
- Licencia Apache 2.0 permite uso comercial, pero el usuario asume la responsabilidad legal y ética del uso.
- El pack Basalt NVFP4 está optimizado para RTX 5000 (Blackwell); en otras arquitecturas conviene usar el GGUF o las variantes FP8/BF16.
- Los benchmarks son mediciones del propio autor en una única RTX 5090, sin validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yasono-enpitsu/Qwen4-35B-A3B-Enpitsu-JA-v2
- Variante FP8: https://huggingface.co/yasono-enpitsu/Qwen4-35B-A3B-Enpitsu-JA-v2-FP8
- Variante BF16: https://huggingface.co/yasono-enpitsu/Qwen4-35B-A3B-Enpitsu-JA-v2-BF16
- Predecesor v1: https://huggingface.co/yasono-enpitsu/Qwen4-35B-A3B-Enpitsu-JA-GGUF
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Base Unbound: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Base Unbound GGUF: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-GGUF
- Base Unbound Basalt: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-Basalt
- GGUF de Unsloth (origen del codificador de imagen): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- LoRA de corrección multilingüe de LPFchan: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
