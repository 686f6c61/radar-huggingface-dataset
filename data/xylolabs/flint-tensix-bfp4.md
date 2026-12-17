# Xylolabs/flint-Tensix-BFP4

## Resumen

flint-Tensix-BFP4 es una version cuantizada del modelo base RecursiveSI/flint, publicada por Xylolabs para ejecutarse sobre las NPU Tensix de Tenstorrent (generaciones Wormhole y Blackhole). El paquete redistribuye los pesos originales en formato block floating point de 4 bits (bfloat4_b) aplicado a los modulos de atencion, MLP y expertos enrutados/compartidos, mientras que el resto de capas permanece en bf16. El resultado se empaqueta en el directorio `bfp4-packed/`, con un tamano de 23,330 GB.

La relevancia de esta ficha radica en que cubre un nicho poco habitual: cuantizacion de un modelo grande (el repo ocupa 23,3 GB) especificamente orientada al stack de software de Tenstorrent (tt-metal, ttnn, tt-forge) en lugar de a GPU convencionales. La cuantizacion se valida con una metrica de divergencia KL media de 0,374 frente a BF16 sobre 16.320 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano, en formato plano y con plantilla de chat), con un limite de 1,5 veces la referencia Q4_K_M.

La licencia es Apache 2.0, heredada del modelo base, y el proyecto se declara independiente y no afiliado a Tenstorrent Inc. No se dispone de informacion sobre arquitectura interna, numero de parametros, longitud de contexto ni idiomas soportados mas alla de lo indicado en la evaluacion de KL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base RecursiveSI/flint; la model card no detalla la arquitectura) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (la model card menciona expertos enrutados y compartidos, lo que sugiere arquitectura MoE, pero no se confirma ni se cuantifica) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | block floating point 4 bits (bfloat4_b) en atencion, MLP y expertos enrutados/compartidos; resto de capas en bf16 |
| Idiomas soportados | no disponible (la evaluacion de KL cubre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetado en tiles (`bfp4-packed/`); requiere desempaquetado a rejilla BF16 para Transformers |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo base RecursiveSI/flint ni su proceso de entrenamiento (tokens, composicion del dataset, RLHF/DPO). Lo unico que se deduce del texto es la presencia de capas de atencion, capas MLP y "expertos enrutados/compartidos", terminologia propia de arquitecturas Mixture of Experts, aunque no se aportan detalles sobre numero de expertos, dimensiones ni mecanismo de enrutamiento.

La innovacion tecnica de esta publicacion es el esquema de cuantizacion: block floating point de 4 bits (bfloat4_b) aplicado selectivamente a los modulos de mayor coste computacional y de memoria, manteniendo el resto en bf16. Los pesos se empaquetan en tiles compatibles con Tensix y se desempaquetan mediante la herramienta `tensix_bfp.packed unpack` para recuperar una rejilla BF16 utilizable en Transformers. La validacion de calidad se realiza con divergencia KL media frente a BF16 sobre 16.320 posiciones de ingles y coreano, con un umbral de 1,5 veces la referencia Q4_K_M; el valor obtenido es 0,374. No se detalla el metodo de cuantizacion (GPTQ u otro) mas alla de la referencia al repositorio `tensix-bfp-gptq` en las imagenes de la model card.

## Capacidades

- Generacion de texto: el pipeline declarado es `text-generation`.
- Ejecucion sobre NPU Tensix de Tenstorrent (Wormhole y Blackhole) mediante tt-metal, ttnn y tt-forge.
- Compatibilidad con Transformers 5.22.2 o superior tras desempaquetar los pesos a rejilla BF16.
- Cuantizacion selectiva con block floating point de 4 bits en atencion, MLP y expertos.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking.
- Capacidades multilingues: no documentadas; la evaluacion de KL incluye ingles y coreano, lo que indica al menos cobertura de esos dos idiomas en la validacion, sin que se declare soporte oficial.

## Casos de uso

- Despliegue en hardware Tenstorrent: el caso principal es ejecutar el modelo base flint sobre aceleradores Wormhole o Blackhole usando el stack tt-metal/ttnn, aprovechando el formato bfp4-packed para reducir el espacio de pesos a 23,3 GB y ajustarse a la memoria disponible en esas NPU.
- Evaluacion de cuantizacion en pipelines de investigacion: el paquete incluye `verify_grid.py` y una metrica de KL frente a BF16, lo que permite reproducir la comparativa de calidad frente a Q4_K_M y validar nuevos esquemas de cuantizacion sobre el mismo modelo base.
- Integracion en Transformers tras desempaquetado: para equipos que ya trabajan con Transformers 5.22.2 o superior, el comando `tensix_bfp.packed unpack` convierte los tiles en una rejilla BF16 estandar, habilitando inferencia de texto en entornos Python convencionales.
- Generacion de texto en ingles y coreano: la evaluacion de KL cubre WikiText-2 y Wikipedia en coreano, en formato plano y con plantilla de chat, por lo que el modelo es adecuado para tareas de generacion y chat en esos dos idiomas dentro de los margenes de calidad medidos.
- Prototipado de inferencia en NPU para equipos sin GPU: al estar orientado a Tensix, permite montar entornos de generacion de texto sobre hardware de Tenstorrent sin depender de CUDA.
- Benchmarking de block floating point: el paquete sirve como referencia practica para medir el impacto de bfloat4_b en atencion y MLP frente a bf16, con un protocolo de evaluacion ya definido (16.320 posiciones, limite de 1,5x Q4_K_M).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La unica metrica reportada es la divergencia KL media frente a BF16:

| Metrica | Valor |
|---|---|
| KL media frente a BF16 (Xylolabs BFP4) | 0,374 |
| Posiciones evaluadas | 16.320 |
| Corpus de evaluacion | WikiText-2 test (ingles) y Wikipedia en coreano, plano y con plantilla de chat |
| Umbral de aceptacion | 1,5 veces la referencia Q4_K_M |
| Tamano empaquetado | 23,330 GB |

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: no disponible. El repo ocupa 23,3 GB en formato empaquetado; el modelo base en BF16 seria considerablemente mayor, pero no se confirma el tamano exacto.
- GPU recomendadas: no aplica de forma principal; el modelo esta orientado a NPU Tensix de Tenstorrent (Wormhole y Blackhole). No se documentan requisitos para GPU NVIDIA o AMD.
- Cabe en GPU consumer: no disponible. No hay datos de VRAM ni de cuantizaciones alternativas para GPU.
- Opciones de despliegue: stack tt-metal, ttnn y tt-forge para Tensix; Transformers 5.22.2 o superior tras desempaquetar con `tensix_bfp.packed unpack`; descarga con `hf download Xylolabs/flint-Tenstorrent-Tensix --include "bfp4-packed/*"`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos suficientes para comparar con alternativas concretas. La unica referencia mencionada en la model card es Q4_K_M, utilizada como umbral de calidad (1,5 veces su KL), pero no se aportan cifras de Q4_K_M ni de otros modelos cuantizados comparables.

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Xylolabs/flint-Tensix-BFP4 | no disponible | no disponible | Apache 2.0 | Cuantizado bfloat4_b para Tensix; KL 0,374 frente a BF16 |
| RecursiveSI/flint | no disponible | no disponible | Apache 2.0 | Modelo base en BF16 |
| Referencia Q4_K_M | no disponible | no disponible | no disponible | Usada solo como umbral de KL (1,5x) |

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, riesgo de alucinacion ni limitaciones de contexto o idioma.
- El modelo esta disenado para NPU Tensix; su uso en GPU o CPU requiere desempaquetar a BF16 y no se garantiza rendimiento ni compatibilidad fuera del stack Tenstorrent.
- La cuantizacion bfloat4_b introduce una divergencia media de KL de 0,374 frente a BF16; aunque queda por debajo del umbral de 1,5 veces Q4_K_M, implica perdida de fidelidad respecto al modelo base.
- La evaluacion de calidad se limita a 16.320 posiciones de ingles y coreano; no hay validacion en otros idiomas ni en tareas de razonamiento, codigo o matematicas.
- El recuento de parametros no esta verificado y no debe inferirse el tamano del modelo ni la VRAM a partir de el.
- La licencia Apache 2.0 permite uso comercial, pero el proyecto es una iniciativa comunitaria independiente y no cuenta con respaldo de Tenstorrent Inc.; las marcas Tensix, Wormhole y Blackhole pertenecen a Tenstorrent Inc.
- El repositorio tiene 165 descargas y 1 like en el momento de la consulta, lo que indica una adopcion muy limitada y poca validacion externa.
- No se documentan capacidades de tool calling, agentes ni modo thinking, por lo que no debe asumirse su disponibilidad en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/flint-Tensix-BFP4
- Modelo base: https://huggingface.co/RecursiveSI/flint
- Repositorio de cuantizacion (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Archivo de benchmarks referenciado: BENCHMARKS.md (en el repositorio del modelo)
- Assets de marca referenciados: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
