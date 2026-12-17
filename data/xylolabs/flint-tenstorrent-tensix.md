# Xylolabs/flint-Tenstorrent-Tensix

## Resumen

flint-Tenstorrent-Tensix es una version cuantizada del modelo base RecursiveSI/flint, publicada por Xylolabs y optimizada para aceleradores Tenstorrent Tensix (Wormhole y Blackhole). El modelo no se distribuye en su formato original: los pesos se han convertido a un formato empaquetado en tiles con cuantizacion block floating point de 4 bits (bfloat4_b) en las capas de atencion, MLP y expertos enrutados/compartidos, mientras que el resto de tensores permanecen en bf16.

El resultado ocupa 23,3 GB en disco en formato empaquetado y esta pensado para ejecutarse sobre el stack tt-metal/ttnn/tt-forge de Tenstorrent, aunque tambien puede desempaquetarse a una rejilla safetensors en BF16 para su uso con Transformers (version 5.22.2 o superior). La relevancia del modelo radica en que demuestra una via practica de cuantizacion de 4 bits especifica para hardware NPU, con una perdida de calidad medida en terminos de divergencia KL (0,374 de media frente a BF16) sobre 16.320 posiciones de texto en ingles y coreano.

La licencia es Apache 2.0, heredada del modelo base, lo que facilita su uso comercial y su integracion en pipelines de investigacion y produccion sobre hardware Tenstorrent.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura del modelo base RecursiveSI/flint, con atencion, MLP y expertos enrutados/compartidos) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | block floating point 4 bits (bfloat4_b) en atencion, MLP y expertos; bf16 en el resto |
| Idiomas soportados | ingles y coreano (evaluados en la medicion de KL); no se detalla la lista completa |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en tiles (carpeta `bfp4-packed/`), con opcion de desempaquetado a rejilla BF16 |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del base RecursiveSI/flint, un modelo de generacion de texto con arquitectura transformer que incluye capas de atencion, MLP y expertos enrutados y compartidos (lo que sugiere un diseno MoE, aunque no se especifica el numero de expertos ni de parametros activos). No se proporcionan datos sobre el entrenamiento original: numero de tokens, composicion del dataset ni si hubo RLHF o DPO.

La innovacion tecnica principal es el esquema de cuantizacion block floating point de 4 bits (bfloat4_b) aplicado selectivamente a las capas de mayor coste computacional, con empaquetado en tiles orientado a las unidades Tensix de Tenstorrent. El proceso se documenta en el repositorio XylolabsInc/tensix-bfp-gptq, que incluye los scripts `pack_tensix.py` y `verify_grid.py`. La verificacion de calidad se realiza mediante divergencia KL frente a BF16 sobre 16.320 posiciones de WikiText-2 y Wikipedia en coreano, con un limite de 1,5 veces la referencia Q4_K_M.

## Capacidades

- Generacion de texto en ingles y coreano (idiomas evaluados en la medicion de calidad).
- Razonamiento y generacion de codigo segun las capacidades heredadas del modelo base RecursiveSI/flint (no se detallan en la informacion disponible).
- Ejecucion sobre aceleradores Tenstorrent Tensix (Wormhole, Blackhole) mediante tt-metal, ttnn y tt-forge.
- Compatibilidad con Transformers 5.22.2 o superior tras desempaquetar los pesos a rejilla BF16.
- No se documenta soporte explicito de tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Inferencia en hardware Tenstorrent: el modelo esta empaquetado especificamente para NPUs Wormhole y Blackhole, por lo que su uso principal es servir generacion de texto en infraestructura Tenstorrent con el stack tt-metal/ttnn.
- Evaluacion de cuantizacion de 4 bits en produccion: util para equipos que quieran medir el impacto real de bfloat4_b frente a BF16 en tareas de generacion, usando la metrica de KL publicada como referencia.
- Investigacion en formatos block floating point: el repositorio tensix-bfp-gptq y los scripts de empaquetado/verificacion permiten reproducir y extender el esquema a otros modelos.
- Despliegue en entornos con restricciones de memoria: los 23,3 GB empaquetados reducen la huella frente a un BF16 completo, facilitando la carga en dispositivos con VRAM/LPDDR limitada.
- Generacion de texto multilingue ingles-coreano: adecuado para aplicaciones que requieran ambos idiomas, dado que la validacion de calidad cubre texto en esas dos lenguas.
- Prototipado con Transformers: tras desempaquetar a BF16, el modelo puede integrarse en pipelines estandar de Hugging Face para pruebas y comparativas frente al modelo base.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Tamano empaquetado | 23,330 GB |
| KL media frente a BF16 | 0,374 |
| Corpus de evaluacion | 16.320 posiciones de WikiText-2 test y Wikipedia en coreano, en texto plano y con plantilla de chat |
| Limite de aceptacion | 1,5 veces la KL de la referencia Q4_K_M |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repo empaquetado ocupa 23,3 GB, por lo que se requiere al menos esa capacidad en el dispositivo o en memoria del host para la carga.
- GPU recomendadas: no aplica directamente; el modelo esta orientado a NPUs Tenstorrent Wormhole y Blackhole.
- Compatibilidad con GPU consumer: no documentada; el formato empaquetado en tiles no es directamente ejecutable en GPU sin desempaquetar a BF16, lo que aumentaria considerablemente la huella.
- Opciones de despliegue: tt-metal, ttnn y tt-forge sobre Tenstorrent; Transformers 5.22.2+ tras desempaquetar con `python -m tensix_bfp.packed unpack`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs/flint-Tenstorrent-Tensix | no disponible | no disponible | safetensors empaquetados bfloat4_b | Apache 2.0 | Tenstorrent Tensix |
| RecursiveSI/flint (base) | no disponible | no disponible | safetensors BF16 | Apache 2.0 | GPU/CPU generico |
| Referencia Q4_K_M (mencionada en la model card) | no disponible | no disponible | cuantizacion 4 bits tipo GGUF | no disponible | CPU/GPU generico |

No se dispone de datos suficientes para comparar rendimiento numerico con alternativas concretas.

## Limitaciones y advertencias

- La cuantizacion introduce una divergencia KL media de 0,374 frente a BF16, lo que implica una perdida de calidad medible respecto al modelo base.
- El formato empaquetado en tiles es especifico de Tenstorrent Tensix; no es portable a GPU o CPU sin desempaquetar a BF16, lo que incrementa el uso de memoria.
- La evaluacion de calidad solo cubre ingles y coreano; el comportamiento en otros idiomas no esta verificado.
- No se documentan sesgos conocidos ni tasas de alucinacion del modelo base.
- El modelo es un proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar el fichero NOTICE para conocer los cambios respecto al modelo base.
- Requiere Transformers 5.22.2 o superior para el quickstart, lo que puede limitar su integracion en entornos con versiones antiguas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/flint-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/RecursiveSI/flint
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: https://huggingface.co/Xylolabs/flint-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
