# parallaxlabs/parallax-2.6-plus-1221

## Resumen

Parallax 2.6 Plus (checkpoint 1221) es un modelo de lenguaje multimodal de tipo Mixture-of-Experts (MoE) desarrollado por Parallax Labs (`parallaxlabs`), construido sobre el modelo base `tvall43/Qwen3.6-14B-A3B-FableVibes`, que a su vez deriva de un `Qwen3.6-35B-A3B-heretic` podado mediante REAP. El modelo cuenta con aproximadamente 13.800 millones de parámetros totales y unos 3.000 millones activos por token, lo que permite una inferencia eficiente en hardware de consumo sin renunciar a una ventana de contexto de hasta 256.000 tokens.

La arquitectura declarada es `qwen3_5_moe_text`, con soporte de Gated DeltaNet, y el pipeline asignado es `image-text-to-text`, lo que indica capacidad de procesamiento conjunto de imagen y texto. El repositorio incluye pesos en safetensors (bfloat16) y múltiples cuantizaciones GGUF generadas con `llama.cpp` con la opción `--no-mtp`.

Es relevante destacar que este repositorio aloja un checkpoint intermedio de la fase SFT 1 (`checkpoint-375`), sin post-entrenamiento final, por lo que el propio autor advierte de posibles asperezas en formato, alineación de seguridad y consistencia del razonamiento en comparación con la versión final. La licencia es Apache 2.0 y el idioma declarado es únicamente inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen3_5_moe_text`, MoE disperso con Gated DeltaNet |
| Parametros totales | ~13,8B (13.759.378.048 segun metadatos del Hub) |
| Parametros activos | ~3B por token |
| Longitud de contexto | Hasta 256K tokens |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M, Q2_K (GGUF) y bfloat16 en safetensors |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16 fusionado) y GGUF |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de tipo transformer con Mixture-of-Experts disperso identificada como `qwen3_5_moe_text`, combinada con Gated DeltaNet, un mecanismo de atención lineal con estado recurrente que busca reducir el coste computacional frente a la atención cuadrática completa en contextos largos. Con ~14B parámetros totales y ~3B activos por token, el modelo activa solo una fracción de sus expertos en cada paso de generación, lo que reduce el coste de inferencia manteniendo la capacidad representacional de un modelo denso de mayor tamaño.

El modelo deriva de `tvall43/Qwen3.6-14B-A3B-FableVibes`, que a su vez procede de un `Qwen3.6-35B-A3B-heretic` podado con REAP (una técnica de eliminación de expertos orientada a reducir el número de parámetros preservando el rendimiento). El checkpoint publicado corresponde a `checkpoint-375` de la primera etapa de SFT (SFT Stage 1) y no ha recibido post-entrenamiento final. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El modelo base emplea el formato nativo de razonamiento de Qwen, emitiendo razonamiento paso a paso dentro de bloques XML antes de la respuesta final (etiquetas think).

## Capacidades

- Generación de texto en inglés con razonamiento paso a paso mediante bloques de pensamiento (etiquetas think), a menudo mapeados a `reasoning_content` en APIs compatibles.
- Procesamiento multimodal imagen-texto (`image-text-to-text`), con capacidad de etiquetado y comprensión de imágenes junto con texto.
- Razonamiento multi-paso estructurado, con presupuestos de generación que en prompts complejos consumen cientos o miles de tokens de pensamiento antes de la respuesta final.
- Eficiencia de inferencia propia de un MoE con ~3B parámetros activos por token.
- Ventana de contexto de hasta 256K tokens, adecuada para documentos largos y conversaciones extensas.
- Compatibilidad con `llama.cpp`, Ollama, LM Studio y `transformers`.
- No se documenta en la información disponible soporte explícito de tool calling, function calling ni orquestación de agentes.

## Casos de uso

- Razonamiento sobre documentos largos: con hasta 256K tokens de contexto, el modelo puede procesar informes extensos, contratos o bases de código completas en una sola pasada y emitir un análisis estructurado con razonamiento previo.
- Análisis y etiquetado de imágenes: el pipeline `image-text-to-text` permite generar descripciones, etiquetas o respuestas sobre imágenes combinadas con instrucciones textuales, útil en pipelines de catalogación o accesibilidad.
- Asistente de razonamiento en local: al activar solo ~3B parámetros por token, el modelo puede ejecutarse en GPU de consumo mediante GGUF Q4_K_M o Q5_K_M, lo que lo hace apto para entornos de desarrollo sin infraestructura en la nube.
- Prototipado de aplicaciones conversacionales: su compatibilidad con Ollama y LM Studio facilita integrarlo en prototipos de chat multi-turno antes de migrar a un modelo post-entrenado.
- Evaluación de checkpoints intermedios: investigadores pueden usar este checkpoint para estudiar la evolución del razonamiento y el formato durante el SFT, comparándolo con la versión final.
- Generación de explicaciones paso a paso: para tareas educativas o de depuración, el formato de razonamiento explícito permite inspeccionar la cadena de pensamiento antes de la respuesta.
- Procesamiento de texto en inglés a escala: tareas de resumen, clasificación o extracción sobre corpus en inglés con requisitos de memoria moderados gracias a las cuantizaciones GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en BF16, los ~13,8B parámetros ocupan aproximadamente 27-28 GB de VRAM; en Q8_0, en torno a 14-15 GB; en Q5_K_M, aproximadamente 9-10 GB; en Q4_K_M, alrededor de 8 GB; en Q3_K_M, unos 6-7 GB; en Q2_K, en torno a 5 GB. Estas cifras son estimaciones basadas en el tamaño del modelo y no en mediciones publicadas.
- GPU recomendadas: para BF16, GPU de datacenter como A100 40GB/80GB o H100; para cuantizaciones Q5_K_M o superiores, GPU de consumo de gama alta como RTX 4090 (24 GB) o RTX 3090 (24 GB).
- Cabe en GPU de consumo: sí, en cuantizaciones Q4_K_M o inferiores en GPU con 8-12 GB de VRAM; con Q5_K_M o Q6_K se recomienda al menos 12-16 GB.
- Opciones de despliegue: `llama.cpp` (incluido `llama-cli` con `-ngl 99`), Ollama, LM Studio y `transformers`. No se menciona soporte explícito de vLLM o TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Parallax 2.6 Plus 1221 | ~13,8B | ~3B | 256K | Apache 2.0 | Hugging Face (safetensors + GGUF) |
| Qwen3.6-14B-A3B-FableVibes (base) | ~14B | ~3B | no disponible | no disponible | Hugging Face |
| Qwen3.6-35B-A3B-heretic (origen) | ~35B | ~3B | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint intermedio sin post-entrenamiento: el autor advierte de asperezas en formato, alineación de seguridad y consistencia del razonamiento frente a la versión final.
- Idiomas: solo se declara inglés; no hay garantía de rendimiento en castellano u otros idiomas.
- Riesgo de alucinación: no se documentan evaluaciones de fiabilidad factual; al ser un checkpoint intermedio, el riesgo puede ser mayor que en modelos post-entrenados.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero al derivar de un modelo base cuyas condiciones no se detallan, conviene verificar la cadena de licencias del modelo original.
- Cuantizaciones bajas: Q2_K y Q3_K_M pueden degradar el razonamiento multi-paso; se recomienda Q5_K_M o superior para tareas de razonamiento.
- Presupuesto de generación: el modo de razonamiento consume cientos o miles de tokens antes de la respuesta, lo que incrementa latencia y coste si no se ajusta `max_tokens`.
- Soporte de tool calling y agentes no documentado; no asumir su disponibilidad en producción.

## Enlaces

- Hugging Face: https://huggingface.co/parallaxlabs/parallax-2.6-plus-1221
- Modelo base: https://huggingface.co/tvall43/Qwen3.6-14B-A3B-FableVibes
- Sitio del desarrollador: `labs.parallaxstudios.xyz` (mencionado en la model card)
