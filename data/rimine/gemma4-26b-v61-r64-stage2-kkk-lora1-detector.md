# rimine/gemma4-26b-v61-r64-stage2-kkk-lora1-detector

## Resumen

`rimine/gemma4-26b-v61-r64-stage2-kkk-lora1-detector` es un adaptador LoRA en formato safetensors publicado por el usuario rimine sobre el modelo base `google/gemma-4-26B-A4B-it`. Segun la model card, se trata de un adaptador de segunda etapa (stage-2) del pipeline "Direct r=64 SFT" con rango r=64, derivado a su vez de un adaptador padre de stage-1 denominado `gemma4-26b-v61-r64-lora1-detector`, con un tamano de repositorio de 0,3 GB (284 MiB segun la model card). No es un modelo completo, sino un modulo de ajuste que debe combinarse con el modelo base para su uso.

El modelo base sobre el que se aplica pertenece a la familia Gemma 4 en su variante 26B-A4B-it, lo que indica una arquitectura Mixture of Experts (MoE) con 26 mil millones de parametros totales y 4 mil millones de parametros activos, segun la nomenclatura estandar de la familia. El adaptador esta orientado a una tarea de "detector" y la model card menciona metricas de seleccion y validacion sobre conjuntos de evaluacion internos (`Test62-v5`, `V3-T1`, `Old22`) con precision de think desactivado (Think-OFF) y una metrica de especificidad de 1,000 sin falsos positivos. La relevancia actual es limitada fuera del contexto del autor: registro con 0 descargas y 0 likes en el momento de la consulta, sin licencia ni idiomas declarados.

Toda la informacion disponible proviene de los metadatos de Hugging Face y de la model card del autor. Los apartados que dependen de datos no publicados se marcan explicitamente como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango r=64) sobre modelo base MoE `google/gemma-4-26B-A4B-it` |
| Parametros totales | No disponible para el adaptador (284 MiB en safetensors); modelo base: 26B por nomenclatura (`A4B`) |
| Parametros activos | 4B en el modelo base, por nomenclatura `A4B` (adaptador: no disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponibles (pesos en safetensors) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (284 MiB / ~0,3 GB en repo) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 64 aplicado sobre `google/gemma-4-26B-A4B-it`, un modelo de la familia Gemma 4 en configuracion MoE con 26B de parametros totales y 4B activos segun su denominacion. Segun la model card, el adaptador se obtuvo mediante un pipeline SFT "Direct r=64" en dos etapas: un adaptador padre de stage-1 (`gemma4-26b-v61-r64-lora1-detector`) y este adaptador de stage-2, que actua como "detector". Se selecciono automaticamente la variante de entrenamiento `st00_zs` en modo Think-OFF (sin modo de razonamiento extendido).

Los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF/DPO) no estan disponibles. La model card reporta verificacion de integridad: 410 de 410 tensores finitos y distintos de cero. Tambien reporta metricas internas de seleccion: `Test62-v5 L50 = 0.6786 (38/56)`, `Spec = 1.000` con 0 falsos positivos, `V3-T1 L50 = 0.7097` y `Old22 L50 = 0.7619`. La definicion exacta de estas metricas y conjuntos no se documenta.

## Capacidades

- Tarea especifica de deteccion (clasificacion binaria o de alertas) segun la nomenclatura "detector" y las metricas de especificidad/positivos de la model card.
- Hereda las capacidades del modelo base `google/gemma-4-26B-A4B-it`: generacion de texto y conversacion en modo instruct/chat.
- Modo Think desactivado (Think-OFF) en la variante seleccionada (`st00_zs`).
- Capacidades de tool calling, agentes, vision, audio o codigo: no disponibles en la informacion proporcionada.
- Soporte multilingue: no disponible.

## Casos de uso

- Filtrado de contenidos en pipelines de moderacion: el adaptador actua como detector especializado sobre el modelo base para clasificar entradas y marcar alertas, aprovechando la metrica de especificidad 1,000 sin falsos positivos reportada en los conjuntos internos del autor.
- Investigacion academica sobre adaptadores LoRA en MoE: permite reproducir el pipeline SFT de dos etapas (stage-1 y stage-2) sobre un MoE de 26B-A4B y comparar el efecto del ajuste con y sin modo Think.
- Evaluacion de tecnicas de deteccion con LLM: el adaptador sirve como punto de partida para experimentar con clasificacion via prompting o salida estructurada, sustituyendo modelos dedicados de clasificacion.
- Integracion en flujos de analisis de registros: el modelo base, combinado con el adaptador, puede procesar lotes de texto y devolver etiquetas de deteccion en entornos de analisis interno.
- Validacion de pipelines de adaptadores: el repositorio sirve para comprobar la carga de adaptadores safetensors de rango 64 en frameworks como PEFT, vLLM con LoRA o TGI con adaptadores.
- Base para ajuste adicional: al ser un adaptador LoRA, puede fusionarse con el modelo base y continuar el entrenamiento sobre conjuntos propios especificos del dominio de deteccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Unicamente se reportan metricas internas del autor en la model card:

| Conjunto | Metrica | Valor |
|---|---|---|
| Test62-v5 L50 (Think-OFF) | Precision | 0.6786 (38/56) |
| Spec | Especificidad | 1.000 (0 okFP) |
| V3-T1 L50 | Precision | 0.7097 |
| Old22 L50 | Precision | 0.7619 |

La definicion exacta de "L50", "Spec" y "okFP" no esta disponible en la informacion proporcionada.

## Requisitos de hardware

- El adaptador en si ocupa 284 MiB (0,3 GB) en safetensors y puede cargarse en cualquier GPU con memoria suficiente para el modelo base.
- El modelo base `google/gemma-4-26B-A4B-it` es un MoE de 26B totales y 4B activos: la VRAM necesaria depende de la cuantizacion elegida, que no esta detallada en la informacion disponible.
- GPU recomendadas para el modelo base: no disponibles en la informacion; por el tamano, se requeririan GPU de datacenter o de gama alta con suficiente VRAM segun cuantizacion.
- Opciones de despliegue: PEFT con PyTorch/Transformers, vLLM con soporte LoRA, TGI con adaptadores; llama.cpp y Ollama no estan confirmados para el modelo base en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la misma categoria (adaptadores de deteccion LoRA sobre Gemma 4) ni datos de benchmarks estandar del modelo base.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `rimine/gemma4-26b-v61-r64-stage2-kkk-lora1-detector` | Adaptador r=64 sobre base 26B-A4B | No disponible | No disponible | Hugging Face (0 descargas) |
| Modelos comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Artefacto sin uso documentado fuera del contexto del autor: 0 descargas y 0 likes en la fecha de la ficha, sin pipeline declarado.
- Licencia no disponible: no se puede confirmar el uso comercial del adaptador ni las condiciones derivadas del modelo base.
- Idiomas no declarados: no se puede asumir soporte multilingue mas alla del modelo base.
- El adaptador no es un modelo autonomo: requiere cargar `google/gemma-4-26B-A4B-it` y, presumiblemente, el adaptador padre de stage-1.
- Las metricas internas reportadas (`L50`, `Spec`) provienen de conjuntos no publicados; no son comparables con benchmarks publicos y no se ha verificado su generalizacion.
- El modo Think-OFF seleccionado implica que el adaptador esta calibrado sin razonamiento extendido; el comportamiento con modo Think activado no esta documentado.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion proporcionada.
- Sin cuantizaciones publicadas ni instrucciones de despliegue; el rendimiento en produccion no esta caracterizado.

## Enlaces

- Hugging Face: https://huggingface.co/rimine/gemma4-26b-v61-r64-stage2-kkk-lora1-detector
- Modelo base citado en la model card: `google/gemma-4-26B-A4B-it` (sin URL proporcionada)
- Adaptador padre citado en la model card: `gemma4-26b-v61-r64-lora1-detector` (sin URL proporcionada)
- Papers, blogs, repositorios y demos: no disponibles en la informacion proporcionada
