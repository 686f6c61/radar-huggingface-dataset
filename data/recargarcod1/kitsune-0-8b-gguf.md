# recargarcod1/Kitsune-0.8B-GGUF

## Resumen

Kitsune 0.8B (versión SemVer 1.2.0) es una adaptación del modelo base `unsloth/Qwen3.5-0.8B` publicada en formato GGUF por el usuario `recargarcod1`. Se presenta como el modelo local gratuito del proyecto Kitsune, consumido por el host embebido "Kitsune Power", que ejecuta inferencia con `llama.cpp` a través de `llama-cpp-2` sin dependencias de ejecutables externos. El repo incluye una cuantización `q4_k_m` de un modelo de 772.845.888 parámetros totales (aproximadamente 0,77 mil millones).

El modelo se regenera semanalmente mediante un ciclo denominado Data Flywheel: un proceso de afinado iterativo que parte de la base `unsloth/Qwen3.5-0.8B` y mezcla trayectorias de la comunidad verificadas y sanitizadas (un 70% nuevas y un 30% de base curada). Según la model card, la versión 1.2.0 reporta una mejora de +68,0 puntos en `score_global` respecto a la versión 1.1.0, calculada sobre 20.000 trayectorias (14.000 nuevas y 6.000 de base).

Su relevancia es acotada: se trata de un modelo pequeño de tipo conversacional, pensado para ejecución local en cliente y actualización automática por revisión de `main` del repositorio, más que para competiciones de benchmarks. La información pública sobre arquitectura interna, licencia, idiomas y resultados de evaluación es muy limitada: la card solo aporta metadatos del ciclo de flywheel y del archivo GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base derivado de Qwen3.5-0.8B; familia de transformer no confirmada en la card) |
| Parametros totales | 772.845.888 (metadatos del Hub) |
| Parametros activos | no aplica (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q4_k_m en el archivo publicado (`Kitsune-0.8B-Q4_K_M.gguf`); otros tipos no disponibles |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | GGUF (libreria llama.cpp) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura más allá de indicar que el modelo base es `unsloth/Qwen3.5-0.8B` y que la inferencia se realiza con `llama.cpp` mediante `llama-cpp-2`. Con 772.845.888 parámetros y los tags `qwen3.5`, se previsiblemente corresponde a la familia Qwen3.5 en tamaño 0.8B, pero no se detalla si emplea atención completa estándar, técnicas de atención lineal o decodificación especulativa. Tampoco se documenta el número de capas, dimensiones ocultas, cabezas de atención ni el vocabulario.

En cuanto al entrenamiento, el procedimiento descrito es un ciclo de Data Flywheel semanal que parte de la base limpia `unsloth/Qwen3.5-0.8B` y afina con trayectorias "verificadas y sanitizadas" de la comunidad. La versión 1.2.0 se generó con 20.000 trayectorias, de las cuales 14.000 son nuevas y 6.000 proceden de la base curada. No se especifica el número de tokens totales consumidos, la composición del dataset, ni si se emplearon técnicas de RLHF, DPO u otras fases de alineamiento. Tampoco se indica el método de cuantización empleado para generar el archivo `q4_k_m` (por ejemplo, si es llama.cpp quantization estándar con `imatrix` o sin ella).

## Capacidades

- Generación de texto de tipo conversacional (tag `conversational`), orientada a diálogo multi-turno.
- Compatible con endpoints (tag `endpoints_compatible`), lo que sugiere integración con APIs de estilo OpenAI.
- Ejecución local en `llama.cpp` y en el host embebido Kitsune Power (`llama-cpp-2`).
- Actualización automática del modelo en cliente: los clientes descargan la última revisión de `main` en segundo plano y la aplican en el siguiente turno.
- Sin evidencia publicada de soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión o audio.
- Capacidades multilingües: no disponibles.
- Modo "thinking" o etiquetas think: no mencionado en la información proporcionada.

## Casos de uso

- **Asistente conversacional embebido en aplicación de escritorio:** un modelo de ~0,77B en cuantización `q4_k_m` (repo de 2,6 GB, archivo inferior a ese tamaño presuntamente) puede cargarse en el propio proceso con `llama-cpp-2` sin depender de ejecutables externos, lo que encaja en aplicaciones cliente con presupuesto de RAM reducido.
- **Despliegue en endpoints compatibles:** el tag `endpoints_compatible` sugiere que puede servirse tras APIs compatibles con OpenAI en `llama.cpp server` y consumirse desde aplicaciones web o móviles.
- **Pruebas de ciclos de Data Flywheel y ajuste iterativo:** útil para equipos que quieran experimentar con el bucle de regeneración semanal a partir de trayectorias propias, ya que la card documenta versionado SemVer, `flywheel_meta.json` y `version.json`.
- **Aplicaciones offline con presupuesto de memoria estricto:** el modelo puede ejecutarse en portátiles con GPU integrada o incluso en CPU, dado el tamaño reducido, aunque no se han publicado cifras de throughput.
- **Integración en prototipos con actualización automática de modelo:** el mecanismo de descarga en segundo plano de la última revisión de `main` permite actualizar pesos sin reiniciar la aplicación, patrón útil para pruebas A/B de versiones.
- **Generación de texto corto para tareas ligeras (resúmenes breves, reescritura, completado de diálogo):** por su tamaño y naturaleza conversacional, encaja en pipelines de bajo coste donde no se requiere razonamiento complejo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

La card únicamente menciona un `score_global` interno con una mejora de +68,0 puntos frente a la versión 1.1.0, sin especificar la métrica, el conjunto de evaluación ni el valor absoluto. No hay datos comparables con otros modelos.

## Requisitos de hardware

- **VRAM estimada:** no disponible explícitamente. Como referencia orientativa, un modelo de ~0,77B en `q4_k_m` suele ocupar menos de ~700 MB de pesos y adicionalmente el contexto en KV cache (no calculable aquí por falta de parámetros de arquitectura).
- **GPU recomendadas:** no disponibles en la información proporcionada. Por tamaño, cabría en GPUs consumer con 4 GB o menos de VRAM (p. ej., GTX 1650, RTX 3050 6 GB, iGPU modernas), sujeto a confirmar configuración de contexto.
- **Cabe en consumer GPU:** previsiblemente sí, por tamaño de pesos, aunque no hay datos oficiales.
- **Opciones de despliegue:** `llama.cpp` (librería principal declarada), `llama-cpp-2` y el host embebido Kitsune Power. Otros runtimes (Ollama, vLLM, TGI) no se mencionan; `Ollama` y `LM Studio` pueden cargar GGUF, pero no está documentado por el autor.
- **Latencia y throughput:** no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Kitsune 0.8B (este) | 772.845.888 | no disponible | no disponible | GGUF (q4_k_m) | Hugging Face, 0 descargas, 0 likes |
| `unsloth/Qwen3.5-0.8B` (base) | no disponible en la información | no disponible | no disponible aquí (consultar repo base) | safetensors presumiblemente | Hub (enlazado como base) |
| Alternativas de ~0,8B en GGUF (p. ej., derivados de Qwen/Llama en ese rango) | no disponible en la información | no disponible | no disponible | GGUF | no disponible |

No hay datos suficientes para una comparativa de rendimiento: la card no publica benchmarks ni métricas estandarizadas frente a otros modelos. La única comparación cuantitativa es interna (+68,0 pts en `score_global` frente a la versión 1.1.0 del propio Kitsune).

## Limitaciones y advertencias

- **Licencia no especificada:** la card no indica licencia del modelo derivado; en uso comercial o redistribución se debe consultar la licencia del modelo base `unsloth/Qwen3.5-0.8B` y confirmar compatibilidad con la distribución del GGUF.
- **Sin datos de idiomas ni cobertura multilingüe:** no se indica qué idiomas domina; el comportamiento fuera del idioma de las trayectorias de entrenamiento es desconocido.
- **Entrenamiento basado en trayectorias de comunidad "verificadas y sanitizadas":** no se describe el método de verificación ni de sanitización, lo que introduce riesgo de sesgos, datos personales residuales o alucinaciones dependientes de la calidad de las trayectorias.
- **Sin benchmarks públicos:** no hay mediciones independientes de calidad; el `score_global` es una métrica interna sin detalle.
- **Contexto no documentado:** se desconoce la ventana máxima soportada, lo que impide planificar tareas de contexto largo.
- **Repositorio sin tracción:** 0 descargas y 0 likes en el momento de la consulta, lo que sugiere ausencia de validación por terceros.
- **Riesgo de alucinación esperable en modelos de ~0,8B:** para razonamiento complejo o matemáticas, la precisión será previsiblemente limitada, aunque no se aportan datos.
- **Actualización automática por `main`:** el mecanismo de descarga en segundo plano de la última revisión de `main` implica que los pesos en cliente pueden cambiar sin intervención del usuario; conviene fijar una revisión concreta por SHA-256 (`441945cf0e3b73331bbd95001cafcabceb7546cfd98b66a25c72f08bb5502523` en la versión 1.2.0) para entornos de producción.
- **Nombre de archivo estable sin versión:** `Kitsune-0.8B-Q4_K_M.gguf` no lleva el número de versión; la versión debe leerse de `version.json` y `flywheel_meta.json`, lo que puede complicar la trazabilidad si solo se dispone del archivo.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/recargarcod1/Kitsune-0.8B-GGUF
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-0.8B
- Documentación de `llama.cpp`: https://github.com/ggml-org/llama.cpp
- Documentación de `llama-cpp-2` (binding Rust): https://github.com/utilityai/llama-cpp-rs
- Ficheros de versión citados en la card: `version.json` y `flywheel_meta.json` dentro del repositorio del modelo.
