# political-model-friday/Spahn-8B-Procurement

## Resumen

Spahn-8B-Procurement es un modelo ficticio de tipo text-generation publicado en Hugging Face por el usuario political-model-friday bajo las etiquetas explicitas `satire`, `parody` y `not-a-real-model`. No existen pesos, checkpoints ni artefactos de inferencia: la model card es una pieza de satira politica que parodia la contratacion publica de material sanitario en Alemania durante 2020 y los debates posteriores sobre transparencia y comisiones. Cualquier intento de descargar o ejecutar el modelo debe entenderse como una broma, no como una herramienta funcional.

La ficha describe, en tono de documentacion tecnica, un supuesto transformer de 8B parametros (con "5,7 Mrd. im Lager", es decir, 5,7 mil millones "en almacen") con un tokenizer llamado MaskPiece y un bucle de agente ReAct sin paso de observacion. Los "datos de entrenamiento", los "benchmarks" y las "cuantizaciones" son igualmente ficticios y estan construidos como alegorias de los escandalos de mascarillas FFP2, los contratos sin concurso y las donaciones justo por debajo del umbral de publicidad.

Su relevancia actual es exclusivamente divulgativa: sirve como ejemplo de satira tecnica bien construida y como recordatorio de que las plataformas de modelos alojan contenido parodico que no debe confundirse con especificaciones reales. No es utilizable para ninguna tarea de NLP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer ficticio con bucle de agente ReAct sin paso de observacion; tokenizer MaskPiece |
| Parametros totales | 8B declarados (5,7 mil millones "en almacen") |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | "Ein Sommer (2020)" (un verano de 2020, sin valor numerico) |
| Tipos de cuantizacion | `procurement-fp16`, `procurement-q4`, `procurement-ffp2`, `donation-fp32`, `donation-q9999` (todos ficticios) |
| Idiomas soportados | de (aleman) |
| Licencia | koalitionsvertrag-1.0 (licencia ficticia, etiquetada como `other`) |
| Formato de pesos | no disponible (no existen pesos) |

## Arquitectura y entrenamiento

La model card describe una arquitectura inexistente: un transformer de 8B con tokenizer propio (MaskPiece, con vocabulario FFP2, KN95, OP y "egal, Hauptsache schnell"), un bucle de agente ReAct deliberadamente roto (sin Observation) y tres hilos de ejecucion (Main para pedidos, Worker para facturas y Daemon para la comision de investigacion). La "busqueda de proveedores" se plantea como k-Nearest-Neighbors con metrica de distancia "al propio distrito electoral", en alusion a las adjudicaciones a empresas de la region del politico.

Los "datos de entrenamiento" enumeran licitaciones Open-House sin limite de cantidad ni control de precio, formularios de pedido de miles de millones aumentados por copiar y pegar, listas de invitados a cenas de donantes de 2020 con importes justo por debajo del umbral de publicidad, e informes de investigacion de 2025 introducidos a posteriori con peso 0,0 y parcialmente censurados. No hay RLHF, DPO ni ninguna innovacion tecnica real; todo el contenido es satira.

## Capacidades

- Generacion de texto: no disponible, el modelo no tiene pesos.
- Razonamiento y matematicas: no disponible.
- Codigo: no disponible.
- Tool calling: la model card define herramientas ficticias (`procure.masks`, `invoice.process`, `lager.check`, `masks.incinerate`, `bericht.schwaerzen`) que devuelven respuestas absurdas o nunca se invocan.
- Agentes y razonamiento multi-paso: el bucle ReAct declarado omite el paso de observacion, por lo que no puede completar tareas.
- Capacidades multilingues: solo aleman declarado, sin verificar.
- Capacidades especiales: ninguna real; las "cuantizaciones" y "adaptadores LoRA" (`lora-fraktionsvorsitz` cargado, `lora-transparenz` censurado, `lora-ruecktritt` no encontrado) son parte de la parodia.

## Casos de uso

- Divulgacion y docencia sobre satira tecnica: usar la model card como ejemplo de como se construye una parodia verosimil de una ficha de modelo, analizando que elementos (tablas de specs, tool calling, benchmarks) generan la ilusion de rigor.
- Analisis de comunicacion politica: estudiar como la satira traduce escandalos de contratacion publica a vocabulario de machine learning (race conditions, endpoints abiertos, deuda tecnica) para un publico tecnico.
- Formacion en alfabetizacion de modelos: emplear el caso para ensenar a distinguir fichas reales de parodias, revisando etiquetas como `not-a-real-model` y la ausencia de pesos.
- Debate sobre etica de la contratacion publica: utilizar los "bugs" enumerados (#2020-04, #2020-05, #2020-06, #2025-06) como disparadores de discusion sobre concurrencia, control de precios y transparencia.
- Ejemplo de licencia abusiva: la licencia ficticia koalitionsvertrag-1.0 sirve para ilustrar clausulas contractuales leoninas en un contexto de formacion juridica o de politica publica.
- Referencia cultural en charlas y articulos: citar el modelo como meme en presentaciones sobre agentes y procurement, siempre indicando explicitamente que no existe.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una tabla de "benchmarks" ficticios (Procurement-Speed SOTA, Procurement-Precision ausstehend, Lager-Utilization >100 %, Marktpreis-Kalibrierung factor ~3, Accountability-Eval delegado a una comision) que no deben interpretarse como metricas reales.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no existen pesos).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: la model card sugiere `ollama run spahn:procurement`, comando que no funciona porque el modelo no esta publicado.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No existen modelos reales comparables porque Spahn-8B-Procurement es una parodia sin pesos. Cualquier comparacion con modelos reales de 8B (por ejemplo, familias Llama, Mistral o Qwen de ese tamano) seria enganosa y no se incluye.

## Limitaciones y advertencias

- No es un modelo real: no hay pesos, checkpoints, tokenizer ni codigo de inferencia. No puede ejecutarse.
- La licencia koalitionsvertrag-1.0 es ficticia; no existe base legal para uso comercial ni de ningun otro tipo.
- El contenido incluye referencias a personas y hechos reales en tono satirico; debe citarse siempre como parodia para evitar difusion de desinformacion.
- Las tablas de specs, benchmarks y cuantizaciones son alegorias, no datos tecnicos; no deben reutilizarse en evaluaciones.
- El unico idioma declarado es el aleman y no hay validacion alguna.
- Riesgo de confusion: un lector que ignore las etiquetas `satire` y `not-a-real-model` podria creer que existe un modelo desplegable, lo que constituye el principal caveat para produccion.

## Enlaces

- Hugging Face: https://huggingface.co/political-model-friday/Spahn-8B-Procurement
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales asociados a este modelo.
