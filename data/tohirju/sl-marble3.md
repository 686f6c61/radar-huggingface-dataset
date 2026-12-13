# Tohirju/sl-marble3

## Resumen

sl-marble3 es un modelo de lenguaje publicado por el usuario Tohirju en Hugging Face, identificado internamente con la arquitectura `qwen3_5_text`, lo que sugiere una adaptación o derivado de la familia Qwen 3.5 orientada a texto. El repositorio contiene 8.953.803.264 parámetros en formato safetensors (aproximadamente 8,95 mil millones), con un tamaño total de 17,9 GB, lo que es coherente con pesos en precisión de 16 bits. La ficha del repositorio no declara pipeline, idiomas soportados ni documentación técnica adicional.

El modelo está distribuido bajo una licencia etiquetada como "other" y con acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de poder descargar los pesos. Esta combinación implica que las condiciones de uso comercial no son equiparables a las de una licencia estándar tipo Apache 2.0 o MIT y deben revisarse caso por caso antes de cualquier despliegue en producción.

La relevancia de este modelo es limitada y debe evaluarse con cautela: no hay métricas publicadas, ni model card descriptiva, ni historial de descargas o interacciones (0 descargas, 0 likes en el momento de la consulta). Se trata, por tanto, de un artefacto de pesos sin validación pública, útil únicamente como base experimental para quien pueda asumir el coste de evaluarlo por su cuenta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5_text (transformer decoder-only, segun el tag del repositorio) |
| Parametros totales | 8.953.803.264 (aproximadamente 8,95 mil millones) |
| Parametros activos | no disponible (no se declara que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors; no hay GGUF ni AWQ en el repo) |
| Idiomas soportados | no disponible |
| Licencia | other (acceso restringido, requiere aceptar condiciones) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El tag `qwen3_5_text` apunta a una arquitectura de transformer decoder-only de la familia Qwen 3.5 en su variante exclusivamente textual, sin torre de visión. Con 8,95 mil millones de parámetros, el tamaño encaja en la franja de modelos densos de gama media-alta, comparable en orden de magnitud a Llama 3.1 8B o Qwen3 8B. Sin embargo, no se ha publicado información sobre número de capas, dimensión oculta, número de cabezas de atención, uso de atención lineal o híbrida, ni sobre la estrategia de tokenización.

Tampoco hay datos sobre el proceso de entrenamiento: no se indica el volumen de tokens, la composición del corpus, si hubo fases de ajuste supervisado, RLHF o DPO, ni si se aplicaron técnicas de destilación. El nombre "sl-marble3" no aporta pistas verificables sobre el propósito (posible fine-tuning, merge o experimento personal). Cualquier afirmación sobre el entrenamiento sería especulativa y, por tanto, se omite.

## Capacidades

- Generación de texto autoregresiva: capacidad esperable por la arquitectura declarada, aunque no validada con documentación ni ejemplos.
- Razonamiento y código: no disponible; no hay evidencia publicada de rendimiento en tareas de programación o matemáticas.
- Tool calling / function calling: no disponible; no se documenta soporte de plantillas de herramientas.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible; el repositorio no declara idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponible. El tag `_text` sugiere ausencia de visión, pero no se confirma en la model card.
- Etiquetas think: no se documenta si el modelo emplea etiquetas think para razonamiento explícito.

## Casos de uso

- Evaluación comparativa interna: serviría como candidato adicional en una batería de pruebas propia frente a modelos de 8B consolidados, midiendo perplejidad y calidad en un corpus del dominio del equipo antes de considerar cualquier uso real.
- Fine-tuning experimental: al ser un checkpoint de 8,95B en safetensors, puede actuar como base para ajuste supervisado con LoRA en tareas específicas, siempre que se acepten las condiciones de acceso y se verifique la licencia.
- Investigación sobre linaje de modelos: útil para estudiar cómo se comportan derivados no documentados de la familia Qwen 3.5 y detectar posibles degradaciones respecto al modelo original.
- Generación de texto en prototipos cerrados: en entornos de desarrollo sin exposición pública, podría emplearse para generar borradores o resúmenes, asumiendo que no hay garantías de calidad ni de idioma.
- Destilación o generación de datos sintéticos: como generador de datos para experimentos internos, con revisión humana obligatoria dada la ausencia de benchmarks.
- Pruebas de infraestructura de despliegue: sirve para validar pipelines de serving (vLLM, TGI) con un checkpoint de ~18 GB en fp16, sin compromiso de calidad del output.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en fp16: aproximadamente 18 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, 24 GB o más para contexto moderado.
- VRAM estimada en cuantización de 8 bits: alrededor de 9-10 GB de pesos.
- VRAM estimada en cuantización de 4 bits: alrededor de 5-6 GB de pesos, si se generan pesos GGUF/AWQ a partir del checkpoint original (no incluidos en el repo).
- GPU recomendadas: A100 40/80 GB o H100 para servicio concurrente con contexto largo; L40S o RTX 6000 Ada para despliegues de una sola instancia.
- GPU de consumo: cabe en RTX 4090 (24 GB) en fp16 con contexto limitado, y en RTX 3090/4080 mediante cuantización; en GPUs de 8-12 GB solo con cuantización de 4 bits.
- Opciones de despliegue: vLLM y TGI para safetensors en fp16; llama.cpp u Ollama requerirían conversión previa a GGUF, que no está publicada.
- Latencia y throughput: no disponible; no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Benchmarks publicos |
|---|---|---|---|---|---|
| sl-marble3 (Tohirju) | 8,95B | no disponible | other (gated) | Restringida, requiere aceptación | No |
| Llama 3.1 8B (Meta) | 8B | 128K | Llama 3.1 Community License | Abierta con condiciones | Si (MMLU, GSM8K, HumanEval) |
| Qwen3 8B (Alibaba) | ~8B | 32K-128K segun variante | Apache 2.0 en varias variantes | Abierta | Si |
| Mistral 7B v0.3 (Mistral AI) | 7,2B | 32K | Apache 2.0 | Abierta | Si |

La comparación es estructural: sl-marble3 se sitúa en el mismo rango de parámetros que estos modelos, pero carece de documentación, benchmarks y de una licencia estándar verificable, lo que lo hace no equivalente en términos de riesgo de adopción.

## Limitaciones y advertencias

- Ausencia total de model card descriptiva: no hay información sobre datos de entrenamiento, sesgos, alineación ni idiomas, lo que impide evaluar riesgos de sesgo de forma fundamentada.
- Riesgo de alucinación desconocido: sin benchmarks ni evaluaciones de fidelidad, no puede asumirse ningún nivel de fiabilidad factual.
- Licencia "other" con acceso gated: las condiciones reales de uso comercial deben leerse en el repositorio; no se puede asumir permiso de explotación comercial.
- Sin historial de uso: 0 descargas y 0 likes implican ausencia de validación por parte de la comunidad y de reportes de errores.
- Contexto e idiomas no declarados: no es posible planificar despliegues multilingües ni de contexto largo con garantías.
- Formato único safetensors: no hay GGUF, AWQ ni GPTQ publicados, lo que obliga a convertir los pesos para inferencia en CPU o GPUs de baja VRAM.
- Linaje incierto: el tag `qwen3_5_text` no confirma que sea un modelo oficial de Alibaba; podría tratarse de un fine-tuning o merge no verificado, con posibles degradaciones respecto al original.
- Fecha de actualización futura (2026-10-20) en los metadatos: conviene verificar la coherencia de las marcas temporales del repositorio antes de confiar en el versionado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Tohirju/sl-marble3
- Perfil del autor: https://huggingface.co/Tohirju
- No se han encontrado papers, blogs, repositorios de código ni demos asociados en la informacion disponible.
