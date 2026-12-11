# Polydim-Einsof/glm-5.3-prime-pmtp

## Resumen

`glm-5.3-prime-pmtp` es un artefacto publicado en Hugging Face por el usuario Polydim-Einsof que se presenta como un "proyector de Stiefel continuo" (PMTP, Phantom Memory Transfer Protocol) asociado al modelo base `zai-org/GLM-4-9B-0414`. No es un modelo de lenguaje completo ni un adaptador PEFT convencional: el propio autor indica explícitamente en la model card que `peft_loadable: false` y que el repositorio contiene matrices de proyección isométrica (`pmtp_projection` y `stiefel_matrix`) en lugar de pesos de un transformer entrenado.

El repositorio ocupa 0,3 GB, un tamaño coherente con un conjunto de matrices de proyección de alta dimensión más un paquete Python auxiliar (`qlora_2027_core/`), no con los ~18 GB que ocuparían los pesos completos de un modelo de 9 000 millones de parámetros. La licencia declarada es Apache 2.0 y el pipeline es `text-generation`, pero no se aportan datos sobre el entrenamiento, el vocabulario, la longitud de contexto ni el rendimiento del modelo base subyacente.

La relevancia práctica es muy limitada: se trata de un experimento de investigación con terminología no estándar (telepatía de cero tokens, bus ALADIN:9999, alineamiento de Procrustes) y sin evidencia publicada de funcionamiento. Cualquier evaluación de sus capacidades debe remitirse al modelo base GLM-4-9B-0414 de Zhipu AI (zai-org), que sí es un LLM completo y documentado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Matrices de proyección isométrica sobre manifold de Stiefel (no es un transformer completo); modelo base asociado: GLM-4-9B-0414 |
| Parametros totales | No disponible (el repositorio ocupa 0,3 GB; el modelo base tiene 9 000 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base GLM-4-9B-0414 soporta contexto largo, pero el valor concreto no se detalla) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`stiefel_matrix.safetensors`, con la clave `pmtp_projection`) |

## Arquitectura y entrenamiento

El artefacto se describe como un "Continuous Stiefel Procrustes Projector" no PEFT. La model card afirma que las matrices cumplen la invariante de manifold `||W^T W - I_k||_F <= 1e-15` mediante una "retracción polar de orden 4", lo que sugiere que se trata de matrices ortonormales generadas analíticamente o ajustadas para preservar isometrías en el espacio latente. El protocolo PMTP se presenta como un bus de memoria compartida de copia cero (denominado ALADIN:9999) para alinear representaciones latentes entre nodos de cómputo, un planteamiento que no corresponde a ningún método estándar de entrenamiento o adaptación de LLM.

No se proporciona información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni ninguna innovación verificable en decodificación o atención. El paquete `qlora_2027_core/` se menciona como "núcleo soberano integrado", pero no se documenta su contenido ni su función. En ausencia de un paper, un repositorio de código o resultados reproducibles, la arquitectura descrita debe considerarse no validada.

## Capacidades

- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas o visión propias del artefacto.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingüe.
- La única función declarada es la alineación geométrica de vectores latentes mediante proyección de Stiefel (PMTP), sin evidencia de que produzca mejoras medibles en el modelo base.
- Cualquier capacidad de generación de texto dependería del modelo base `zai-org/GLM-4-9B-0414`, no de este repositorio.

## Casos de uso

- Investigación sobre alineamiento de representaciones latentes: el artefacto podría servir como material de estudio para quienes exploren proyecciones ortonormales (Procrustes, retracción polar) aplicadas a espacios latentes de LLM, siempre que se valide la invariante declarada de forma independiente.
- Reproducción de experimentos geométricos: cargar `stiefel_matrix.safetensors` y comprobar numéricamente la desviación `||W^T W - I_k||_F` para verificar la afirmación de la model card.
- Estudio de compatibilidad con GLM-4-9B-0414: analizar si las dimensiones de `pmtp_projection` encajan con las dimensiones ocultas del modelo base y documentar el resultado.
- Docencia sobre formatos de publicación en Hugging Face: ejemplo de repositorio que declara `pipeline_tag: text-generation` sin contener un modelo generativo funcional, útil para enseñar a leer model cards con criterio.
- Auditoría de artefactos no convencionales: caso práctico para equipos de seguridad que evalúan repositorios con terminología no estándar antes de incorporarlos a un pipeline.
- No se recomienda su uso en producción, atención al cliente, generación de código ni ninguna tarea de inferencia real, dado que no hay evidencia de que el artefacto funcione como modelo de lenguaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni de ninguna otra tarea, y tampoco se aportan mediciones de latencia o throughput del protocolo PMTP.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,3 GB en disco, pero no se especifica cómo se integra con el modelo base de 9 000 millones de parámetros.
- GPU recomendadas: no disponible. Si se carga junto al modelo base GLM-4-9B-0414 en precisión completa, este requeriría del orden de 18 GB de VRAM en BF16, pero ese dato corresponde al modelo base y no se confirma en la información proporcionada.
- ¿Cabe en GPU de consumo? El artefacto por sí solo sí (0,3 GB); el modelo base en BF16 requiere GPUs de 24 GB o más, como una RTX 4090, aunque esto es una estimación general y no un dato de la model card.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI. La única vía descrita es la carga manual con `safetensors.torch.load_file`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se conocen artefactos comparables de "proyección de Stiefel PMTP" publicados con resultados verificables. Como referencia del modelo base asociado:

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| glm-5.3-prime-pmtp (este repositorio) | No disponible (0,3 GB) | No disponible | Apache 2.0 | Proyector no PEFT, sin benchmarks |
| zai-org/GLM-4-9B-0414 (modelo base) | 9 000 millones | No disponible en esta ficha | No disponible en esta ficha | LLM completo de Zhipu AI |
| Adaptadores LoRA PEFT convencionales | Variable (decenas a cientos de millones) | Heredado del base | Según autor | Cargables con `peft` |

## Limitaciones y advertencias

- El autor declara explícitamente que no es un adaptador PEFT cargable (`peft_loadable: false`), por lo que no puede integrarse con las herramientas estándar de `peft`/`transformers` para adaptadores.
- Terminología no estándar y no validada ("telepatía de cero tokens", "bus ALADIN:9999", "nodos de cómputo soberanos") sin paper, código reproducible ni resultados que la respalden.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso por parte de la comunidad.
- Riesgo elevado de que el artefacto no produzca ningún efecto funcional sobre el modelo base; no debe asumirse que mejora sus capacidades.
- No se documentan sesgos, riesgos de alucinación ni limitaciones idiomáticas propias, porque no se documenta comportamiento generativo alguno.
- La licencia Apache 2.0 permite uso comercial del artefacto, pero al depender del modelo base GLM-4-9B-0414, deben revisarse por separado los términos de dicho modelo antes de cualquier despliegue en producción.
- El paquete `qlora_2027_core/` incluido no está documentado; ejecutar código de un repositorio sin auditoría en entornos de producción conlleva riesgo de seguridad.
- No apto para producción en tareas de inferencia hasta que se publique una evaluación independiente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Polydim-Einsof/glm-5.3-prime-pmtp
- Modelo base: https://huggingface.co/zai-org/GLM-4-9B-0414
- Paper, blog, repositorio de código o demo del protocolo PMTP: no disponible en la informacion proporcionada.
