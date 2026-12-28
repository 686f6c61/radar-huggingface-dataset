# Xylolabs/phi-4-Tensix-BFP8

## Resumen

Xylolabs/phi-4-Tensix-BFP8 es una publicacion de pesos cuantizados en formato block floating point (BFP) de microsoft/phi-4, empaquetados especificamente para las NPU Tensix de Tenstorrent (Wormhole y Blackhole). El modelo lo desarrolla Xylolabs, un proyecto comunitario independiente no afiliado a Tenstorrent Inc., y no es un modelo nuevo: hereda la arquitectura y el entrenamiento de phi-4, un transformer denso de 14.700 millones de parametros de Microsoft, y anade un pipeline de cuantizacion propio (tensix-bfp-gptq) y kernels de ejecucion (tensix-kernels, tensix-runner) sobre tt-metal/ttnn.

Su relevancia ahora es de infraestructura: permite ejecutar phi-4 sobre aceleradores Tenstorrent con formatos propietarios bfloat4_b y bfloat8_b que esos chips aceleran de forma nativa, reduciendo el peso empaquetado a 11,563 GB (BFP4) o 16,544 GB (BFP8) frente a los 26,0 GB del repositorio. El repo incluye dos carpetas: bfp4-packed (atencion y MLP gate/up en bfloat4_b, MLP down en bfloat8_b, resto bf16) y bfp8-packed (atencion y MLP en bfloat8_b, resto bf16), con calidad medida como divergencia KL frente al modelo base.

El aviso importante es la nomenclatura: el identificador del repo dice BFP8, pero la model card documenta el ID Xylolabs/phi-4-Tenstorrent-Tensix y los comandos de descarga apuntan a esa ruta, mientras que la carpeta bfp4-packed es la variante principal en las tablas de rendimiento. Conviene verificar la ruta exacta antes de automatizar descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base microsoft/phi-4); pesos empaquetados para NPU Tensix de Tenstorrent |
| Parametros totales | No disponible en la informacion proporcionada (el recuento de parametros del repo figura como no verificado) |
| Parametros activos | No procede (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Block floating point: bfloat4_b, bfloat8_b y bf16 (resto de capas) |
| Idiomas soportados | Ingles (declarado); la evaluacion KL cubre ingles y coreano |
| Licencia | MIT |
| Formato de pesos | Pesos empaquetados (packed) para Tensix; desempaquetables a BF16 con tensix-bfp-gptq. El tag del repo indica safetensors |

## Arquitectura y entrenamiento

Este repositorio no entrena un modelo: cuantiza y empaqueta microsoft/phi-4. La arquitectura subyacente es la de phi-4 (transformer denso), con cuantizacion block floating point aplicada de forma selectiva por tipo de capa. En la variante BFP4, las proyecciones de atencion y las capas gate/up del MLP usan bfloat4_b, la proyeccion down del MLP usa bfloat8_b y el resto de parametros se mantiene en bf16; en la variante BFP8, atencion y MLP usan bfloat8_b y el resto bf16. El pipeline de cuantizacion es tensix-bfp-gptq, y la ejecucion se apoya en tensix-kernels sobre TT-NN 0.83.0 y tt-metal.

La calidad se reporta como divergencia KL agregada sobre 16.280 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano, en formato plano y con plantilla de chat): 0,02224 para bfp4-packed y 0,00071 para bfp8-packed. La verificacion de correccion indica coincidencia greedy-32 con transformers (31+1/32 o 32/32) y un PCC minimo por capa de 0,999992 o superior. No hay informacion sobre datos de entrenamiento, RLHF/DPO ni innovaciones de atencion, porque no se entrenado aqui.

## Capacidades

- Generacion de texto en ingles, heredada de phi-4.
- Razonamiento y resolucion de problemas de matematicas y logica en la medida en que las soporte el modelo base (no se documentan resultados en esta ficha).
- Generacion de codigo, como capacidad del modelo base; no hay evaluaciones publicadas en la informacion disponible.
- No se documenta soporte de tool calling ni de function calling en esta informacion.
- No se documenta modo de razonamiento explicito ni etiquetas think.
- Ejecucion de decode trazado (plain traced decode) con MTP desactivado en las mediciones; no se describe decodificacion especulativa.
- Multilingue limitado: el modelo declara ingles; la evaluacion KL incluye texto en coreano, pero no es una declaracion de soporte de ese idioma.

## Casos de uso

- Despliegue en hardware Tenstorrent: ejecutar phi-4 sobre Wormhole o Blackhole (por ejemplo, TT-QuietBox 2) usando tensix-runner y tensix-kernels, para evitar GPUs NVIDIA en entornos con NPU disponible.
- Inferencia con presupuesto de memoria reducido: usar bfp4-packed (11,563 GB empaquetado) cuando la memoria del dispositivo o la necesidad de mas chips sea limitante, aceptando una divergencia KL de 0,02224 frente a la variante BFP8 (0,00071).
- Servicio de texto en ingles en produccion, con hasta 4 chips Blackhole midiendo 4.381,77 prefill de 512 tokens y 65,25 tokens/s en tg128 en la variante BFP4, dato util para dimensionar throughput por replica.
- Evaluacion de calidad de cuantizacion: usar los datos de KL y la coincidencia greedy-32 como protocolo de referencia antes de adoptar BFP4 o BFP8 en un flujo propio, con la advertencia de que la evaluacion se hizo sobre 16.280 posiciones y no sobre benchmarks estandar.
- Investigacion en formatos block floating point: el pipeline tensix-bfp-gptq permite desempaquetar a BF16 y comparar capa por capa (PCC minimo 0,999992) para estudiar degradacion por bloque y tipo de capa.
- Integracion via transformers para lectura o validacion: el repo declara la libreria transformers y formato safetensors, por lo que puede cargarse para comprobar pesos y comparar salidas frente a la ejecucion en NPU.
- Prototipado con agentes de codigo: la model card propone un prompt para que un agente descargue el modelo y ejecute el tutorial "Slowstart for humans" en tensix-runner, util como automatizacion de entorno de pruebas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K y similares) en la informacion disponible. Los datos publicados son de calidad de cuantizacion y de rendimiento en hardware Tenstorrent:

| Carpeta | Formato | Tamano empaquetado (GB) | KL media |
|---|---|---:|---:|
| bfp4-packed | Atencion y MLP gate/up bfloat4_b; MLP down bfloat8_b; resto bf16 | 11,563 | 0,02224 |
| bfp8-packed | Atencion y MLP bfloat8_b; resto bf16 | 16,544 | 0,00071 |

Mediciones en Tenstorrent Blackhole (TT-QuietBox 2, p300c, 180 W TDP, reloj de fabrica, batch 1, decode trazado sin MTP):

| Carpeta | Chips | pp512 | tg128 | d4096 | Steady | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| bfp4-packed | 1 | 2.484,35 | 40,36 | 37,10 | 41,12 | 87,0 | 2,115 |
| bfp4-packed | 2 | 3.433,64 | 61,64 | 58,84 | 67,15 | 159,2 | 2,371 |
| bfp4-packed | 4 | 4.381,77 | 65,25 | 54,18 | 64,36 | 234,2 | 3,639 |
| bfp8-packed | 1 | 1.916,99 | 30,12 | 27,82 | 29,52 | 88,8 | 3,007 |
| bfp8-packed | 2 | 3.185,27 | 51,14 | 47,16 | 52,57 | 162,2 | 3,086 |
| bfp8-packed | 4 | 4.063,34 | 65,97 | 56,17 | 69,77 | 271,0 | 3,884 |

Datos tomados con tensix-runner (fuente de 2026-12-13 a 2026-12-17) y tensix-kernels (fuente de 2026-12-14 a 2026-12-17) sobre TT-NN 0.83.0.

## Requisitos de hardware

- Hardware objetivo: NPU Tensix de Tenstorrent, generaciones Wormhole y Blackhole; las mediciones publicadas son sobre Blackhole p300c (TT-QuietBox 2, 180 W TDP por chip).
- Memoria: no se declara VRAM ni cantidad de memoria por chip en la informacion disponible. El tamano empaquetado es de 11,563 GB (BFP4) y 16,544 GB (BFP8), y el repo completo ocupa 26,0 GB.
- Escalado medido: 1, 2 y 4 chips Blackhole, con tg128 de 40,36 a 65,25 tokens/s en BFP4 y de 30,12 a 65,97 tokens/s en BFP8; el escalado de prefill (pp512) va de 2.484,35 a 4.381,77 en BFP4.
- Consumo: 87,0 W (P4, 1 chip) a 234,2 W (P4, 4 chips); 88,8 W a 271,0 W en BFP8. Energia por token entre 2,115 y 3,884 J/tok.
- No cabe en GPU consumer: los pesos estan empaquetados para Tensix y no se documenta ejecucion en CUDA. Para GPU habria que desempaquetar a BF16 con tensix-bfp-gptq y usar el modelo base, sin datos de VRAM en esta informacion.
- Opciones de despliegue: tensix-runner (run con --kernels), tensix-kernels (rama v0.3.0 en el ejemplo de la model card), tensix-bfp-gptq para desempaquetar y, segun los tags del repo, transformers y safetensors para lectura. No se documenta vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/phi-4-Tensix-BFP8 | No disponible (base: phi-4) | No disponible | Pesos empaquetados Tensix (bfloat4_b/bfloat8_b) para Wormhole y Blackhole | MIT | Hugging Face, 17 descargas, 0 likes |
| microsoft/phi-4 | No disponible en esta informacion | No disponible en esta informacion | BF16 para GPU; sin empaquetado Tensix | MIT | Hugging Face (modelo base) |
| Variante bfp4-packed de este repo | No disponible | No disponible | bfloat4_b/bfloat8_b, 11,563 GB | MIT | Incluida en el mismo repositorio |
| Variante bfp8-packed de este repo | No disponible | No disponible | bfloat8_b, 16,544 GB | MIT | Incluida en el mismo repositorio |

No se dispone de datos de otros modelos cuantizados de phi-4 para comparar en esta informacion.

## Limitaciones y advertencias

- Nomenclatura confusa: el ID del repo es Xylolabs/phi-4-Tensix-BFP8, pero la model card y los comandos de ejemplo usan Xylolabs/phi-4-Tenstorrent-Tensix. Verificar la ruta antes de automatizar descargas.
- Exclusividad de hardware: son pesos empaquetados para Tensix; no se documenta ejecucion en CUDA ni en CPU. El desempaquetado a BF16 requiere tensix-bfp-gptq.
- Divergencia de calidad medible: la variante BFP4 tiene una KL media de 0,02224, muy superior a la de BFP8 (0,00071); en tareas sensibles a errores puede no ser aceptable.
- Evaluacion de KL limitada a 16.280 posiciones en ingles y coreano; no es una evaluacion exhaustiva de capacidades y puede no reflejar el comportamiento en dominios especializados.
- La verificacion greedy-32 se reporta como 31+1/32 o 32/32, es decir que en algunos casos no hay coincidencia total con transformers; el PCC minimo por capa es 0,999992.
- El modelo declara solo ingles; el uso en coreano no esta declarado como soportado, aunque se haya usado texto en coreano en la evaluacion.
- No hay informacion sobre sesgos, alucinacion ni seguridad; estas caracteristicas son las del modelo base phi-4 y deberian evaluarse antes de produccion.
- Proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.; los nombres de marca pertenecen a Tenstorrent.
- Adopcion muy baja (17 descargas, 0 likes) y repositorio creado en noviembre de 2026: el soporte y la estabilidad de los kernels dependen de versiones concretas (tensix-runner, tensix-kernels, TT-NN 0.83.0).
- Licencia MIT compatible con uso comercial, pero se debe citar microsoft/phi-4 y respetar su aviso; las modificaciones se documentan en NOTICE.
- Recuento de parametros del repo no verificado: no inferir tamano de pesos ni requisitos de memoria a partir de el.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/phi-4-Tensix-BFP8
- Modelo base: https://huggingface.co/microsoft/phi-4
- Ruta citada en la model card: https://huggingface.co/Xylolabs/phi-4-Tenstorrent-Tensix
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/phi-4-tenstorrent-tensix/
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Detalles de benchmarks (BENCHMARKS.md): https://huggingface.co/Xylolabs/phi-4-Tensix-BFP8/blob/main/BENCHMARKS.md
- Avisos de modificaciones (NOTICE): https://huggingface.co/Xylolabs/phi-4-Tensix-BFP8/blob/main/NOTICE
- Licencia: https://huggingface.co/Xylolabs/phi-4-Tensix-BFP8/blob/main/LICENSE
