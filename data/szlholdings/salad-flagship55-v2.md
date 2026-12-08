# SZLHOLDINGS/salad-flagship55-v2

## Resumen

salad-flagship55-v2 es un adaptador PEFT (LoRA/QLoRA, segun la libreria `peft` declarada) publicado por SZLHOLDINGS sobre el modelo base `nvidia/Nemotron-Mini-4B-Instruct`. Se trata de un artefacto de un "estate" interno de modelos que el autor describe como historico y ya superado ("historical/superseded frontier artifact"). El repositorio pesa 3,4 GB y contiene 489 ficheros, de los cuales 201 son ficheros de pesos, una estructura inusualmente fragmentada para un adaptador.

El modelo base, Nemotron-Mini-4B-Instruct, es un transformer decoder-only de 4.000 millones de parametros desarrollado por NVIDIA, orientado a instrucciones y con ventana de contexto de 4.096 tokens. El adaptador hereda, por tanto, esas caracteristicas de arquitectura y contexto, y anade un ajuste fino especifico del dominio del autor.

La relevancia practica es limitada: la model card no documenta datos de entrenamiento, hiperparametros del adaptador (rango, alpha, modulos objetivo), idiomas ni resultados de evaluacion. La unica verificacion publicada es una prueba de carga y generacion en CPU con una salida de ejemplo trivial ("operational\n\nExplanation:"). La ficha refleja, por tanto, lo que consta y marca explicitamente como "no disponible" todo lo que no.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT sobre transformer decoder-only (base: nvidia/Nemotron-Mini-4B-Instruct) |
| Parametros totales | No disponible para el adaptador; el modelo base tiene 4.000 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la card; el modelo base soporta 4.096 tokens |
| Tipos de cuantizacion | No disponible (el quickstart usa bfloat16; el adaptador en si no publica variantes cuantizadas) |
| Idiomas soportados | No disponible |
| Licencia | other (sin texto de licencia publicado en la card) |
| Formato de pesos | safetensors (adaptador PEFT en la subcarpeta `final/`) |

## Arquitectura y entrenamiento

El artefacto es un adaptador PEFT, no un modelo completo. Se carga superponiendolo al modelo base Nemotron-Mini-4B-Instruct mediante `PeftModel.from_pretrained`, con los pesos y el tokenizer alojados en la subcarpeta `final/` del repositorio. La model card no especifica la tecnica concreta (LoRA, QLoRA, DoRA), ni el rango, ni el alpha, ni los modulos a los que se aplica la adaptacion.

No se documentan datos de entrenamiento: ni numero de tokens, ni composicion del dataset, ni si hubo RLHF, DPO o ajuste supervisado. Tampoco se describen innovaciones tecnicas. El unico dato operativo verificable es la auditoria del autor (lap105/lap108) que confirma 489 ficheros, 201 ficheros de pesos, cero descargas publicas y un escaneo de secretos sin hallazgos sobre todos los ficheros de texto y el historial git completo.

## Capacidades

- Generacion de texto condicionada a instrucciones, heredada del modelo base Nemotron-Mini-4B-Instruct.
- Carga y generacion verificadas en CPU con transformers y peft (recibo de ejecucion del 2026-12-08).
- Tool calling y function calling: no documentado en la card; el modelo base esta orientado a instrucciones, pero no hay evidencia publicada para este adaptador.
- Razonamiento multi-paso y uso como agente: no documentado.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.
- Ajuste de dominio: la etiqueta `szl-estate` sugiere una especializacion en el dominio interno del autor, sin detalle publico.

## Casos de uso

- Evaluacion de adaptadores PEFT sobre Nemotron-Mini-4B: sirve como ejemplo reproducible de carga de un adaptador con subcarpeta `final/` en transformers y peft, util para validar pipelines de integracion de adaptadores.
- Reproduccion de la verificacion en CPU: el quickstart documentado permite comprobar en una maquina sin GPU que el adaptador y el tokenizer cargan y generan texto, como prueba de integridad del artefacto.
- Linea base interna de dominio: para un equipo que ya use Nemotron-Mini-4B, el adaptador puede servir como punto de partida o comparacion frente a ajustes propios, dado que comparte el modelo base.
- Pruebas de empaquetado y distribucion: la estructura de 489 ficheros y 201 ficheros de pesos es un caso util para probar herramientas de auditoria de repositorios, escaneo de secretos y verificacion de arboles de pesos.
- Prototipado de bajo coste en entornos sin GPU: al ser un adaptador sobre un modelo de 4B, puede ejecutarse en CPU o en GPU de consumo para pruebas de humo, no para produccion.
- Docencia y formacion: como ejemplo real de model card incompleta y de artefacto marcado como superado, sirve para practicar la evaluacion critica de modelos antes de adoptarlos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica evidencia de funcionamiento es cualitativa (carga y generacion en CPU con la salida de ejemplo "operational\n\nExplanation:"), sin metricas de calidad, latencia ni throughput.

## Requisitos de hardware

- VRAM estimada: no disponible para el adaptador de forma aislada; depende del modelo base. Nemotron-Mini-4B-Instruct en bfloat16 requiere del orden de 8 GB de VRAM para los pesos, mas memoria para el contexto y el runtime.
- GPU recomendadas: no especificadas por el autor. Para el modelo base en bfloat16, una GPU con 16 GB o mas (RTX 4090, A100, H100) es un punto de partida razonable; en cuantizacion de 4 bits podria caber en GPUs de 8-12 GB.
- GPU de consumo: probablemente si, con el modelo base cuantizado, aunque el autor no publica requisitos ni variantes cuantizadas.
- Despliegue: el unico flujo documentado es transformers + peft en CPU. vLLM, llama.cpp, Ollama o TGI no estan documentados para este adaptador; su uso requeriria fusionar el adaptador con el modelo base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| salad-flagship55-v2 (este) | Adaptador sobre base de 4B | No disponible (base: 4.096) | other | Publico, 0 descargas | Historico/superado; sin benchmarks |
| nvidia/Nemotron-Mini-4B-Instruct | 4B | 4.096 | No disponible en esta informacion | Publico en Hugging Face | Modelo base; orientado a instrucciones |
| Adaptadores PEFT genericos sobre modelos de 4B | Variable | Heredado del base | Variable | Variable | Comparacion generica; no disponible un equivalente directo documentado |

No se dispone de datos de rendimiento del adaptador que permitan una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- El autor declara el artefacto como historico y superado por su linea actual; no debe tratarse como la version recomendada.
- Cero descargas publicas y procedencia interna: no hay validacion externa ni uso documentado en produccion.
- Model card incompleta: sin datos de entrenamiento, hiperparametros del adaptador, idiomas ni evaluacion.
- Licencia "other" sin texto publicado: el uso comercial es incierto y requiere contactar con el autor o revisar la licencia del modelo base.
- Riesgo de alucinacion: inherente al modelo base de 4B; no hay evaluacion especifica que lo acote.
- Contexto limitado a 4.096 tokens en el modelo base, insuficiente para tareas de contexto largo.
- Estructura de repositorio atipica (201 ficheros de pesos): conviene auditar los ficheros antes de cargarlos en entornos de produccion.
- Sesgos: no documentados; se heredan los del modelo base y los de cualquier dato de ajuste no publicado.
- Sin soporte documentado para tool calling, agentes o multimodalidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SZLHOLDINGS/salad-flagship55-v2
- Modelo base: https://huggingface.co/nvidia/Nemotron-Mini-4B-Instruct
- Repositorio de evidencias del autor: https://huggingface.co/SZLHOLDINGS/wave-logs
- Libreria PEFT: https://github.com/huggingface/peft
- Transformers: https://github.com/huggingface/transformers
