# vwdubb/Muse-Glimmer-1.5-30B-Spellbreak-NVFP4-Basalt

## Resumen

Muse-Glimmer-1.5-30B-Spellbreak-NVFP4-Basalt es un empaquetado en formato `.basalt` del modelo Muse-Glimmer-1.5-30B en su variante "uncensored" de spellbreak, cuantizada en NVFP4 y distribuida por el usuario vwdubb. El paquete se construye con el conversor oficial `jesdga95/basalt` (motor v0.10.0, arquitectura `museglimmer`) a partir de dos referencias: el checkpoint NVFP4 de Meta (`meta-models/Muse-Glimmer-1.5-30B-NVFP4`) y el merge LoRA de spellbreak sobre la versión BF16 de 30B. El resultado es un único archivo de 19,3 GB con secciones de tokenizer, GGUF (17,95 GiB) y metadatos.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: cuantización NVFP4 (formato de 4 bits de NVIDIA), un adaptador LoRA "uncensored" fusionado directamente sobre los tensores cuantizados (208 proyecciones de auto-atención q/k/v/o en 52 capas, con r=32 y alpha=32), y decodificación especulativa mediante el drafter DFlash 2 de Meta. El modelo es denso (no MoE), multimodal (texto, imagen y vídeo) y declara una ventana de contexto de hasta 1.048.576 tokens.

El paquete está pensado para servirse con el motor Basalt (`basalt serve`), no con los runners habituales de Hugging Face, lo que condiciona fuertemente su despliegue. La licencia declarada es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (`museglimmer`), con torre de visión; 52 capas según el merge LoRA documentado |
| Parametros totales | 30B (según el nombre del modelo; no se detalla el desglose exacto) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Hasta 1.048.576 tokens (según la model card) |
| Tipos de cuantizacion | NVFP4 (4 bits, NVIDIA Model Optimizer); KV cache en int8 (recomendado), fp8 o nvfp4 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` (pack propietario del motor Basalt; contiene sección GGUF interna de 17,95 GiB) |

## Arquitectura y entrenamiento

El modelo subyacente es Muse-Glimmer-1.5-30B de Meta, un transformer denso con torre de visión que permite entrada de texto, imagen y vídeo. La variante aquí distribuida parte de la release NVFP4 de Meta (cuantizada con NVIDIA Model Optimizer) y le aplica el adaptador LoRA "uncensored" de spellbreak, que afecta a 208 proyecciones de auto-atención (q, k, v y o) repartidas en 52 capas. El adaptador tiene rango 32, `lora_alpha=32` y escalado `alpha/r = 1.0`; la fusión se realiza calculando `delta = lora_B @ lora_A`, sumando `W' = W + delta` y recodificando sobre la rejilla NVFP4 original. Según la model card, solo cambian los bytes empaquetados de esos 208 tensores; el resto de tensores, escalas, configuración y la torre de visión son idénticos byte a byte a la release de Meta.

La verificación del conversor (`convert.py --verify`) reporta que todas las secciones SHA-256 coinciden y que 2.931 tensores de la release son byte-idénticos en el pack. La magnitud del delta LoRA es coherente con las estadísticas documentadas por spellbreak (delta relativo medio ≈ 0,015). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; tampoco se detalla el método de cuantización NVFP4 más allá de la referencia a NVIDIA Model Optimizer.

Como innovación técnica destacable, el paquete incluye el drafter DFlash 2 de Meta para decodificación especulativa, activado por defecto con `--spec 16` (el modelo objetivo verifica cada borrador). También se documentan niveles de esfuerzo de razonamiento (`low`, `medium`, `high`, `xhigh`) y parámetros de muestreo recomendados (temperatura 1.0, top_p 0.95, top_k 64).

## Capacidades

- Generación de texto y razonamiento con niveles de esfuerzo configurables (`low`, `medium`, `high`, `xhigh`).
- Entrada multimodal: texto, imagen y vídeo mediante `--vision dynamic`.
- Decodificación especulativa integrada con el drafter DFlash 2 (hasta 16 tokens de borrador por paso, verificados por el modelo objetivo).
- Ventana de contexto muy larga, hasta 1.048.576 tokens.
- Cuantización NVFP4 con opciones de KV cache en int8, fp8 o nvfp4.
- Variante "uncensored": el adaptador LoRA de spellbreak modifica las proyecciones de atención para reducir los rechazos del modelo base.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (los idiomas no están declarados).

## Casos de uso

- Análisis de documentos largos: con hasta 1.048.576 tokens de contexto, el modelo puede procesar libros completos, expedientes o bases de código extensas en una sola pasada, evitando estrategias de troceado y recuperación.
- Procesamiento de vídeo e imagen: la torre de visión con `--vision dynamic` permite describir, resumir o extraer información de fotogramas y vídeos, útil en pipelines de moderación de contenido o catalogación de archivos multimedia.
- Asistentes de razonamiento con esfuerzo ajustable: los niveles `low`/`medium`/`high`/`xhigh` permiten equilibrar latencia y profundidad según la tarea, por ejemplo usando `low` en clasificación rápida y `xhigh` en problemas matemáticos o de planificación.
- Generación de texto sin filtros editoriales: la variante uncensored está orientada a casos donde el modelo base rechaza contenido legítimo (ficción, investigación de seguridad, análisis de discurso), aunque requiere revisión humana por los riesgos asociados.
- Servicio de inferencia de alto rendimiento en GPU NVIDIA: la cuantización NVFP4 reduce el footprint a 19,3 GB, lo que permite servir el modelo en una sola tarjeta de gama alta con decodificación especulativa activada para mejorar el throughput.
- Evaluación comparativa de cuantizaciones: el pack incluye metadatos y verificación de hashes que lo hacen adecuado para estudios de reproducibilidad sobre el impacto de NVFP4 y de la fusión LoRA en la calidad del modelo.
- Investigación sobre decodificación especulativa: la integración del drafter DFlash 2 permite medir ganancias de velocidad frente a decodificación autoregresiva estándar en un modelo de 30B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo pesa 19,3 GB (sección GGUF de 17,95 GiB), por lo que se necesita al menos ~20 GB de VRAM para los pesos, más la KV cache. Con contexto de 1.048.576 tokens la KV cache puede crecer considerablemente; se recomienda int8 para reducirla.
- GPU recomendadas: no se especifican modelos concretos en la información disponible. Por el formato NVFP4 y el tamaño, se requiere una GPU NVIDIA con soporte para NVFP4 (generación Blackwell o posterior según la documentación de NVIDIA Model Optimizer).
- ¿Cabe en consumer GPU?: no disponible. El tamaño de 19,3 GB es compatible con tarjetas de 24 GB o más, pero el requisito de NVFP4 limita las opciones.
- Opciones de despliegue: motor Basalt ≥ 0.10.0 (`basalt serve --model Muse-Glimmer-1.5-30B-Spellbreak-NVFP4.basalt`). Modelo denso: una sola tarjeta o `--gpu-mode split`; no hay modo peer. Decodificación especulativa activada por defecto (`--spec 16`, desactivable con `--spec 0`). No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Spellbreak-NVFP4-Basalt (este) | 30B denso | 1.048.576 | NVFP4 | Apache-2.0 | Pack `.basalt`, motor Basalt |
| meta-models/Muse-Glimmer-1.5-30B-NVFP4 | 30B denso | No disponible en esta ficha | NVFP4 | Apache-2.0 (según el pack) | Hugging Face, formato NVFP4 de Meta |
| spellbreak/Muse-Glimmer-1.5-30B-uncensored | 30B denso | No disponible en esta ficha | BF16 (merge LoRA) | Apache-2.0 (según el pack) | Hugging Face |
| Muse-Glimmer-1.5-30B (BF16 original de Meta) | 30B denso | No disponible en esta ficha | BF16 | Apache-2.0 (según el pack) | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La variante "uncensored" reduce los rechazos del modelo base; esto implica un mayor riesgo de generar contenido sensible o inapropiado y exige controles adicionales en producción.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad o benchmarks que permitan cuantificarlo.
- Idiomas soportados no declarados: no se puede garantizar el rendimiento multilingüe.
- La cuantización NVFP4 y la fusión del LoRA sobre tensores cuantizados pueden introducir degradaciones de calidad no medidas en la información disponible.
- El formato `.basalt` es propietario del motor Basalt; no es directamente compatible con los runners estándar (vLLM, llama.cpp, Ollama, TGI) salvo conversión no documentada.
- El contexto de 1.048.576 tokens requiere una KV cache muy grande; sin cuantización int8/fp8/nvfp4 el consumo de memoria puede ser prohibitivo.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el pack incluye `USAGE_POLICY.md` del repositorio de spellbreak cuyas condiciones no se detallan en la información disponible.
- El autor declara no estar afiliado a spellbreak, Meta ni a los autores de Basalt; la procedencia y verificación dependen de la documentación del pack.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que impide valorar su adopción o validación por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/vwdubb/Muse-Glimmer-1.5-30B-Spellbreak-NVFP4-Basalt
- Modelo base (spellbreak): https://huggingface.co/spellbreak/Muse-Glimmer-1.5-30B-uncensored
- Modelo base NVFP4 (Meta): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Drafter DFlash 2: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant
- Conversor Basalt: https://github.com/jesdga95/basalt
