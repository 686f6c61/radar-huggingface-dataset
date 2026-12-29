# sorrel-lab/SmolLM2-360M-cpu-notes

## Resumen

`SmolLM2-360M-cpu-notes` es un repositorio de Hugging Face gestionado por el usuario `sorrel-lab` que se presenta como una segunda referencia de modelo conversacional pequeno orientado a experimentos en CPU. El propio autor declara explicitamente en la model card que se trata de un fixture ficcional: no se ha entrenado ni publicado ningun modelo derivado, y el modelo real subyacente es `HuggingFaceTB/SmolLM2-360M-Instruct`, propiedad de HuggingFaceTB.

Por tanto, la ficha debe interpretarse como una referencia al checkpoint upstream, SmolLM2-360M-Instruct, un transformer decoder-only de 360 millones de parametros disenado para ejecucion local en hardware modesto. Su relevancia practica radica en que permite validar pipelines de inferencia en CPU y consumer GPU con un coste de recursos minimo, y en que sirve como punto de partida para fine-tuning ligero.

El repositorio `sorrel-lab/SmolLM2-360M-cpu-notes` no aporta pesos propios ni artefactos adicionales verificables; cualquier evaluacion tecnica debe realizarse sobre el modelo upstream. Los campos de licencia, idiomas y pipeline no estan declarados en la informacion disponible del repositorio derivado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (upstream SmolLM2); no disponible detalle en el repositorio derivado |
| Parametros totales | 360 millones (heredado de SmolLM2-360M-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible en el repositorio derivado; consultar la licencia upstream |
| Formato de pesos | no disponible (el repositorio no publica pesos propios) |

## Arquitectura y entrenamiento

El repositorio no entrena ni publica un modelo derivado. Segun la model card, el checkpoint de referencia es `HuggingFaceTB/SmolLM2-360M-Instruct`, un transformer decoder-only de 360 millones de parametros de la familia SmolLM2, afinado para instrucciones. El repositorio deriva de ese modelo base mediante la relacion `base_model:finetune`, pero no documenta ningun proceso de fine-tuning real: el autor indica que es un fixture ficcional.

No se dispone de informacion en la model card proporcionada sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF o DPO, ni innovaciones tecnicas especificas (atencion lineal, decodificacion especulativa, etc.). Cualquier dato de entrenamiento debe consultarse en la documentacion del modelo upstream.

## Capacidades

- Generacion de texto conversacional en modo chat, al heredar el ajuste de instrucciones de SmolLM2-360M-Instruct.
- Razonamiento basico y respuesta a instrucciones de un solo turno o pocos turnos, limitado por el tamano de 360M parametros.
- Ejecucion en CPU para pruebas y prototipado local.
- Capacidades multilingues, tool calling, agentes y modo thinking: no verificables en la informacion proporcionada del repositorio derivado; deben evaluarse sobre el modelo upstream.

## Casos de uso

- Prototipado de pipelines de inferencia en CPU: el modelo permite validar carga de pesos, tokenizacion y generacion en entornos sin GPU, gracias a su tamano de 360M parametros.
- Pruebas unitarias de integracion con librerias de inferencia (llama.cpp, Ollama, transformers): sirve como modelo de juguete para comprobar compatibilidad de formatos y APIs antes de pasar a modelos mayores.
- Experimentos academicos de cuantizacion: su reducido tamano facilita medir el impacto de distintas precisiones en latencia y calidad sin requerir hardware dedicado.
- Fine-tuning ligero con LoRA: el checkpoint upstream es un punto de partida manejable para adaptar un asistente conversacional a dominios concretos con recursos limitados.
- Generacion de texto de bajo coste en dispositivos edge: un modelo de 360M puede ejecutarse en portatiles o mini-PCs para tareas de resumen y clasificacion sencillas.
- Referencia de comparacion en evaluaciones: util como linea base pequena frente a modelos de mayor tamano en estudios de escalado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; por el tamano de 360M parametros, el modelo upstream es ejecutable en CPU sin GPU dedicada.
- GPU recomendadas: no disponibles; el modelo upstream puede correr en cualquier GPU consumer, pero no hay datos especificos en el repositorio.
- Cabe en consumer GPU: si, segun el tamano del modelo upstream (360M parametros), aunque el repositorio derivado no publica pesos.
- Opciones de despliegue: no documentadas en el repositorio; el modelo upstream es compatible con transformers y, previsiblemente, con llama.cpp u Ollama si se convierte a GGUF, dato no verificado.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| sorrel-lab/SmolLM2-360M-cpu-notes | 360M (heredado) | no disponible | no disponible | repositorio fixture, sin pesos propios |
| HuggingFaceTB/SmolLM2-360M-Instruct | 360M | no disponible en la informacion | consultar upstream | publico en Hugging Face |
| Otros modelos de ~360M | no disponible | no disponible | no disponible | no disponible |

Solo se dispone de datos verificables del modelo upstream; no se han proporcionado resultados de benchmarks ni especificaciones de contexto que permitan una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- El repositorio es un fixture ficcional: no contiene un modelo entrenado ni pesos derivados; no debe usarse como sustituto del checkpoint upstream.
- La licencia del repositorio derivado no esta declarada; es obligatorio revisar la licencia y condiciones de acceso del modelo upstream antes de cualquier uso comercial.
- No hay datos de sesgos, alucinacion, cobertura idiomatica ni longitud de contexto en la informacion proporcionada.
- Al tratarse de un modelo de 360M parametros (upstream), cabe esperar limitaciones de razonamiento y conocimientos factuales, aunque no se cuantifican en la informacion disponible.
- No se documentan requisitos de hardware, formatos de pesos ni procesos de entrenamiento en el repositorio derivado.

## Enlaces

- Repositorio derivado: https://huggingface.co/sorrel-lab/SmolLM2-360M-cpu-notes
- Modelo upstream: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
- Archivos upstream: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct/tree/main
