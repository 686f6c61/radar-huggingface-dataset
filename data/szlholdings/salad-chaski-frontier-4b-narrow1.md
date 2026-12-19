# SZLHOLDINGS/salad-chaski-frontier-4b-narrow1

## Resumen

`salad-chaski-frontier-4b-narrow1` es un adaptador PEFT (LoRA) publicado por SZLHOLDINGS sobre el modelo base `Qwen/Qwen3.5-4B`. No se distribuyen pesos completos del modelo, sino un conjunto de pesos de adaptador en formato safetensors que debe cargarse sobre el modelo base mediante la libreria `peft`. El repositorio se describe a si mismo como un artefacto historico y reemplazado ("historical/superseded frontier artifact") dentro del linaje interno de SZL Holdings.

El modelo resuelve, en principio, tareas de generacion de texto en el dominio del "estate" de SZL Holdings, aunque la model card no documenta el dataset de entrenamiento, el objetivo de ajuste ni las capacidades resultantes. La relevancia practica es limitada: el repositorio registra cero descargas y cero "likes", el tamano del repo es de 0.0 GB y no se publican benchmarks ni evaluaciones. Su interes es principalmente como ejemplo de gobernanza de artefactos (escaneo de secretos, auditoria de linaje y verificacion de carga en CPU), no como modelo de proposito general.

La arquitectura subyacente es la del modelo base Qwen3.5-4B (transformer decoder-only de aproximadamente 4.000 millones de parametros), pero el adaptador no anade parametros al modelo en tiempo de inferencia mas alla de los pesos LoRA. No hay informacion disponible sobre el rango, los modulos objetivo ni la configuracion exacta del adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT (LoRA) sobre transformer decoder-only Qwen3.5-4B |
| Parametros totales | No disponible (adaptador; el modelo base tiene aproximadamente 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3.5-4B; no documentada en la card) |
| Tipos de cuantizacion | No disponible (el ejemplo de carga usa bfloat16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT, subcarpeta `final/`) |

## Arquitectura y entrenamiento

El artefacto es un adaptador PEFT que se carga sobre `Qwen/Qwen3.5-4B` con `PeftModel.from_pretrained(..., subfolder="final")`. La model card no especifica el tipo exacto de adaptador (LoRA, QLoRA, DoRA), el rango, el alpha, los modulos objetivo ni la tasa de aprendizaje. Tampoco documenta el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o SFT.

La unica evidencia operativa publicada es una "receipt" de verificacion en CPU fechada el 2026-12-08T03:08:52Z, en la que se cargaron adaptador y tokenizador desde el repo y se ejecuto una generacion. La salida de muestra registrada es `'Thinking Process:\n\n1.  **'`, lo que sugiere que el ajuste induce un patron de razonamiento con etiquetas think, aunque no se aporta ninguna evaluacion de calidad. El repositorio declara 31 ficheros y 1 fichero de pesos, con escaneo de secretos sin hallazgos sobre texto e historial git.

## Capacidades

- Generacion de texto autoregresiva mediante el modelo base Qwen3.5-4B mas el adaptador.
- Indicios de modo de razonamiento estructurado (la muestra de generacion comienza con un bloque de "Thinking Process" y etiquetas think), sin evaluacion publicada.
- Carga y ejecucion verificadas en CPU con `transformers` y `peft` en precision bfloat16.
- Soporte de tool calling, agentes, vision, audio o multilingueismo: no disponible en la informacion proporcionada.
- Capacidades de codigo y matematicas: no disponibles de forma especifica para este adaptador.

## Casos de uso

- Auditoria de linaje de artefactos: el repositorio sirve como caso de estudio para verificar que un adaptador PEFT se carga correctamente sobre su modelo base y que el proceso de escaneo de secretos no encuentra hallazgos.
- Reproduccion de verificaciones en CPU: el quickstart documentado permite reproducir una carga y generacion minima en un entorno sin GPU, util para pipelines de validacion de artefactos internos.
- Pruebas de regresion de adaptadores: puede emplearse como referencia historica para comparar el comportamiento de la linea "frontier" actual frente a esta version reemplazada.
- Experimentacion con ajuste sobre Qwen3.5-4B: sirve como plantilla de estructura de repositorio (subcarpeta `final/`, safetensors, tokenizador incluido) para publicar adaptadores propios.
- Evaluacion de gobernanza de modelos: el modelo encaja en flujos de auditoria que exigen trazabilidad de procedencia, conteo de ficheros y registro de descargas.
- Docencia sobre PEFT: ejemplo minimo de carga de un adaptador con `PeftModel` y tokenizador desde el mismo repo.

No se recomienda su uso en produccion para atencion al cliente, generacion de codigo, agentes o cualquier tarea de proposito general, dado que no hay evaluaciones ni documentacion de capacidades.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al cargar el modelo base Qwen3.5-4B en bfloat16 se requieren aproximadamente 8 GB de VRAM, mas el pequeno sobrecoste del adaptador LoRA.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano del modelo base, cabria en GPUs consumer con 12-16 GB (por ejemplo RTX 3060 12 GB, RTX 4070, RTX 4090) y en GPUs de datacenter (A100, H100) sin problema.
- Cabe en GPU consumer: si, siempre que se disponga de al menos 8-12 GB de VRAM para el modelo base en bfloat16 o cuantizado.
- Opciones de despliegue: `transformers` + `peft` (verificado en CPU); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI. La cuantizacion a GGUF no esta soportada por el formato de adaptador PEFT sin fusion previa con el modelo base.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| salad-chaski-frontier-4b-narrow1 | Adaptador sobre Qwen3.5-4B | No disponible | Apache 2.0 | Publico, 0 descargas | Artefacto historico reemplazado |
| Qwen/Qwen3.5-4B | Aproximadamente 4B | No disponible en esta ficha | No disponible en esta ficha | Publico | Modelo base sobre el que se aplica el adaptador |
| Adaptadores PEFT genericos sobre Qwen3.5-4B | Adaptador | Heredado del base | Variable | Variable | No se dispone de comparativa cuantitativa |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- El propio autor marca el modelo como "historical/superseded", reemplazado por la linea frontier actual; no debe usarse como modelo vigente.
- Cero descargas y cero "likes" en el momento de la auditoria; es un artefacto interno sin validacion externa.
- No hay benchmarks, evaluaciones ni documentacion de capacidades especificas del adaptador.
- No se documenta el dataset de entrenamiento ni el metodo de ajuste, por lo que no se pueden evaluar sesgos ni riesgos de alucinacion de forma informada.
- El ejemplo de generacion publicado es un fragmento truncado (`'Thinking Process:\n\n1.  **'`), sin evidencia de calidad de la salida completa.
- Requiere cargar el modelo base Qwen3.5-4B ademas del adaptador; no es un modelo autocontenido.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de evaluaciones hace desaconsejable su despliegue en produccion sin validacion propia.
- No hay informacion sobre idiomas soportados ni sobre el comportamiento fuera del dominio de ajuste.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SZLHOLDINGS/salad-chaski-frontier-4b-narrow1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Indice del estate: https://huggingface.co/datasets/SZLHOLDINGS/commander-bridge
- Registro de auditoria (wave-logs): https://huggingface.co/SZLHOLDINGS/wave-logs
- Organizacion en GitHub: https://github.com/szl-holdings
