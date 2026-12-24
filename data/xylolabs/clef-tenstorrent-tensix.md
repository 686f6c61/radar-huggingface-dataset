# Xylolabs/clef-Tenstorrent-Tensix

## Resumen

Clef for Tenstorrent Tensix es una version cuantizada de Cloudflare/clef, empaquetada en formato de tiles Tensix (block floating point) para ejecutarse en NPUs de Tenstorrent (Wormhole y Blackhole). El modelo mantiene la tarea original del base —clasificacion de texto y decision entre opciones permitidas— pero reexpresa los pesos en bfloat4_b para las capas MLP y bfloat8_b para atencion y DeltaNet, dejando el resto en bf16. El artefacto ocupa 23,371 GB en el directorio `bfp4-packed/` y lo publica Xylolabs, un proyecto comunitario no afiliado a Tenstorrent Inc.

La relevancia de esta ficha es doble: por un lado, permite ejecutar Clef sin GPUs en hardware Tenstorrent; por otro, sirve como referencia de cuantizacion agresiva con perdida controlada, con una divergencia media KL de 0,00939 frente a BF16 medida sobre 44 registros (55 preguntas, de 152 a 16.384 tokens). El repositorio pesa 23,4 GB, esta bajo Apache 2.0, soporta ingles y coreano, y requiere codigo personalizado (`custom-code`) y el runtime `tensix-runner` para funcionar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Cloudflare/clef; la model card menciona atencion y DeltaNet, lo que apunta a una arquitectura hibrida, sin detalle adicional) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el benchmark interno evalua hasta 16.384 tokens) |
| Tipos de cuantizacion | block floating point: `bfloat4_b` (MLP), `bfloat8_b` (atencion y DeltaNet), `bf16` (resto) |
| Idiomas soportados | ingles (en), coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors; tiles Tensix empaquetados en `bfp4-packed/`; posible desempaquetado a BF16 |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura del modelo base, mas alla de referenciar capas de atencion y DeltaNet, lo cual sugiere un diseno hibrido con mecanismos de estado recurrente. La informacion disponible se centra en la cuantizacion: los pesos se convierten a formato de tiles Tensix en block floating point, con precision reducida especificamente en las MLP (`bfloat4_b`) y en atencion y DeltaNet (`bfloat8_b`), conservando bf16 en el resto de componentes. El proceso lo realizan las herramientas `tensix-bfp-gptq` (cuantizacion y desempaquetado) y `tensix-kernels` (kernels de ejecucion).

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; esos datos pertenecen a la ficha de Cloudflare/clef, no incluida en la informacion proporcionada. La validacion numerica publicada indica que la decodificacion greedy de 32 pasos coincide con transformers (32/32) y que el coeficiente PCC por capa es >= 0,999992 en configuraciones de 1, 2 y 4 chips.

## Capacidades

- Clasificacion de texto y decision: el pipeline es `text-classification` y el modelo se etiqueta como `decision-model`, orientado a elegir entre opciones permitidas.
- Evaluacion de opciones multiples con seguimiento de distribuciones: la metrica KL se mide sobre distribuciones de opciones permitidas.
- Procesamiento de entradas largas: evaluado hasta 16.384 tokens en el benchmark interno.
- Idiomas: ingles y coreano.
- Ejecucion en NPU Tenstorrent: kernels nativos para Wormhole y Blackhole mediante `tensix-runner` y `tt-metal`/`ttnn`.
- Desempaquetado a BF16 para uso en stacks convencionales.
- No disponible: soporte de tool calling, generacion generalista, razonamiento multi-paso o agentes.

## Casos de uso

- Clasificacion de documentos en produccion sobre NPUs Tenstorrent: el modelo puede desplegarse en Wormhole o Blackhole con `tensix-runner`, evitando GPUs, en entornos donde la decision entre categorias o clases predefinidas es la tarea principal.
- Enrutamiento de solicitudes o moderacion de contenido en ingles y coreano: encaja en aplicaciones donde se debe escoger una opcion permitida (por ejemplo, la categoria o accion correcta) y la distribucion de probabilidades es util.
- Clasificacion de entradas largas: con validacion hasta 16.384 tokens, sirve para decidir sobre documentos extensos sin truncado agresivo.
- Despliegue multichip de bajo consumo: con datos de 4 chips Blackhole a 2.094,75 tok/s de prefill y 45,60 tok/s de decodificacion tg128, es viable para servidores de inferencia de clasificacion con presupuestos termicos estrictos.
- Estudio de cuantizacion block floating point: el modelo, junto con su metrica KL de 0,00939 frente a BF16, es un caso de referencia para investigar la perdida de precision en bfloat4_b y bfloat8_b en capas diferenciadas.
- Integracion en pipelines academicos o de investigacion: la coincidencia greedy 32/32 con transformers permite verificaciones cruzadas entre el runtime Tensix y stack de transformers sobre el mismo modelo base.
- Demo o prueba de concepto de ecosistema Tenstorrent: la guia de Model Zoo y el repositorio `tensix-runner` facilitan la puesta en marcha con un ejemplo de una linea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K y similares) en la informacion disponible. Si se publican metricas de rendimiento en hardware Tenstorrent Blackhole (TT-QuietBox 2), con p300c (limite de 180 W), batch 1 y decodificacion trazada sin MTP:

| Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | Decode sostenido tg (tok/s) | Potencia (W) | Energia (J/tok) |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 972,41 | 18,39 | 18,03 | 18,86 | 77,6 | 4,116 |
| 2 | 1.426,32 | 28,48 | 28,06 | 29,81 | 143,6 | 4,819 |
| 4 | 2.094,75 | 45,60 | 44,98 | 48,42 | 271,3 | 5,602 |

Fidelidad numerica frente a BF16: divergencia KL media de 0,00939 sobre 44 registros (55 preguntas, entre 152 y 16.384 tokens); coincidencia greedy-32 con transformers (32/32); PCC por capa >= 0,999992 en 1, 2 y 4 chips.

## Requisitos de hardware

- Hardware objetivo: NPUs Tensix de Tenstorrent (Wormhole, Blackhole); el modelo no esta pensado para GPUs en su formato empaquetado.
- Espacio en disco: 23,4 GB para `bfp4-packed/` (peso total del repositorio); el desempaquetado a BF16 requiere mas espacio (no cuantificado en la informacion disponible).
- GPUs recomendadas: no aplicable; para ejecutar en GPU seria necesario el modelo base o el desempaquetado a BF16.
- Despliegue: `tensix-runner` con `tensix-kernels` (fuente de 2026-12-14) sobre TT-NN 0.83.0; ejemplos con `hf download --include "bfp4-packed/*"`.
- Desempaquetado: `python -m tensix_bfp.packed unpack ...` de `tensix-bfp-gptq`.
- Latencia y throughput: segun la tabla anterior (18,39 a 45,60 tok/s de decodificacion tg128 en 1 a 4 chips).
- vLLM, llama.cpp, Ollama o TGI: no soportados por el formato Tensix empaquetado; el BF16 desempaquetado podria cargarse con herramientas estandar, aunque no se documenta en la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| Xylolabs/clef-Tenstorrent-Tensix | no disponible | no disponible | tiles Tensix BFP (bfloat4_b/bfloat8_b/bf16) | Apache 2.0 | publico, 28 descargas |
| Cloudflare/clef (base) | no disponible | no disponible | no disponible | Apache 2.0 | publico |
| Alternativas cuantizadas para Tensix | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No hay datos publicados de calidad (accuracy, F1 ni benchmarks) del modelo base ni de la version cuantizada; la unica validacion publicada es la divergencia KL frente a BF16.
- La cuantizacion a `bfloat4_b` en MLP puede degradar la calibracion de probabilidades; la divergencia KL media de 0,00939 es baja pero no nula y conviene evaluarla por caso de uso.
- Idiomas restringidos a ingles y coreano; cualquier despliegue en castellano u otros idiomas carece de soporte documentado.
- Tarea limitada a clasificacion y decision entre opciones; no es un modelo de generacion generalista.
- Requiere `custom-code` y el runtime `tensix-runner`; no funciona con llama.cpp, vLLM, Ollama ni TGI en su formato Tensorrent empaquetado.
- Es un proyecto comunitario independiente, no afiliado a Tenstorrent Inc.; las marcas Wormhole, Blackhole y Tensix pertenecen a Tenstorrent Inc.
- Licencia Apache 2.0, permisiva para uso comercial; las modificaciones se documentan en `NOTICE` y los scripts auxiliares en `CODE_LICENSE`.
- Distribucion muy baja (28 descargas, 0 likes) en el momento de la consulta; riesgos de mantenimiento y soporte comunitario limitados.
- No se conoce la longitud de contexto real ni el tamano de parametros, lo que dificulta el dimensionamiento previo.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/clef-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Cloudflare/clef
- Guia de Model Zoo: https://modelzoo.xylolabs.com/m/clef-tenstorrent-tensix/
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Cuantizacion tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Kernels tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Benchmark interno: BENCHMARKS.md (en el repositorio del modelo)
