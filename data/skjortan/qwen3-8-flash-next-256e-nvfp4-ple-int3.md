# skjortan/Qwen3.8-Flash-Next-256E-NVFP4-PLE-INT3

## Resumen

Qwen3.8-Flash-Next-256E-NVFP4-PLE-INT3 es una variante cuantizada y podada de un modelo de lenguaje de tipo Mixture of Experts (MoE) de la familia Qwen3.8, publicada por el usuario skjortan en Hugging Face. El modelo parte de codelight-ai/Qwen3.8-Flash-Next-NVFP4-PLE-INT3 y aplica una poda de expertos hasta dejar 256 (de ahí el sufijo 256E), junto con cuantización NVFP4 para los pesos de los expertos y una representación INT3 para los embeddings posicionales (PLE). El resultado es un checkpoint de aproximadamente 56.150 millones de parámetros totales con un tamaño de repositorio de 185,6 GB.

El modelo está pensado para generación de texto y conversación, y hereda la arquitectura experimental `qwen4_exp` del modelo base. Su relevancia radica en el interés técnico de combinar varias técnicas de compresión agresivas (poda de expertos, cuantización FP4 y embeddings de baja precisión) sobre un MoE grande, algo que resulta útil para estudiar el equilibrio entre reducción de memoria, velocidad de inferencia y degradación de calidad en hardware moderno con soporte para formatos de 4 bits.

La información pública disponible es muy limitada: no hay model card detallada en los datos proporcionados, no se especifican idiomas soportados ni se han publicado resultados de benchmarks. El acceso es restringido (gated), por lo que es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos. La licencia declarada es qwen-community-license-1.0, con implicaciones que conviene revisar antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), familia Qwen3.8, arquitectura experimental `qwen4_exp` |
| Parametros totales | 56.151.779.219 (≈56,15 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (expertos), INT3 (embeddings posicionales PLE), etiqueta 8-bit / modelopt; safetensors |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-license-1.0 (etiquetada como `license:other`) |
| Formato de pesos | safetensors (repo de 185,6 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer de tipo Mixture of Experts con 256 expertos tras la poda (sufijo 256E). La arquitectura declarada en las etiquetas es `qwen4_exp`, lo que sugiere una variante experimental dentro de la línea Qwen. La característica técnica más destacable es la combinación de tres estrategias de compresión: poda de expertos (expert-pruning), cuantización NVFP4 para los pesos de los expertos y cuantización INT3 para los embeddings posicionales (PLE). El checkpoint se generó con herramientas de NVIDIA ModelOpt, según la etiqueta `modelopt`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF, DPO u otro tipo de ajuste por preferencias en el modelo base. Tampoco se detalla el proceso exacto de poda (criterio de selección de expertos, porcentaje eliminado) ni el impacto medido en calidad. El modelo base es codelight-ai/Qwen3.8-Flash-Next-NVFP4-PLE-INT3, del que este checkpoint hereda la configuración y sobre el que aplica la reducción a 256 expertos.

## Capacidades

- Generación de texto y conversación multi-turno, según el pipeline declarado (`text-generation`, `conversational`).
- Razonamiento y generación de código: capacidades heredadas de la familia Qwen3.8, aunque no se documentan resultados específicos para esta variante.
- Soporte de tool calling / function calling: no confirmado en la información disponible; probable por herencia del modelo base, pero no verificable.
- Capacidades de agente y razonamiento multi-paso: no documentadas para esta variante.
- Capacidades multilingües: no disponibles; no se especifica la lista de idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- Inferencia eficiente en memoria gracias a la cuantización NVFP4 e INT3, orientada a hardware con soporte de FP4.

## Casos de uso

- Investigación sobre compresión de MoE: el modelo sirve como banco de pruebas para medir la degradación de calidad al podar expertos y cuantizar a NVFP4/INT3, comparando contra el checkpoint base sin podar.
- Despliegue en hardware con soporte FP4: instituciones con GPUs Blackwell o similares pueden evaluar el throughput de un MoE de 56B en formato de 4 bits frente a alternativas en FP8 o BF16.
- Generación de texto conversacional en entornos controlados: adecuado para prototipos de asistentes donde el acceso es restringido y se requiere validar la calidad antes de un despliegue mayor.
- Evaluación comparativa de pipelines de cuantización: útil para equipos que usan ModelOpt y quieren contrastar recetas de cuantización sobre un mismo modelo base.
- Experimentación académica con modelos gated: al requerir aceptación de condiciones, encaja en laboratorios que necesitan trazabilidad de licencia y acceso.
- Pruebas de integración con frameworks de inferencia que soportan safetensors y cuantización de 4 bits (por ejemplo, vLLM con soporte NVFP4, si está disponible), para medir latencia y consumo de VRAM reales.
- Fine-tuning ligero o evaluación de adaptadores sobre un MoE podado, siempre que la licencia lo permita y se disponga del hardware adecuado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 56,15 mil millones de parámetros en NVFP4 (≈4 bits) más los embeddings PLE en INT3, el peso teórico ronda los 28-30 GB, a lo que hay que sumar overhead de activaciones y caché KV; el repo completo ocupa 185,6 GB, lo que sugiere que no todos los tensores están en 4 bits o que se incluyen múltiples artefactos.
- GPU recomendadas: hardware con soporte nativo de FP4 (familia NVIDIA Blackwell, como B200 o RTX 50xx) para aprovechar NVFP4; GPUs con 48-80 GB (A100 80GB, H100, L40S) podrían ejecutar el modelo si el framework descomprime o emula FP4, con penalización de rendimiento.
- ¿Cabe en GPU de consumo? Potencialmente en GPUs de 24-32 GB solo si el runtime soporta NVFP4 de forma nativa y el overhead es bajo; en la práctica, un MoE de 56B suele requerir más memoria que la disponible en consumer, por lo que no es un objetivo realista sin cuantizaciones adicionales.
- Opciones de despliegue: vLLM (si soporta NVFP4 y la arquitectura `qwen4_exp`), TensorRT-LLM con ModelOpt, y potencialmente llama.cpp/Ollama solo si existe conversión a GGUF (no indicada). TGI no documentado para este formato.
- Latencia y throughput: no disponibles; dependen críticamente del soporte hardware de FP4 y del número de expertos activos por token, que no se especifica.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Acceso |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-256E-NVFP4-PLE-INT3 (este) | 56,15B totales | no disponible | NVFP4 + INT3 | qwen-community-license-1.0 | Gated |
| codelight-ai/Qwen3.8-Flash-Next-NVFP4-PLE-INT3 (base) | no disponible | no disponible | NVFP4 + INT3 | no disponible | no disponible |
| Modelos Qwen3.8 estándar (sin podar) | no disponible | no disponible | BF16/FP8 | qwen-community-license-1.0 | Público/gated según variante |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas. La comparación se limita a parámetros, formato y licencia.

## Limitaciones y advertencias

- La poda de expertos y la cuantización agresiva (NVFP4, INT3) pueden degradar la calidad respecto al modelo base; no se han publicado evaluaciones que cuantifiquen esa pérdida.
- No hay información sobre sesgos conocidos ni sobre la composición del dataset de entrenamiento.
- Riesgo de alucinación inherente a los modelos generativos; sin benchmarks ni model card detallada, no es posible acotarlo.
- Idiomas soportados no especificados: no se puede garantizar un rendimiento adecuado en castellano u otras lenguas distintas del inglés.
- Licencia qwen-community-license-1.0 (etiquetada como `license:other`): es imprescindible revisar los términos antes de cualquier uso comercial; puede incluir restricciones de uso, atribución o límites de despliegue.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que añade fricción para automatizaciones y CI/CD.
- El modelo se marca como experimental (`qwen4_exp`), por lo que la estabilidad de la arquitectura y el soporte en frameworks de inferencia no están garantizados.
- El tamaño del repositorio (185,6 GB) implica requisitos de almacenamiento y ancho de banda considerables para la descarga.
- Sin datos de contexto máximo, no se puede garantizar el comportamiento en conversaciones o documentos largos.

## Enlaces

- Hugging Face: https://huggingface.co/skjortan/Qwen3.8-Flash-Next-256E-NVFP4-PLE-INT3
- Modelo base: https://huggingface.co/codelight-ai/Qwen3.8-Flash-Next-NVFP4-PLE-INT3
- No se han encontrado papers, blogs, repositorios o demos adicionales en la información proporcionada.
