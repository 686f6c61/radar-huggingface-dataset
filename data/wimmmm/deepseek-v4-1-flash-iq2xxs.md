# wimmmm/deepseek-v4.1-flash-iq2xxs

## Resumen

DeepSeek-V4.1-Flash-IQ2XXS es una cuantizacion GGUF uniforme de aproximadamente 2,3 bits del checkpoint oficial `deepseek-ai/DeepSeek-V4.1-Flash-1017`, publicada por el usuario wimmmm. El modelo original es un Mixture of Experts (MoE) multimodal de DeepSeek con capacidad image-text-to-text y una ventana de contexto de 1.048.576 tokens. Esta version empaqueta el checkpoint en un contenedor "radiance" orientado a inferencia en GPUs AMD RDNA4 (gfx1201), concretamente en configuraciones de 4x Radeon AI PRO R9700.

La relevancia de esta ficha radica en que demuestra la viabilidad de servir un MoE de gran tamano con contexto de un millon de tokens en hardware consumer/prosumer AMD mediante cuantizacion agresiva (iq2_xxs en los expertos enrutados), manteniendo el tronco y la atencion en q6_K-q8_0. El autor declara explicitamente que no hay abliteration y que el comportamiento coincide con el modelo oficial.

El contenedor pesa 251 GiB y se sirve con el runtime `stilldeadcode/radiance` (version 2.6.0), un stack ROCm propio del ecosistema radiance. No se trata de un modelo nuevo entrenado desde cero, sino de una distribucion de pesos cuantizados con un runtime especifico, lo que condiciona fuertemente su portabilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (image-text-to-text); detalles completos del modelo base no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (el modelo base es MoE, pero no se especifica el numero de expertos activos) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | GGUF uniforme ~2,3 bits (iq2_xxs en expertos enrutados); tronco/atencion q6_K-q8_0; Engram iq4_nl; KV cache fp8 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF dentro de contenedor radiance (`.rad`); no safetensors estandar |
| Tamano del contenedor | 251 GiB |
| Runtime | `stilldeadcode/radiance:2.6.0` (ROCm, AMD) |
| Hardware objetivo | 4x AMD Radeon AI PRO R9700 (gfx1201, RDNA4) |
| Drafter especulativo | DSpark drafter omitido (`num-speculative-tokens: 0`) |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal de DeepSeek con pipeline image-text-to-text, segun los tags del repositorio. La model card no detalla la composicion del dataset de entrenamiento, el numero de tokens vistos, ni si hubo fases de RLHF o DPO; esa informacion no esta disponible en el material proporcionado. Tampoco se especifica el numero total de parametros ni cuantos expertos se activan por token.

La innovacion tecnica de esta publicacion no esta en el entrenamiento sino en el empaquetado: se aplica la receta de forma UD-IQ1_S de bakon3 pero elevando todos los expertos enrutados a iq2_xxs, generando un GGUF uniforme de ~2,3 bits con la matriz de importancia de Unsloth UD-IQ1_S. El tronco y la atencion se mantienen en q6_K-q8_0 para preservar calidad, y el modulo Engram se cuantiza a iq4_nl. La conversion se realizo con `rad-convert` en la imagen `stilldeadcode/radiance:2.4.1` y se sirve en la 2.6.0. El autor indica que no se aplico abliteration, de modo que el comportamiento debe coincidir con el modelo oficial. El runtime emplea colocacion `expert_tiered` con pool de host fijado en memoria (pinned) y disk-tier para los pesos, lo que permite que los expertos se distribuyan entre VRAM, RAM y disco.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno, heredados del modelo base DeepSeek-V4.1-Flash-1017.
- Procesamiento multimodal image-text-to-text (entrada de imagenes y texto), segun el pipeline declarado.
- Ventana de contexto de 1.048.576 tokens, adecuada para documentos extensos, repositorios de codigo o historiales largos.
- Servicio concurrente limitado a 4 secuencias (`max-num-seqs: 4`) y 4096 tokens por lote en la configuracion de referencia.
- Cache de prefijo de 4096 MiB para reutilizar contexto entre peticiones.
- Soporte de tool calling, agentes y modo thinking: no disponible en la informacion proporcionada (no se confirma ni se descarta).
- Capacidades multilingues: no disponible.
- Capacidades de codigo y matematicas: no disponible de forma explicita en la model card.

## Casos de uso

- Analisis de documentos de gran extension: con 1.048.576 tokens de contexto, el modelo puede ingerir libros tecnicos completos, expedientes o bases de codigo en una sola pasada sin trocear, algo inviable en modelos de 32k-128k.
- Procesamiento de imagenes con contexto textual largo: al ser image-text-to-text, permite tareas como extraccion de datos de capturas o diagramas acompanados de especificaciones extensas en el mismo prompt.
- Despliegue en laboratorios con hardware AMD: el contenedor radiance y la configuracion para 4x R9700 permiten montar un nodo de inferencia sobre ROCm sin depender de CUDA.
- Investigacion sobre cuantizacion extrema: sirve como banco de pruebas para medir la degradacion de un MoE a ~2,3 bits frente al checkpoint oficial en tareas de razonamiento.
- Prototipado de asistentes con memoria larga: la cache de prefijo de 4096 MiB y el contexto de 1M facilitan chatbots que recuerdan conversaciones muy extensas.
- Evaluacion comparativa de variantes de cuantizacion: el autor ofrece datos de rendimiento frente a la variante mixta iq1_s/iq2_xxs y a la MXFP4, lo que permite elegir el equilibrio velocidad/calidad.
- Servicio batch de baja concurrencia: con `max-num-seqs: 4` encaja en entornos de investigacion donde prima el contexto largo sobre el throughput masivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card solo aporta metricas de rendimiento del runtime en 4x R9700 a 300 W, con contexto de 1M, KV en fp8 y 4 secuencias:

| Imagen | Decode x1 | Decode x4 | Decode x8 | Prefill @32k | Smoke test |
|---|---|---|---|---|---|
| upstream 2.6.0 | 54,6 tok/s | 65,6 tok/s | 96,9 tok/s | 2.796 tok/s | 8/8 PASS |
| bakon ds41-novl | 52,9 tok/s | 142,7 tok/s | 95,0 tok/s | no disponible | no disponible |

Como referencia, el autor cita que la variante mixta iq1_s/iq2_xxs (243 GiB) alcanza 71,6 tok/s en x1 y 139-168 tok/s en x4 en el mismo equipo, pero con salidas mas ruidosas, y que la variante MXFP4 "lossless" (386 GiB) rinde ~4 tok/s porque sus 69 GiB/rank de expertos se transmiten por PCIe.

## Requisitos de hardware

- VRAM: la configuracion de referencia usa 4 ranks (tp: 4) con un pool de host fijado de ~48 GiB por rank; el contenedor completo ocupa 251 GiB, por lo que no cabe integramente en VRAM y requiere colocacion tiered con disco.
- GPU recomendadas: 4x AMD Radeon AI PRO R9700 (gfx1201, RDNA4), que es el unico hardware validado en la model card.
- GPU consumer: no se documenta soporte en GPUs consumer convencionales; el stack depende de ROCm y de gfx1201.
- Despliegue: exclusivamente mediante el runtime `stilldeadcode/radiance:2.6.0` en podman, con `--privileged`, `/dev/kfd`, `/dev/dri` y limites de memlock elevados. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 54,6 tok/s en decode x1 y 2.796 tok/s de prefill a 32k en la configuracion indicada; el rendimiento cae drasticamente si el pool de host colapsa y los expertos se transmiten desde disco.
- Requisito critico: el servicio podman debe ejecutarse con `LimitMEMLOCK=infinity` o `ulimit -l unlimited`; de lo contrario el pool colapsa y la inferencia se ralentiza mucho.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware |
|---|---|---|---|---|---|
| deepseek-v4.1-flash-iq2xxs (esta ficha) | no disponible (MoE) | 1.048.576 | iq2_xxs uniforme, 251 GiB | MIT | 4x R9700 (ROCm) |
| Variante mixta iq1_s/iq2_xxs | no disponible (MoE) | 1.048.576 | mixta, 243 GiB | MIT | 4x R9700 (ROCm) |
| Variante MXFP4 "lossless" | no disponible (MoE) | 1.048.576 | MXFP4, 386 GiB | MIT | 4x R9700, imagen bakon |
| DeepSeek-V4.1-Flash-1017 (oficial) | no disponible (MoE) | 1.048.576 | pesos originales | no disponible | no disponible |

Las tres variantes comparten modelo base y contexto; difieren en tamano, velocidad y fidelidad de salida. La MXFP4 es la mas fiel pero la mas lenta por streaming PCIe, mientras que la iq1_s/iq2_xxs es mas rapida pero con salidas mas ruidosas.

## Limitaciones y advertencias

- La cuantizacion a ~2,3 bits puede degradar la calidad respecto al checkpoint oficial; el autor no aporta benchmarks de calidad que lo cuantifiquen.
- El autor advierte que la variante mixta comparable produce salidas "mas ruidosas"; no se descarta un efecto similar, aunque menor, en esta variante uniforme.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no hay evaluacion especifica publicada para esta cuantizacion.
- Dependencia total del runtime radiance y de ROCm/gfx1201: no es portable a CUDA ni a stacks estandar como vLLM o llama.cpp.
- La configuracion de referencia limita a 4 secuencias concurrentes, lo que restringe el uso en produccion de alta carga.
- El rendimiento depende criticamente del limite de memlock del host; una mala configuracion degrada el throughput de forma severa.
- Idiomas soportados no documentados; no se puede garantizar calidad multilingue.
- Licencia MIT declarada por el publicador de la cuantizacion; conviene verificar la licencia del checkpoint base antes de uso comercial.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria.
- El DSpark drafter esta omitido, por lo que no hay decodificacion especulativa activa en esta configuracion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/wimmmm/deepseek-v4.1-flash-iq2xxs
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Imagen de runtime: docker.io/stilldeadcode/radiance:2.6.0 (referenciada en la model card)
- Imagen de conversion: stilldeadcode/radiance:2.4.1 (referenciada en la model card)
