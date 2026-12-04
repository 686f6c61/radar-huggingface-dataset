# Xylolabs/Sophon-Realtime-32B-Flash-Tenstorrent-Tensix

## Resumen

Sophon-Realtime-32B-Flash-Tenstorrent-Tensix es una distribucion cuantizada de los pesos del modelo adventists-ai/Sophon-Realtime-32B-Flash-BF16, publicada por Xylolabs y optimizada especificamente para el hardware Tenstorrent Tensix. El objetivo no es otro que permitir la inferencia de un modelo de 32.000 millones de parametros sobre aceleradores Tenstorrent sin perder fidelidad respecto al original en BF16, aprovechando los formatos nativos de bloque flotante de la pila TT-NN (ttnn.bfloat4_b y ttnn.bfloat8_b).

La publicacion incluye un unico directorio (bfp4d/) con pesos en safetensors que combinan precision BF16 para normas y embeddings, bfloat4_b para las matrices de las capas medias de MLP y expertos, y bfloat8_b para down_proj, expertos compartidos, primera y ultima capa y atencion. Segun la model card, la divergencia media en KL respecto al modelo BF16 es de 0,0224 y el acuerdo top-1 alcanza el 94,82 %, lo que indica una degradacion muy contenida para una cuantizacion de 4 bits en la mayor parte de las matrices.

El modelo es relevante ahora porque representa un paso practico hacia el despliegue de LLM de gran tamano en silicio no-GPU (Tenstorrent), un ecosistema en crecimiento para inferencia de bajo coste energetico. La licencia Apache 2.0 facilita su adopcion comercial, si bien el modelo base y el pipeline de cuantizacion deben validarse por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada del modelo base Sophon-Realtime-32B-Flash) |
| Parametros totales | 32 000 millones (aproximado, segun nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat4_b, bfloat8_b (block floating point), bf16 para normas y embeddings |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (cuantizados para TT-NN) |
| Tamano del repo | 65,5 GB (28,143 GB empaquetado en bfp4d/) |
| Modelo base | adventists-ai/Sophon-Realtime-32B-Flash-BF16 (revision 9a08b689) |
| Hardware objetivo | Tenstorrent Tensix (tt-metal / TT-NN) |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde al modelo base Sophon-Realtime-32B-Flash-BF16, del que no se detallan en la informacion disponible ni la composicion del dataset de entrenamiento ni el proceso de alineacion (RLHF/DPO). Lo que si se documenta es el proceso de cuantizacion: Xylolabs aplica GPTQ con estimador OBS basado en Hessiano y descenso por coordenadas para calibrar los pesos, de modo que las matrices lineales cuantizadas caigan de forma bit-exacta sobre la rejilla de ttnn.bfloat4_b o ttnn.bfloat8_b. Esto evita una segunda perdida de cuantizacion al empaquetar en TT-NN.

La estrategia de precision es mixta y selectiva: las capas medias de gate/up del MLP y de los expertos se llevan a bfloat4_b, mientras que down_proj, expertos compartidos, primera y ultima capa y atencion se mantienen en bfloat8_b; normas y embeddings permanecen en BF16. Esta asignacion busca preservar las partes mas sensibles del modelo (entrada/salida y atencion) mientras comprime agresivamente el cuerpo de la red. No se especifican innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto autoregresiva (pipeline text-generation).
- Razonamiento y conversacion multi-turno, heredados del modelo base de 32B.
- Capacidad de codigo y matematicas: no confirmada explicitamente en la informacion disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (el campo de idiomas no esta relleno).
- Capacidades especiales (vision, audio, modo thinking): no disponibles.
- Inferencia optimizada en hardware Tenstorrent Tensix mediante TT-NN.

## Casos de uso

- Despliegue en aceleradores Tenstorrent: el caso principal; permite ejecutar un LLM de 32B en tarjetas Tensix usando TT-NN sin re-cuantizar, gracias a que los pesos ya estan en la rejilla bfloat4_b/bfloat8_b.
- Servicio de generacion de texto en produccion con coste energetico reducido: adecuado para entornos donde el consumo por token es un criterio critico y se dispone de hardware Tenstorrent.
- Prototipado de pipelines de inferencia con tensix-runner: util para equipos que evaluan el ecosistema tt-metal antes de comprometerse con hardware.
- Investigacion en cuantizacion: el modelo sirve como referencia reproducible de GPTQ con OBS + descenso por coordenadas sobre formatos de bloque flotante, con metricas KL y top-1 publicadas.
- Evaluacion comparativa BF16 vs BFP4/BFP8: permite medir en produccion la perdida real de calidad (KL 0,0224, top-1 94,82 %) frente al original.
- Generacion de texto en entornos on-premise con requisitos de licencia permisiva: la licencia Apache 2.0 facilita su integracion en productos comerciales.
- Base para fine-tuning o destilacion posterior sobre hardware Tenstorrent: no documentado, pero plausible dado el formato estandar safetensors.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card unicamente reporta metricas de fidelidad de la cuantizacion respecto al modelo BF16:

| Metrica | Valor |
|---|---|
| KL media respecto a BF16 | 0,022400 |
| Acuerdo top-1 | 94,82 % |
| Tamano empaquetado (bfp4d/) | 28,143 GB |

## Requisitos de hardware

- VRAM/memoria: el directorio empaquetado ocupa 28,143 GB; el repo completo son 65,5 GB (incluye pesos sin empaquetar y metadatos).
- GPU recomendadas: no aplica de forma nativa; el modelo esta pensado para aceleradores Tenstorrent Tensix (tt-metal / TT-NN).
- Compatibilidad con GPU consumer: no documentada. El formato bfloat4_b/bfloat8_b de TT-NN no es directamente cargable en CUDA sin conversion.
- Opciones de despliegue: TT-NN (ttnn.bfloat4_b / ttnn.bfloat8_b), tensix-bfp-gptq y tensix-runner; la model card menciona tambien carga con transformers, aunque el formato esta optimizado para TT-NN.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Sophon-Realtime-32B-Flash-Tenstorrent-Tensix | ~32B | no disponible | bfloat4_b / bfloat8_b | Apache 2.0 | Tenstorrent Tensix |
| adventists-ai/Sophon-Realtime-32B-Flash-BF16 | ~32B | no disponible | BF16 | no disponible | GPU generica |
| Alternativas de 32B en BFP4/BFP8 para TT-NN | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de calidad por cuantizacion: aunque contenida (KL 0,0224), existe una divergencia respecto al BF16 que puede afectar a tareas sensibles a la precision.
- Dependencia de hardware: el formato esta disenado para Tensix; su uso fuera de TT-NN requiere conversion y puede no ser bit-exacto.
- Idiomas soportados no declarados: riesgo de comportamiento irregular en lenguas distintas del ingles si el modelo base no las cubre.
- Sesgos y alucinaciones: no documentados en la informacion disponible; deben evaluarse por separado sobre el modelo base.
- Capacidades (tool calling, agentes, vision) no confirmadas: no asumir su disponibilidad sin validacion.
- Licencia: Apache 2.0 en esta distribucion, pero conviene verificar la licencia del modelo base adventists-ai/Sophon-Realtime-32B-Flash-BF16 antes de uso comercial.
- Modelo recien publicado (diciembre de 2026) con 0 descargas y 0 likes: sin validacion comunitaria ni reportes de produccion.
- Fecha de creacion inusual (2026): verificar la procedencia y vigencia de los artefactos antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Sophon-Realtime-32B-Flash-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/adventists-ai/Sophon-Realtime-32B-Flash-BF16
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Assets de Xylolabs: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
