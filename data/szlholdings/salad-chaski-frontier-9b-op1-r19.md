# SZLHOLDINGS/salad-chaski-frontier-9b-op1-r19

## Resumen

`salad-chaski-frontier-9b-op1-r19` es un adaptador PEFT (LoRA, presumiblemente, dado el formato de la librería peft y el tamaño de 0,1 GB del repositorio) publicado por SZLHOLDINGS sobre el modelo base Qwen/Qwen3.5-9B. No es un modelo completo: se carga aplicando el adaptador sobre el checkpoint de Qwen3.5-9B, con los pesos del adaptador almacenados en los subdirectorios `final/` y `ckpt/step_342/`. Se trata de un artefacto interno de un programa denominado "salad-chaski-frontier-9b-op1", descrito por el autor como un programa de frontera "abstention-aware" (consciente de la abstención) sobre Qwen3.5-9B.

La model card se marca explícitamente como "historical frontier rung (superseded, retained for provenance)": r19 está superado por la versión operativa vigente en el momento de la auditoría, SZLHOLDINGS/salad-chaski-frontier-9b-op1-r20-shrink25, y el propio autor indica que se conserva únicamente por trazabilidad. El repositorio tiene 29 archivos, 4 ficheros de pesos y 0 descargas en el momento de la auditoría (2026-12-06), lo que el autor atribuye a que es un artefacto interno de la "estate" y no a un defecto.

Su relevancia práctica es limitada para desarrolladores externos: sirve como referencia de un adaptador PEFT breve (0,1 GB) sobre un modelo de 9B, con una receta de carga verificada en CPU y un historial de auditoría documentado, pero no aporta benchmarks públicos, datos de entrenamiento ni evaluación reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT sobre transformer decoder-only (Qwen/Qwen3.5-9B); arquitectura interna del adaptador no detallada en la model card |
| Parametros totales | No disponible (modelo base Qwen/Qwen3.5-9B; tamaño de parámetros del base no indicado en la información disponible) |
| Parametros activos | No aplica (no se indica que el modelo base sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (la receta usa bfloat16 para el modelo base; no se documentan cuantizaciones del adaptador) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería peft); subdirectorios `final/` y `ckpt/step_342/` |

## Arquitectura y entrenamiento

El artefacto es un adaptador PEFT sobre el modelo base Qwen/Qwen3.5-9B, con la convención estándar de PEFT: `adapter_config.json` en el subdirectorio correspondiente identifica el modelo base y la configuración del adaptador. El repositorio ocupa 0,1 GB y contiene 29 archivos, de los cuales 4 son ficheros de pesos según la auditoría del autor. No se documenta el rango del adaptador, los módulos objetivo (target modules), el hiperparámetro `r` ni si se trata de LoRA, QLoRA o DoRA; tampoco se especifica si el adaptador estuvo congelado o entrenado con el base en precisión completa.

No hay información sobre datos de entrenamiento: número de tokens, composición del dataset, uso de RLHF/DPO o preferencias, ni técnicas de entrenamiento específicas. La única información operativa es de procedencia y auditoría: la receta de carga se ejecutó literalmente en CPU (recibo de carga y generación de 2026-12-08T03:09:09Z), y el escaneo de secretos sobre todos los ficheros de texto y el historial de git no encontró coincidencias (lap108). El programa se describe como "abstention-aware" (orientado a que el modelo reconozca cuándo abstenerse), aunque la model card no detalla qué técnica implementa ese comportamiento. El repositorio se declara superado por r20-shrink25.

## Capacidades

- Generación de texto autoregresiva mediante el modelo base Qwen/Qwen3.5-9B más el adaptador.
- El nombre del programa ("abstention-aware") sugiere un objetivo de calibración de abstención, pero no se documenta ni se verifica en la model card.
- La generación de ejemplo reproducida en la model card muestra una cadena de razonamiento: "Thinking Process:\n\n1. **", coherente con un comportamiento de razonamiento paso a paso heredado del modelo base; no se confirma "thinking mode" explícito ni etiquetas think.
- Soporte de tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no documentadas.
- Visión, audio u otras modalidades: no documentadas.

## Casos de uso

- Investigación en adaptación eficiente sobre modelos de 9B: el repositorio demuestra un parche pequeño (0,1 GB) sobre Qwen3.5-9B y una receta de carga PEFT reproducible; es un ejemplo de patrón de distribución de adaptadores en subcarpetas (`final/`, `ckpt/step_342/`), útil como plantilla para pipelines propios.
- Reproducibilidad y trazabilidad en entornos de auditoría interna: la model card documenta recepción de carga, auditoría de archivos y escaneo de secretos, lo que sirve de referencia para procesos de validación de artefactos en entornos regulados.
- Carga en hardware modesto: al ser un adaptador de 0,1 GB que se combina con el modelo base (y cuya receta se ejecutó en CPU), puede integrarse en espacios de trabajo sin GPUs dedicadas para pruebas de carga y generación de muestra.
- Evaluación comparativa de versiones de un programa de adaptadores (r1x frente a r20): serviría para reprocesar una línea de adaptadores en un marco de linaje, aunque el autor la declara superada.
- Reproducción de la receta de carga en Python: útil para desarrolladores que necesitan un ejemplo mínimo de `AutoModelForCausalLM` + `PeftModel` con `subfolder`, y no un modelo listo para producción.
- Prototipado de razonamiento paso a paso: la muestra de generación sugiere salida en formato "Thinking Process", aprovechable para experimentos de prompt de cadena de pensamiento si se acepta la falta de evaluación.

Nota: dado que el artefacto está marcado como histórico y superado, no se recomienda como componente de producción ni para atención al cliente, generación de código o extracción estructurada sin validación propia y evaluación adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no informa de MMLU, HumanEval, GSM8K ni de evaluaciones del programa "abstention-aware"; únicamente menciona "eval verdicts" alojados en el repositorio SZLHOLDINGS/wave-logs, sin datos cuantitativos en esta ficha.

## Requisitos de hardware

- VRAM estimada: no disponible para el adaptador en sí (0,1 GB de ficheros); el consumo real depende del modelo base Qwen/Qwen3.5-9B, del que la información disponible no da tamaño de parámetros ni presupuesto de memoria. A modo orientativo y no verificado, un modelo denso de 9B en bfloat16 requiere en el entorno de 18 GB de VRAM (pesos en bf16, sin contar caché KV).
- GPU recomendadas: no documentadas. La receta de verificación se ejecutó en CPU.
- ¿Cabe en GPU de consumo?: no se puede afirmar con los datos disponibles; dependerá del presupuesto de VRAM del modelo base y de la cuantización empleada.
- Opciones de despliegue: carga mediante `transformers` + `peft` con subcarpeta (`final/` o `ckpt/step_342/`); no se documenta despliegue con vLLM, llama.cpp, Ollama, TGI ni exportación a GGUF.
- Latencia y throughput: no disponibles. Sólo consta una generación de muestra de 6 caracteres ("Thinking Process:\n\n1. **") en CPU, sin tiempos.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Contexto | Licencia | Estado | Descargas documentadas |
|---|---|---|---|---|---|---|
| SZLHOLDINGS/salad-chaski-frontier-9b-op1-r19 (este) | Adaptador PEFT | Qwen/Qwen3.5-9B | No disponible | Apache 2.0 | Histórico, superado por r20-shrink25 | 0 en auditoría (2026-12-06) |
| SZLHOLDINGS/salad-chaski-frontier-9b-op1-r20-shrink25 | Adaptador PEFT | Qwen/Qwen3.5-9B (según la linha del programa) | No disponible | No disponible en la información | Vigente en auditoría (2026-12-06) | No disponible |
| Qwen/Qwen3.5-9B | Modelo base completo | — | No disponible | No disponible en la información | Activo | No disponible |

No se dispone de alternativas públicas de la misma categoría (adaptadores de abstención sobre Qwen3.5-9B) en la información proporcionada; no se pueden comparar rendimientos sin benchmarks publicados.

## Limitaciones y advertencias

- Estado histórico: la propia model card declara el artefacto como "historical/superseded"; no debe usarse como versión de referencia.
- No es un modelo autónomo: requiere descargar Qwen/Qwen3.5-9B y aplicar el adaptador; la carga directa desde la raíz del repositorio falla y exige indicar `subfolder` (`final/` o `ckpt/step_342/`).
- Ausencia total de evaluación reproducible: sin benchmarks, sin datos de entrenamiento, sin descripción de hiperparámetros del adaptador.
- Riesgo de alucinación: no evaluado; se desconoce si el supuesto comportamiento "abstention-aware" se cumple y con qué tasa de falsos positivos/negativos.
- Sesgos: no documentados; cualquier sesgo provendrá de los datos del modelo base y del adaptador, sin taxonomía publicada.
- Idiomas y contexto: no disponibles; no se puede asegurar soporte multilingüe ni ventana de contexto.
- Restricciones de licencia: Apache 2.0 en el repositorio del adaptador, pero el uso comercial también depende de la licencia del modelo base Qwen/Qwen3.5-9B, no confirmada aquí.
- Trazabilidad: la propiedad del artefacto se gestiona mediante una "governance scorecard" interna de SZL Holdings, con repositorios de registro externos (wave-logs, commander-bridge) que no forman parte de esta ficha.
- 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso externo ni de verificación independiente.

## Enlaces

- Repo Hugging Face: https://huggingface.co/SZLHOLDINGS/salad-chaski-frontier-9b-op1-r19
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio de auditoría/logs citado en la card: https://huggingface.co/datasets/SZLHOLDINGS/wave-logs
- Índice de la estate: https://huggingface.co/datasets/SZLHOLDINGS/commander-bridge
- Organización en GitHub: https://github.com/szl-holdings
- Versión sucesora citada: SZLHOLDINGS/salad-chaski-frontier-9b-op1-r20-shrink25 (sin URL directa en la información disponible; se asume el patrón https://huggingface.co/SZLHOLDINGS/salad-chaski-frontier-9b-op1-r20-shrink25)
