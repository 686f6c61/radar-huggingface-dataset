# Xylolabs/Sophon-Realtime-32B-Flash-Tenstorrent-Tensix

## Resumen

Sophon-Realtime-32B-Flash-Tenstorrent-Tensix es una cuantizacion especifica de los pesos de adventists-ai/Sophon-Realtime-32B-Flash-BF16, publicada por Xylolabs con el objetivo de ejecutar un modelo de 32 000 millones de parametros sobre aceleradores Tenstorrent Tensix (Wormhole y Blackhole). No es un modelo nuevo, sino un checkpoint cuantificado en formato block-floating-point (BFP) y empaquetado en mosaicos Tensix dentro del directorio `bfp4d-packed/`.

El checkpoint emplea una mezcla de precisiones por capa: `bfloat4_b` en las proyecciones gate y up de las capas MLP intermedias, `bfloat8_b` en las capas down, las capas de borde y las capas de atencion, y `bf16` en el resto. El resultado ocupa 28,159 GB empaquetados y mantiene una divergencia media de KL frente al BF16 original de 0,02240, con un 94,82 % de coincidencias top-1.

Su relevancia esta en que ofrece una ruta concreta de despliegue de un modelo de 32B sobre NPUs de Tenstorrent fuera del ecosistema CUDA, con datos publicados de prefill, decode, consumo y energia por token para configuraciones de 1, 2 y 4 chips Blackhole p300c.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (derivada del modelo base Sophon-Realtime-32B-Flash-BF16) |
| Parametros totales | 32B (segun la denominacion del modelo; recuento exacto no disponible) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Block-floating-point: `bfloat4_b`, `bfloat8_b` y `bf16` combinados por capa; empaquetado Tensix (`bfp4d-packed/`) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados (`bfp4d-packed/`); desempaquetable a BF16 con `tensix-bfp-gptq` |

Detalle por bloque de la cuantizacion:

| Bloque | Precision |
|---|---|
| MLP capas intermedias: gate y up | `bfloat4_b` |
| MLP down, capas de borde y atencion | `bfloat8_b` |
| Resto de pesos | `bf16` |

## Arquitectura y entrenamiento

El checkpoint hereda la arquitectura del modelo base adventists-ai/Sophon-Realtime-32B-Flash-BF16, de aproximadamente 32 000 millones de parametros, pero la informacion disponible no detalla su tipo de atencion, numero de capas, dimensiones ocultas ni datos de entrenamiento (tokens, composicion del corpus, uso de RLHF o DPO).

La contribucion tecnica de esta publicacion es el esquema de cuantizacion. Xylolabs aplica block-floating-point con asignacion de precision heterogenea: reduce a 4 bits los pesos de las dos proyecciones mayores del MLP en las capas centrales (`bfloat4_b`) y mantiene 8 bits en las capas donde el error acumula mas (down-projection, primera y ultima capa, y mecanismos de atencion), dejando el resto en BF16. Los pesos se almacenan ya empaquetados en mosaicos para el flujo de ejecucion de Tensix (`tt-metal`/`ttnn`, version TT-NN 0.83.0). Segun el autor, la verificacion greedy con 32 tokens coincide con la implementacion de transformers (`32/32`) y la correlacion de Pearson por capa es igual o superior a 0,999976 en las configuraciones de 1, 2 y 4 chips.

## Capacidades

- Generacion de texto autoregresiva en modo decoder-only, con pipeline `text-generation`.
- Inferencia de baja latencia orientada a casos de uso en tiempo real, segun la nomenclatura del modelo base.
- Ejecucion en NPUs Tenstorrent Tensix (Wormhole y Blackhole) mediante `tensix-runner` y kernels `tensix-kernels`.
- Escalado multi-chip: perfiles validados con 1, 2 y 4 chips Blackhole p300c.
- Decode trazado (traced) con MTP desactivado; el autor reporta que la coincidencia greedy-32 con transformers se mantiene.
- Desempaquetado a BF16 para volver al formato estandar mediante `tensix-bfp-gptq`.
- Capacidades concretas de razonamiento, codigo, matematicas, tool calling, agentes, vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Despliegue on-premise sobre hardware Tenstorrent: el checkpoint permite servir un modelo de 32B en un TT-QuietBox 2 con 4 chips Blackhole a 39,28 tok/s sostenidos y 280,6 W, evitando dependencias de CUDA.
- Inferencia interactiva con latencia ajustada: en un solo chip se obtienen 17,31 tok/s en decode tg128 a 88,9 W, adecuado para asistentes conversacionales internos con presupuesto de energia limitado.
- Procesamiento por lotes de documentos: el prefill de 2 203,63 tok/s con 4 chips y 1 636,42 tok/s con 2 chips reduce el coste de preprocesado en cargas de resumen y extraccion de informacion.
- Evaluacion comparativa de cuantizacion: al publicarse la divergencia KL (0,02240) y el top-1 (94,82 %) frente a BF16, sirve como referencia reproducible en estudios de cuantizacion BFP en aceleradores no GPU.
- Investigacion sobre eficiencia energetica: los datos de J/token (5,086 con 1 chip hasta 7,144 con 4) permiten analizar el compromiso rendimiento/energia en arquitecturas Tensix.
- Prototipado de despliegues edge o de borde: la combinacion de consume moderado (88,9 W por chip) y paquetes de 28,159 GB encaja en entornos con restricciones de espacio y refrigeracion.
- Integracion en pipelines de investigacion sobre NPUs abiertas: el codigo de `tensix-runner`, `tensix-kernels` y `tensix-bfp-gptq` esta disponible para modificar kernels y cuantizacion.

## Benchmarks y rendimiento

Metricas de cuantizacion del paquete `bfp4d-packed/` frente al modelo BF16:

| Metrica | Valor |
|---|---:|
| Tamano empaquetado (GB) | 28,159 |
| Divergencia KL media frente a BF16 | 0,02240 |
| Top-1 (%) | 94,82 |

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, p300c con limite de placa de 180 W, batch 1, decode trazado sin MTP):

| Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | tg sostenido (tok/s) | Potencia (W) | Energia (J/tok) |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 950,66 | 17,31 | 16,28 | 17,47 | 88,9 | 5,086 |
| 2 | 1 636,42 | 28,94 | 26,67 | 29,94 | 165,9 | 5,542 |
| 4 | 2 203,63 | 37,65 | 34,77 | 39,28 | 280,6 | 7,144 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix, generaciones Wormhole y Blackhole; las cifras publicadas corresponden a Blackhole p300c con limite de 180 W por placa en un TT-QuietBox 2.
- Tamano del checkpoint: 28,159 GB empaquetados; el repositorio completo ocupa 28,2 GB.
- Configuraciones validadas: 1, 2 y 4 chips. El prefill escala de 950,66 a 2 203,63 tok/s y el decode sostenido de 17,47 a 39,28 tok/s al pasar de 1 a 4 chips.
- Consumo y energia: 88,9 W (1 chip), 165,9 W (2 chips) y 280,6 W (4 chips); 5,086 / 5,542 / 7,144 J por token respectivamente.
- Cabe en GPU de consumo: no aplica en el formato publicado; para uso en GPU es necesario desempaquetar a BF16 (operacion inversa documentada) y disponer de memoria suficiente para un modelo de 32B en 16 bits, cantidad no detallada en la informacion disponible.
- Opciones de despliegue: `tensix-runner` con `tensix-kernels` sobre TT-NN 0.83.0; soporte en vLLM, llama.cpp, Ollama o TGI: no disponible en la informacion proporcionada.
- Compatibilidad de kernel: los datos de 1, 2 y 4 chips provienen de revisiones de codigo de 2026-12-15, 2026-12-16 y 2026-12-17, con `tensix-kernels` de 2026-12-14; versiones distintas pueden alterar las cifras.
- Latencia y throughput: los valores anteriores son la unica referencia publicada; no hay datos de latencia por peticion ni de concurrencia con batch mayor que 1.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---:|---|---|---|---|---|
| Xylolabs/Sophon-Realtime-32B-Flash-Tenstorrent-Tensix | 32B | Tensix BFP empaquetado (bfp4d) | No disponible | 39,28 tok/s sostenidos con 4 chips Blackhole; KL 0,02240 y top-1 94,82 % frente a BF16 | Apache 2.0 | Hugging Face, 0 descargas y 0 likes en el momento de la consulta |
| adventists-ai/Sophon-Realtime-32B-Flash-BF16 | 32B | BF16 (safetensors) | No disponible | Modelo de referencia; sin datos de rendimiento en la informacion disponible | No disponible | Hugging Face |
| Otros modelos de 32B cuantizados para Tensix | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparativa directa documentada es con el modelo base BF16, del que esta publicacion es una derivacion cuantizada.

## Limitaciones y advertencias

- Es una cuantizacion, no un modelo entrenado: la calidad final depende de la perdida introducida por el esquema BFP (KL media 0,02240, top-1 94,82 %), que puede manifestarse como degradacion en tareas sensibles a precision.
- El checkpoint esta empaquetado para Tensix y no es cargable directamente en frameworks CUDA o CPU estandar; requiere desempaquetado previo con `tensix-bfp-gptq`.
- Dependencia de versiones concretas de `tensix-runner`, `tensix-kernels` y TT-NN 0.83.0; cambios de version pueden romper la reproducibilidad de los datos publicados.
- Las cifras de rendimiento se han medido con batch 1, decode trazado sin MTP y un limite de 180 W por placa, por lo que no representan cargas con concurrencia alta ni rendimiento con decodificacion especulativa activada.
- No se dispone de informacion sobre idiomas soportados, sesgos, tasas de alucinacion ni evaluaciones de seguridad; estas caracteristicas se heredan del modelo base, cuyas evaluaciones no aparecen en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero las modificaciones deben documentarse en el archivo `NOTICE` del repositorio.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Adopcion practicamente nula en el momento de la consulta (0 descargas, 0 likes), lo que limita la evidencia externa de estabilidad en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Sophon-Realtime-32B-Flash-Tenstorrent-Tensix
- Modelo base BF16: https://huggingface.co/adventists-ai/Sophon-Realtime-32B-Flash-BF16
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/sophon-realtime-32b-flash-tenstorrent-tensix/
- Runner de inferencia: https://github.com/XylolabsInc/tensix-runner
- Kernels Tenstix: https://github.com/XylolabsInc/tensix-kernels
- Herramienta de cuantizacion y desempaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: https://huggingface.co/Xylolabs/Sophon-Realtime-32B-Flash-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
