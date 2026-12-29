# Xylolabs/Raon-1-nano-Tenstorrent-Tensix-BFP8

## Resumen

Raon-1-nano-Tenstorrent-Tensix-BFP8 es una cuantizacion en BFP8 (block floating point bfloat8_b) del modelo KRAFTON/Raon-1-nano, publicada por Xylolabs para su ejecucion sobre hardware Tenstorrent (familias Wormhole y Blackhole) mediante el stack tt-metal/ttnn. El objetivo no es solo reducir el peso de los pesos, sino almacenarlos en el formato nativo de tiles Tensix que consume el compilador TT-NN, de modo que la inferencia en aceleradores Tenstorrent no requiera conversiones de formato en tiempo de ejecucion.

El modelo base es un transformer con atencion de tipo MLA (multi-head latent attention) con mecanismo de atencion delta y MLP, y se distribuye como checkpoint de generacion de texto para coreano e ingles. La cuantizacion mantiene en bfloat8_b el MLP, la atencion delta, la gated MLA (excepto `kv_b_proj`), la entrada por capa y la cabeza LM, dejando el resto en bf16. Los pesos se empaquetan como bytes de tile Tensix (archivos `tensix_pack.json` y `quant4.json`) y pueden desempaquetarse a bf16 para su uso en Transformers.

La relevancia ahora es de nicho pero concreta: es una de las pocas conversiones publicas de un modelo coreano-ingles al formato nativo de Tenstorrent, con una divergencia media respecto al BF16 de 0.0019 en KL. Aun asi, el propio autor advierte de que el modelo completo solo se ha ejecutado en el simulador de Blackhole y no se proporciona aun comando de ejecucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con gated MLA, atencion delta y MLP (heredada del modelo base) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP8 (bfloat8_b en bloque) para MLP, delta-attention, gated MLA salvo `kv_b_proj`, per-layer-input y LM head; resto en bf16 |
| Idiomas soportados | Coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados (`bfp8-packed/`, `tensix_pack.json`, `quant4.json`), desempaquetables a bf16 con `tensix_bfp.packed` |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base KRAFTON/Raon-1-nano (revision `fcf2d1d`), que emplea atencion latente multicabeza con compuerta (gated MLA), un mecanismo de atencion delta y un MLP por bloque, segun los detalles transparentados en la model card. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base recibio RLHF o DPO; estos datos deben consultarse en la model card de KRAFTON/Raon-1-nano.

La innovacion tecnica de esta publicacion es de cuantizacion y despliegue. El peso se convierte a formato de bloque bfloat8_b y se empaqueta en bytes de tile Tensix con la herramienta `tensix_bfp.packed` del repositorio `tensix-bfp-gptq`. La carpeta resultante pesa 5.66 GB y presenta una divergencia media de 0.0019 en KL respecto al checkpoint BF16 de referencia. Los valores empaquetados son identicos a la rejilla desempaquetada salvo el signo del cero (-0.0 se carga como +0.0). El flujo de ejecucion usa Transformers 5.22.1 o superior y `trust_remote_code=True`, que carga el archivo de modelado del modelo base.

## Capacidades

- Generacion de texto en coreano e ingles.
- Razonamiento y generacion de codigo: no documentado en la informacion disponible.
- Soporte de tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues limitadas a ko y en.
- Formato nativo para ejecucion en hardware Tenstorrent (Wormhole, Blackhole) via tt-metal/ttnn.
- Compatibilidad con el ecosistema Transformers mediante desempaquetado previo a bf16.
- Capacidades especiales (modo thinking, vision, audio): no documentado.

## Casos de uso

- Inferencia de bajo coste en aceleradores Tenstorrent: el paquete de tiles se carga directamente en TT-NN sobre Wormhole o Blackhole, evitando conversiones de formato en tiempo de ejecucion y aprovechando el formato bfloat8_b nativo del hardware.
- Experimentacion e investigacion en cuantizacion en bloque: la publicacion permite reproducir el pipeline `tensix-bfp-gptq` sobre un modelo de 5.66 GB empaquetado y comparar la divergencia de 0.0019 KL frente a BF16.
- Evaluacion de flujos de despliegue en simulado: sirve como caso de prueba para el simulador de Blackhole y para el repositorio `tensix-runner` antes de disponer de hardware real.
- Conjunto de evaluacion multilingue coreano-ingles: el modelo base cubre ko y en, por lo que puede usarse como punto de comparacion en tareas de generacion de texto en esos dos idiomas.
- Prototipado de pipelines de desempaquetado y carga: util para equipos que integran `tensix_bfp.packed` en sus propios scripts de conversion de checkpoints a bf16 para Transformers.
- Banco de pruebas de compilacion TT-NN: al ser un modelo completo empaquetado en tiles, permite validar el compilador y las rutas de carga de tensores bloqueados en la plataforma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Unico dato de rendimiento proporcionado: divergencia media KL de 0.0019 frente al modelo BF16 de referencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamanigo empaquetado de la carpeta es de 5.66 GB y el repo de 5.7 GB.
- GPU recomendadas: no aplica directamente; el formato de pesos esta pensado para Tenstorrent Wormhole y Blackhole.
- Compatibilidad con GPU de consumo: solo mediante desempaquetado a bf16 y uso en Transformers; requisitos concretos de VRAM no disponibles.
- Opciones de despliegue: TT-NN / tt-metal sobre Tenstorrent (Wormhole, Blackhole), simulador de Blackhole via `tensix-runner` (posterior a v0.2.1), y Transformers 5.22.1+ tras desempaquetar a bf16 con `tensix_bfp.packed`.
- Latencia y throughput estimados: no disponible; el autor indica que el modelo completo solo se ha ejecutado en el simulador de Blackhole y no ofrece comando de ejecucion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Raon-1-nano-Tenstorrent-Tensix-BFP8 | no disponible | no disponible | KL 0.0019 frente a BF16 | Apache 2.0 | Hugging Face, 7 descargas |
| KRAFTON/Raon-1-nano (base) | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Raon-1-nano-Tenstorrent-Tensix (variante original citada en la card) | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Otros modelos cuantizados de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo completo solo se ha ejecutado en el simulador de Blackhole; no hay comando de ejecucion publicado ni evidencia de ejecucion en hardware Wormhole/Blackhole real.
- Los pesos estan empaquetados como bytes de tile Tensix y requieren desempaquetado a bf16 para su uso en Transformers; no son cargables directamente por librerias convencionales.
- La documentacion para empezar es escueta y la propia tarjeta remite a un "Slowstart" y a un prompt para agentes de codigo; hay riesgo de configuracion erronea si no se revisa el archivo de modelado que carga `trust_remote_code=True`.
- La cuantizacion BFP8 introduce una divergencia de 0.0019 KL frente a BF16; no se han publicado evaluaciones de tareas downstream para cuantificar el impacto.
- Idiomas limitados a coreano e ingles; no hay soporte documentado para espanol.
- No se han publicado datos de arquitectura (parametros, contexto) ni de entrenamiento en esta publicacion; deben consultarse en KRAFTON/Raon-1-nano.
- Proyecto comunitario no afiliado ni respaldado por Tenstorrent Inc.; las marcas Wormhole, Blackhole y Tensix pertenecen a Tenstorrent.
- Licencia Apache 2.0, con cambios documentados en `NOTICE`; no se identifican restricciones adicionales para uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Raon-1-nano-Tenstorrent-Tensix-BFP8
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-nano
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/raon-1-nano-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
