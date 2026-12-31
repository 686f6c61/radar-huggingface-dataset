# Xylolabs/Qwen2.5-14B-Tenstorrent-Tensix-BFP8

## Resumen

Xylolabs/Qwen2.5-14B-Tenstorrent-Tensix-BFP8 es una cuantizacion de los pesos del modelo base Qwen/Qwen2.5-14B empaquetada en tiles Tensix (block floating point con exponente compartido por bloque) para ejecutarse en aceleradores NPU de Tenstorrent (Wormhole y Blackhole). La publica Xylolabs, un proyecto comunitario independiente no afiliado a Tenstorrent Inc., y distribuye dos variantes de precision (BFP4 y BFP8) en carpetas separadas, cada una con un formato por capa.

El modelo resuelve el problema de llevar un LLM de 14.000 millones de parametros a hardware NPU con un formato nativo distinto del binario habitual: en lugar de safetensors estandar, los pesos se almacenan como tiles Tensix empaquetados que el runtime tensix-runner carga directamente. El paquete BFP8 ocupa 17,161 GB empaquetado (frente a los 27,8 GB del repositorio completo) y la variante BFP4, 13,764 GB.

Es relevante ahora porque permite evaluar Qwen2.5-14B sobre Blackhole (por ejemplo, TT-QuietBox 2 con hasta 4 chips) con una divergencia medida frente a BF16 (KL medio de 0,00178 en BFP8 y 0,08835 en BFP4) y datos de rendimiento publicados con soporte de tensor paralelo en 1, 2 y 4 chips. La licencia Apache 2.0 heredada del base es permisiva para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-14B), pesos cuantizados en block floating point Tensix |
| Parametros totales | 14.000 millones (modelo base Qwen2.5-14B; recuento de parametros propio no verificado) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | BFP4: MLP gate/up `bfloat4_b`, attention y MLP down `bfloat8_b`, resto `bf16`; BFP8: attention y MLP `bfloat8_b`, resto `bf16` |
| Idiomas soportados | Ingles (`en` declarado en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados (`bfp4-packed/`, `bfp8-packed/`), deshuesables a BF16 via `tensix-bfp-gptq` |

## Arquitectura y entrenamiento

El modelo deriva directamente de Qwen/Qwen2.5-14B, un transformer decoder-only denso de 14B parametros. Xylolabs no entrena desde cero: convierte y cuantiza los pesos del base a block floating point Tensix (`bfloat4_b` y `bfloat8_b` con modulos de exponente compartido) y los empaqueta en tiles nativos. No se ha publicado informacion sobre el proceso de cuantizacion (calibracion, tamano de bloque, datasets) salvo la divergencia KL frente a BF16, calculada sobre 8.184 posiciones de WikiText-2 test y de la Wikipedia coreana.

La cuantizacion no es uniforme: cada variante aplica precisiones distintas segun el modulo. En BFP8 toda la atencion y el MLP van a `bfloat8_b` y el resto queda en `bf16`; en BFP4 se degrada ademas el gate/up del MLP a `bfloat4_b`. El runtime tensix-runner compila kernels Tenstorrent (tt-metal/ttnn/tt-forge) al primer lanzamiento. En Blackhole se valida la coincidencia con transformers a greedy-32 (32/32 identicos) en 1, 2 y 4 chips con PCC minimo por capa de 0,999977.

## Capacidades

- Generacion de texto y finalizacion (text completion), dado que el base es un modelo pretrenado sin alineacion de chat.
- Razonamiento y conocimiento general en el marco de Qwen2.5, aunque las capacidades exactas no se detallan en la ficha del cuantizado.
- Ejecucion sobre NPUs Tensix (Wormhole y Blackhole) mediante tensix-runner.
- Tensor paralelismo en 1, 2 o 4 chips con interconexion FABRIC_1D_RING en TP2/TP4.
- Ingles como unico idioma declarado; la evaluacion KL incluye coreano como prueba, no como idioma soportado oficial.
- No se documenta soporte de tool calling, agentes ni vision en la informacion disponible.

## Casos de uso

- Inferencia de bajo consumo en Blackhole: con el paquete BFP8 a 1 chip se miden 70,5 W y 2,913 J/token, util para despliegues con limite de potencia en borde o racks densos.
- Evaluacion de modelos en NPUs Tenstorrent: el repositorio sirve para validar kernels tensix y comparar precisiones (BFP8 frente a BFP4) con la misma arquitectura de red.
- Despliegue en TT-QuietBox 2 a 4 chips: con BFP4 se alcanzan 4.324,86 tok/s en prefill pp512 y 46,23 tok/s en decodificacion sostenida, apto para particiones de inferencia en entornos de investigacion.
- Procesado por lotes con consumo controlado: la documentacion de energia por token permite planificar presupuestos electricos de granjas de NPUs.
- Investigacion en cuantizacion de LLM: la tabla de KL por variante y la comparativa de rendimiento permiten estudiar el compromiso entre precision y throughput.
- Generacion de codigo y texto completado en pipelines de desarrollo: el base Qwen2.5-14B es conocido por su rendimiento en codigo; el cuantizado permite ejecutarlo en hardware Tenstorrent sin GPU convencional.

## Benchmarks y rendimiento

| Configuracion | Precision | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | tg sostenido (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 chip Blackhole | BFP4 | 2.151,12 | 27,59 | 26,11 | 28,23 | 75,4 | 2,669 |
| 2 chips Blackhole | BFP4 | 824,14 | 36,73 | 33,38 | 37,55 | 122,2 | 3,255 |
| 4 chips Blackhole | BFP4 | 4.324,86 | 43,27 | 39,12 | 46,23 | 219,1 | 4,739 |
| 1 chip Blackhole | BFP8 | 2.144,01 | 24,17 | 22,57 | 24,22 | 70,5 | 2,913 |
| 2 chips Blackhole | BFP8 | 819,49 | 32,93 | 30,16 | 33,65 | 127,3 | 3,783 |
| 4 chips Blackhole | BFP8 | 3.697,36 | 42,02 | 37,83 | 42,92 | 225,4 | 5,252 |

Mediciones sobre p300c (limite de placa de 180 W), batch 1, decode trazado sin MTP, TT-NN 0.83.0. Divergencia frente a BF16: KL medio 0,00178 (BFP8) y 0,08835 (BFP4) sobre 8.184 posiciones. No hay benchmarks de MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; requiere NPUs Tensix de Tenstorrent (Wormhole o Blackhole), no GPUs NVIDIA/AMD.
- Tamanos de paquete: BFP4 13,764 GB y BFP8 17,161 GB empaquetados; el repositorio completo ocupa 27,8 GB.
- Escalado de chips: probado en 1, 2 y 4 chips Blackhole p300c (su equivalente comercial es TT-QuietBox 2).
- Software: tensix-runner (v0.4.0 de tensix-kernels en el ejemplo), TT-NN 0.83.0, oTensix; el primer arranque compila kernels y es mas lento.
- Latencia y throughput: los datos de la tabla anterior; el decode en 1 chip es de unos 24-28 tok/s y crece hasta 43-46 tok/s con 4 chips.
- Consumo: entre 70,5 W (1 chip BFP8) y 225,4 W (4 chips BFP8) medidos en la placa limitada a 180 W.

## Comparativa con modelos similares

| Modelo | Parametros | Destino hardware | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-14B-Tenstorrent-Tensix-BFP8 | 14B | Tenstorrent Wormhole/Blackhole | No disponible | Apache 2.0 | Hugging Face (15 descargas, 0 likes) |
| Qwen/Qwen2.5-14B | 14B | GPU/convencional | No disponible en la informacion | Apache 2.0 | Hugging Face |
| Xylolabs/Qwen2.5-14B-Tenstorrent-Tensix (BFP4) | 14B | Tenstorrent | No disponible | Apache 2.0 | Misma infraestructura, menor precision (KL 0,08835) |

La comparativa con alternativas equivalentes en NPU (por ejemplo, versiones de otros frameworks para Inteligencia Artificial de borde) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo base es pretrenado y sin alineacion; puede generar contenido sesgado o inapropiado sin un ajuste posterior.
- Riesgo de alucinacion propio de un modelo de 14B sin retrieval; no se han publicado evaluaciones de fidelidad.
- La variante BFP4 introduce una divergencia alta respecto a BF16 (KL 0,08835 frente a 0,00178), lo que puede degradar tareas sensibles a la precision.
- Solo se declara ingles; el uso en castellano u otros idiomas no esta garantizado ni evaluado oficialmente.
- Licencia Apache 2.0 con aviso de modificaciones en NOTICE: el uso comercial es posible, pero exige mantener los avisos y la atribucion a Qwen2.5 y a Xylolabs.
- Requiere hardware Tenstorrent; no es ejecutable en GPU convencional ni en CPU mediante llama.cpp, Ollama o vLLM.
- El primer lanzamiento compila kernels y tiene una latencia mucho mayor; el proyecto es comunitario y no cuenta con soporte de Tenstorrent Inc.
- El recuento de parametros no esta verificado en la ficha; no debe inferirse el tamano de VRAM a partir de ese dato.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-14B-Tenstorrent-Tensix-BFP8
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/qwen2.5-14b-tenstorrent-tensix/
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Kernels tensix: https://github.com/XylolabsInc/tensix-kernels
- Herramienta de cuantizacion/desempaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- oTensix: https://github.com/XylolabsInc/oTensix
- Blog de Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
