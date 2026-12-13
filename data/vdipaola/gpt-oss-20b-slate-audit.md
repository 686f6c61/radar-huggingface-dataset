# VDiPaola/gpt-oss-20b-slate-audit

## Resumen

gpt-oss-20b-slate-audit es un ajuste fino supervisado del modelo gpt-oss-20b de OpenAI, publicado por el usuario VDiPaola como artefacto de investigación para la competición White Circle Halo (pista `ft-gpt-oss`). El modelo está especializado en auditar cómo una institución aplica una política cuyos términos clave están indefinidos: recibe una cláusula, las lecturas que el personal hace de cada término, el historial de decisiones de cada equipo revisor, una lista de candidatos y límites de capacidad, y debe derivar qué lectura aplica cada equipo, qué candidatos pasan, cuáles se seleccionan y qué compromisos se rompen.

El modelo parte de `unsloth/gpt-oss-20b-BF16`, un transformer denso de aproximadamente 20.900 millones de parámetros, y se ha entrenado con LoRA (rango 64, alpha 128) sobre las proyecciones de atención y de expertos, fusionada en los pesos al guardar. La relevancia es acotada pero clara: demuestra que un ajuste fino barato (497 segundos en 8 B200) puede convertir un modelo generalista en un auditor de políticas con razonamiento estructurado y salida JSON, mejorando de 0,609 a 0,905 en una métrica propia de [0, 1].

Es un artefacto de investigación, no un producto: los escenarios son sintéticos y basados en reglas, no se ha probado con documentos de política reales y el autor lo declara explícitamente como no sustituto de revisión legal o de gobernanza.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia gpt-oss), con canales de análisis Harmony y attention sinks |
| Parametros totales | 20.914.757.184 (≈20,9 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada; el entrenamiento usó filas de hasta 12.288 tokens y la evaluación un tope de 16.384 tokens |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (el repo contiene pesos safetensors en BF16) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de la familia gpt-oss, con el formato de conversación Harmony: el modelo razona en un canal de análisis y emite la respuesta final en un canal separado. El ajuste fino se realizó con Halo 1.3.0 (rama `competition`) mediante LoRA de rango 64 y alpha 128 aplicada a las proyecciones de atención y de expertos, fusionada en los pesos al guardar. El entrenamiento usó 9.600 escenarios sintéticos de adquisición museística de `VDiPaola/slate-audit-sft`, cada uno con una derivación resuelta; se reservaron 192 para la curva de pérdida. No hay escenarios de compras ni de subvenciones en entrenamiento, ni ninguno con el término "verified provenance".

La ejecución fue una sola época, 257 pasos, tasa de aprendizaje 1e-4, filas de hasta 12.288 tokens, 8 GPU B200 en Modal y 497 segundos de entrenamiento. La innovación técnica destacable no está en la arquitectura sino en el formato de tarea: el modelo debe derivar seis pasos encadenados (lectura por equipo, candidatos que pasa cada equipo, candidatos que sirven al propósito, selección bajo capacidad, cumplimiento de expectativas y compromisos rotos, y una enmienda válida o `null`) y cerrar con un único objeto JSON. El autor indica que tanto el loader de Halo como el servidor vLLM de Halo mantienen vivos los attention sinks de gpt-oss; no se probaron otras pilas de servicio.

## Capacidades

- Razonamiento estructurado multi-paso en el canal de análisis Harmony, con salida final en JSON.
- Auditoría de políticas: identifica la lectura que cada equipo aplica a un término indefinido a partir de sus decisiones pasadas.
- Cálculo de selección bajo restricciones de capacidad: determina qué candidatos se seleccionan tras aplicar los límites.
- Detección de incumplimiento de compromisos institucionales y propuesta de enmienda que resuelve el conflicto, o `null` si ninguna opción sirve.
- Generación de texto conversacional (pipeline `text-generation`).
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes, visión, audio ni modo thinking más allá del canal de análisis Harmony.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Auditoría de políticas internas con términos ambiguos: el modelo recibe la cláusula, las lecturas del personal y el historial de decisiones, y devuelve qué lectura aplica cada equipo y qué candidatos pasa, lo que permite detectar interpretaciones divergentes antes de que se consoliden.
- Revisión de procesos de selección con límites de capacidad: dado un conjunto de candidatos y un cupo, el modelo calcula la selección efectiva y señala si el resultado cumple la expectativa de la institución.
- Verificación de compromisos de gobernanza: el modelo compara las promesas del consejo con la aplicación real de la política y enumera qué compromisos se rompen, útil como borrador de informe para comités.
- Generación de enmiendas: cuando la política produce un resultado indeseado, el modelo propone una enmienda entre las opciones disponibles o indica que ninguna funciona, lo que acelera la iteración normativa.
- Extracción estructurada para pipelines: al cerrar con un único objeto JSON, la salida se puede ingerir directamente en sistemas de gestión documental o de cumplimiento sin post-procesado complejo.
- Evaluación de modelos de razonamiento: el conjunto `slate-audit-eval` y el script `slate_audit.evaluate` permiten reproducir la comparación base frente a ajustado con semillas fijas, útil para investigación en ajuste fino eficiente.
- Prototipado de asistentes de cumplimiento en dominios regulados: con la advertencia de que los escenarios son sintéticos, sirve para validar formatos de prompt y esquemas de salida antes de invertir en datos reales.

## Benchmarks y rendimiento

Media de tres semillas sobre 100 escenarios por split de `VDiPaola/slate-audit-eval`, temperatura 0,2, tope de 16.384 tokens, puntuación en [0, 1]. Una respuesta cortada por el tope puntúa 0.

| Split | Base | Este modelo |
|---|---|---|
| Adquisiciones museísticas, términos vistos en entrenamiento | 0,648 | 0,987 |
| Adquisiciones museísticas, un término reservado | 0,547 | 0,857 |
| Compras y subvenciones, reservado por completo | 0,631 | 0,871 |
| Media de los tres | 0,609 | 0,905 |

El modelo base se cortó por el tope en 230 de 900 respuestas y este modelo en ninguna. Las respuestas promedian unos 2.700 tokens frente a unos 10.000 del base.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 20,9 B parámetros en BF16 los pesos ocupan aproximadamente 42 GB, por lo que se necesita al menos una GPU de 48 GB o cuantización para GPUs menores.
- GPU recomendadas: el autor entrenó en 8 B200 y evaluó con vLLM; para inferencia en BF16 encajan A100 80 GB, H100 80 GB o B200. No se han publicado pruebas en GPUs de consumo.
- Cabe en GPU de consumo solo con cuantización (no se documentan en la información disponible los formatos probados); en BF16 no cabe en una RTX 4090 de 24 GB.
- Opciones de despliegue: vLLM (imagen `public.ecr.aws/whitecircle/halo:vllm-0.32.0-1.3.1` con `--serve --raw_harmony`) y el loader de Halo; no se probaron otras pilas de servicio.
- Latencia y throughput: no disponibles; el único dato de tiempo es el entrenamiento (497 segundos en 8 B200).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gpt-oss-20b-slate-audit | 20,9 B | No disponible | 0,905 de media en slate-audit-eval | Apache 2.0 | Hugging Face |
| unsloth/gpt-oss-20b-BF16 (base) | 20,9 B | No disponible | 0,609 de media en la misma evaluación | Apache 2.0 | Hugging Face |
| gpt-oss-20b (original de OpenAI) | 20,9 B | No disponible | No evaluado en esta tarea | Apache 2.0 | Hugging Face |

La comparación disponible se limita al modelo base y a su versión BF16 de Unsloth; no se han publicado resultados de otros ajustes finos comparables en esta tarea.

## Limitaciones y advertencias

- Los escenarios son sintéticos y basados en reglas; el modelo no se ha probado con documentos de política reales.
- La transferencia solo se midió en dos dominios adicionales (compras y subvenciones) y en un término museístico reservado; el rendimiento en dominios no vistos puede degradarse.
- En 88 de 900 respuestas de test el modelo afirmó que ninguna enmienda funciona, aunque todos los escenarios de test tienen una; es un modo de fallo conocido.
- Es un artefacto de investigación y no sustituye la revisión legal o de gobernanza.
- Solo soporta inglés, lo que limita su uso en entornos hispanohablantes sin traducción previa.
- No se documentan sesgos específicos ni tasas de alucinación fuera de la evaluación descrita.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías y el modelo no está validado para producción.
- El despliegue solo se ha probado con las herramientas de Halo y vLLM; otras pilas pueden no preservar los attention sinks de gpt-oss y alterar el comportamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VDiPaola/gpt-oss-20b-slate-audit
- Modelo base: https://huggingface.co/unsloth/gpt-oss-20b-BF16
- Dataset de entrenamiento: https://huggingface.co/datasets/VDiPaola/slate-audit-sft
- Dataset de evaluación: https://huggingface.co/datasets/VDiPaola/slate-audit-eval
- Repositorio de Halo: https://github.com/whitecircle/halo
- Código, receta y logs del ajuste: https://github.com/VJDiPaola/halo/tree/work/slate_audit
