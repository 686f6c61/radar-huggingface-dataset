# Xylolabs/Qwen3.8-Flash-Next-Strata

## Resumen

Qwen3.8-Flash-Next-Strata es una cuantizacion calibrada a 4 bits de Qwen/Qwen3.8-Flash-Next (MoE de 125B parametros totales y 6B activos, con una tabla de n-gramas de 51B) realizada por Xylolabs para cuatro chips Tenstorrent Blackhole. El objetivo no es ser un checkpoint generico para GPU, sino un formato de pesos especifico de acelerador ("Strata") que reduce el almacenamiento a 108,4 GB manteniendo una divergencia KL media de 0,040 respecto a los pesos FP8 originales de Qwen, medido sobre las propias chips.

Resuelve un problema de despliegue: llevar un MoE de 125B a un TT-QuietBox 2 (dos P300x2) con paralelismo tensor 4 y experto 4 (tp4-ep4) y vLLM como servidor, sirviendo a un unico usuario texto a texto con 4.224 tokens de ventana compartida entre prompt y respuesta. Es relevante ahora porque demuestra inferencia de 63 tok/s y 2,90 J/token en hardware no-GPU con calibracion de codigos por experto y por tabla de n-gramas.

Publicado el 30 de diciembre de 2026 con 0 descargas y 0 likes, la ficha esta orientada a desarrolladores e investigadores que evaluan despliegues sobre Blackhole y no como alternativa generalista en CUDA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con tabla de n-gramas; derivada de Qwen3.8-Flash-Next |
| Parametros totales | 125B (modelo base) |
| Parametros activos | 6B (modelo base); la tabla de n-gramas suma 51B adicionales |
| Longitud de contexto | 4.224 tokens para prompt y respuesta conjuntamente (segun configuracion de servido de la model card) |
| Tipos de cuantizacion | Codigos calibrados a 4 bits (formato Strata), derivados por calibracion desde los pesos FP8 de Qwen |
| Idiomas soportados | no disponible |
| Licencia | Qwen Community License 1.0 (`qwen-community-1.0`, etiqueta `other`) |
| Formato de pesos | safetensors (formato Strata, 108,4 GB de repositorio) |

Datos adicionales del repositorio: pipeline `text-generation`, etiqueta `fp8`, `blackhole`, `tp4-ep4`, `vllm`, tamano del repositorio 108,4 GB.

## Arquitectura y entrenamiento

La arquitectura subyacente es el MoE de Qwen3.8-Flash-Next: 125B parametros totales con 6B activos por token, al que se anade una tabla de n-gramas de 51B parametros. Xylolabs no entrena el modelo, sino que cuantiza y calibra los pesos: los codigos de los expertos y los de la tabla de n-gramas se ajustan (fitted) sobre 448 fragmentos de 2.048 tokens que quedan fuera del conjunto de test, lo que evita fuga de datos en la evaluacion de divergencia.

No se detalla en la informacion disponible el numero de tokens de preentrenamiento, la composicion del dataset, ni si hubo RLHF o DPO; esos datos pertenecen al modelo base y no se reproducen aqui. La innovacion tecnica destacable es el propio empaquetado Strata: cuantizacion a 4 bits con calibracion de codigos separada para expertos y tabla de n-gramas, disenada para el layout de memoria de cuatro chips Blackhole con tp4-ep4. Como consecuencia de la cuantizacion, la divergencia KL media frente a los pesos FP8 es de 0,040 (rango del 95 %: 0,022 a 0,059), con un Top-1 del 91,7 % coincidente con el modelo de referencia.

## Capacidades

- Generacion de texto conversacional y continuacion de prosa en ingles (la model card cita "English prose" como caso medido).
- Razonamiento dentro de la ventana de 4.224 tokens, con el limite compartido entre prompt y respuesta.
- Inferencia sobre tabla de n-gramas de 51B junto al MoE, que acelera la prediccion de tokens frecuentes en dominio.
- Servido como API HTTP mediante tt-model con comprobacion (`tt-model check`) y endpoint local en el puerto 20000.
- Ejecucion en modo de un solo usuario (sin batching concurrente documentado).
- Compatibilidad con vLLM y con el ecosistema tt-model / tt-model-manager para el despliegue.
- Soporte de agentes de codificacion a traves de un prompt de quickstart que guia al agente en la instalacion.
- Capacidades multimodales, audio, vision y tool calling: no disponible (texto unicamente segun la model card).

## Casos de uso

- Servicio de chat de texto en un TT-QuietBox 2: con un unico usuario y 63 tok/s de generacion, es adecuado para bancos de pruebas y prototipos donde se dispone de hardware Blackhole y no de GPU, con TTFT de 1,13 s para un prompt de 512 tokens.
- Evaluacion de cuantizacion en hardware real: la comparacion directa frente a los pesos FP8 de Qwen con KL media de 0,040 y Top-1 del 91,7 % sirve como banco de validacion de pipelines de cuantizacion a 4 bits (tensix-bfp-gptq, tt-strata).
- Investigacion sobre eficiencia energetica: con 183,0 W y 2,90 J/token medidos, permite experimentos reproducibles de coste energetico por token frente a GPUs, usando BENCHMARKS.md como protocolo.
- Generacion de prosa y resumes en ingles: el caso medido en la model card se ejecuta en prosa inglesa hasta 4.096 tokens con 62,16 tok/s y 181,1 W, adecuado para generacion de documentos cortos en un entorno de desarrollo interno.
- Agentes de codificacion asistida: el prompt de quickstart instruye a un agente para ejecutar el modelo en tt-model, de modo que el agente puede desplegar y verificar el servicio sin intervencion manual.
- Validacion de despliegues tp4-ep4: sirve para comprobar la estabilidad de la particion tensor 4 / experto 4 en cuatro chips Blackhole antes de llevarla a cargas mayores.
- Prototipos con automatizacion local: al empaquetarse la descarga y el arranque en `tt-model pull` y `tt-model serve`, encaja en entornos aislados sin acceso a repositorios de modelos grandes durante la ejecucion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos publicados son de divergencia frente a FP8 y de rendimiento en hardware:

| Metrica | Valor |
|---|---|
| KL, WikiText | 0,064 |
| KL, chat | 0,027 |
| KL, held-out | 0,028 |
| Media KL (rango 95 %) | 0,040 (0,022 a 0,059) |
| Top-1 coincidente con FP8 | 91,7 % |
| Tamano de pesos | 108,4 GB |

Condiciones de medida de la KL: 180 posiciones con 272 a 496 tokens de precondicionamiento, medido en las chips.

| Prompt | Respuesta | TTFT | Velocidad de prompt | Generacion | Potencia | J/token | Memoria por chip |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 512 | 128 | 1,13 s | 452,7 tok/s | 63,05 tok/s | 183,0 W | 2,90 | 25,6 GiB |

Condiciones: TT-QuietBox 2 (180 W por chip), un usuario, MTP desactivado, boost de CPU host desactivado, prosa en ingles, tt-strata v0.1.7. Tras 4.096 tokens: 62,16 tok/s y 181,1 W.

## Requisitos de hardware

- Hardware objetivo: cuatro chips Tenstorrent Blackhole en una TT-QuietBox 2 (dos P300x2), con particion tp4-ep4.
- Memoria: 25,6 GiB por chip durante la inferencia, segun la tabla de rendimiento.
- Almacenamiento: 108,4 GB para los pesos Strata.
- GPU NVIDIA: no disponible; los pesos no estan publicados en formato CUDA (GGUF, FP8 estandar, AWQ o GPTQ convencionales), por lo que no hay soporte documentado en A100, H100 ni RTX 4090.
- Despliegue: tt-model / tt-model-manager, `tt-model pull Xylolabs/Qwen3.8-Flash-Next-Strata-tt-model`, `tt-model serve ... --port 20000`, y comprobacion con `tt-model check`. vLLM aparece como etiqueta y en la pila de servido.
- Prestaciones: 63,05 tok/s de generacion, 452,7 tok/s de procesado de prompt, TTFT de 1,13 s, 183,0 W y 2,90 J/token.
- Limitaciones operativas de despliegue: un solo usuario concurrente, solo texto, MTP desactivado, ventana de 4.224 tokens para prompt y respuesta en conjunto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad hardware |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-Strata (este) | 125B MoE, 6B activos + 51B n-gram | 4.224 tokens conjuntos | KL media 0,040 vs FP8; 63,05 tok/s en TT-QuietBox 2 | Qwen Community License 1.0 | Tenstorrent Blackhole (4 chips) |
| Qwen3.8-Flash-Next (base, BF16/FP8) | 125B MoE, 6B activos | no disponible en la informacion | no disponible | Qwen Community License 1.0 | GPUs NVIDIA/AMD, vLLM, SGLang |
| Qwen/Qwen3.8-Flash-Next-FP8 | 125B MoE | no disponible en la informacion | referencia de la comparacion KL | Qwen Community License 1.0 | GPUs con soporte FP8 (H100/H200) |
| Otros MoE de escala comparable | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa se limita a las variantes del propio modelo base: el checkpoint Strata ocupa una fraccion de los pesos BF16 y es la referencia practica para medir la perdida de calidad de la cuantizacion a 4 bits. No hay datos de modelos de terceros en la informacion disponible.

## Limitaciones y advertencias

- Texto unicamente; la model card no declara vision, audio ni tool calling.
- Ventana efectiva de 4.224 tokens sumando prompt y respuesta, mucho menor que la del modelo base segun la model card; los contextos largos no son viables sin cambios en la configuracion de servido.
- Un solo usuario simultaneo: no hay batching concurrente documentado, por lo que no es apto para servicio multiusuario tal cual.
- Latencia de primer token de 1,13 s con prompt de 512 tokens; con prompts largos el TTFT crece de forma apreciable.
- Solo se documenta prosa en ingles; los idiomas soportados figuran como no disponibles, por lo que el comportamiento multilingue no esta verificado.
- Riesgo de alucinacion y sesgos inherentes al modelo base de 125B: no se publican evaluaciones de seguridad, sesgo ni tasas de alucinacion para este checkpoint.
- Perdida de calidad por cuantizacion: KL media 0,040 con un rango del 95 % que llega a 0,059 y un 8,3 % de tokens en los que el Top-1 difiere del modelo FP8; en tareas sensibles conviene validar frente a la referencia.
- Licencia Qwen Community License 1.0: no es una licencia permisiva tipo Apache 2.0 y puede imponer condiciones y requisitos de atribucion (NOTICE) para uso comercial; revisar el texto antes de producción.
- Dependencia fuerte de hardware: sin soporte documentado para GPU NVIDIA o AMD, el checkpoint queda ligado a Blackhole y a la pila tt-model/tt-strata.
- Versiones concretas del stack (tt-strata v0.1.7) y condiciones de medida (MTP desactivado, sin boost de CPU) son las que producen las cifras publicadas; replicarlas fuera de esas condiciones no esta garantizado.
- Proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.
- 0 descargas y 0 likes en el momento de la ficha: no hay evidencia comunitaria de uso ni informes de incidencias.

## Enlaces

- Pagina del modelo: https://huggingface.co/Xylolabs/Qwen3.8-Flash-Next-Strata
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Pesos FP8 de referencia: https://huggingface.co/Qwen/Qwen3.8-Flash-Next-FP8
- Paquete tt-model del checkpoint: https://huggingface.co/Xylolabs/Qwen3.8-Flash-Next-Strata-tt-model
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next/blob/main/LICENSE
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Metodologia y comprobaciones: BENCHMARKS.md en el repositorio del modelo
