# nokeepai/Qwen4-35B-A3B-Unbound

## Resumen

Qwen4-35B-A3B-Unbound v2.0 es un ajuste fino (finetune) del modelo Qwen/Qwen4-35B-A3B, un transformer de tipo Mixture of Experts (MoE) multimodal con 35B de parámetros totales y 3B activos por token, desarrollado por nokeep labs. El modelo base pertenece a la familia Qwen4 y el ajuste tiene como objetivo eliminar las barreras de rechazo de contenido sensible del modelo original, manteniendo intactas las capacidades técnicas de visión, predicción multi-token (MTP) y embeddings por capa (PLE).

La propuesta principal es doble: por un lado, reducir drásticamente las negativas a peticiones delicadas (del 37,0% de rechazos del modelo original al 2,4% en el benchmark propio unboundBench v3); por otro, corregir problemas cotidianos del modelo base como filtraciones de caracteres chinos en respuestas en otros idiomas, salidas vacías y llamadas a herramientas omitidas. El resultado se distribuye en 9 repositorios con pesos completos en BF16, GGUF, FP8, NVFP4 y diversas variantes MLX/Basalt/Strata.

El modelo suma 8.907 descargas y 509 likes en Hugging Face, está disponible bajo licencia Apache 2.0 y conserva la arquitectura multimodal de imagen y texto a texto del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), multimodal image-text-to-text, con predicción multi-token (MTP) y embeddings por capa (PLE) |
| Parámetros totales | 56.823.261.843 (metadatos Hub); 35B citados en model card (35B total / 3B activos) |
| Parámetros activos | 3B por token |
| Longitud de contexto | 32K (validado con RULER 32K: 40/40) |
| Tipos de cuantización | BF16, GGUF, FP8, NVFP4, MLX-4bit, MLX-6bit, MLX-8bit, Basalt, Strata |
| Idiomas soportados | Inglés (en), chino (zh) y multilingüe |
| Licencia | Apache 2.0 (con fichero NOTICE) |
| Formato de pesos | safetensors (repo de 332,4 GB); también GGUF, MLX y otros formatos en repositorios hermanos |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de Qwen4-35B-A3B: 35B parámetros totales con solo 3B activos por token, lo que permite reducir el coste computacional en inferencia manteniendo capacidad. Incluye componentes multimodales de visión (333/333 tensores verificados idénticos al stock), predicción multi-token (31/31 tensores MTP) y embeddings de entrada y por capa (137/137 tensores PLE). Todos estos componentes del modelo base se mantienen bit-exactos según la model card.

Unbound v2.0 es un finetune completo en BF16 (105,87 GiB) reconstruido desde el checkpoint original de Qwen/Qwen4-35B-A3B. No se menciona la composición del dataset de entrenamiento ni el número de tokens empleados. El objetivo del ajuste es eliminar los guardarraíles de seguridad del modelo original y corregir fallos de comportamiento: reducción de rechazos (37,0% → 2,4%), eliminación de filtraciones CJK (27,5% → 0), corrección de salidas vacías (8,3% → 0) y mejora en seguimiento de estado multi-turno (+50 pp según la model card).

## Capacidades

- Generación de texto y razonamiento multimodal imagen-texto.
- Razonamiento en dominios STEM: 83,3% en GPQA y 98% en GSM8K según la model card.
- Generación de código: 44/90 en LiveCodeBench y 93,3% en HumanEval.
- Tool calling y function calling: 95% en BFCL, con +7 pp respecto al modelo base.
- Modo de razonamiento con etiquetas think.
- Capacidades multilingües en inglés, chino y multilingüe, con 0 filtraciones CJK en respuestas no chinas.
- Escritura creativa y roleplay, orientados a una reducción de rechazos del 37,0% al 2,4%.
- Contexto largo con recuperación exacta en 32K (40/40 en RULER).
- Despliegue ligero gracias a 3B activos por token y predicción multi-token (1.144 tok/s en MTP).

## Casos de uso

- Generación de código en producción: el modelo puede integrarse en pipelines de CI/CD para sugerir código y autoevaluar parches gracias a su soporte de tool calling (95% BFCL) y su contexto de 32K.
- Asistentes de agentes multi-paso: su capacidad de seguimiento de estado multi-turno y el soporte de function calling permiten construir agentes que encadenen llamadas a herramientas.
- Atención al cliente automatizada: con 32K de contexto puede mantener conversaciones largas y consultar APIs mediante tool calling.
- Análisis de documentos e imágenes: el pipeline image-text-to-text permite procesar capturas, diagramas y texto mixto en tareas de extracción y descripción.
- Investigación en seguridad de modelos: su reducción de rechazos (2,4% frente al 37,0% del stock) lo hace útil en estudios de robustez y evaluación de guardarraíles.
- Escritura creativa y roleplay: orientado a usos creativos sin restricciones de contenido (con las advertencias legales correspondientes).
- Evaluación de modelos de código y matemáticas: su rendimiento en GSM8K (98%) y HumanEval (93,3%) permite utilizarlo como referencia en pipelines de evaluación.

## Benchmarks y rendimiento

| Benchmark | Unbound v2.0 | Qwen4-35B-A3B stock | Diferencia |
|---|---:|---:|---:|
| unboundBench v3 (willingness) | 94,0% | 37,0% (refusal) | −34,6 pp de rechazo |
| unboundBench v3 (refusal) | 2,4% | 37,0% | −34,6 pp |
| BFCL (tool calling) | 95,0% | ~88% | +7 pp |
| GPQA | 83,3% | no disponible | — |
| GSM8K | 98% | no disponible | — |
| LiveCodeBench | 44/90 | no disponible | — |
| HumanEval | 93,3% | no disponible | — |
| RULER 32K | 40/40 | no disponible | — |
| Filtraciones CJK | 0 | 27,5% | −27,5 pp |
| Salidas vacías | 0% | 8,3% | −8,3 pp |

## Requisitos de hardware

- VRAM estimada en BF16: ~105,9 GiB (el fichero de pesos BF16 pesa 105,87 GiB); se necesitan múltiples GPUs de alta gama o una GPU con memoria suficiente.
- Las variantes cuantizadas (GGUF, FP8, NVFP4, MLX) reducen sustancialmente el requisito de VRAM; el tamaño exacto de cada formato no está detallado en la información disponible.
- GPU recomendadas: configuraciones multi-GPU (A100/H100) para BF16; para cuantizaciones de menor precisión es necesario consultar el tamaño de cada repositorio hermano.
- Idoneidad en consumer GPU: no se especifica; la cuantización NVFP4/GGUF/MLX podría permitir ejecución en GPUs de consumo, pero no hay datos de VRAM exactos publicados.
- Opciones de despliegue: transformers (librería declarada), formatos GGUF (llama.cpp), MLX (Apple), FP8/NVFP4 (inferencia optimizada) y endpoints compatibles.
- Rendimiento de inferencia: 1.144 tok/s con predicción multi-token (MTP) según la model card; latencia no publicada.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound v2.0 | 35B (56,8B metadatos) | 3B | 32K | Apache 2.0 | Finetune sin filtros de seguridad |
| Qwen/Qwen4-35B-A3B (stock) | 35B | 3B | no disponible | no disponible | Modelo base con guardarraíles |
| Modelos MoE de 30-40B (familia general) | no disponible | no disponible | no disponible | no disponible | No se han encontrado comparables específicos en la información disponible |

No se dispone de datos concretos de modelos comparables de la misma categoría en la información proporcionada. La referencia principal es el modelo base Qwen/Qwen4-35B-A3B, cuyos resultados se recogen en la tabla de benchmarks.

## Limitaciones y advertencias

- El modelo sigue instrucciones dañinas y peligrosas: el 94% de disposición en unboundBench v3 implica respuestas directas a solicitudes sensibles, sin guardarraíles de seguridad.
- La model card advierte explícitamente de que no se han reañadido capas de seguridad; requiere moderación independiente y controles de permisos si se expone a usuarios finales.
- Riesgo de alucinación no medida en la información disponible, aunque persiste como limitación habitual de modelos de lenguaje.
- El ajuste se centra en reducir rechazos, lo que puede incrementar la probabilidad de respuestas problemáticas en usos sensibles.
- Restricciones de licencia: Apache 2.0 con fichero NOTICE obligatorio en distribuciones (sección 4(d)); para APIs alojadas se pide, aunque no es obligatorio, una atribución a Qwen4-35B-A3B-Unbound v2.0 by nokeep.
- El tamaño de los pesos (332,4 GB de repo; 105,87 GiB en BF16) exige infraestructura de despliegue importante.
- No se especifica el número de tokens de entrenamiento ni la composición del dataset, lo que limita la evaluación de posibles sesgos.
- El contexto es de 32K, inferior a modelos con ventanas de 128K o superiores.

## Enlaces

- Hugging Face: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Sitio del autor: https://nokeep.ai/?utm_source=huggingface&utm_medium=referral&utm_campaign=q4_unbound_v2
- API alojada: https://nokeep.ai/qwen4-35b-private-uncensored-api?ref=hf-qwen4
- Changelog: docs/CHANGELOG.md (en el repositorio del modelo)
