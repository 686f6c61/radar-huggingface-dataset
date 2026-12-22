# oneiron-dev/afterglow-night-adapters

## Resumen

Afterglow Night Adapters es un conjunto de cuatro adaptadores LoRA/QLoRA en formato GGUF publicados por oneiron-dev para el modelo base Muse Glimmer 30B (de meta-models). Cada adaptador codifica en los pesos los apuntes de trabajo de una persona ficticia distinta, de modo que el modelo puede responder preguntas sobre esa persona sin que los apuntes aparezcan en el prompt. Forman parte de Afterglow, un proyecto de hackathon en el que Glimmer toma notas durante el dia y entrena un adaptador pequeno por la noche, validandolo a la manana contra el modelo base y revirtiendolo si no supera las comprobaciones de honestidad y olvido.

El interes del proyecto es metodologico mas que de rendimiento bruto: demuestra un ciclo de aprendizaje continuo con validacion automatica (12 de 40 actualizaciones superaron los controles entre las noches 4 y 11) sobre un modelo de 30.000 millones de parametros servido con llama.cpp en una unica RTX 4090. No es un modelo generalista mejorado: los adaptadores solo anaden hechos concretos sobre las personas inventadas y pueden alterar el estilo de respuesta del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA/QLoRA (formato GGUF) sobre Muse Glimmer 30B; arquitectura del base no disponible |
| Parametros totales | No disponible (adaptadores; el base es Muse-Glimmer-30B) |
| Parametros activos | No aplica |
| Longitud de contexto | 32.768 tokens en la configuracion de ejemplo con llama-server (`-c 32768`) |
| Tipos de cuantizacion | GGUF; el base de referencia es Q4_K_M (KQuant, 17 GB) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (sujeta ademas a la Muse Glimmer Usage Policy de Meta al usarse con Glimmer) |
| Formato de pesos | GGUF (adaptadores LoRA para llama.cpp) |

Otros datos del repositorio: tamano de 0.8 GB, 396 descargas, 0 likes, creado el 6 de diciembre de 2026 y actualizado el 21 de diciembre de 2026.

## Arquitectura y entrenamiento

Los artefactos son adaptadores LoRA/QLoRA entrenados sobre Muse Glimmer 30B (modelo base en GGUF, `meta-models/Muse-Glimmer-30B-GGUF`, commit `70bf1b61`). El proceso de Afterglow es un bucle de aprendizaje continuo nocturno: el modelo base recopila apuntes durante el dia, se entrena un adaptador pequeno sobre ellos por la noche y, a la manana, la actualizacion se evalua contra Glimmer sin adaptador en preguntas retenidas y congeladas antes del entrenamiento. Solo se conservan las actualizaciones que superan las comprobaciones de honestidad y de olvido; entre las noches 4 y 11 pasaron 12 de 40 y el resto se revirtio.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas como RLHF o DPO. Los cuatro adaptadores corresponden a cuatro personas ficticias (por ejemplo, Ines Varga, con el archivo `w1-ines-varga-d9.gguf` y un segundo perfil `w2-solo-developer-d9.gguf`); todo lo aprendido es inventado y no procede de datos de personas reales. El despliegue de referencia se hizo con llama.cpp v0.7.0 (`620d2225`), con carga de varios adaptadores a escala 0 y seleccion por peticion mediante `--lora-scaled`, `--lora-init-without-apply` y el campo `lora` en `/v1/chat/completions`.

## Capacidades

- Recuperacion de hechos memorizados: con el adaptador de Ines Varga activo y sin apuntes en el prompt, Glimmer acierta 54 de 115 hechos retenidos frente a 1 del modelo base.
- Personalizacion por perfil: cuatro adaptadores independientes, conmutables por peticion en el servidor llama.cpp.
- Aprendizaje continuo validado: las actualizaciones se filtran con controles de honestidad y de olvido antes de conservarse.
- Servido multi-adaptador: permite cargar varios LoRA a escala 0 y activar uno por solicitud.
- Generacion de texto y respuesta a preguntas sobre los apuntes aprendidos.
- No hay informacion sobre tool calling, function calling, agentes, capacidades multilingues, vision, audio ni modo de razonamiento.

## Casos de uso

- Investigacion sobre aprendizaje continuo: usar el ciclo Afterglow para estudiar como se consolidan hechos en adaptadores pequenos sin reentrenar el modelo base, aprovechando el mecanismo de validacion y rollback documentado.
- Demostracion de memoria personal persistente: servir Glimmer con un adaptador activo para que responda preguntas sobre un perfil concreto sin inyectar los apuntes en el prompt, reduciendo el contexto consumido.
- Evaluacion de tecnicas anti-olvido: reproducir las comprobaciones de honestidad y olvido sobre 200 preguntas para medir cuanto desplaza un adaptador el comportamiento del modelo base.
- Enrutado de perfiles en un mismo servidor: cargar los cuatro adaptadores con `--lora-scaled` a escala 0 y activar el adecuado por peticion mediante el campo `lora`, util para comparar perfiles en una sola instancia.
- Pruebas de despliegue en hardware de consumo: validar el servido de un modelo de 30B cuantizado en Q4_K_M con LoRA en una RTX 4090 usando llama-server con `-ngl 99 -fa on -c 32768 --jinja`.
- Auditoria de sesgos inducidos por fine-tuning: medir como las actualizaciones nocturnas vuelven al modelo mas decidido, mas conciso y menos propenso a decir que no sabe, antes de decidir si un adaptador es apto para produccion.

## Benchmarks y rendimiento

Resultados publicados en la model card (hechos acertados sobre preguntas retenidas, con los apuntes fuera del prompt y dentro del prompt):

| Perfil | Sin adaptador (notas off) | Con adaptador (notas off) | Sin adaptador (notas en prompt) | Con adaptador (notas en prompt) |
|---|---|---|---|---|
| Perfil 1 (Ines Varga, noche 9) | 1 / 115 | 54 / 115 | 69 | 86 |
| Perfil 2 | 0 / 128 | 62 / 128 | 42 | 83 |
| Perfil 3 | 0 / 137 | 60 / 137 | 74 | 86 |
| Perfil 4 | 0 / 128 | 36 / 128 | 48 | 66 |

Datos adicionales: 12 de 40 actualizaciones nocturnas (noches 4 a 11) superaron los controles; los cuatro adaptadores publicados pasaron las comprobaciones sobre 200 preguntas. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma directa; el base de referencia es `Muse-Glimmer-30B-KQuant-17GB-Q4_K_M.gguf` (17 GB en Q4_K_M) y los adaptadores ocupan 0.8 GB en total.
- GPU recomendadas: el autor indica que ejecuto el sistema en una unica RTX 4090; no se especifican otras GPU.
- Cabe en GPU de consumo: si, segun el autor, en una RTX 4090 con el base en Q4_K_M.
- Opciones de despliegue: llama.cpp v0.7.0 (`620d2225`) con `llama-server`; descarga con `hf download`. No hay informacion sobre vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables de la misma categoria (adaptadores LoRA GGUF de aprendizaje continuo sobre un base de 30B).

## Limitaciones y advertencias

- Los adaptadores solo anaden los hechos de las personas ficticias; no mejoran a Glimmer en general.
- El entrenamiento sobre hechos nuevos puede desplazar la forma en que Glimmer responde a otras preguntas; el autor advierte explicitamente de no usar estos adaptadores como adaptador de chat por defecto.
- Las actualizaciones tempranas vuelven al modelo mas decidido, mas conciso y menos propenso a admitir que no sabe; es una medicion sobre 200 preguntas, no una garantia.
- Requieren el modelo base Muse Glimmer 30B para funcionar; no son modelos autonomos.
- La licencia Apache 2.0 del repositorio convive con la Muse Glimmer Usage Policy de Meta, que se aplica a cualquier uso de los adaptadores con Glimmer; conviene revisar ambas antes de un uso comercial.
- No hay informacion sobre sesgos, riesgo de alucinacion fuera del dominio de los apuntes ni cobertura idiomatica.
- Los datos de entrenamiento son inventados; no deben tratarse como conocimiento factual sobre personas reales.

## Enlaces

- Hugging Face: https://huggingface.co/oneiron-dev/afterglow-night-adapters
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B-GGUF
- Repositorio del proyecto: https://github.com/oneiron-dev/muse-glimmer-afterglow
- Script de servido de referencia: https://github.com/oneiron-dev/muse-glimmer-afterglow/blob/main/app/serve/serve_on_host.py
- Metadatos en JSON: https://huggingface.co/oneiron-dev/afterglow-night-adapters/resolve/main/oneiron-release.json
- Politica de uso del base: https://huggingface.co/oneiron-dev/afterglow-night-adapters/blob/main/USAGE_POLICY.md
