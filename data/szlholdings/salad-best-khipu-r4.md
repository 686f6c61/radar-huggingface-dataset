# SZLHOLDINGS/salad-best-khipu-r4

## Resumen

salad-best-khipu-r4 es un adaptador PEFT (LoRA) publicado por SZLHOLDINGS sobre el modelo base SZLHOLDINGS/SZL-Nemotron-Mini-4B-Estate-v1, un transformer de aproximadamente 4.000 millones de parametros de la familia Nemotron Mini. El adaptador no es un modelo autonomo: requiere cargar primero los pesos del modelo base y aplicar despues las matrices de bajo rango incluidas en el subdirectorio `final/` del repositorio. El card lo describe explicitamente como un artefacto historico y superado por la linea frontier actual de la organizacion.

El modelo no tiene traccion publica: cero descargas y cero likes en el momento de la auditoria interna (2026-12-06), y el propio autor lo clasifica como artefacto de linaje interno. La relevancia practica para un desarrollador externo es limitada; su interes es principalmente documental, como ejemplo de pipeline de adaptacion PEFT sobre un modelo base de 4B con verificacion de carga en CPU.

La informacion publicada es escasa: no hay datos de composicion del dataset de entrenamiento, hiperparametros del adaptador, evaluaciones cuantitativas ni lista de idiomas. Todo lo que sigue se limita a lo verificable en el repositorio y en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT (LoRA) sobre transformer decoder-only; modelo base SZL-Nemotron-Mini-4B-Estate-v1 (familia Nemotron Mini) |
| Parametros totales | No disponible para el adaptador; el modelo base es de aproximadamente 4.000 millones de parametros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; el quickstart oficial usa bfloat16 |
| Idiomas soportados | No disponible |
| Licencia | other (terminos no detallados en el card) |
| Formato de pesos | safetensors (adaptador PEFT); requiere el modelo base en bfloat16 |
| Tamano del repositorio | 0,4 GB, 67 ficheros, 21 ficheros de pesos |
| Libreria | peft (compatible con transformers) |
| Subcarpeta del adaptador | `final/` |

## Arquitectura y entrenamiento

El artefacto es un adaptador de bajo rango (PEFT/LoRA) acoplado a un transformer decoder-only de la familia Nemotron Mini, con aproximadamente 4.000 millones de parametros en el modelo base. El adaptador modifica un subconjunto de las matrices del modelo base mediante descomposiciones de rango reducido, lo que explica su tamano de 0,4 GB frente a los varios gigabytes que ocuparian los pesos completos en bfloat16.

No se publican datos sobre el dataset de entrenamiento, el numero de tokens vistos, la composicion del corpus, ni si se aplicaron tecnicas de alineacion como RLHF o DPO. Tampoco se detallan los hiperparametros del adaptador (rango, alpha, modulos objetivo). La unica verificacion tecnica documentada es una prueba de carga y generacion ejecutada en CPU el 2026-12-08, con salida de ejemplo "operational", que confirma que el adaptador y el tokenizer cargan correctamente desde el repositorio mediante `PeftModel.from_pretrained`.

## Capacidades

- Generacion de texto autoregresiva heredada del modelo base Nemotron Mini 4B.
- Aplicacion de un ajuste fino especifico del dominio "szl-estate" mediante el adaptador LoRA.
- Carga y ejecucion en CPU verificada (prueba de humo del autor, lap108).
- Compatibilidad con el ecosistema transformers y peft para integracion en pipelines existentes.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio, modo thinking ni razonamiento multi-paso.
- Cobertura multilingue: no disponible.

## Casos de uso

- Reproduccion de linaje interno: cargar el adaptador junto al modelo base para reconstruir exactamente el estado del artefacto en un momento dado, util en auditorias de trazabilidad de modelos.
- Prueba de humo de infraestructura PEFT: usar el par base + adaptador como caso de test para validar que un entorno con transformers y peft carga correctamente adaptadores en bfloat16 y en CPU.
- Investigacion de adaptadores de bajo rango: estudiar el impacto de un LoRA de 0,4 GB sobre un modelo de 4B en tareas de dominio especifico, siempre que se disponga de datos de evaluacion propios.
- Base para experimentacion controlada: partir de este adaptador como punto de comparacion frente a nuevos adaptadores entrenados sobre el mismo modelo base.
- Documentacion de pipelines de publicacion: servir de referencia sobre como estructurar un repositorio PEFT con subcarpeta `final/`, tokenizer incluido y verificacion de carga registrada.
- Despliegue experimental en entornos con GPU modesta: el modelo base de 4B en bfloat16 ocupa aproximadamente 8 GB de VRAM, por lo que cabe en GPUs de consumo alto con suficiente memoria, aunque no hay datos de rendimiento publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento es cualitativo: la generacion de prueba en CPU produjo la cadena "operational", sin metricas de latencia ni throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8 GB para el modelo base en bfloat16, mas una sobrecarga pequena por el adaptador (0,4 GB en disco). En cuantizacion de 4 bits no hay datos publicados, pero el modelo base rondaria los 2,5-3 GB.
- GPU recomendadas: no especificadas por el autor. Por tamano del modelo base, una RTX 4090 (24 GB) o una A100 (40/80 GB) son holgadas; una RTX 3090 o 4080 de 16 GB tambien deberian acomodar el modelo en bfloat16.
- Cabe en GPU de consumo: si, en tarjetas con al menos 12-16 GB de VRAM para el modelo base en bfloat16.
- Opciones de despliegue: transformers + peft (ruta oficial verificada). vLLM, llama.cpp, Ollama y TGI no estan documentados para este adaptador; su uso requeriria fusionar el adaptador con el modelo base previamente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| salad-best-khipu-r4 (adaptador) | Base ~4B | No disponible | other | Repositorio publico, 0 descargas | Adaptador LoRA, requiere modelo base |
| SZL-Nemotron-Mini-4B-Estate-v1 (base) | ~4B | No disponible | No disponible | Repositorio publico | Modelo base del adaptador |
| Nemotron Mini 4B (familia original) | ~4B | No disponible en esta ficha | No disponible | Publico | Referencia de arquitectura del modelo base |

No se dispone de datos de rendimiento comparativos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El propio autor marca el artefacto como historico y superado por la linea frontier actual; no debe usarse como referencia de ultima generacion.
- Cero descargas publicas y ausencia de evaluaciones: no hay evidencia de calidad fuera de la prueba de carga en CPU.
- No es un modelo autonomo: sin el modelo base SZL-Nemotron-Mini-4B-Estate-v1 no funciona.
- Licencia "other" sin terminos detallados en el card: es imprescindible contactar con el autor antes de cualquier uso comercial.
- No hay informacion sobre sesgos, riesgo de alucinacion ni comportamiento multilingue; se debe asumir el comportamiento del modelo base, que tampoco esta documentado aqui.
- Longitud de contexto desconocida: no es posible planificar cargas con ventanas largas sin verificacion empirica.
- El card incluye referencias a un sistema de logs interno (SZLHOLDINGS/wave-logs) que no constituye documentacion tecnica verificable de forma independiente.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/SZLHOLDINGS/salad-best-khipu-r4
- Modelo base: https://huggingface.co/SZLHOLDINGS/SZL-Nemotron-Mini-4B-Estate-v1
- Logs de auditoria del autor: https://huggingface.co/SZLHOLDINGS/wave-logs
