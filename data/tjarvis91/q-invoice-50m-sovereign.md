# tjarvis91/Q-Invoice-50M-Sovereign

## Resumen

Q-Invoice-50M-Sovereign es un checkpoint de investigacion de aproximadamente 50 millones de parametros, desarrollado por Thomas D. Jarvis (JE Horizon LLC) dentro de la familia de especialistas Qovaryx. Su tarea prevista es la extraccion de campos estructurados a partir de texto de facturas ya transcrito: recibe texto de factura y devuelve un JSON con los campos extraidos. No realiza OCR ni renderizado de PDF; esas etapas son componentes externos.

El modelo parte de un decodificador propio (`qovaryx_finance_decoder`) afinado sobre la base `tjarvis91/qovaryx-50m-scratch-base`, con una anchura de 512, 12 capas y un vocabulario de 32.000 tokens. Se distribuye con licencia Apache-2.0, pesos en formato PyTorch (`pytorch_model.pt`) y solo soporta ingles. Su relevancia actual es limitada: el propio autor lo marca como artefacto archivado de investigacion exploratoria, no integrado en ningun instalador de escritorio en produccion y sin evidencia de rendimiento fuera de un conjunto interno de 60 filas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador transformer propio (`qovaryx_finance_decoder`), solo decodificador, 12 capas, anchura 512 |
| Parametros totales | Aproximadamente 50M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo se publica checkpoint PyTorch `pytorch_model.pt`; no hay versiones GGUF ni cuantizadas) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`pytorch_model.pt`); no es un `AutoModel` estandar de Transformers |
| Vocabulario | 32.000 tokens (`tokenizer.json` propio del checkpoint) |
| Biblioteca | PyTorch (`library_name: pytorch`) |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

El modelo es un decodificador de tipo transformer de aproximadamente 50M de parametros, configurado con anchura 512, 12 capas y vocabulario de 32.000 tokens. Es un afinamiento (`base_model_relation: finetune`) del checkpoint base `tjarvis91/qovaryx-50m-scratch-base`, que segun la model card es un artefacto separado inicializado aleatoriamente y con vocabulario y pesos no intercambiables con este release. La carga historica se realiza importando `FinanceDecoder` y `DecoderConfig` desde el paquete `bleeding_edge.model.decoder`, paquete de codigo fuente que no se incluye en el repositorio; el runtime compilado Q-Office-Suite no sustituye a esa instalacion del paquete fuente.

No hay datos publicados sobre el numero de tokens de entrenamiento, la composicion del conjunto de datos, ni sobre el uso de RLHF o DPO. La model card solo indica que la tarea prevista es la extraccion de campos estructurados de facturas y que existe una evaluacion historica sobre un conjunto interno de `n = 60` filas (`metric: json_content`).

## Capacidades

- Extraccion de campos estructurados de texto de factura con salida en formato JSON.
- Generacion de texto en ingles (etiqueta `text-generation` del pipeline).
- Orientado a inferencia local, segun la etiqueta `local-inference`.
- No dispone de soporte de vision: el OCR, el renderizado de PDF y la validacion contable son componentes separados.
- No hay informacion publicada sobre tool calling, function calling, agentes, razonamiento multi-paso, modo pensamiento ni capacidad multimodal.
- Capacidad multilingue: no; solo ingles.

## Casos de uso

- Demo tecnica de extraccion de campos de facturas en texto plano: se introduce la transcripcion de una factura y se obtiene un JSON con los campos; el modelo es adecuado unicamente como referencia academica, dado su tamano reducido y su caracter archivado.
- Experimentos de investigacion sobre decodificadores pequenos especializados en tareas de estructura reconocidas: sirve para reproducir la evaluacion historica sobre textos de facturas y comparar arquitecturas de 50M parametros.
- Prueba de concepto de inferencia local sin GPU dedicada: con 50M de parametros y ~0,2 GB de pesos, se puede ejecutar en CPU y en GPUs de consumo como RTX 3090 o RTX 4090 sin cuantizacion.
- Base para afinar una variante propia: al estar bajo Apache-2.0 y ser un afinamiento del base publico, puede partirse de el para otros dominios de extraccion estructurada, aunque la dependencia del paquete `bleeding_edge.model.decoder` no incluido anade trabajo de ingenieria.
- Evaluacion de riesgos de despliegue: util como ejemplo de task specialist con fiabilidad no establecida (60/60 en un fixture interno) que no debe usarse en flujos contables reales sin validacion adicional.
- Estudio comparativo de especialistas estrechos frente a modelos genericos de mayor tamano en tareas de extraccion de campos.

## Benchmarks y rendimiento

| Metrica | Valor | Ambito |
|---|---|---|
| `json_content` | 60/60 (media 1,000) | Fixture interno de `n = 60` filas |
| Intervalo de confianza binomial 95% exacto (Clopper-Pearson) | [0,940; 1,000] | Calculado por el autor sobre 60/60 |

La model card advierte de que el valor `ci_lower: 1.0` del bootstrap original es degenerado por varianza cero y no debe citarse como cota de confianza; el intervalo valido para 60/60 es [0,940; 1,000]. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con exactitud; con ~50M de parametros y 0,2 GB de pesos en precision completa, el modelo cabe en cualquier GPU actual con menos de 1 GB de VRAM en pesos y deberia poder ejecutarse en CPU.
- GPU recomendadas: no se especifican; por tamano cabe en RTX 3090, RTX 4090, A100, H100 y GPUs de gama entrada como RTX 3060.
- En GPU de consumo: si, dado que el tamano del checkpoint es de 0,2 GB.
- Opciones de despliegue: no hay integracion con vLLM, llama.cpp, Ollama ni TGI. La carga requiere `FinanceDecoder` y `DecoderConfig` del paquete `bleeding_edge.model.decoder`, no incluido, y el modelo no es un `AutoModel` de Transformers.
- Latencia y throughput estimados: no disponible.
- Almacenamiento: alrededor de 0,2 GB para el repositorio completo, incluyendo `pytorch_model.pt`, `config.json`, `tokenizer.json` y `release.json`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Estado |
|---|---|---|---|---|---|
| Q-Invoice-50M-Sovereign | ~50M | No disponible | Extraccion de campos de factura (ingles) | Apache-2.0 | Archivado, investigacion |
| Q-Triage-50M-Sovereign | ~50M | No disponible | Clasificacion / triaje | Apache-2.0 | Investigacion |
| Q-SheetExtract-50M-Sovereign | ~50M | No disponible | Extraccion de hojas de calculo | Apache-2.0 | Investigacion |
| Q-ToolCall-50M-Sovereign | ~50M | No disponible | Tool calling | Apache-2.0 | Investigacion |
| qovaryx-50m-scratch-base | ~50M | No disponible | Base aleatoria (no entrenada para tarea) | No disponible | Base |

Los diez checkpoints de la suite Q-50M Sovereign comparten escala y licencia; la model card no publica comparativas de rendimiento con otros modelos de la familia ni con modelos de terceros.

## Limitaciones y advertencias

- Estado archivado: la model card lo califica como artefacto archivado de investigacion exploratoria; no se ejecuta en ningun instalador de escritorio en produccion (el Qovaryx 3.1.22.0 publicado es un rebalanceador de carteras ETF deterministico, sin IA).
- Evaluacion insuficiente: la unica cifra publicada es 60/60 sobre un fixture interno de 60 filas; no acredita rendimiento en documentos arbitrarios, esquemas distintos ni flujos reales.
- No hacer afirmaciones de confianza usando el bootstrap original: el intervalo valido para 60/60 es [0,940; 1,000] segun Clopper-Pearson.
- Riesgo de alucinacion y salida no validada: la model card indica que la descripcion de tarea no garantiza salida correcta, valida o segura; hay que contrastar los campos con la factura original.
- Dependencia de codigo no incluido: se requiere `bleeding_edge.model.decoder`; el runtime compilado Q-Office-Suite no es sustituto.
- Incompatibilidad con el base publico: el vocabulario y los pesos de `qovaryx-50m-scratch-base` no son intercambiables; usar configuracion y tokenizador de este checkpoint juntos.
- Solo ingles: no hay datos de rendimiento en castellano ni otros idiomas.
- Restricciones de licencia: Apache-2.0 segun los metadatos existentes, pero el autor no certifica la procedencia ni la licencia de cada ejemplo de entrenamiento historico, componente de runtime o dependencia aguas abajo.
- Clasificacion no equivale a senal de trading: los resultados de tareas de clasificacion o extraccion no establecen implicaciones financieras ni recomendaciones de inversion.
- No es un `AutoModel` de Transformers: las cadenas de herramientas estandar de HF pueden no funcionar directamente.
- Sin datos de contexto maximo ni de cuantizacion publicados, por lo que no se puede dimensionar el despliegue sin revisar `config.json`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/tjarvis91/Q-Invoice-50M-Sovereign
- Version concreta citada por el autor: https://huggingface.co/tjarvis91/Q-Invoice-50M-Sovereign/tree/af0126e50515313bf5b7ff854aa6fcdc75dfb8ef
- Coleccion en Hugging Face: https://huggingface.co/collections/Qovaryx/je-horizon-research-6b1c996092de2f0b69077b48
- Modelo base: https://huggingface.co/tjarvis91/qovaryx-50m-scratch-base
- Suite Q-50M Sovereign (diez checkpoints): incluye Q-RAG, Q-Triage, Q-DocCite, Q-Invoice, Q-ToolCall, Q-Meeting, Q-FinCite, Q-CmdSafe, Q-SheetExtract y Q-Coder bajo https://huggingface.co/tjarvis91
- Articulos de investigacion de JE Horizon: https://jehorizon.com/research/
- Resumenes y citas en GitHub: https://github.com/jarvist0254/research
- Notas de investigacion publicas: https://github.com/thron-j/qovaryx-ai-research
- Aplicacion Qovaryx en Microsoft Store: https://jehorizon.com/qovaryx/ (ID `9PM4GV91FGFC`)
- Metodologia del rebalanceador ETF: https://jehorizon.com/qovaryx/methodology/
- Registro de superficies y autoridad del proyecto: https://jehorizon.com/status/
- Informacion de la empresa: https://jehorizon.com/llms.txt
- Contacto de soporte: support@jehorizon.com
- Comunidad Discord (no soporte): enlace referenciado en la model card
