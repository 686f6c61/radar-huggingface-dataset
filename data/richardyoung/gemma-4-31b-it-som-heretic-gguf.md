# richardyoung/gemma-4-31B-it-SOM-heretic-GGUF

## Resumen

`richardyoung/gemma-4-31B-it-SOM-heretic-GGUF` es una cuantizacion en formato GGUF del modelo `richardyoung/gemma-4-31B-it-SOM-heretic`, una variante "heretic" (abliterated/uncensored) afinada a partir de un Gemma de cuarta generacion de 31B parametros en su version instruct. El autor, richardyoung, publica los pesos en GGUF para su uso con llama.cpp y Ollama, con cuantizaciones generadas mediante imatrix. El modelo cuenta con 30.697.345.596 parametros reales segun los safetensors del modelo base.

El prefijo "SOM" y el calificativo "heretic" indican que se ha aplicado una tecnica de ablacion de rechazos (refusal ablation) para reducir la tendencia del modelo a declinar peticiones, orientandolo a investigacion sobre comportamiento de modelos y evaluacion de sesgos de seguridad. La licencia declarada es Apache 2.0, aunque el acceso al repositorio esta restringido y requiere aceptar condiciones en Hugging Face.

Es relevante para desarrolladores e investigadores que necesitan ejecutar localmente un modelo de ~31B en hardware de consumo o servidor mediante llama.cpp, con cuantizaciones optimizadas y comportamiento menos restrictivo que el modelo instruct original, a costa de renunciar a las garantias de seguridad del alineamiento estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 4, segun modelo base) |
| Parametros totales | 30.697.345.596 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con imatrix (variantes concretas no detalladas en la informacion) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); modelo base en safetensors |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de su pertenencia a la familia Gemma 4 en variante instruct de 31B parametros. El modelo base `richardyoung/gemma-4-31B-it-SOM-heretic` es un fine-tune del Gemma 4 31B instruct al que se le ha aplicado una tecnica de abliteration/heretic, que consiste en identificar y ablacionar las direcciones de activacion asociadas a los rechazos para reducir la tasa de respuestas negativas. No se especifican en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO adicionales sobre el modelo heretic.

La publicacion en GGUF se ha realizado con cuantizacion asistida por imatrix (importance matrix), una tecnica que calibra los pesos de cuantizacion a partir de un corpus de calibracion para reducir la perdida de calidad en bits bajos. No se dispone de informacion sobre innovaciones adicionales como decodificacion especulativa o atencion lineal en esta variante.

## Capacidades

- Generacion de texto conversacional en ingles (unico idioma declarado).
- Razonamiento y respuesta a instrucciones heredadas del modelo instruct base.
- Comportamiento "uncensored"/abliterated: menor tendencia a rechazar peticiones que el modelo instruct original.
- Ejecucion local via llama.cpp y Ollama gracias al formato GGUF.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling ni modo thinking.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el modelo permite estudiar como la ablacion de rechazos afecta a la distribucion de respuestas, comparandolo con el Gemma 4 instruct original en el mismo hardware.
- Evaluacion de robustez de filtros: util para probar clasificadores de contenido y guardrails frente a un modelo menos restrictivo, midiendo tasas de evasion.
- Despliegue local en estaciones de trabajo: con cuantizaciones GGUF imatrix se puede ejecutar en una sola GPU de consumo o en CPU con RAM suficiente, sin depender de API externa.
- Prototipado de asistentes conversacionales en ingles: permite iterar rapidamente con Ollama antes de decidir si se migra a un modelo con garantias de seguridad.
- Analisis de sesgos y comportamiento: al ser una variante heretic, sirve para comparar respuestas sobre temas sensibles frente al modelo base y documentar diferencias.
- Experimentos de cuantizacion: el repo permite evaluar la degradacion de calidad de las distintas variantes GGUF con imatrix frente al modelo en safetensors.
- Docencia y formacion: entorno controlado para explicar tecnicas de abliteration y sus implicaciones eticas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta; con 30.697 millones de parametros, en FP16 requeriria aproximadamente 61 GB, en Q8 ~33 GB, en Q4 ~18-20 GB (estimaciones orientativas segun tamano, no confirmadas en la informacion).
- GPU recomendadas: no especificadas en la informacion; por tamano, orientadas a A100 80 GB, H100 o configuraciones multi-GPU para precisiones altas.
- GPU de consumo: plausible en RTX 4090 (24 GB) con cuantizaciones Q4/Q5, y en GPUs de 16 GB solo con cuantizaciones muy agresivas o descarga parcial a RAM; no confirmado.
- Despliegue: llama.cpp y Ollama (tags del repo); compatible con endpoints.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| richardyoung/gemma-4-31B-it-SOM-heretic-GGUF | 30,7B | no disponible | apache-2.0 | GGUF | Variante heretic/abliterated, acceso restringido |
| richardyoung/gemma-4-31B-it-SOM-heretic | 30,7B | no disponible | apache-2.0 | safetensors | Modelo base del GGUF |
| Gemma 4 31B instruct (original) | ~31B | no disponible | licencia Gemma | safetensors/GGUF | Alineamiento estandar, rechazos esperados |
| Otras variantes heretic de la familia Gemma | ~31B | no disponible | variable | GGUF | Comportamiento similar; datos no disponibles |

## Limitaciones y advertencias

- Modelo abliterated: la reduccion de rechazos implica mayor probabilidad de generar contenido danino, sesgado o inapropiado; no apto para produccion orientada al publico sin guardrails externos.
- Riesgo de alucinacion inherente a modelos de ~31B; no se documentan mitigaciones especificas.
- Solo idioma ingles declarado; el rendimiento en castellano no esta garantizado.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que limita la distribucion automatica en pipelines.
- La licencia Apache 2.0 declarada puede entrar en conflicto con las condiciones del modelo Gemma subyacente; conviene verificar los terminos del modelo base antes de uso comercial.
- No se documentan benchmarks ni evaluaciones de calidad de las cuantizaciones; el rendimiento real puede diferir del modelo en precision completa.
- El tag `research` sugiere que el autor lo orienta a investigacion, no a despliegue productivo.

## Enlaces

- Hugging Face: https://huggingface.co/richardyoung/gemma-4-31B-it-SOM-heretic-GGUF
- Modelo base: https://huggingface.co/richardyoung/gemma-4-31B-it-SOM-heretic
- No se han encontrado en la informacion proporcionada papers, blogs, repositorios o demos adicionales.
