# SZLHOLDINGS/salad-chaski-frontier-9b-op1-r2

## Resumen

`salad-chaski-frontier-9b-op1-r2` es un repositorio de la organizacion SZLHOLDINGS en Hugging Face etiquetado como modelo de generacion de texto derivado de Qwen/Qwen3.5-9B. Segun la propia model card, se trata de un artefacto de la linea "salad-chaski-frontier-9b-op1", descrita como un programa de investigacion sobre frontier models con conciencia de la abstencion sobre la base de Qwen3.5-9B. El autor declara el modelo como material del "estate" interno de SZL Holdings, gobernado por trazabilidad documental.

El dato critico es que la auditoria interna de la model card (LAP105, 2026-12-06) confirma que el repositorio no contiene archivos de pesos: solo 13 archivos de documentacion y configuracion, con un tamano total de 0,0 GB. La propia tarjeta avisa de que `from_pretrained` fallara y que no debe citarse como un modelo ejecutable. Es, por tanto, una ficha de catalogo y no un artefacto listo para despliegue.

Su relevancia actual es metodologica mas que tecnica: sirve como ejemplo de repositorio "card-only" dentro de un linaje de modelos auditados, y como recordatorio de la importancia de verificar la presencia real de ficheros de pesos antes de evaluar o integrar cualquier modelo de forma automatica. No proporciona ninguna mejora utilizable sobre su modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivado de Qwen3.5-9B segun `base_model`; no se detalla en la card) |
| Parametros totales | no disponible (la nomenclatura indica 9B; no hay pesos ni configuracion verificable) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (no hay ficheros de pesos publicados) |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura, el numero de tokens de entrenamiento ni la composicion del dataset. El unico dato estructural verificable es la relacion de finetuning declarada en los metadatos: `base_model: Qwen/Qwen3.5-9B` con `base_model:finetune:Qwen/Qwen3.5-9B`. Esto sugiere un ajuste fino del modelo Qwen3.5-9B, aunque no se especifica el metodo (SFT, DPO, RLHF) ni las etapas intermedias.

El autor describe la linea como un "abstention-aware frontier program", es decir, un programa orientado a que el modelo reconozca cuando no dispone de informacion suficiente. Sin embargo, no se aporta ningun detalle tecnico sobre como se implementa esa capacidad ni evidencias de que el ajuste se haya materializado en un artefacto ejecutable. La auditoria indica que el estado del repositorio es "STAGED / NO WEIGHT FILES AT AUDIT", pendiente de completarse a traves de la cola secuencial del estate.

## Capacidades

- Generacion de texto: el pipeline declarado es `text-generation`, pero no hay pesos que permitan verificarlo.
- Razonamiento y seguimiento de instrucciones: no disponible (sin artefacto ejecutable).
- Generacion de codigo y matematicas: no disponible.
- Capacidades multimodales (vision, audio): no disponibles.
- Tool calling y function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Multilingue: no disponible; el campo de idiomas figura como "no disponibles".
- Capacidad especial: la card menciona un enfoque "abstention-aware", sin descripcion tecnica ni evaluaciones asociadas.
- Etiquetas think: no se mencionan en la informacion proporcionada.

## Casos de uso

- Evaluacion de protocolos de auditoria de modelos: el repositorio sirve como caso de prueba para pipelines automatizados de descubrimiento de modelos, verificando que detectan repositorios sin ficheros de pesos antes de descargar o intentar cargarlos.
- Pruebas de gobernanza y trazabilidad de artefactos: valido para investigar como se documentan linajes de modelos internos mediante metadatos (`base_model`, `szl-audit`, `szl-kind`) y recibos de auditoria.
- Catalogacion de modelos para directorios internos: util como ejemplo de ficha documental de un rung de una escalera de modelos, sin consumo de recursos de inferencia.
- Investigacion sobre modelos "card-only" y reproducibilidad: permite estudiar por que una ficha de modelo puede existir sin pesos y que implicaciones tiene para la citacion academica y tecnica.
- Base para preguntas sobre disponibilidad: el propio autor sugiere abrir una issue en el repositorio para consultar el estado de publicacion de pesos, un flujo util en integraciones con proveedores externos.
- Formacion sobre verificacion de artefactos en Hugging Face: ejemplo practico de que un `pipeline_tag` y una licencia no garantizan que el modelo sea ejecutable.
- Comparacion de modelo base Qwen3.5-9B: si se necesitara una evaluacion real de la familia Qwen3.5-9B, habria que acudir al repositorio oficial Qwen/Qwen3.5-9B; este repositorio no aporta pesos propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; no hay pesos publicados.
- GPU recomendadas: no aplica. Un modelo de 9B en precision FP16 requeriria del orden de 18-20 GB de VRAM, pero esa cifra es una estimacion generica de categoria y no una medicion de este artefacto.
- Cabe en consumer GPU: no evaluable sin pesos; como referencia general, un 9B en cuantizacion de 4 bits suele caber en GPUs de 8-10 GB, pero no aplica a este repositorio.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no aplica; la carga con `from_pretrained` falla por ausencia de ficheros de pesos.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad de pesos |
|---|---|---|---|---|
| SZLHOLDINGS/salad-chaski-frontier-9b-op1-r2 | no disponible (nomenclatura 9B) | no disponible | apache-2.0 | No; repositorio card-only |
| Qwen/Qwen3.5-9B (modelo base) | no disponible en los datos ofrecidos | no disponible | no disponible en los datos ofrecidos | Repositorio oficial del modelo base |
| SZLHOLDINGS/salad-chaski-frontier-9b-op1-r20-shrink25 | no disponible | no disponible | no disponible | Indicado en la card como incumbent operativo del linaje |

La comparativa se limita a la relacion de linaje declarada por el autor; no hay datos de rendimiento ni especificaciones verificables de estos artefactos.

## Limitaciones y advertencias

- Ausencia total de pesos: la carga via `from_pretrained` falla; no es un error de instalacion ni de entorno.
- Riesgo de citacion improcedente: la propia card advierte que el repositorio no debe citarse como un modelo ejecutable.
- Sin informacion de sesgos: no hay documentacion sobre sesgos ni filtros de seguridad, al no existir evaluacion del ajuste.
- Riesgo de al que se refiere el "abstention-aware": no hay evidencia publica de su eficacia; no debe asumirse que el modelo base deje de alucinar por portar esa etiqueta.
- Idiomas no documentados: el campo de idiomas esta marcado como no disponible; la cobertura linguistica del ajuste es desconocida.
- Licencia: apache-2.0 segun los metadatos, pero al no haber pesos, las condiciones practicas de uso del artefacto son irrelevantes hasta que se publiquen.
- Metadatos como confianza: los tags `szl-audit` y `szl-kind:card-only` reflejan un proceso interno del autor sin verificacion externa; conviene revisar los recibos enlazados antes de tomar decisiones basadas en ellos.
- Produccion: no es apto para despliegue en produccion bajo ninguna configuracion mientras no se publiquen los ficheros de pesos y un responsable verifique su integridad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SZLHOLDINGS/salad-chaski-frontier-9b-op1-r2
- Indice del estate: https://huggingface.co/datasets/SZLHOLDINGS/commander-bridge
- Organizacion en GitHub: https://github.com/szl-holdings
- Recibos de auditoria mencionados en la card: repositorio `SZLHOLDINGS/wave-logs`, ruta `mesh/2026-12-06/ouroboros/lap105-model-audit/`
- Modelo base declarado: https://huggingface.co/Qwen/Qwen3.5-9B
- Incumbent operativo del linaje mencionado: SZLHOLDINGS/salad-chaski-frontier-9b-op1-r20-shrink25 (sin URL completa en los datos proporcionados)
