# staccs/cadence-9b-Qwencoin

## Resumen

`staccs/cadence-9b-Qwencoin` es un repositorio de Hugging Face publicado por el usuario `staccs` que se presenta como un "open bake" (una variante experimental construida sobre el checkpoint `abhisheke203/cadence-9b`). El identificador del repositorio sugiere un modelo de 9.000 millones de parametros, y los metadatos del Hub confirman 8.953.803.264 parametros en pesos completos, con un tamano de repositorio de 21,0 GB en formato safetensors.

La model card es inusual: el propio autor retira las afirmaciones de versiones anteriores sobre circuitos SHA-256, QWork/1 y Leanify/1 supuestamente incrustados en los pesos, y publica una tabla de compuertas ("gate") en la que la mayoria de las filas figuran como pendientes o fallidas. La fila `forward-reads-circuit` esta marcada como `fail` y la construccion se declara como "none: no conversion of this family has passed the gate". Es decir, el repositorio se describe a si mismo como un artefacto de trabajo abierto, no como un modelo validado.

El modelo base pertenece a la familia `Qwen3_5ForCausalLM` (`model_type: qwen3_5_text`) y esta etiquetado con `writing`, `dpo`, `sft` y `conversational`. No hay informacion publicada sobre licencia efectiva, idiomas soportados, longitudes de contexto ni resultados de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen3.5 (`Qwen3_5ForCausalLM`, `model_type: qwen3_5_text`); la model card menciona un host con Gated DeltaNet + SwiGLU |
| Parametros totales | 8.953.803.264 (aprox. 8,95 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | no disponible en el Hub; la model card indica que se preservan los terminos de la licencia upstream de `abhisheke203/cadence-9b`, sin especificar cual es |
| Formato de pesos | safetensors (libreria `transformers`) |
| Tamano del repositorio | 21,0 GB |
| Modelo base | `abhisheke203/cadence-9b` |
| Pipeline | text-generation |
| Descargas / likes | 144 descargas, 0 likes |
| Fecha de creacion | 2026-12-08 |
| Ultima actualizacion | 2026-12-17 |

## Arquitectura y entrenamiento

La model card identifica la familia como `Qwen3_5ForCausalLM` con `model_type: qwen3_5_text`, y en la lista de tareas pendientes describe el host como "Gated DeltaNet + SwiGLU", lo que apunta a una arquitectura hibrida que combina capas de atencion lineal (DeltaNet con compuertas) con capas feed-forward SwiGLU. No se detalla el numero de capas, dimensiones ocultas, cabezas de atencion ni la composicion exacta del bloque hibrido.

Respecto al entrenamiento, las etiquetas del repositorio indican `sft` y `dpo`, lo que sugiere un ajuste supervisado seguido de optimizacion por preferencias directas sobre el checkpoint base `abhisheke203/cadence-9b`. Sin embargo, no se publican volumenes de datos, composicion del dataset, hiperparametros ni detalles del proceso de alineamiento. La model card tampoco documenta innovaciones tecnicas verificadas: de hecho, retira explicitamente las afirmaciones previas sobre circuitos SHA-256, QWork/1 y Leanify/1, y senala que la fila `forward-reads-circuit` falla porque el checkpoint preparado no contiene un mapa de pesos y "una construccion que no produjo tensores no es un bake".

## Capacidades

- Generacion de texto conversacional, segun el pipeline declarado (`text-generation`) y la etiqueta `conversational`.
- Escritura creativa o redaccion, segun la etiqueta `writing`.
- Ajuste mediante SFT y DPO, segun las etiquetas del repositorio.
- Soporte de tool calling: la model card menciona la sintaxis nativa de herramientas de la familia (`<tool_call><function=NAME><parameter=K>V</parameter></function></tool_call>`, con variantes `qwen_hermes`/`qwen35_xml`), aunque la fila `tool-slot` figura como pendiente y no hay evidencia de que el modelo emita llamadas correctamente.
- Capacidades de razonamiento multi-paso o modo "thinking": no disponible.
- Capacidades multilingues: no disponible.
- Vision, audio u otras modalidades: no disponible.
- Plantilla de chat: la model card indica "none upstream", es decir, no se proporciona plantilla de chat en el repositorio.

## Casos de uso

- Redaccion asistida de textos largos: el modelo puede emplearse para generar borradores y reescrituras en un pipeline de edicion, aprovechando la etiqueta `writing` y el ajuste SFT/DPO. No obstante, al no conocerse la longitud de contexto, la idoneidad para documentos extensos no puede confirmarse.
- Prototipado de asistentes conversacionales: con 8,95 B de parametros y pesos safetensors, puede cargarse con `transformers` para experimentar con dialogos multi-turno en entornos de investigacion, siempre que se aporte una plantilla de chat propia.
- Experimentacion academica sobre arquitecturas hibridas: la combinacion declarada de Gated DeltaNet y SwiGLU lo convierte en un objeto de estudio para comparar atencion lineal frente a atencion completa en tareas de generacion.
- Evaluacion de tecnicas de alineamiento: al estar etiquetado con `sft` y `dpo` y derivar de un checkpoint publico, puede usarse como punto de partida para reproducir o contrastar recetas de ajuste por preferencias.
- Integracion en pipelines de investigacion con tool calling: la model card describe una sintaxis de llamadas a herramientas de la familia Qwen, de modo que, si se valida, podria conectarse a funciones externas en flujos agenticos; hoy esa validacion esta pendiente.
- Base para fine-tuning especifico de dominio: los pesos completos en safetensors permiten continuar el entrenamiento con LoRA o ajuste completo sobre datos propios de redaccion tecnica o editorial.
- Docencia y formacion: sirve como ejemplo practico de model card con compuertas de conformidad y de como documentar artefactos no validados en un repositorio abierto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (BF16/FP16): aproximadamente 18 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, del orden de 20-24 GB.
- VRAM estimada con cuantizacion de 8 bits: alrededor de 9-10 GB de pesos, mas overhead; con 4 bits, alrededor de 5-6 GB.
- GPU recomendadas para precision completa: A100 40 GB, H100 80 GB, L40S 48 GB o dos RTX 4090 de 24 GB en tensor parallel.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con cuantizacion de 8 o 4 bits; en GPUs de 16 GB solo con cuantizacion de 4 bits y contexto reducido.
- Opciones de despliegue: `transformers` (libreria declarada), y en principio vLLM, TGI o llama.cpp/Ollama si se generan conversiones GGUF o AWQ/GPTQ, aunque no se distribuyen cuantizaciones en el repositorio.
- Latencia y throughput estimados: no disponible.
- Nota: el repositorio pesa 21,0 GB, por lo que la descarga y el almacenamiento requieren espacio en disco equivalente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `staccs/cadence-9b-Qwencoin` | 8,95 B | no disponible | no disponible (hereda la del upstream) | Hugging Face, safetensors | Bake abierto con compuertas pendientes o fallidas |
| `abhisheke203/cadence-9b` | no disponible | no disponible | no disponible | Hugging Face | Checkpoint base declarado del anterior |
| Qwen3.5 (familia oficial) | no disponible | no disponible | no disponible | no disponible | Familia de arquitectura referenciada (`Qwen3_5ForCausalLM`) |
| Qwen3 8B (referencia de la misma escala) | 8,2 B | 32.768 tokens (ampliable) | Apache 2.0 | Hugging Face, GGUF, vLLM | Alternativa consolidada de tamano comparable; datos no verificados en esta ficha |

La comparativa con modelos de la misma categoria queda limitada porque no se dispone de especificaciones del checkpoint base ni de resultados de evaluacion del modelo descrito.

## Limitaciones y advertencias

- Estado de validacion: la propia model card declara que la fila `forward-reads-circuit` falla y que la mayoria de compuertas estan pendientes; el repositorio se describe como "card revision (no weights changed)", es decir, sin cambios verificados en los pesos.
- Afirmaciones retiradas: las versiones anteriores del repositorio afirmaban contener circuitos SHA-256, QWork/1 y Leanify/1; el autor las retira explicitamente para este commit.
- Sin plantilla de chat: la model card indica "none upstream", por lo que el formato de prompt debe definirse manualmente.
- Licencia incierta: no se especifica la licencia en el Hub y solo se remite a los terminos del modelo upstream, que no se detallan; antes de cualquier uso comercial debe consultarse la licencia de `abhisheke203/cadence-9b`.
- Idiomas y contexto desconocidos: no hay datos sobre cobertura linguistica ni longitud de ventana, lo que impide garantizar calidad multilingue o en contextos largos.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad, tasas de alucinacion ni pruebas de seguridad.
- Tool calling no verificado: la sintaxis de llamadas a herramientas se describe en la model card, pero la fila correspondiente del gate esta pendiente.
- Sesgos: no disponible; no se documentan analisis de sesgo.
- Uso en produccion: no recomendado sin una evaluacion propia previa, dado el caracter experimental y no validado del artefacto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/staccs/cadence-9b-Qwencoin
- Modelo base declarado: https://huggingface.co/abhisheke203/cadence-9b
- Sitio mencionado en la model card (FullStacc Radio): https://fullstacc.fun
- Reproductor embebido: https://fullstacc.fun/embed
- URL del stream: https://fullstacc.fun/stream
- Resultados de busqueda web no relacionados con el modelo (juego de cartas STACCS): https://boardgamegeek.com/boardgame/449465/staccs, https://sticcy.cc/products/staccs-card-game-3d-energy
