# SZLHOLDINGS/salad-chaski-frontier-4b-narrow1

## Resumen

salad-chaski-frontier-4b-narrow1 es un adaptador PEFT publicado por SZLHOLDINGS sobre el modelo base Qwen/Qwen3.5-4B. Se distribuye como un artefacto de la "estate" interna de SZL Holdings, con metadatos de auditoría (szl-estate, adapter, szl-audit:2026-12-21) y licencia Apache 2.0. No es un modelo completo: contiene únicamente los pesos del adaptador (delimitados como LoRA/PEFT por la librería `peft`), y requiere cargar el modelo base Qwen3.5-4B para su uso.

El modelo se presenta explícitamente en su model card como un artefacto histórico ya superado ("historical/superseded frontier artifact"). Su relevancia práctica es limitada: registra 0 descargas y 0 likes en Hugging Face, el tamaño del repositorio aparece como 0.0 GB y los archivos del adaptador están ubicados en la subcarpeta `final/`, no en la raíz. La model card incluye una receta de carga verificada en CPU y una generación de ejemplo que sugiere un modo de razonamiento textual.

Al ser un adaptador sobre un modelo de 4B parámetros, su interés principal es documental: muestra un patrón de despliegue PEFT con subcarpeta, con trazabilidad de auditoría interna. No hay información pública sobre datos de entrenamiento, benchmarks, idiomas soportados ni hiperparámetros del adaptador.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT (LoRA) sobre transformer causal Qwen/Qwen3.5-4B; arquitectura interna del adaptador no disponible |
| Parametros totales | No disponible (adaptador PEFT; tamaño del repo: 0.0 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (heredada del modelo base Qwen/Qwen3.5-4B, no especificada en la ficha) |
| Tipos de cuantizacion | No disponible; la carga verificada usa bfloat16 sobre el modelo base |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería PEFT), ubicados en la subcarpeta `final/` |
| Modelo base | Qwen/Qwen3.5-4B |
| Librería | peft |
| Tamaño del repositorio | 0.0 GB |
| Etiqueta de auditoría | szl-audit:2026-12-21 |
| Fecha de creación | 2026-11-24 |
| Última actualización | 2026-12-24 |

## Arquitectura y entrenamiento

El artefacto es un adaptador PEFT (tipo LoRA, según la librería declarada `peft` y la etiqueta `szl-kind:adapter`) montado sobre el transformer causal Qwen/Qwen3.5-4B. No se publica en la ficha el rango del adaptador, las capas a las que se aplica, el módulo objetivo (`target_modules`) ni los hiperparámetros de entrenamiento. La carga verificada en la model card indica que el adaptador se aplica mediante `PeftModel.from_pretrained` sobre el modelo base cargado en bfloat16, con subcarpeta `final/`.

No hay información sobre el corpus de entrenamiento, el volumen de tokens, la composición del dataset ni si se emplearon técnicas de alineamiento como RLHF o DPO. La model card registra una verificación de operatividad en CPU con fecha 2026-12-08 y una generación de ejemplo que comienza con el texto "Thinking Process:\n\n1.  **", lo que sugiere que el adaptador induce o mantiene un patrón de razonamiento estructurado (etiquetas think y pensamiento por pasos), aunque no se documenta explícitamente el mecanismo de entrenamiento detrás de ese comportamiento.

Un detalle relevante de gobernanza: el adaptador se declara como "TRAINED ESTATE ARTIFACT" con linaje interno y una auditoría de 31 archivos en el repositorio (1 archivo de pesos), escaneo de secretos sin hallazgos y un historial de versiones que lo marca como superado por la línea frontier actual.

## Capacidades

- Generación de texto condicionada por el adaptador sobre el modelo base Qwen3.5-4B.
- Razonamiento por pasos con salida en formato "Thinking Process" (según la generación de ejemplo de la receta verificada).
- Alineamiento textual específico de la "estate" SZL (comportamiento de estilo no especificado en la ficha).
- Soporte de tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (el formato de ejemplo sugiere pensamiento por pasos, sin garantías documentadas).
- Capacidades multilingües: no disponible.
- Vision o audio: no disponible (pipeline `text-generation`).
- Modo thinking: implicado por la salida de ejemplo, no documentado formalmente.

## Casos de uso

- Reproducción de experimentos PEFT: sirve como plantilla verificada para cargar adaptadores con subcarpeta `final/` sobre Qwen3.5-4B, útil en equipos que replican el patrón de despliegue de SZL Holdings.
- Auditoría de linaje y cumplimiento: el artefacto incluye etiquetas de auditoría y referencias a registros de verificación, por lo que puede emplearse como ejemplo de trazabilidad de modelos en pipelines de gobernanza.
- Investigación sobre adaptadores de razonamiento: el formato "Thinking Process" de la generación de ejemplo permite estudiar cómo un adaptador PEFT modifica el estilo de razonamiento de un modelo base de 4B.
- Pruebas de regresión de cadenas de carga: la receta de carga en CPU es reproducible y puede usarse para validar compatibilidad entre versiones de `transformers`, `peft` y el modelo base Qwen3.5-4B.
- Evaluación comparativa de adaptadores: al ser un artefacto histórico, puede servir como punto de partida frente a adaptadores posteriores de la misma línea frontier.
- Demostración interna de despliegue en CPU: la verificación oficial se ejecutó en CPU, lo que lo hace adecuado para entornos sin GPU en pruebas de integración.
- Base para fine-tuning posterior: al ser un adaptador con licencia Apache 2.0, puede combinarse o extenderse con otros adaptadores siempre que se respeten las licencias del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card únicamente reporta una generación de ejemplo tras la carga del adaptador ("Thinking Process:\n\n1.  **") y una verificación de operatividad en CPU fechada el 2026-12-08, sin métricas de evaluación cuantitativas.

## Requisitos de hardware

- El adaptador en sí ocupa un tamaño despreciable (el repositorio figura como 0.0 GB), por lo que el requisito real lo marca el modelo base Qwen3.5-4B.
- VRAM estimada para el modelo base de 4B: aproximadamente 8-9 GB en bfloat16 y 4-5 GB en cuantización de 4 bits (estimación habitual para transformers de 4B; no confirmada en la ficha).
- GPU recomendadas: una GPU consumer con 8 GB o más (RTX 3070/4060/4070, RTX 4090) es suficiente para el modelo base en bfloat16 o cuantizado; en servidor, A100/H100 no son necesarias para un 4B, aunque pueden usarse.
- Cabe en GPU consumer: sí, en tarjetas con 8 GB o más para bfloat16 y con 6 GB o más si se cuantiza el modelo base.
- Verificación oficial en CPU: la model card confirma una ejecución correcta en CPU con bfloat16 (no apta para producción por latencia).
- Opciones de despliegue: `transformers` + `peft` (ruta documentada). Otras opciones como vLLM, llama.cpp, Ollama o TGI no están documentadas para este adaptador y requieren conversión explícita.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros base | Contexto | Licencia | Disponibilidad pública |
|---|---|---|---|---|---|
| salad-chaski-frontier-4b-narrow1 | Adaptador PEFT (LoRA) | Qwen/Qwen3.5-4B (4B) | No disponible | Apache 2.0 | Sí en HF, 0 descargas |
| Qwen/Qwen3.5-4B | Modelo base completo | 4B | No especificado en esta ficha | No disponible en esta ficha (Qwen suele usar Apache 2.0 para modelos abiertos) | Sí en HF |
| Otros adaptadores PEFT de la "estate" SZL | Adaptadores LoRA | Qwen3.5-4B u otros | No disponible | Apache 2.0 | Sí, sin descargas registradas |
| Modelos abiertos de 4B comparables (p. ej. familia Llama 3.2 3B, Gemma 2 2B/9B) | Modelos completos | 2B-9B | 8K-128K según modelo | Licencias variadas (Llama Community, Gemma Terms, Apache) | Sí |

Comparativa no disponible con datos de rendimiento: no hay benchmarks publicados para este adaptador ni evaluación comparativa frente a alternativas.

## Limitaciones y advertencias

- Artefacto histórico: la propia model card lo declara "historical/superseded frontier artifact", superado por la línea frontier actual; no debe usarse como modelo de referencia de última generación.
- No es un modelo autónomo: solo funciona cargando el modelo base Qwen/Qwen3.5-4B; la carga desde la raíz del repositorio falla, es obligatorio usar `subfolder="final"`.
- Compatibilidad del modelo base: una sección de la model card cita "Qwen/Qwen3.5-9B" como base de ejemplo, mientras que el metadato `base_model` indica Qwen/Qwen3.5-4B. La instrucción fiable es usar el `base_model` registrado en `adapter_config.json`; esa discrepancia documental puede inducir errores de configuración.
- Sin evaluaciones públicas: no hay benchmarks, métricas de alucinación, ni análisis de sesgo. No hay datos sobre idiomas soportados ni longitud de contexto real del adaptador.
- Cero descargas: el repositorio tiene 0 descargas y 0 likes; no existe comunidad que haya validado el artefacto fuera del linaje interno.
- Riesgo de alucinación: no evaluado y, en consecuencia, no mitigado para producción.
- Licencia Apache 2.0 sobre el adaptador, pero el uso comercial depende también de la licencia y términos del modelo base Qwen3.5-4B, que deben verificarse por separado.
- Gobernanza interna: el artefacto incluye referencias a auditorías internas y doctrina de "measured truth" de SZL Holdings; el soporte y las garantías de mantenimiento son propios del emisor, no de un proceso abierto.
- El nombre "narrow1" y la etiqueta "narrow" sugieren un ajuste acotado a un dominio específico no documentado, lo que limita la generalización.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/salad-chaski-frontier-4b-narrow1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Índice de la estate: https://huggingface.co/datasets/SZLHOLDINGS/commander-bridge
- Organización en GitHub: https://github.com/szl-holdings
- Registros de auditoría citados en la model card: repo SZLHOLDINGS/wave-logs (nombre de repositorio, sin URL directa disponible)
