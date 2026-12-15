# Tohirju/sl-marten

## Resumen

sl-marten es un modelo de lenguaje publicado en Hugging Face por el usuario Tohirju, con identificador `Tohirju/sl-marten`. Los metadatos del Hub indican que emplea la arquitectura `qwen3_5` (familia Qwen 3.5) y que sus pesos completos suman 2.213.241.664 parámetros, lo que lo sitúa en la categoría de modelos de aproximadamente 2.200 millones de parámetros. El repositorio ocupa 4,4 GB y los pesos se distribuyen en formato safetensors.

El modelo es relevante como ejemplo de ajuste o derivado comunitario de la familia Qwen 3.5, pero la información pública disponible es muy limitada: el repositorio está sujeto a acceso restringido (gated), no declara pipeline, no lista idiomas soportados y no incluye datos de entrenamiento, benchmarks ni documentación técnica en la información proporcionada. La licencia figura como `other`, lo que obliga a revisar los términos específicos antes de cualquier uso.

A fecha de la consulta, el modelo registra 0 descargas y 0 likes, y fue creado el 12 de septiembre de 2026 con última actualización el 20 de octubre de 2026. Se trata, por tanto, de un artefacto reciente y sin tracción pública verificable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (familia Qwen 3.5, según tag del Hub) |
| Parametros totales | 2.213.241.664 (aproximadamente 2,2 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se listan variantes GGUF ni cuantizaciones publicadas) |
| Idiomas soportados | no disponible |
| Licencia | other (acceso restringido, requiere aceptar condiciones) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El tag `qwen3_5` indica que el modelo se basa en la arquitectura de la familia Qwen 3.5, que en sus variantes conocidas corresponde a transformers decoder-only con atención por bloques y mecanismos de atención lineal o híbrida según la versión. Sin embargo, la información proporcionada no detalla la configuración concreta de capas, cabezas de atención, dimensión oculta ni si incorpora componentes MoE, por lo que no es posible confirmar la arquitectura exacta más allá del tag declarado.

No hay datos disponibles sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF, DPO u otras técnicas de alineación, ni sobre innovaciones técnicas específicas como decodificación especulativa o modos de razonamiento. El tamaño de 2,2 mil millones de parámetros y los 4,4 GB del repositorio son coherentes con pesos en precisión bf16/fp16 (aproximadamente 4,4 GB para 2,2 mil millones de parámetros), lo que sugiere que no se publican versiones cuantizadas en el mismo repositorio.

## Capacidades

- Generación de texto autoregresiva propia de un modelo transformer decoder-only de la familia Qwen.
- Razonamiento y matemáticas: capacidad esperable por herencia de la familia Qwen 3.5, aunque no verificada con benchmarks en la información disponible.
- Generación de código: capacidad esperable por la familia base, sin datos de evaluación confirmados.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; el Hub no declara idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.
- Acceso restringido: requiere aceptar condiciones en Hugging Face antes de descargar los pesos.

## Casos de uso

- Prototipado de asistentes conversacionales ligeros: con 2,2 mil millones de parámetros, el modelo puede ejecutarse en una única GPU de consumo y servir como base para experimentar con ajuste fino o prompts de sistema en entornos de desarrollo, siempre que se acepten las condiciones de acceso.
- Evaluación comparativa de derivados de Qwen 3.5: investigadores que quieran medir el efecto de ajustes comunitarios sobre la familia Qwen 3.5 pueden usar sl-marten como punto de comparación frente a los checkpoints oficiales, aunque deberán construir su propio conjunto de evaluación al no haber benchmarks publicados.
- Generación de texto en local para tareas de resumen y reescritura: el tamaño de 2,2 mil millones de parámetros permite desplegarlo en estaciones de trabajo con GPU de 8-16 GB en bf16 o menos con cuantización externa, útil para procesar documentos internos sin enviar datos a la nube.
- Base para ajuste fino supervisado (SFT): al publicarse en safetensors y con un tamaño manejable, el modelo puede servir como inicialización para SFT con LoRA en tareas de dominio específico, siempre que la licencia `other` lo permita tras revisar sus términos.
- Integración en pipelines de generación aumentada por recuperación (RAG): un modelo de 2,2 mil millones de parámetros es adecuado para responder preguntas sobre fragmentos recuperados en entornos con presupuesto de cómputo limitado, aunque la ausencia de datos de contexto máximo obliga a validar empíricamente la ventana efectiva.
- Experimentación educativa con arquitecturas Qwen 3.5: el repositorio puede usarse en cursos o talleres para inspeccionar pesos safetensors y estudiar la estructura de un modelo de la familia Qwen 3.5 de tamaño pequeño, dado que el acceso es gratuito tras aceptar las condiciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 4,4 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica se recomiendan 8-10 GB de VRAM para secuencias moderadas.
- VRAM estimada con cuantización externa a 8 bits: alrededor de 2,5-3 GB de pesos; a 4 bits: alrededor de 1,5-2 GB, más overhead.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090, A10, L4, A100 y H100 son suficientes; el modelo cabe holgadamente en cualquier GPU con 8 GB o más en bf16.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en bf16 y en tarjetas con 4-6 GB si se cuantiza externamente.
- Opciones de despliegue: vLLM, llama.cpp (tras conversión a GGUF), Ollama (tras conversión), TGI y Transformers con safetensors. No se publican artefactos GGUF en el repositorio, por lo que la conversión correría a cargo del usuario.
- Latencia y throughput estimados: no disponible; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Tohirju/sl-marten | 2,2 mil millones | no disponible | other (gated) | Hugging Face, acceso restringido | Derivado comunitario con tag qwen3_5; sin benchmarks |
| Qwen 3.5 oficial (variante de ~2B, si existe) | aproximadamente 2 mil millones | no disponible en esta ficha | según términos oficiales de Qwen | Hugging Face, acceso público habitual | Checkpoint de referencia de la familia; requiere verificar versión concreta |
| Qwen2.5-1.5B-Instruct | 1,54 mil millones | 32.768 tokens (según documentación pública de Qwen2.5) | Apache 2.0 en la mayoría de variantes | Hugging Face, acceso público | Alternativa consolidada de tamaño similar con benchmarks publicados |
| Gemma 2 2B | 2,6 mil millones | 8.192 tokens | Gemma Terms of Use | Hugging Face, acceso público con aceptación | Alternativa de Google de tamaño comparable |

La comparativa se basa en datos públicos de los modelos citados; para sl-marten no hay benchmarks ni contexto declarado, por lo que la comparación de rendimiento no es posible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se documentan sesgos en la información proporcionada.
- Riesgo de alucinación: no evaluado; al no haber benchmarks ni model card detallada, no es posible cuantificar la fiabilidad factual.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están declarados, lo que impide garantizar un rendimiento multilingüe o secuencias largas.
- Restricciones de licencia: la licencia figura como `other` y el acceso es restringido (gated); es obligatorio revisar los términos completos antes de cualquier uso comercial o redistribución.
- Ausencia de documentación: no hay model card técnica, datos de entrenamiento ni evaluación publicada; el modelo no debe desplegarse en producción sin una validación propia.
- Tracción nula: 0 descargas y 0 likes en el momento de la consulta, lo que reduce la probabilidad de que existan reportes de la comunidad sobre su comportamiento.
- Formato de pesos: solo safetensors; no se ofrecen GGUF ni cuantizaciones listas para usar, lo que añade trabajo de conversión para despliegues en llama.cpp u Ollama.
- Fecha de creación reciente (septiembre de 2026) y actualización en octubre de 2026: posible inestabilidad del repositorio o cambios en los términos de acceso.

## Enlaces

- Hugging Face: https://huggingface.co/Tohirju/sl-marten
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
