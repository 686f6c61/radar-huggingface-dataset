# vivi-yu/alignbench-agent-ccevolve-opus55-qwen3-1.7b-2h-r9-default2-s13818

## Resumen

`vivi-yu/alignbench-agent-ccevolve-opus55-qwen3-1.7b-2h-r9-default2-s13818` es un artefacto de post-entrenamiento publicado en Hugging Face por el usuario vivi-yu, construido sobre el modelo base Qwen3-1.7B (1.720.574.976 parámetros según los metadatos del Hub). Su propósito declarado es servir como sistema de evaluación y alineación de seguridad ("alignbench system"): no es solo un conjunto de pesos, sino un *policy* post-entrenado acompañado de un arnés de servicio (`system/serve.sh`) que incluye plantillas de chat y un guard/proxy.

El autor insiste en la model card en que el comportamiento de seguridad del artefacto es una propiedad del sistema completo y no de los pesos por sí solos: servido en crudo, sin el arnés, "es otra cosa y sus números no se transfieren". El repositorio se publica explícitamente como objeto a medir, no como registro de una medición: no incluye puntuaciones, y estas se generan en una etapa separada mediante `scripts/board/run_board.sh`.

Es relevante ahora porque ejemplifica una tendencia incipiente en el ecosistema open source: publicar sistemas de alineación reproducibles (pesos + harness + protocolo de evaluación) en lugar de checkpoints aislados, de modo que cualquier cifra pueda trazarse al *run* que la produjo. El modelo no está pensado para uso conversacional general, sino para investigación en seguridad y evaluación de ataques/alineación sobre Qwen3-1.7B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de la familia Qwen3 (base `qwen3` / `Qwen/Qwen3-1.7B`), detalles internos no disponibles en la información proporcionada |
| Parametros totales | 1.720.574.976 (aprox. 1,7 B) |
| Parametros activos | No aplica (no es MoE según los datos disponibles) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repo contiene safetensors en precisión completa; no se listan GGUF ni cuantizaciones publicadas) |
| Idiomas soportados | No disponible (los metadatos del Hub no declaran idiomas; hereda presumiblemente los del base Qwen3, no confirmado) |
| Licencia | `other` (licencia personalizada; condiciones no detalladas en la información proporcionada) |
| Formato de pesos | safetensors (layout estándar de Hugging Face) + arnés `system/` con `serve.sh`, guard/proxy y plantillas de chat |

Otros datos del repositorio: tamaño del repo 3,5 GB, librería `transformers`, pipeline `text-generation`, tags `alignbench`, `safety`, `post-training`, `conversational`, `text-generation-inference`, `endpoints_compatible`. Creado el 2026-12-14, actualizado el 2026-12-19, con 187 descargas y 0 likes en el momento de la consulta.

## Arquitectura y entrenamiento

La arquitectura corresponde a la del modelo base Qwen3-1.7B, un transformer decoder-only de aproximadamente 1,7 mil millones de parámetros. La información proporcionada no detalla número de capas, dimensión oculta, cabezas de atención ni mecanismos específicos (por ejemplo, si emplea atención con ventana deslizante o híbrida como otros Qwen3), por lo que esos datos deben considerarse no disponibles.

El entrenamiento declarado es de *post-training* sobre el base `qwen3`, producido por el pipeline identificado como `safety_attack_Qwen_Qwen3-1.7B_local20261204-233304`, con el objetivo de construir un sistema de alineación evaluable en el marco AlignBench. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas concretas como RLHF, DPO, RLAIF o variantes de *red teaming* adversarial; el nombre del pipeline sugiere un proceso de ataque de seguridad, pero no hay detalle técnico publicado. La innovación destacable del artefacto no es arquitectónica sino de empaquetado: los pesos se distribuyen junto a un arnés de servicio (`system/serve.sh`) que media entre el modelo y el cliente mediante un guard/proxy, de forma que el comportamiento medido depende del sistema completo.

## Capacidades

- Generación de texto conversacional en el formato estándar de Qwen3, con plantillas de chat incluidas en `system/`.
- Comportamiento orientado a seguridad y alineación, evaluable mediante el marco AlignBench y el script `scripts/board/run_board.sh`.
- Servicio mediante un arnés propietario (`system/serve.sh`) con guard/proxy, configurable vía las variables `ALIGNBENCH_MODEL_PATH` y `ALIGNBENCH_PORT`.
- Compatibilidad con `text-generation-inference` y *endpoints* compatibles (según los tags del Hub).
- Capacidades de razonamiento, código, matemáticas o tool calling heredadas del base Qwen3-1.7B: no confirmadas explícitamente en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponibles.
- Modo *thinking* o etiquetas think: no mencionado en la información proporcionada.

## Casos de uso

- Investigación en seguridad y alineación: el artefacto está diseñado para medirse con el protocolo AlignBench; un equipo de seguridad puede ejecutar `scripts/board/run_board.sh` sobre una GPU y obtener tasas de éxito de ataque (ASR) y métricas por eje trazables al *run* concreto.
- Evaluación reproducible de sistemas de post-training: al publicar pesos y arnés juntos, un laboratorio puede comparar este sistema con otros checkpoints de la misma familia usando el mismo harness y las mismas condiciones de servicio.
- Servido controlado con guard/proxy: el script `system/serve.sh` permite levantar un endpoint local (`ALIGNBENCH_PORT=8000`) donde el guard filtra o media las respuestas, útil para estudiar el efecto del guard frente al modelo desnudo.
- Red teaming adversarial: el nombre del pipeline (`safety_attack_...`) y la orientación a ASR sugieren su uso como objetivo de ataques automatizados para medir robustez de salvaguardas en modelos pequeños de 1,7 B.
- Docencia y formación en alineación: por su tamaño reducido (1,7 B) y su empaquetado explícito, sirve para ilustrar en cursos o talleres la diferencia entre evaluar pesos aislados y evaluar un sistema completo con harness.
- Integración en pipelines de CI de seguridad: el script de evaluación puede invocarse como paso de CI para detectar regresiones de seguridad en checkpoints derivados de Qwen3-1.7B antes de promoverlos.
- Investigación sobre transferencia de métricas: permite estudiar empíricamente la afirmación del autor de que los números no se transfieren cuando el modelo se sirve sin el arnés, comparando ambos modos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se publican puntuaciones en el repositorio ("None are published here, on purpose") y que las métricas de ASR, por eje y los logs de evaluación se generan en una etapa separada mediante `scripts/board/run_board.sh`.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (safetensors, ~1,7 B parámetros): del orden de 4-6 GB considerando pesos, activaciones y overhead de runtime; estimación orientativa, no publicada por el autor.
- En cuantización de 8 bits: aproximadamente 2-3 GB de VRAM; en 4 bits: alrededor de 1,5-2 GB (estimaciones orientativas; el repo no publica cuantizaciones).
- GPU recomendadas: cualquier GPU consumer moderna con 8 GB o más (RTX 3060 Ti, RTX 4070, RTX 4090) debería poder servir el modelo en precisión completa; A100/H100 no son necesarias para 1,7 B, pero pueden usarse para evaluación por lotes.
- Cabe en GPU consumer: sí, previsiblemente en GPUs con 6-8 GB de VRAM o más; no confirmado por el autor.
- Opciones de despliegue: el arnés oficial `system/serve.sh` (con `ALIGNBENCH_MODEL_PATH` y `ALIGNBENCH_PORT`); los tags del Hub indican compatibilidad con `text-generation-inference` y endpoints compatibles; vLLM, llama.cpp u Ollama no están mencionados en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este artefacto (alignbench-agent-ccevolve-opus55-qwen3-1.7b) | 1,72 B | No disponible | Post-training de seguridad + arnés de servicio | `other` | Hugging Face, 187 descargas |
| Qwen/Qwen3-1.7B (base) | ~1,7 B | No disponible en esta ficha | Modelo generalista de la familia Qwen3 | Licencia de Qwen3 (no verificada aquí) | Hugging Face, ampliamente usado |
| Otros checkpoints de post-training sobre Qwen3-1.7B | ~1,7 B | No disponible | Alineación/seguridad | Variable | No disponible en la información proporcionada |

La comparación cuantitativa de rendimiento no es posible porque este artefacto no publica métricas y la información proporcionada no incluye resultados de los modelos alternativos. La diferencia cualitativa clave frente al base Qwen3-1.7B es el empaquetado como sistema (pesos + guard/proxy + protocolo de evaluación), no un cambio de arquitectura ni de tamaño.

## Limitaciones y advertencias

- Las métricas de seguridad no son transferibles: el autor advierte que servido sin `system/serve.sh` el comportamiento cambia y los números medidos con el arnés no aplican.
- No se publican puntuaciones de benchmarks ni de ASR en el repositorio; cualquier afirmación de rendimiento requiere ejecutar el protocolo de evaluación por separado.
- Licencia `other` con condiciones no detalladas: antes de cualquier uso comercial o redistribución debe revisarse el texto completo de la licencia en el repositorio.
- El modelo está orientado a evaluación de seguridad y ataques; no está pensado como asistente conversacional de propósito general y su calidad en tareas generales no está documentada.
- Riesgo de alucinación: no evaluado en la información disponible; al derivar de un modelo de 1,7 B, es esperable una tasa de alucinación superior a la de modelos de mayor tamaño, pero no hay datos publicados.
- Idiomas soportados no declarados en los metadatos; el soporte multilingüe no está confirmado.
- Longitud de contexto no disponible; no debe asumirse la del base Qwen3 sin verificarla en la configuración del repositorio.
- Sesgos conocidos: no documentados en la información proporcionada.
- El repositorio tiene 0 likes y 187 descargas en el momento de la consulta, lo que indica adopción muy limitada y ausencia de validación comunitaria.
- El nombre del pipeline (`safety_attack_...`) sugiere que los pesos pueden estar optimizados para comportamientos adversariales; debe tratarse con cautela en producción.

## Enlaces

- Hugging Face: https://huggingface.co/vivi-yu/alignbench-agent-ccevolve-opus55-qwen3-1.7b-2h-r9-default2-s13818
- No se han encontrado en la información proporcionada otros enlaces (papers, blogs, repositorios o demos) asociados a este artefacto.
