# SZLHOLDINGS/salad-chaski-frontier-9b-narrow1

## Resumen

`salad-chaski-frontier-9b-narrow1` es un adaptador PEFT (LoRA) publicado por SZLHOLDINGS que se aplica sobre el modelo base Qwen/Qwen3.5-9B, un transformador denso de 9.000 millones de parametros. El repositorio no contiene pesos completos, sino unicamente los ficheros del adaptador (0,1 GB en total, 32 ficheros y un unico fichero de pesos), lo que permite aplicar el ajuste encima del modelo base sin duplicar el coste de almacenamiento ni de descarga.

El autor lo describe como un artefacto historico de su linea "frontier", ya superado por una linea posterior, y como un activo interno del "estate" de SZL Holdings con cero descargas publicas en el momento de la auditoria. La model card documenta una verificacion operativa ejecutada en CPU el 8 de diciembre de 2026: carga del adaptador y del tokenizador desde el subfolder `final/` y generacion de texto, con una salida de ejemplo que comienza con un bloque de razonamiento etiquetado como "Thinking Process".

Su relevancia practica es limitada fuera del ecosistema del autor: no hay datos publicados de entrenamiento, benchmarks ni evaluaciones de calidad, la licencia declarada es Apache 2.0 y el unico uso documentado es la carga mediante `peft` junto con `transformers`. Para cualquier evaluacion seria conviene tratarlo como un adaptador experimental de procedencia interna mas que como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT (LoRA) sobre un transformer denso; modelo base Qwen/Qwen3.5-9B |
| Parametros totales | No disponible para el adaptador; el modelo base declara 9B en su identificador |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (depende del modelo base) |
| Tipos de cuantizacion | No disponible; la verificacion documentada usa bfloat16 en el modelo base |
| Idiomas soportados | No disponibles (el campo `language` no aparece en los metadatos) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) en el subfolder `final/` |

## Arquitectura y entrenamiento

El artefacto es un adaptador de ajuste fino eficiente en parametros (PEFT) que se carga con `PeftModel.from_pretrained` sobre `Qwen/Qwen3.5-9B`. El modelo base es un transformer denso de la familia Qwen3.5 con 9.000 millones de parametros; el adaptador anade matrices de bajo rango sobre las proyecciones del modelo base, de modo que el repositorio ocupa 0,1 GB frente a los aproximadamente 18 GB en bfloat16 que requeriria el modelo completo.

No se publica informacion sobre el conjunto de datos de entrenamiento, el numero de tokens, la composicion del dataset, el rango y el alpha del adaptador, ni si hubo etapas de RLHF o DPO. La model card solo aporta procedencia y trazabilidad: carpeta `final/`, modelo base registrado en `adapter_config.json`, escaneo de secretos sobre todos los ficheros de texto y el historial completo de git con cero coincidencias (lap108), y una auditoria de modelo a nivel de estate (lap105, 6 de diciembre de 2026). La generacion de ejemplo de la verificacion en CPU muestra una salida con etiquetas think, lo que sugiere que el ajuste preserva el modo de razonamiento del modelo base, aunque no se documenta de forma explicita.

## Capacidades

- Generacion de texto autoregresiva mediante la libreria `transformers` y el pipeline `text-generation`.
- Razonamiento en modo "thinking": la salida de ejemplo de la verificacion arranca con un bloque "Thinking Process", coherente con el comportamiento por defecto de la familia Qwen3.5; no se confirma si el adaptador refuerza o modifica este modo.
- Carga y ejecucion verificadas en CPU con el modelo base en bfloat16, lo que permite probar el adaptador sin GPU.
- Capacidades heredadas del modelo base (codigo, matematicas, multilingue, tool calling): no documentadas ni verificadas para este adaptador en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Vision o audio: no disponible.

## Casos de uso

- Evaluacion de adaptadores LoRA en investigacion: cargar el adaptador sobre Qwen/Qwen3.5-9B con `peft` permite comparar la salida base frente a la ajustada con un coste de almacenamiento de 0,1 GB, util para estudios de ablation sobre ajuste fino eficiente.
- Reproduccion de artefactos de procedencia: el repositorio incluye trazabilidad de auditoria (lap105, lap108) y un quickstart ejecutado literalmente, lo que lo convierte en un caso de estudio de gobernanza de modelos y cadenas de custodia.
- Pruebas de humo en CPU: el flujo documentado (carga en bfloat16 y generacion en CPU) sirve para validar infraestructura de inferencia y pipelines de carga de PEFT sin aprovisionar GPU.
- Integracion en pipelines de ajuste fino interno: al ser un adaptador sobre un base de 9B, puede combinarse o sustituirse por otros adaptadores en un mismo servicio de inferencia, reduciendo el coste de servir variantes especializadas.
- Docencia y demostraciones de PEFT: la necesidad de cargar desde el subfolder `final/` y de usar `PeftModel.from_pretrained` lo convierte en un ejemplo practico de los errores tipicos al servir adaptadores (llamada a la raiz del repo, gestion del tokenizador).
- Base para experimentos de razonamiento: la presencia de etiquetas think en la generacion de ejemplo permite estudiar como el ajuste afecta al modo de razonamiento del modelo base, siempre que se validen las salidas con evaluaciones propias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica evidencia de funcionamiento es una verificacion en CPU del 8 de diciembre de 2026 que confirma la carga del adaptador y del tokenizador y una generacion de texto, sin metricas de calidad, latencia ni throughput.

## Requisitos de hardware

- VRAM para inferencia: el adaptador en si ocupa 0,1 GB; el requisito real lo marca el modelo base Qwen/Qwen3.5-9B. En bfloat16, el peso completo ronda los 18 GB, por lo que se necesitan aproximadamente 20-24 GB de VRAM para inferencia con margen para la cache KV.
- GPU recomendadas: A100 40/80 GB, H100, L40S o A6000 para servicio en bfloat16. En consumer, una RTX 4090 (24 GB) es el minimo razonable en bfloat16 sin cuantizar.
- Opciones en consumer GPU de menor VRAM: cuantizacion del modelo base a 8 bits (unos 10 GB) o 4 bits (unos 5-6 GB) mediante bitsandbytes o GGUF, siempre cargando el adaptador PEFT encima; el autor no documenta ninguna de estas rutas.
- Despliegue: el flujo documentado es `transformers` + `peft` (carga desde el subfolder `final/`). vLLM, TGI, llama.cpp u Ollama no estan documentados para este adaptador; la conversion a GGUF requeriria fusionar previamente el adaptador con el modelo base.
- Latencia y throughput: no disponibles. La verificacion en CPU confirma ejecucion, no rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| salad-chaski-frontier-9b-narrow1 (este) | Adaptador sobre 9B | No disponible | Apache 2.0 | Hugging Face, 0 descargas | Artefacto historico interno, sin benchmarks |
| Qwen/Qwen3.5-9B | 9B | No disponible en esta ficha | Segun el modelo base | Hugging Face | Modelo base denso; el adaptador se aplica sobre el |
| Otros adaptadores PEFT sobre Qwen3.5 | Variable | Depende del base | Variable | Hugging Face | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de modelos comparables con datos publicados de rendimiento para este adaptador; la comparativa relevante es frente a su propio modelo base, y no hay evaluaciones que cuantifiquen la mejora o el deterioro introducidos.

## Limitaciones y advertencias

- Estado declarado por el autor: artefacto historico y superado por una linea frontier posterior; no deberia adoptarse como modelo de referencia actual.
- Cero descargas publicas y procedencia interna: no hay evidencia externa de calidad, y los benchmarks brillan por su ausencia.
- Riesgo de alucinacion: inherente a un modelo generativo de 9B sin evaluaciones publicadas que lo acoten; la salida de ejemplo es un unico fragmento truncado.
- Idiomas no declarados en los metadatos: no se puede asumir soporte multilingue verificado para el adaptador.
- Carga desde subfolder: una llamada `from_pretrained` sobre la raiz del repositorio falla; hay que indicar `subfolder="final"` tanto en el adaptador como en el tokenizador.
- Licencia Apache 2.0 declarada en el adaptador, pero el uso comercial depende tambien de la licencia y condiciones del modelo base Qwen/Qwen3.5-9B, que deben verificarse por separado.
- El campo `base_model` de los tags apunta a `Qwen/Qwen3.5-9B`; si el identificador del base cambia o se retira, el adaptador queda inutilizable.
- No hay informacion sobre sesgos, datos de entrenamiento ni evaluaciones de seguridad; en produccion requeriria una evaluacion propia.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/salad-chaski-frontier-9b-narrow1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Indice del estate: https://huggingface.co/datasets/SZLHOLDINGS/commander-bridge
- Organizacion en GitHub: https://github.com/szl-holdings
- Registro de auditoria citado en la model card: SZLHOLDINGS/wave-logs (no se proporciona URL directa)
