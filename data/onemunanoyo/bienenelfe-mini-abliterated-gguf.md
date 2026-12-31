# onemunanoyo/Bienenelfe-Mini-Abliterated-GGUF

## Resumen

Bienenelfe-Mini-Abliterated-GGUF es una compilación de pesos en formato GGUF de una variante "abliterada" del modelo Aleph-Alpha/Bienenelfe-Mini, publicada por el usuario onemunanoyo en Hugging Face. El modelo original procede de Aleph-Alpha y es un transformer de tipo Mixture of Experts (MoE) con aproximadamente 11.924,5 millones de parámetros totales, orientado a generación de texto conversacional en inglés y alemán.

La variante abliterada modifica tensores específicos (`attn_output` y `ffn_down_shexp`) en las capas 24 a 45 (44 tensores en total) para eliminar sesgos de rechazo en las respuestas, manteniendo intactos el resto de pesos, incluidos los expertos enrutados. Se distribuye bajo licencia Apache-2.0 en cuatro variantes de cuantización (BF16, Q8_0, Q6_K_XL y Q4_K_M) con verificación de checksums SHA-256.

La relevancia actual radica en que ofrece una alternativa ejecutable en hardware de consumo mediante llama.cpp, con una cuantización Q4_K_M de 8,00 GB que cabe en GPU de gama media, y con soporte de modo "thinking" configurable mediante `--reasoning-budget`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de tipo Mixture of Experts (MoE), derivado de Aleph-Alpha/Bienenelfe-Mini |
| Parametros totales | 11.924.513.024 (~11,92 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K_XL (Q6_K con embeddings, output head, attn_v y attn_output en q8_0), Q4_K_M |
| Idiomas soportados | Ingles (en), aleman (de) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |
| Tamano del repositorio | 55,5 GB |
| Variantes disponibles | BF16: 23,89 GB (22,25 GiB) · Q8_0: 12,73 GB (11,86 GiB) · Q6_K_XL: 10,86 GB (10,12 GiB) · Q4_K_M: 8,00 GB (7,45 GiB) |
| Runtime probado | llama.cpp build b13267 |

## Arquitectura y entrenamiento

El modelo base Aleph-Alpha/Bienenelfe-Mini es un transformer Mixture of Experts. La ficha del autor indica que el modelo original tiene aproximadamente 11,92 B de parámetros totales, pero no detalla el número de parámetros activos, la composición del dataset de entrenamiento, el número de tokens vistos ni si hubo fases de RLHF o DPO. Tampoco se documenta la longitud máxima de contexto soportada ni innovaciones específicas de atención.

La edición abliterada aplica modificaciones acotadas a 44 tensores repartidos en las capas 24 a 45: los tensores `attn_output` y `ffn_down_shexp`. El resto de pesos, incluidos los expertos enrutados, queda intacto. El autor no registra el valor del peso aplicado en la edición. Las cuantizaciones Q6_K_XL aplican q8_0 a los embeddings, la output head, `attn_v` y `attn_output`, manteniendo el resto en Q6_K.

El autor menciona un presupuesto de razonamiento configurable (`--reasoning-budget`) en llama.cpp, con valor 0 para desactivar el modo thinking, lo que sugiere entrenamiento con modo de razonamiento, aunque el modelo base no lo documenta explícitamente en la información disponible.

## Capacidades

- Generación de texto conversacional en inglés y alemán.
- Modo razonamiento ("thinking") configurable mediante `--reasoning-budget` en llama.cpp (0 para desactivarlo).
- Compatibilidad con endpoints de inferencia (etiqueta `endpoints_compatible`).
- Formato de pesos GGUF optimizado para llama.cpp y runtimes compatibles.
- Variante abliterada orientada a reducir rechazos en respuestas.
- Soporte de tool calling o function calling: no disponible.
- Capacidades de visión o audio: no disponible.
- Capacidades de agentes o razonamiento multi-paso: no disponible.

## Casos de uso

- **Inferencia local en GPU de consumo**: con la cuantización Q4_K_M (8,00 GB) y un ajuste `-ncmoe` que descarga capas MoE a RAM, el modelo puede ejecutarse en GPUs de 8 GB de VRAM con llama.cpp. El ejemplo documentado del autor usa Q6_K_XL con `-ncmoe 44` para encajar en 8 GB.
- **Asistentes conversacionales en inglés y alemán**: el modelo está orientado a generación de texto conversacional y cubre ambos idiomas, lo que lo hace adecuado para chatbots en entornos bilingües de habla inglesa y alemana.
- **Despliegue en servidores sin pila CUDA compleja**: al distribuirse en GGUF probado con llama.cpp b13267, se integra en pipelines basados en CPU/GPU mixtos mediante llama-server o herramientas como Ollama y llama.cpp.
- **Investigación sobre abliteración y alineamiento**: la variante documenta explícitamente los tensores editados (`attn_output` y `ffn_down_shexp` en capas 24-45), lo que permite comparar su comportamiento frente al modelo base en estudios de eliminación de rechazos.
- **Aplicaciones de generación de texto con presupuesto de cómputo acotado**: el control `--reasoning-budget` permite desactivar el modo razonamiento para respuestas más rápidas o activarlo para tareas que requieren pasos intermedios.
- **Prototipado de agentes conversacionales**: la etiqueta `conversational` y la compatibilidad con endpoints permiten integrarlo en prototipos multi-turno, aunque no se documenta tool calling nativo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El autor remite a un archivo `EVALUATION.md` en el repositorio del modelo con tablas de evaluación, condiciones y registros, pero los valores concretos no están incluidos en la información proporcionada.

## Requisitos de hardware

- **VRAM estimada para inferencia**:
  - BF16 (23,89 GB): no cabe en GPU de consumo; requiere GPUs de datacenter o descarga de capas a RAM.
  - Q8_0 (12,73 GB): requiere alrededor de 12-13 GB de VRAM si se carga completa en GPU.
  - Q6_K_XL (10,86 GB): el ejemplo documentado usa `-ncmoe 44` para encajar en 8 GB de VRAM descargando capas MoE a RAM del sistema.
  - Q4_K_M (8,00 GB): aproximadamente 8 GB de VRAM si se carga completa en GPU, o menos con `-ncmoe`.
- **GPU recomendadas**: no disponibles en la información del autor. Por tamaño, Q4_K_M y Q6_K_XL con `-ncmoe` son compatibles con GPUs de 8 GB en adelante; BF16 y Q8_0 requieren GPUs de gama alta o datacenter.
- **Compatibilidad con GPU de consumo**: apto en GPUs de 8 GB o más con cuantizaciones Q4_K_M y Q6_K_XL ajustando `-ncmoe`.
- **Opciones de despliegue**: llama.cpp (versión probada b13267), compatible con runtimes que consumen GGUF como Ollama o llama-server. Compatible con endpoints (etiqueta `endpoints_compatible`).
- **Latencia y throughput**: no disponibles. El autor no publica mediciones de velocidad.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo ni de especificaciones completas de alternativas comparables en la información proporcionada.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Bienenelfe-Mini-Abliterated-GGUF | ~11,92 B (MoE) | no disponible | Apache-2.0 | GGUF | Variante abliterada, 4 cuantizaciones |
| Aleph-Alpha/Bienenelfe-Mini | ~11,92 B (MoE) | no disponible | no disponible en esta ficha | no disponible en esta ficha | Modelo base sin abliterar |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | No identificadas en la información disponible |

## Limitaciones y advertencias

- La edición abliterada elimina mecanismos de rechazo en 44 tensores de las capas 24-45; puede aumentar la probabilidad de respuestas no filtradas o inapropiadas y afectar a la alineación del modelo base.
- El efecto exacto de la edición no está cuantificado: el autor no registra el peso aplicado ni métricas de degradación en tareas estándar.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no hay evaluación publicada en la información disponible que lo cuantifique.
- Soporte idiomático limitado a inglés y alemán según las etiquetas; no se documenta rendimiento en otros idiomas.
- No se documenta tool calling, function calling, agentes ni capacidades multimodales; la etiqueta `conversational` sugiere uso principal en chat.
- Longitud de contexto no disponible; no debe asumirse un contexto largo sin verificar el modelo base.
- Los tamaños de archivo indicados en decimal GB no equivalen a requisitos de VRAM o RAM; hay que añadir overhead del runtime y, si se usa `-ncmoe`, RAM del sistema para las capas descargadas.
- Licencia Apache-2.0 permite uso comercial y modificación, con las obligaciones estándar de atribución y avisos; verificar la licencia del modelo base en su repositorio original por si impone condiciones adicionales.
- La información sobre el modelo base (contexto, datos de entrenamiento, benchmarks) no está incluida en esta ficha; conviene consultar Aleph-Alpha/Bienenelfe-Mini.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/onemunanoyo/Bienenelfe-Mini-Abliterated-GGUF
- Modelo base: https://huggingface.co/Aleph-Alpha/Bienenelfe-Mini
- Variante BF16: https://huggingface.co/onemunanoyo/Bienenelfe-Mini-Abliterated-GGUF/blob/main/Bienenelfe-Mini-Abliterated-BF16.gguf
- Variante Q8_0: https://huggingface.co/onemunanoyo/Bienenelfe-Mini-Abliterated-GGUF/blob/main/Bienenelfe-Mini-Abliterated-Q8_0.gguf
- Variante Q6_K_XL: https://huggingface.co/onemunanoyo/Bienenelfe-Mini-Abliterated-GGUF/blob/main/Bienenelfe-Mini-Abliterated-Q6_K_XL.gguf
- Variante Q4_K_M: https://huggingface.co/onemunanoyo/Bienenelfe-Mini-Abliterated-GGUF/blob/main/Bienenelfe-Mini-Abliterated-Q4_K_M.gguf
- Checksums SHA-256: https://huggingface.co/onemunanoyo/Bienenelfe-Mini-Abliterated-GGUF/blob/main/SHA256SUMS
- Manifiesto completo: https://huggingface.co/onemunanoyo/Bienenelfe-Mini-Abliterated-GGUF/blob/main/MANIFEST.json
- Evaluación: https://huggingface.co/onemunanoyo/Bienenelfe-Mini-Abliterated-GGUF/blob/main/EVALUATION.md
- Guía de uso: https://huggingface.co/onemunanoyo/Bienenelfe-Mini-Abliterated-GGUF/blob/main/USAGE.md
- Página de apoyo del autor: https://ko-fi.com/onemunanoyo
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
