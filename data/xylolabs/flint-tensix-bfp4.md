# Xylolabs/flint-Tensix-BFP4

## Resumen

flint-Tensix-BFP4 es una version cuantizada de RecursiveSI/flint, publicada por Xylolabs y orientada especificamente a las NPU Tensix de Tenstorrent (Wormhole y Blackhole). El modelo parte de los pesos del modelo base flint y aplica cuantizacion en bloque de coma flotante (block floating point, bfloat4_b) sobre las capas de atencion, MLP y expertos enrutados/compartidos, manteniendo el resto en bf16. El resultado es un repositorio de 23,3 GB en formato safetensors empaquetado en tiles, listo para ejecutarse sobre el stack tt-metal/ttnn/tt-forge.

La relevancia de esta ficha radica en que se trata de una cuantizacion de precision muy baja (4 bits en bloque) dirigida a hardware de inferencia especifico, no a GPU convencionales. La model card reporta una divergencia media de KL de 0,374 frente a BF16 medida sobre 16.320 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), con un limite de aceptacion de 1,5 veces la referencia Q4_K_M. La licencia es Apache 2.0, heredada del modelo base.

El modelo se distribuye bajo la libreria transformers y esta pensado para despliegue en aceleradores Tenstorrent mediante el runner de Xylolabs, con un flujo de desempaquetado a rejilla BF16 para su uso en Transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base RecursiveSI/flint; la model card no detalla la arquitectura) |
| Parametros totales | no disponible (el recuento del repositorio no esta verificado y no debe inferirse) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | block floating point bfloat4_b (BFP4) en atencion, MLP y expertos enrutados/compartidos; resto en bf16 |
| Idiomas soportados | no disponible (la evaluacion KL cubre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetado en tiles (carpeta `bfp4-packed/`), con opcion de desempaquetar a rejilla BF16 |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base (tipo de transformer, numero de capas, dimensiones, atencion, etc.). La referencia a "expertos enrutados/compartidos" en la descripcion de la cuantizacion sugiere la presencia de componentes tipo mezcla de expertos (MoE), aunque no se confirma de forma explicita ni se detallan proporciones.

El proceso de cuantizacion consiste en convertir a bfloat4_b las matrices de atencion, MLP y expertos, dejando el resto de tensores en bf16. Los pesos se empaquetan en tiles compatibles con Tensix y se distribuyen en la carpeta `bfp4-packed/`. La validacion de calidad se realiza mediante divergencia KL frente a BF16 sobre 16.320 posiciones de texto en ingles y coreano, tanto en texto plano como con plantilla de chat, obteniendo un valor medio de 0,374 y fijando como criterio de aceptacion 1,5 veces la referencia Q4_K_M. No se proporcionan datos de entrenamiento, tokens vistos, ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto (pipeline `text-generation`).
- Ejecucion sobre NPU Tensix de Tenstorrent (Wormhole y Blackhole) mediante tt-metal, ttnn y tt-forge.
- Desempaquetado a rejilla BF16 para su uso en Transformers (requiere Transformers 5.22.2 o superior para el quickstart).
- Capacidades multilingues: la evaluacion cubre ingles y coreano, aunque no se declara una lista oficial de idiomas.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Inferencia en aceleradores Tenstorrent: despliegue de generacion de texto en Wormhole o Blackhole usando el runner `XylolabsInc/tensix-runner`, aprovechando el empaquetado en tiles y la cuantizacion BFP4 para reducir huella de memoria.
- Evaluacion de cuantizacion de baja precision: uso del modelo como referencia para medir el impacto de bfloat4_b frente a BF16 y Q4_K_M en tareas de generacion, replicando la metodologia de KL sobre WikiText-2 y Wikipedia en coreano.
- Servicio multilingue en ingles y coreano: generacion de texto en entornos donde el hardware disponible es una NPU Tensix y se requiere soporte para ambos idiomas evaluados.
- Integracion en pipelines de Transformers: desempaquetado de `bfp4-packed/` a rejilla BF16 con `tensix_bfp.packed unpack` para ejecutar el modelo en entornos estandar de Python con Transformers 5.22.2 o superior.
- Experimentacion academica con formatos block floating point: analisis de la degradacion de calidad (KL 0,374) y del compromiso entre tamano de pesos (23,3 GB empaquetados) y fidelidad respecto al modelo base.
- Prototipado de despliegues edge con NPU: pruebas de concepto en placas Tensix para validar latencia y throughput antes de pasar a produccion, usando el run guide del Model Zoo de Xylolabs.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la divergencia KL media frente a BF16:

| Metrica | Valor |
|---|---|
| KL media vs BF16 (16.320 posiciones, ingles y coreano) | 0,374 |
| Limite de aceptacion | 1,5 veces la referencia Q4_K_M |
| Tamano empaquetado | 23,330 GB |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamano del repositorio es de 23,3 GB empaquetados, pero el recuento de parametros no esta verificado y no debe inferirse.
- GPU recomendadas: no aplica de forma directa; el modelo esta cuantizado para NPU Tensix de Tenstorrent (Wormhole, Blackhole).
- Cabe en consumer GPU: no disponible; el formato empaquetado en tiles esta pensado para Tensix. Existe la opcion de desempaquetar a rejilla BF16 para Transformers, pero no se documentan requisitos de memoria para ese caso.
- Opciones de despliegue: `XylolabsInc/tensix-runner`, stack tt-metal/ttnn/tt-forge, y Transformers 5.22.2 o superior tras desempaquetar.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/flint-Tensix-BFP4 | no disponible | no disponible | bfloat4_b (BFP4) + bf16 | Apache 2.0 | Hugging Face, 73 descargas |
| RecursiveSI/flint (base) | no disponible | no disponible | BF16 (referencia) | Apache 2.0 | Hugging Face |
| Referencia Q4_K_M (mencionada en la model card) | no disponible | no disponible | Q4_K_M | no disponible | no disponible |

No se dispone de datos suficientes para comparar rendimiento numerico con alternativas de la misma categoria.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia media de KL de 0,374 frente a BF16; en produccion conviene validar la calidad en el dominio concreto de uso.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.
- La lista de idiomas soportados no esta declarada; la evaluacion solo cubre ingles y coreano.
- La longitud de contexto y el numero de parametros no estan disponibles, lo que dificulta planificar despliegues.
- El modelo esta orientado a hardware Tensix; su uso en GPU requiere desempaquetar a BF16 y no se garantiza el rendimiento.
- La licencia Apache 2.0 permite uso comercial, pero el proyecto es independiente y no esta afiliado ni respaldado por Tenstorrent Inc.; las marcas Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- El recuento de parametros del repositorio no esta verificado; no deben inferirse tamano de pesos ni VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/flint-Tensix-BFP4
- Modelo base: https://huggingface.co/RecursiveSI/flint
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/flint-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/flint-Tensix-BFP4/blob/main/BENCHMARKS.md
