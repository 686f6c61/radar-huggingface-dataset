# zsulysses/Amuse-Glummer-30B-v1-STQ-Basalt

## Resumen

Amuse-Glummer-30B-v1-STQ-Basalt es una cuantizacion de terceros del modelo TheDrummer/Amuse-Glummer-30B-v1, publicada por el usuario zsulysses. Se distribuye en dos packs en formato Basalt (heredero del esquema STQ PAIR1 de sushi) con precisión efectiva de 3.00 bpw y 2.50 bpw, pensados para ejecutarse en GPU de consumo con 16 GB o 12 GB de VRAM. El modelo base es un fine-tune de Meta Muse-Glimmer-1.5-30B, un modelo de 30.000 millones de parametros de arquitectura multivariante (torre de visión y drafter incluidos en el pack NVFP4 de referencia).

La relevancia de esta ficha radica en que demuestra la viabilidad de servir un modelo de 30B en una RTX 5060 Ti de 16 GB manteniendo contextos de hasta 131.072 tokens con rendimiento práctico (62 tokens/s en prosa, 119 tokens/s en código). No obstante, la dependencia de Basalt v0.11 o superior, la llamada a GPUs serie RTX 50 y la licencia no explícita del modelo base son caveats importantes para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Amuse-Glummer-30B-v1 sobre Muse-Glimmer-1.5-30B; incluye torre de vision y drafter) |
| Parametros totales | 30B (modelo base); metadatos del Hub: 3.328.416 (sanitizado, no representativo) |
| Parametros activos | No disponible |
| Longitud de contexto | Hasta 229.376 tokens funcionales; 131.072 recomendado (recall degradada por encima de 180k) |
| Tipos de cuantizacion | Basalt STQ PAIR1 a 3.00 bpw y 2.50 bpw; KV cache en NVFP4; imatrix incluida |
| Idiomas soportados | No disponibles |
| Licencia | No disponible (remite a la model card original de TheDrummer; base Muse-Glimmer-1.5-30B en Apache 2.0 con usage policy) |
| Formato de pesos | Basalt (.basalt); imatrix permite conversion a GGUF |

## Arquitectura y entrenamiento

La cuantizacion parte de TheDrummer/Amuse-Glummer-30B-v1, que a su vez deriva de Meta Muse-Glimmer-1.5-30B, un modelo multimodal de 30B con torre de vision integrada. El pack de cuantizacion se construye con el esquema STQ PAIR1 de sushi, disenado por florian862-art para las cuantizaciones de Muse-Glimmer. Segun la model card, los embeddings, la cabeza de salida, la torre de vision y el drafter provienen de un pack NVFP4 de waldie, lo que explica que la cuantizacion preserve componentes auxiliares criticos para la decodificacion especulativa.

El ajuste de cuantizacion se realizo sobre un corpus con peso sesgado hacia roleplay (RP). El autor probo varias corridas y selecciono la que mas se acercaba al original en RP, a cambio de una ligera perdida en el uso agente (agentic use). No se detalla el numero de tokens de entrenamiento ni si hubo fases de RLHF o DPO adicionales sobre el modelo base.

## Capacidades

- Generacion de texto en prosa (roleplay y conversacion), con ajuste especifico hacia ese dominio.
- Generacion de codigo (69 tokens/s con 3.00 bpw y ~140 tokens/s con 2.50 bpw en Basalt v0.12.0).
- Capacidades multimodales por herencia de Muse-Glimmer 1.5 (torre de vision en el pack NVFP4).
- Razonamiento con niveles configurables (`medium` por defecto; `xhigh` con advertencias del autor del modelo base).
- Decodificacion especulativa mediante drafter (activada por defecto en Basalt; `--spec 0` la desactiva).
- Soporte de contexto largo: funcional hasta ~229k, con recall degradada en pruebas a 180k y 225k.
- Uso agente: el autor senala un coste ligero en este ambito frente al modelo original.
- Tool calling / function calling: no se documenta explicitamente en la informacion disponible.
- Idiomas: no disponibles.

## Casos de uso

- Roleplay y narrativa interactiva: es el dominio hacia el que esta sesgado el corpus de tuning, con 93,0% top-1 en RP held-out (3.00 bpw) y 90,4% (2.50 bpw). Adecuado para aplicaciones de chat largo con memoria conversacional extendida.
- Generacion de codigo asistida en local: los 119 tokens/s en codigo con 3.00 bpw (140 con 2.50) lo hacen viable para autocompletado e integracion en editores sobre hardware de 16 GB.
- Procesamiento de documentos extensos: el contexto de 131k (y hasta 229k con recall reducida) permite resumir o extraer informacion de contratos, informes o codigo multi-archivo en una sola pasada.
- Inferencia de vision en local: la torre de vision incluida en el pack NVFP4 permite describir imagenes o extraer datos sin depender de APIs externas.
- Experimentacion en investigacion: la imatrix publicada permite generar variantes GGUF propias y ajustar trade-offs entre bpw y calidad sin reentrenar.
- Servidores de bajo presupuesto: el modo 2.50 bpw cabe en 12 GB con `--spec 0` o contexto reducido, habilitando despliegues en tarjetas de gama media.
- Pipelines de codigo con verificacion: la combinacion de并不意味着 decodificacion especulativa + contexto largo reduce el coste de iteraciones sobre repos completos.

## Benchmarks y rendimiento

| Metrica | 3.00 bpw | 2.50 bpw |
|---|---|---|
| Top-1 held out RP | 93,0% | 90,4% |
| Top-1 Basalt Suite | 93,6% | 90,8% |
| Generacion prose (tok/s, Basalt v0.12.0, RTX 5060 Ti) | ~62 | ~65 |
| Generacion codigo (tok/s, Basalt v0.12.0, RTX 5060 Ti) | ~119 | ~140 |
| Lectura de prompt 48K (tok/s) | ~1.700 | no disponible |
| Lectura de prompt 122K (tok/s) | ~1.400 | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los valores anteriores corresponden a evaluaciones internas del autor.

## Requisitos de hardware

- VRAM estimada: 16 GB para el pack 3.00 bpw con contexto de 131k y `--vram-reserve-mib 300`; 12 GB para el 2.50 bpw a 131k con `--spec 0` o contexto acortado.
- GPU recomendadas: RTX 50-series obligatoria (Basalt v0.11 o superior requieren soporte NVFP4). Pruebas realizadas en RTX 5060 Ti de 16 GB.
- Infraestructura de datacenter (A100, H100): no disponible en la documentacion; el formato Basalt esta orientado a GPUs de consumo serie 50.
- Opciones de despliegue: `basalt serve` (libreria Basalt); conversion a GGUF posible mediante la imatrix incluida; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 62-65 tok/s en prosa y 119-140 tok/s en codigo con el drafter activo; 1.700 tok/s de prefilling a 48k y 1.400 a 122k.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zsulysses/Amuse-Glummer-30B-v1-STQ-Basalt | 30B | 131k recomendado (229k funcional) | RP held-out 93,6%/90,8% (Basalt Suite) | No disponible | Hub, formato Basalt |
| TheDrummer/Amuse-Glummer-30B-v1 | 30B | No disponible | Referencia de calidad en RP y agentic | No disponible | Hub, formato original |
| Muse-Glimmer-1.5-30B (Meta) | 30B | No disponible | Base del modelo | Apache 2.0 + usage policy | Hub |
| florian862-art/Muse-Glimmer-1.5-30B-STQ-Basalt | 30B | No disponible | Cuantizacion similar de Glimmer base | Heredada de Muse-Glimmer | Hub |

## Limitaciones y advertencias

- Licencia no disponible: el autor remite a la model card de TheDrummer y debe contactarse con el para uso comercial. La base Muse-Glimmer-1.5-30B es Apache 2.0, pero la cadena de derivacion introduce incertidumbre legal.
- Sesgo de dominio: el tuning esta sesgado hacia RP, con una ligera perdida en uso agente. No es un modelo optimizado para tareas de agente automatizado.
- Recall en contexto muy largo: pruebas a 180k y 225k mostraron recall inconsistente. Recomendado operar a 131k o menos para aplicaciones que dependan de recuperacion fiable.
- Nivel `xhigh` de razonamiento: el autor advierte que puede tener problemas.
- Dependencia de GPU serie RTX 50: requiere soporte NVFP4, lo que excluye GPUs anteriores para el modo documentado.
- Riesgo de alucinacion y sesgos: no disponibles en la informacion proporcionada.
- Cambios de cuantizacion: la imatrix permite regenerar pesos, pero la correspondencia entre cuantizaciones puede variar.
- Descargas y likes en el repositorio: 0 al momento de la ficha. Modelo muy reciente (creado 2027-01-01), con poca validacion comunitaria.
- Tamano del repositorio: 28,2 GB, a tener en cuenta en almacenamiento aunque los packs individuales sean menores.

## Enlaces

- Hugging Face: https://huggingface.co/zsulysses/Amuse-Glummer-30B-v1-STQ-Basalt
- Modelo base: https://huggingface.co/TheDrummer/Amuse-Glummer-30B-v1
- Modelo original: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Usage policy del modelo original: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/USAGE_POLICY.md
- Cuantizaciones de referencia: https://huggingface.co/florian862-art/Muse-Glimmer-1.5-30B-STQ-Basalt
- Repositorio sushi (formato STQ PAIR1): https://github.com/beamivalice/sushi
