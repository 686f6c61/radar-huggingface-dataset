# perfectdev/g31-evaluate

## Resumen

El modelo `perfectdev/g31-evaluate` es un checkpoint publicado en Hugging Face por el usuario `perfectdev` bajo licencia Apache 2.0. Por los metadatos disponibles, se trata de un modelo de 31.273.088.876 parámetros (aproximadamente 31,3 mil millones) almacenado en formato safetensors, con un repositorio de 62,6 GB, lo que sugiere pesos en precisión de 16 bits. El tag `gemma4` indica que la arquitectura subyacente deriva de la familia Gemma de Google, aunque no se dispone de confirmación oficial por parte del autor.

La información pública es muy limitada: no hay model card descriptiva, no se especifican idiomas, pipeline ni resultados de evaluación, y el acceso está restringido (gated), requiriendo aceptar condiciones en Hugging Face. El nombre "evaluate" sugiere que podría tratarse de un checkpoint intermedio o de evaluación más que de un modelo final listo para producción.

Dado el escaso detalle disponible, esta ficha se limita a documentar lo que puede verificarse a partir de los metadatos del repositorio y a señalar explícitamente qué datos no están publicados. Cualquier uso en producción debería ir precedido de una evaluación propia del checkpoint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (tag `gemma4`, sin confirmación oficial del autor) |
| Parametros totales | 31.273.088.876 (~31,3 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo solo con safetensors; no se publican GGUF ni cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El tag `gemma4` apunta a una arquitectura de la familia Gemma, es decir, un transformer decoder-only con atención multi-cabeza y normalización RMSNorm, aunque no hay documentación del autor que lo confirme ni que detalle variantes (por ejemplo, atención local/global alternada o tamaño de vocabulario). El recuento de parámetros (31,3 B) no coincide con ningún tamaño canónico publicado de Gemma, lo que sugiere un modelo ajustado, fusionado o modificado respecto a una base original.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, si hubo fases de RLHF, DPO o ajuste supervisado, ni sobre innovaciones técnicas específicas (decodificación especulativa, atención lineal, etc.). La fecha de creación del repositorio (2026-12-03) y la ausencia de model card impiden reconstruir el proceso de entrenamiento a partir de fuentes públicas.

## Capacidades

- Generación de texto: capacidad esperable por tratarse de un transformer decoder-only, aunque no verificada documentalmente.
- Razonamiento y matemáticas: no disponible.
- Generación de código: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (no se declaran idiomas).
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Modo de evaluación: el nombre del checkpoint sugiere un uso orientado a evaluación más que a despliegue conversacional, sin confirmación.

## Casos de uso

- Evaluación comparativa interna: utilizar el checkpoint como referencia en pipelines de evaluación propios (por ejemplo, comparar perplejidad o rendimiento en tareas de código y matemáticas frente a otros modelos de ~30 B), dado que el nombre "evaluate" sugiere ese propósito.
- Investigación sobre arquitecturas derivadas de Gemma: analizar diferencias de pesos y comportamiento respecto a checkpoints oficiales de la familia, siempre que se acepten las condiciones de acceso.
- Fine-tuning supervisado: partir de los pesos safetensors para ajuste con LoRA o QLoRA en tareas de dominio específico, aprovechando el formato estándar y la licencia Apache 2.0.
- Destilación o generación de datos sintéticos: usar el modelo como generador de datos en entornos controlados, previa validación de calidad, dado que no hay benchmarks publicados que garanticen su fiabilidad.
- Despliegue experimental en clústeres con GPUs de 80 GB: servir el modelo con vLLM o TGI tras convertirlo a los formatos soportados, como paso previo a una validación formal.
- Reproducción de experimentos: servir como artefacto de referencia en estudios de reproducibilidad sobre checkpoints comunitarios de gran tamaño, documentando las condiciones de acceso restringido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: en torno a 62-64 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda al menos 80 GB por GPU para contexto corto.
- VRAM estimada con cuantización de 8 bits: aproximadamente 32-35 GB, viable en una A100 40 GB o H100 40 GB con margen limitado.
- VRAM estimada con cuantización de 4 bits: aproximadamente 18-22 GB, viable en una RTX 4090 (24 GB) o RTX A6000 (48 GB), siempre que se genere la cuantización a partir de los safetensors originales.
- GPUs recomendadas: H100 80 GB o A100 80 GB para precisión completa; A100 40 GB o L40S para 8 bits; RTX 4090 para 4 bits en contextos moderados.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) con cuantización de 4 bits y contexto reducido; en RTX 3090 (24 GB) de forma similar.
- Opciones de despliegue: vLLM y TGI para safetensors en BF16/FP16; llama.cpp u Ollama tras convertir a GGUF; no se publican cuantizaciones oficiales en el repositorio.
- Latencia y throughput estimados: no disponible (no hay datos publicados).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Acceso | Benchmarks públicos |
|---|---|---|---|---|---|
| perfectdev/g31-evaluate | ~31,3 B | no disponible | Apache 2.0 | Restringido (gated) | No publicados |
| Gemma 2 27B (Google) | 27 B | 8.192 tokens | Gemma Terms | Abierto con condiciones | Sí publicados |
| Qwen2.5 32B (Alibaba) | 32,5 B | 131.072 tokens | Apache 2.0 | Abierto | Sí publicados |
| Mistral Small 24B (Mistral AI) | 24 B | 32.768 tokens | Apache 2.0 | Abierto | Sí publicados |

La comparación se ofrece a título orientativo por rango de tamaño; no existen datos de rendimiento del checkpoint evaluado que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Ausencia total de model card: no hay información sobre datos de entrenamiento, sesgos conocidos ni evaluación de seguridad.
- Riesgo de alucinación: no cuantificado; sin benchmarks ni evaluaciones publicadas no puede estimarse su fiabilidad en tareas factuales.
- Idiomas y contexto desconocidos: no se declaran capacidades multilingües ni longitud de ventana, lo que impide planificar despliegues conversacionales de contexto largo.
- Licencia Apache 2.0: permite uso comercial y modificación, pero el autor no ofrece garantías ni asume responsabilidad sobre el comportamiento del modelo.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face; el uso automatizado en producción debe revisar dichas condiciones.
- Origen incierto de los pesos: el tag `gemma4` no confirma que los pesos deriven legítimamente de un modelo Gemma oficial; conviene verificar la procedencia antes de un uso comercial.
- Sin cuantizaciones oficiales: cualquier conversión a GGUF o AWQ debe realizarse y validarse por el usuario.
- Fecha de creación futura en los metadatos (2026-12-03): posible inconsistencia que conviene contrastar antes de confiar en el repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/perfectdev/g31-evaluate
- No se han encontrado papers, blogs, repositorios de código ni demos asociados en la información disponible.
