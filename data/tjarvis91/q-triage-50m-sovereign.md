# tjarvis91/Q-Triage-50M-Sovereign

## Resumen

Q-Triage-50M-Sovereign es un checkpoint de investigacion de tipo decoder-only con aproximadamente 50 millones de parametros, desarrollado por tjarvis91 bajo el paraguas de JE Horizon LLC (familia Qovaryx). Su tarea prevista es sugerir una categoria y una prioridad para texto de tickets de soporte: una tarea de clasificacion de texto estructurado, no de generacion libre. El modelo deriva por fine-tuning de `tjarvis91/qovaryx-50m-scratch-base` y se publica con licencia Apache-2.0 y pesos en PyTorch.

El checkpoint tiene importancia practica limitada y su propio autor lo etiqueta como artefacto de investigacion archivado, no incorporado a ningun instalador en produccion. Su interes tecnico radica en dos cosas: es un ejemplo de especializacion extrema de un modelo diminuto para `local-inference`, y documenta de forma poco habitual los limites estadisticos de su evaluacion. El dato historico de `60 / 60` aciertos exactos procede de un fixture interno de 60 filas, cuyo intervalo de confianza binomial exacto de Clopper-Pearson al 95 % es `[0.940, 1.000]`; el propio README advierte de que ese `1.0` no debe citarse como cota de confianza.

La configuracion describe un decoder personalizado de anchura 512, 12 capas y vocabulario de 32.000 tokens. No es un lanzamiento `AutoModel` de Transformers: su cargador historico importa `FinanceDecoder` y `DecoderConfig` de un paquete de codigo fuente (`bleeding_edge.model.decoder`) que no esta incluido en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only personalizado (`FinanceDecoder`, clase `qovaryx_finance_decoder`), sin dependencia de `AutoModel` |
| Parametros totales | Aproximadamente 50M (config: anchura 512, 12 capas) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo se publica checkpoint PyTorch sin cuantizar) |
| Vocabulario | 32.000 tokens (tokenizer propio del checkpoint) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`pytorch_model.pt`), con `config.json`, `tokenizer.json` y `release.json` |
| Tamano del repo | 0,2 GB |
| Pipeline declarado | `text-generation` |
| Tarea declarada | Ticket triage (categoria y prioridad) |
| Modo de ejecucion | `local-inference`, libreria `pytorch` |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de arquitectura propia, definido mediante `DecoderConfig` y una anchura de representacion de 512 con 12 capas y un vocabulario de 32.000 tokens. La etiqueta de arquitectura del fabricante es `qovaryx_finance_decoder`, y la implementacion se engloba dentro del paquete `bleeding_edge.model.decoder` (clase `FinanceDecoder`). No hay datos publicados sobre atencion lineal, decodificacion especulativa ni otras innovaciones de eficiencia.

El entrenamiento parte del modelo base `tjarvis91/qovaryx-50m-scratch-base` mediante fine-tuning (`base_model_relation: finetune`). No se documenta el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF, DPO o aprendizaje por preferencias. El unico dato de evaluacion disponible es un fixture interno de `n = 60` filas con metrica `routing_label_accuracy`, donde se registra un 60/60 (media 1,000), con un intervalo de confianza exacto al 95 % de `[0.940, 1.000]`. El bootstrap de varianza cero que produjo el valor `ci_lower: 1.0` se declara degenerado y no debe usarse como cota.

Advertencia importante de dependencias: el modelo base publico con nombre similar (`qovaryx-50m-scratch-base`) es un artefacto separado inicializado aleatoriamente, con vocabulario y pesos no intercambiables con esta release. Ademas, el paquete de codigo fuente necesario para cargar el modelo no esta en el repositorio y el runtime compilado de Q-Office-Suite no sustituye a la instalacion del paquete fuente.

## Capacidades

- Tarea principal: asignacion de categoria y prioridad a texto de ticket de soporte (clasificacion estructurada).
- Generacion de texto condicionada a plantillas propias de la tarea (pipeline `text-generation`).
- Especializacion estrecha en clasificacion de texto estructurado, orientada a inferencia local.
- Sin soporte documentado de tool calling o function calling.
- Sin soporte documentado de agentes ni razonamiento multi-paso.
- Multilingue: no; solo ingles (`en`).
- Sin capacidades especiales documentadas (no hay modo thinking, vision ni audio).
- No es un modelo apto para generacion abierta: el autor remarca que la salida son etiquetas estrechas de clasificacion, no senales ni recomendaciones.

## Casos de uso

- Enrutamiento inicial de tickets de soporte: clasificar cada ticket entrante en una categoria y asignarle una prioridad antes de que un operador humano lo revise, lo que reduce el trabajo manual de triaje en bandejas de entrada con plantillas de categorias estables.
- Pre-etiquetado en herramientas de mesa de ayuda: el modelo sirve para proposiciones de etiqueta que el agente confirma o corrige, aceptable en un modelo de 50M por su coste de inferencia casi nulo y su ejecucion local.
- Enrutado entre colas tecnicas: separar tickets de facturacion, incidencias tecnicas y consultas generales en un entorno con categorias fijas y bien definidas, siempre con revision humana.
- Clasificacion en entornos con requisitos de privacidad: al ejecutarse localmente con pesos PyTorch de 0,2 GB, permite clasificar texto sensible sin salida a servicios externos de API.
- Base para investigacion comparativa de especializacion estrecha: sirve como referencia metodologica de fine-tuning de un modelo de 50M con vocabulario y decoder propios, y como ejemplo de documentacion estadistica de intervalos de confianza.
- Prototipado de evaluacion de calidad en clasificacion: util para construir arneses de test propios y comparar contra el fixture interno de 60 filas, midiendo si la precision se degrada con esquemas de etiquetas distintos.
- Generacion de datos anotados para entrenar clasificadores mas grandes: con revision humana, las sugerencias de categoria y prioridad pueden usarse como propuestas iniciales en procesos de anotacion asistida.

## Benchmarks y rendimiento

| Evaluacion | Conjunto | Metrica | Resultado | Observaciones |
|---|---|---|---|---|
| Routing label accuracy | Fixture interno, n = 60 | Exactitud exacta | 60 / 60 (media 1,000) | IC binomial exacto de Clopper-Pearson al 95 %: [0.940, 1.000] |
| Intervalo inferior bootstrap | Mismo fixture | `ci_lower` | 1,0 | Bootstrap degenerado de varianza cero; no usar como cota |

No se han publicado resultados de benchmarks publicos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor indica expresamente que el resultado del fixture interno no implica capacidad de generalizacion ni aptitud para produccion.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja por el tamano del checkpoint (repo de 0,2 GB en PyTorch). Con pesos de ~50M en fp32 se situaria en torno a 0,2 GB solo de pesos; no hay datos oficiales de VRAM publicados.
- GPU recomendadas: no disponible; no se publican pruebas de despliegue en A100, H100 ni RTX 4090.
- Ejecucion en GPU de consumo: por el tamano del modelo, cabe con holgura en cualquier GPU de consumo contemporanea e incluso corre en CPU; no hay benchmarks que lo confirmen.
- Opciones de despliegue: el cargador oficial es PyTorch con `FinanceDecoder` y `DecoderConfig` importados de `bleeding_edge.model.decoder`, paquete que no esta incluido en el repositorio. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y no es un modelo `AutoModel` de Transformers.
- Latencia y throughput estimados: no disponible.
- Requisito operativo: debe usarse la configuracion y el tokenizer de este checkpoint de forma conjunta; mezclarlos con los del modelo base aleatorio no es valido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Q-Triage-50M-Sovereign | ~50M | No disponible | 60/60 en fixture interno de n = 60 (IC95 % [0.940, 1.000]) | Apache-2.0 | Repo PyTorch, sin paquete fuente de carga |
| qovaryx-50m-scratch-base | ~50M | No disponible | Modelo base aleatorio; sin benchmarks | No disponible | Repo publico separado, vocabulario no intercambiable |
| Q-RAG-50M-Sovereign (misma familia) | ~50M | No disponible | No disponible en la informacion proporcionada | Apache-2.0 | Mismo autor; especialista estrecho de otra tarea |
| Q-DocCite-50M-Sovereign (misma familia) | ~50M | No disponible | No disponible en la informacion proporcionada | Apache-2.0 | Mismo autor; especialista estrecho de otra tarea |

No se proporcionan datos de modelos de terceros con los que hacer una comparacion cuantitativa. Los checkpoints hermanos de la suite Q-50M comparten escala y estilo de publicacion, pero cada uno cubre una tarea distinta y ninguno dispone de benchmarks publicos en la informacion disponible.

## Limitaciones y advertencias

- Artefacto archivado: el README, fechado el 9 de diciembre de 2026, califica el checkpoint como artefacto de investigacion exploratoria archivado que no se ejecuta en ningun instalador de escritorio distribuido.
- Evaluacion no representativa: la unica metrica procede de 60 filas de un fixture interno, sin datos de generalizacion a entradas arbitrarias, documentos no familiares, esquemas distintos o flujos desplegados. No hay afirmacion de aptitud para produccion.
- Intervalo de confianza mal citado en origen: el `ci_lower: 1.0` del `release.json` proviene de un bootstrap degenerado de varianza cero; la cota correcta es [0.940, 1.000].
- Dependencia de codigo ausente: el repositorio no incluye el paquete fuente necesario para cargar el modelo y no es un lanzamiento `AutoModel`; el runtime compilado no lo sustituye.
- Intercambio de artefactos: el modelo base publico de nombre parecido tiene vocabulario y pesos distintos; no son intercambiables con esta release.
- Idioma: solo ingles; no hay soporte declarado para castellano ni otros idiomas.
- Riesgo de alucinacion y salidas invalidas: el propio autor senala que la descripcion de la tarea no garantiza salidas correctas, validas o seguras, y que categorias y prioridades requieren revision humana, especialmente en tipo de incidencia no familiar.
- Confusion de dominio: el autor insiste en que clasificacion no equivale a senal de trading ni a recomendacion de inversion. El producto Qovaryx 3.1.22.0 distribuido en Microsoft Store es un rebalanceador determinista no basado en IA y no ejecuta este modelo.
- Trazabilidad de datos: la licencia Apache-2.0 consta en los metadatos, pero el autor aclara que no certifica la procedencia ni la licencia de cada ejemplo historico de entrenamiento, componente de runtime o dependencia aguas abajo.
- Sesgos: no disponible; no se publica ninguna evaluacion de sesgos, toxicidad o robustez.
- Uso comercial: la licencia Apache-2.0 lo permite en terminos formales, pero la falta de benchmarks, de contexto documentado y de paquete fuente hace inviable su uso en produccion con garantias.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/tjarvis91/Q-Triage-50M-Sovereign
- Revision archivada: https://huggingface.co/tjarvis91/Q-Triage-50M-Sovereign/tree/ddd3a212dee3c203134254c536609d43ea040c6b
- Modelo base: https://huggingface.co/tjarvis91/qovaryx-50m-scratch-base
- Coleccion JE Horizon Research: https://huggingface.co/collections/Qovaryx/je-horizon-research-6b1c996092de2f0b69077b48
- Q-RAG-50M-Sovereign: https://huggingface.co/tjarvis91/Q-RAG-50M-Sovereign
- Q-DocCite-50M-Sovereign: https://huggingface.co/tjarvis91/Q-DocCite-50M-Sovereign
- Q-Invoice-50M-Sovereign: https://huggingface.co/tjarvis91/Q-Invoice-50M-Sovereign
- Q-ToolCall-50M-Sovereign: https://huggingface.co/tjarvis91/Q-ToolCall-50M-Sovereign
- Q-Meeting-50M-Sovereign: https://huggingface.co/tjarvis91/Q-Meeting-50M-Sovereign
- Q-FinCite-50M-Sovereign: https://huggingface.co/tjarvis91/Q-FinCite-50M-Sovereign
- Q-CmdSafe-50M-Sovereign: https://huggingface.co/tjarvis91/Q-CmdSafe-50M-Sovereign
- Q-SheetExtract-50M-Sovereign: https://huggingface.co/tjarvis91/Q-SheetExtract-50M-Sovereign
- Q-Coder-50M-Sovereign: https://huggingface.co/tjarvis91/Q-Coder-50M-Sovereign
- JE Horizon Research: https://jehorizon.com/research/
- Resumenes y citas en GitHub: https://github.com/jarvist0254/research
- Notas publicas de investigacion: https://github.com/thron-j/qovaryx-ai-research
- Registro de superficies y autoridad: https://jehorizon.com/status/
- Producto Qovaryx (rebalanceador ETF): https://jehorizon.com/qovaryx/
- Metodologia de Qovaryx: https://jehorizon.com/qovaryx/methodology/
- Informacion de la empresa: https://jehorizon.com/llms.txt
- Discor d comunitario JE Horizon: https://jehorizon.com
- Soporte: support@jehorizon.com
- Ficha del producto en Microsoft Store: identificador 9PM4GV91FGFC
