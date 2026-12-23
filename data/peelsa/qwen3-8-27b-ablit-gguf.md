# peelsa/Qwen3.8-27B-ablit-GGUF

## Resumen

`peelsa/Qwen3.8-27B-ablit-GGUF` es un paquete de cuantizaciones en formato GGUF del modelo `peelsa/Qwen3.8-27B-ablit`, una variante del `Qwen/Qwen3.8-27B` de Qwen a la que se ha aplicado una ablación de dirección de rechazo (refusal ablation) mediante proyección de un vector de dirección en una banda de capas intermedias y tardías. El autor, peelsa, distribuye las cuantizaciones bajo licencia Apache 2.0 y declara que no se ha realizado entrenamiento, fine-tuning ni adición de adaptadores: únicamente se han cuantizado los tensores resultantes de la ablación.

El modelo base cuenta con 27.320.697.856 parámetros (aproximadamente 27,3 mil millones) y está orientado a generación de texto conversacional. La relevancia de esta ficha radica en que permite ejecutar un modelo de ese tamaño en hardware de consumo mediante cuantización de 4 a 8 bits, con tamaños de archivo que van de 15,66 GiB (Q4_K_M) a 27,05 GiB (Q8_0). Se trata de un repositorio derivado de terceros, no oficial de Qwen, con cero descargas y cero likes en el momento de la consulta.

La información disponible sobre arquitectura interna, datos de entrenamiento, benchmarks y requisitos de hardware es muy limitada: la model card solo documenta los ficheros GGUF, sus checksums SHA-256, un comando de ejecución con `llama-server` y recomendaciones de muestreo para el modo de razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.8-27B; no se detalla en la informacion proporcionada) |
| Parametros totales | 27.320.697.856 (27,3 B aprox.) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base no cuantizado) |

Tabla de ficheros publicados:

| Fichero | Cuantizacion | Tamano | SHA-256 |
|---|---|---|---|
| `model-Q4_K_M.gguf` | Q4_K_M | 15,66 GiB | `6f9ef68f855386f0718e5d6db111292c04f7dd2b7ad7bba6674eda033917d5d5` |
| `model-Q5_K_M.gguf` | Q5_K_M | 18,19 GiB | `a4ac3107b846f77f597b67e5d6d09d5eaf4cf3577b0f575965db1782caf1d84b` |
| `model-Q6_K.gguf` | Q6_K | 20,89 GiB | `e019b1442ae0c96098b35d5082b586f9a800605bfd14c9a152ec6d4aab979f6a` |
| `model-Q8_0.gguf` | Q8_0 | 27,05 GiB | `9a6db46325ae11d64ae5d5dab1a28e8e415554a55e807de8399244396b91ec78` |

Tamano total del repositorio: 87,8 GB.

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base `Qwen/Qwen3.8-27B` (tipo de transformer, número de capas, dimensiones de atención, mecanismo de atención, etc.). Lo único documentado es el procedimiento de derivación: la variante `ablit` se obtuvo proyectando una única dirección de rechazo fuera de los pesos del modelo base, en una banda de capas que el autor describe como "limpia, de intermedias a tardías". Según la autodeclaración de Peelsa, no hubo entrenamiento, fine-tuning, adaptadores ni código añadido; los ficheros contienen únicamente tensores, metadatos y la plantilla de chat sin modificar del modelo base.

Las cuantizaciones GGUF se generaron directamente a partir de los pesos de `peelsa/Qwen3.8-27B-ablit` en los cuatro niveles indicados. No se proporcionan datos sobre número de tokens de entrenamiento, composición del dataset, uso de RLHF o DPO, ni innovaciones técnicas del modelo base. La model card menciona que el modelo tiende a deliberar extensamente dentro de bloques de etiquetas think con el muestreo por defecto, lo que sugiere la presencia de un modo de razonamiento explícito en la plantilla de chat, aunque no se detalla su funcionamiento.

## Capacidades

- Generación de texto conversacional en modo multi-turno (pipeline `text-generation`, tag `conversational`).
- Modo de razonamiento con etiquetas think, desactivable mediante el parámetro `enable_thinking: false` de la plantilla de chat.
- Ajuste del comportamiento de razonamiento mediante parámetros de muestreo: `presence_penalty` de 1,0 a 1,5, `temperature` 0,6, `top_p` 0,95, `top_k` 20 y presupuesto de `max_tokens` de 8192 o superior.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (el campo de idiomas aparece como no disponible).
- Capacidades de visión, audio u otras modalidades: no disponibles.
- Comportamiento de rechazo reducido por ablación de una dirección en capas intermedias y tardías (según la autodeclaración del autor).

## Casos de uso

- Despliegue local en estación de trabajo con GPU de consumo: usar `model-Q4_K_M.gguf` (15,66 GiB) con `llama-server -m model-Q4_K_M.gguf -ngl 99` permite servir el modelo en una GPU con 16-24 GB de VRAM, sin depender de APIs externas.
- Asistente conversacional con razonamiento controlable: activar o desactivar el modo think según la tarea; para respuestas rápidas usar `enable_thinking: false` y para tareas complejas mantenerlo con `max_tokens` de 8192 o más y los parámetros de muestreo recomendados.
- Evaluación de técnicas de ablación de rechazo: el repositorio sirve como material de estudio para investigadores que quieran comparar el comportamiento del modelo base frente a la variante con la dirección de rechazo proyectada fuera, verificando los checksums SHA-256 publicados.
- Integración en pipelines de generación de texto con endpoints compatibles: el tag `endpoints_compatible` indica que los ficheros pueden servirse a través de interfaces compatibles con la API de endpoints, útil para prototipos de backend conversacional.
- Experimentación con cuantizaciones en distintos niveles de precisión: los cuatro ficheros permiten medir el compromiso entre calidad y tamaño (de 15,66 GiB en Q4_K_M a 27,05 GiB en Q8_0) en el mismo modelo.
- Servicio de chat en entornos con requisitos de licencia permisiva: al estar bajo Apache 2.0, puede integrarse en productos comerciales sin restricciones copyleft, siempre que se cumplan las obligaciones de atribución de la licencia.
- Reproducción y auditoría de artefactos: los checksums SHA-256 permiten verificar la integridad de cada fichero GGUF antes de su despliegue en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamaño del fichero GGUF más la memoria de contexto y overhead del runtime. Orientativamente, 16-18 GB para Q4_K_M (15,66 GiB), 19-21 GB para Q5_K_M (18,19 GiB), 21-23 GB para Q6_K (20,89 GiB) y 28-30 GB para Q8_0 (27,05 GiB). Estas cifras son estimaciones basadas en el tamaño de los ficheros, no datos publicados por el autor.
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño de los ficheros, Q4_K_M y Q5_K_M encajan en GPUs de consumo de 24 GB (por ejemplo, RTX 4090) con margen limitado; Q8_0 requiere GPUs de 32 GB o superiores (por ejemplo, A100 40 GB, H100).
- Cabe en GPU de consumo: sí, en el caso de Q4_K_M y Q5_K_M en tarjetas de 24 GB; Q6_K y Q8_0 quedan fuera del rango de 24 GB si se quiere cargar el modelo completo en VRAM.
- Opciones de despliegue: `llama-server` (documentado en la model card con el comando `llama-server -m model-Q4_K_M.gguf -ngl 99`); al ser formato GGUF, es compatible con el ecosistema llama.cpp, aunque no se mencionan explícitamente Ollama, vLLM ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `peelsa/Qwen3.8-27B-ablit-GGUF` (este) | 27,3 B | no disponible | sin benchmarks publicados | Apache 2.0 | GGUF, 4 cuantizaciones |
| `peelsa/Qwen3.8-27B-ablit` (modelo padre) | 27,3 B | no disponible | sin benchmarks publicados | Apache 2.0 | pesos sin cuantizar |
| `Qwen/Qwen3.8-27B` (base upstream) | 27,3 B | no disponible | no disponible en la informacion | Apache 2.0 (segun la model card) | pesos oficiales de Qwen |

No se dispone de datos de rendimiento ni de contexto para ninguno de los tres, por lo que la comparativa se limita a parámetros, licencia y formato de distribución. No se han identificado en la información proporcionada otros modelos comparables de la misma categoría.

## Limitaciones y advertencias

- Repositorio derivado no oficial: el modelo procede de un autor individual (peelsa) y no de Qwen; no cuenta con validación externa ni con descargas o likes en el momento de la consulta.
- Ablación de rechazo: la eliminación de una dirección de rechazo puede aumentar la probabilidad de que el modelo responda a solicitudes que el modelo base rechazaría. Esto traslada al operador la responsabilidad de aplicar filtros de contenido y políticas de uso en producción.
- Riesgo de alucinación: no se han publicado evaluaciones de fiabilidad factual; al ser un modelo de 27 B sin benchmarks disponibles, el riesgo de alucinación no está cuantificado.
- Modo de razonamiento verboso: la model card advierte de que, con el muestreo por defecto, el modelo delibera extensamente dentro de bloques de etiquetas think, lo que incrementa el consumo de tokens y la latencia si no se ajustan los parámetros o se desactiva el modo think.
- Contexto e idiomas no documentados: no se indica la longitud de contexto ni la lista de idiomas soportados, lo que impide garantizar su comportamiento en castellano o en contextos largos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero exige conservar los avisos de copyright y la licencia, e incluir el texto de la licencia en las redistribuciones.
- Ausencia de benchmarks: no hay datos publicados de MMLU, HumanEval, GSM8K ni de evaluaciones comparativas, por lo que no se puede verificar la calidad del modelo ni el impacto de la ablación en tareas estándar.
- Tamaño del repositorio: 87,8 GB en total; la descarga completa de las cuatro cuantizaciones requiere espacio en disco considerable.
- Requisitos de VRAM no confirmados: las estimaciones de memoria son orientativas y no proceden de mediciones publicadas por el autor.

## Enlaces

- Repositorio GGUF: https://huggingface.co/peelsa/Qwen3.8-27B-ablit-GGUF
- Modelo padre (ablit): https://huggingface.co/peelsa/Qwen3.8-27B-ablit
- Modelo base upstream: https://huggingface.co/Qwen/Qwen3.8-27B
- Organización del autor: https://huggingface.co/peelsa
