# tjarvis91/Q-Meeting-50M-Sovereign

## Resumen
Q-Meeting-50M-Sovereign es un checkpoint de investigacion archivado de aproximadamente 50 millones de parametros, desarrollado por Thomas D. Jarvis (JE Horizon LLC) dentro de la familia Qovaryx. Su tarea prevista es estructurar notas de reunion aportadas por el usuario, convirtiendo texto de reuniones en resumenes y elementos de accion. Forma parte de un conjunto de diez especialistas estrechos de ~50M de parametros (Q-RAG, Q-Triage, Q-DocCite, Q-Invoice, Q-ToolCall, Q-FinCite, Q-CmdSafe, Q-SheetExtract y Q-Coder), disenados para inferencia local.

El modelo es un decoder personalizado de solo decoder, con ancho 512, 12 capas y vocabulario de 32.000 tokens, afinado a partir de la base `tjarvis91/qovaryx-50m-scratch-base`. Es relevante como artefacto de investigacion sobre especializacion de modelos muy pequenos para tareas estructuradas; sin embargo, el autor indica explicitamente que esta archivado, no se ejecuta en ningun instalador de escritorio en produccion y no constituye un lanzamiento de `AutoModel` de Transformers.

La publicacion es de junio de 2026 y el repositorio ocupa unos 0,2 GB. La evaluacion se limita a un fixture interno de 60 filas, con resultados que no respaldan afirmaciones de precision general ni de preparacion para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder personalizado de solo decoder (`FinanceDecoder`/`DecoderConfig` de `bleeding_edge.model.decoder`), ancho 512, 12 capas |
| Parametros totales | ~50M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`pytorch_model.pt`); no es safetensors ni GGUF |
| Vocabulario | 32.000 tokens (`tokenizer.json` propio) |
| Modelo base | `tjarvis91/qovaryx-50m-scratch-base` (finetune) |
| Descargas / likes | 107 descargas / 0 likes |

## Arquitectura y entrenamiento
La arquitectura es un decoder transformer de solo decoder de implementacion propia, no estandar de Transformers. Segun el `config.json` descrito en la model card, tiene ancho de 512, 12 capas y un vocabulario de 32.000 tokens. El cargador historico importa `FinanceDecoder` y `DecoderConfig` del paquete `bleeding_edge.model.decoder`, que no se distribuye en el repositorio; el autor advierte que el runtime compilado de Q-Office-Suite no sustituye a la instalacion del paquete fuente.

El checkpoint procede de un finetune sobre `tjarvis91/qovaryx-50m-scratch-base`. El autor advierte que la base publica de inicializacion aleatoria es un artefacto separado y que su vocabulario y pesos no son intercambiables con esta publicacion; debe usarse el `tokenizer.json` y la configuracion de este checkpoint conjuntamente. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO. El paquete de codigo fuente y el tokenizador deben emplearse juntos; el repositorio no incluye el paquete fuente necesario para la carga.

## Capacidades
- Estructuracion de texto de reunion en notas y elementos de accion (tarea prevista, no garantizada).
- Generacion de texto en ingles.
- Formato de salida orientado a JSON (la metrica de evaluacion es `json_content`).
- No hay evidencia en la informacion disponible de soporte de tool calling, function calling, modo de razonamiento, agentes multi-paso, vision, audio ni capacidades multilingues.
- Especialista de tarea estrecha: no es un modelo de proposito general.

## Casos de uso
- Extraccion de elementos de accion de actas: el modelo recibe transcripciones o notas de reunion y genera una lista estructurada de acciones; su tamano de ~50M permite ejecutarlo en local, aunque la fiabilidad fuera del fixture interno no esta demostrada.
- Resumen de reuniones internas con esquema fijo: util para prototipos que necesiten un formato JSON constante, siempre que se valide cada salida contra la fuente.
- Evaluacion de investigacion sobre especializacion: sirve como referencia para comparar checkpoints de ~50M en tareas de extraccion estructurada.
- Pruebas de inferencia local en entornos con recursos minimos: el checkpoint de 0,2 GB es adecuado para experimentos en CPU o GPU de gama baja, aunque requiere el paquete fuente `bleeding_edge.model.decoder`.
- Generacion de borradores de minutas para revision humana: el autor indica que deben revisarse nombres, decisiones y acciones asignadas contra el texto original.
- Estudio de calibracion estadistica: el caso ilustra el uso de intervalos de Clopper-Pearson para muestras pequenas, con un intervalo 95% exacto de [0,940, 1,000] para 60/60.
- No se recomienda su uso en flujos de produccion ni como senal financiera: el autor especifica que la clasificacion no equivale a senal de trading.

## Benchmarks y rendimiento
El unico dato publicado corresponde a un fixture interno de retencion de `n = 60` filas con la metrica `json_content`: 60/60 exactos (`mean = 1.000`). El bootstrap de varianza cero produjo `ci_lower = 1.0`, pero el autor advierte que no debe citarse como cota de confianza; el intervalo binomial de Clopper-Pearson del 95% bilateral exacto es [0,940, 1,000].

| Evaluacion | Muestra | Metrica | Resultado | Intervalo 95% |
|---|---|---|---|---|
| Fixture interno de retencion | 60 filas | `json_content` | 60/60 (media 1,000) | [0,940, 1,000] (Clopper-Pearson exacto) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor senala que una muestra de 60 filas no establece el rendimiento en entradas arbitrarias, documentos no familiares, esquemas distintos o flujos desplegados.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la informacion proporcionada; con ~50M de parametros en precisión completa el checkpoint ocupa unos 0,2 GB en disco, pero no se indica la huella en memoria ni el formato de ejecucion.
- GPU recomendadas: no disponible; el autor lo describe como orientado a inferencia local, sin especificar modelos de GPU.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible.
- Opciones de despliegue: no es un lanzamiento `AutoModel` de Transformers; requiere el paquete fuente `bleeding_edge.model.decoder` (no incluido en el repositorio). No se documentan soportes de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Q-Meeting-50M-Sovereign | ~50M | no disponible | 60/60 en fixture interno (`json_content`) | Apache-2.0 | Hugging Face, checkpoint PyTorch con dependencia de paquete fuente externo |
| Q-RAG-50M-Sovereign | ~50M | no disponible | no disponible | no disponible | Hugging Face (mismo suite) |
| Q-ToolCall-50M-Sovereign | ~50M | no disponible | no disponible | no disponible | Hugging Face (mismo suite) |
| Q-Coder-50M-Sovereign | ~50M | no disponible | no disponible | no disponible | Hugging Face (mismo suite) |

Los modelos comparables del mismo suite tienen tareas distintas y no se han publicado sus resultados en la informacion disponible. No se dispone de comparativas con modelos de otra familia.

## Limitaciones y advertencias
- Artefacto archivado: el autor lo califica como exploracion archivada que no se ejecuta en ningun instalador de escritorio en produccion.
- Evaluacion limitada: 60/60 en un fixture interno de 60 filas no establece precision general; el intervalo 95% exacto es [0,940, 1,000] y el `ci_lower = 1.0` del bootstrap no debe citarse.
- Riesgo de omision o invencion: el autor indica que pueden faltar o inventarse detalles; deben revisarse nombres, decisiones y acciones asignadas contra la fuente.
- Dependencia de codigo no incluida: la carga depende de `bleeding_edge.model.decoder`, ausente del repositorio; el runtime compilado de Q-Office-Suite no sustituye a la instalacion del paquete fuente.
- Incompatibilidad de artefactos: el vocabulario y los pesos de la base `qovaryx-50m-scratch-base` no son intercambiables con este checkpoint; debe usarse el tokenizador y la configuracion propios.
- Idioma: solo ingles; no hay evidencia de capacidades multilingues.
- Contexto y cuantizacion no documentados: no se especifica la longitud maxima de contexto ni formatos de cuantizacion disponibles.
- Licencia: Apache-2.0 en los metadatos, pero el autor no certifica la procedencia o licencia de cada ejemplo historico de entrenamiento, componente de runtime o dependencia aguas abajo.
- Uso financiero: la clasificacion no equivale a senal de trading ni a recomendacion de inversion; las puntuaciones del fixture no implican pronostico financiero ni ventaja operativa.
- Despliegue: no es un lanzamiento `AutoModel` de Transformers y no se documentan pipelines estandar de servido.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/tjarvis91/Q-Meeting-50M-Sovereign
- Revision archivada: https://huggingface.co/tjarvis91/Q-Meeting-50M-Sovereign/tree/1a7fd9124950968a27827593ba62faf4db85c919
- Coleccion JE Horizon en Hugging Face: https://huggingface.co/collections/Qovaryx/je-horizon-research-6b1c996092de2f0b69077b48
- Q-RAG-50M-Sovereign: https://huggingface.co/tjarvis91/Q-RAG-50M-Sovereign
- Q-Triage-50M-Sovereign: https://huggingface.co/tjarvis91/Q-Triage-50M-Sovereign
- Q-DocCite-50M-Sovereign: https://huggingface.co/tjarvis91/Q-DocCite-50M-Sovereign
- Q-Invoice-50M-Sovereign: https://huggingface.co/tjarvis91/Q-Invoice-50M-Sovereign
- Q-ToolCall-50M-Sovereign: https://huggingface.co/tjarvis91/Q-ToolCall-50M-Sovereign
- Q-FinCite-50M-Sovereign: https://huggingface.co/tjarvis91/Q-FinCite-50M-Sovereign
- Q-CmdSafe-50M-Sovereign: https://huggingface.co/tjarvis91/Q-CmdSafe-50M-Sovereign
- Q-SheetExtract-50M-Sovereign: https://huggingface.co/tjarvis91/Q-SheetExtract-50M-Sovereign
- Q-Coder-50M-Sovereign: https://huggingface.co/tjarvis91/Q-Coder-50M-Sovereign
- Web de JE Horizon: https://jehorizon.com
- Articulos de investigacion JE Horizon: https://jehorizon.com/research/
- Resumenes y citas en GitHub: https://github.com/jarvist0254/research
- Notas publicas de investigacion: https://github.com/thron-j/qovaryx-ai-research
- Aplicacion Qovaryx (ETF rebalancer, no relacionada con este checkpoint): https://jehorizon.com/qovaryx/
- Metodologia de Qovaryx: https://jehorizon.com/qovaryx/methodology/
- Registro de superficies y autoridad: https://jehorizon.com/status/
- Informacion de la empresa: https://jehorizon.com/llms.txt
- Discord de la comunidad (enlaces en la model card, no disponibles como URL directa)
- Soporte: support@jehorizon.com
