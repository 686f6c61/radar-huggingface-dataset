# unigilby/Inkling-2-Mini-DFlash2-SiOQ-L0-sm70

## Resumen

Inkling-2-Mini-DFlash2-SiOQ-L0-sm70 es un drafter especulativo (modelo borrador para decodificacion especulativa) empaquetado por el usuario unigilby a partir del modelo base incoai/Inkling-2-Mini-DFlash2. Se distribuye en el formato propietario SiOQ (Silicon-Optimized Quantization) v0.8.0, un contenedor de pesos con mmap de copia cero y empaquetado de precision mixta disenado para maximizar el rendimiento del ancho de banda de memoria en una generacion concreta de hardware. En este caso, el layout ABI esta fijado a NV_SM70, es decir, exclusivamente para GPU NVIDIA Volta, en concreto la Tesla V100-PCIE de 32 GB.

El modelo no es un generador autonomo, sino un componente auxiliar que se empareja con un modelo objetivo (unigilby/Inkling-2-Mini-SiOQ-L0-sm70) dentro del stack gilby/TensorFold. Su funcion es proponer tokens candidatos que el modelo objetivo verifica, acelerando la generacion sin perdida de calidad (lossless) respecto al modelo base. La model card reporta una mejora medible en V100-32GB: 63,64 tok/s en codigo y 54,37 tok/s en chat con temperatura 1.0, frente a 48,44 y 48,36 tok/s del modelo sin drafter.

El repositorio ocupa 1,0 GB y no contiene ficheros .safetensors: el peso esta empaquetado en un unico contenedor SIOQ0001 de 0,92 GiB con paginas alineadas a 4 KiB. La licencia es Apache 2.0 y la libreria de carga es tensorfold, por lo que no es utilizable con transformers, vLLM ni llama.cpp de forma directa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (drafter especulativo derivado de incoai/Inkling-2-Mini-DFlash2; la model card no detalla la arquitectura interna) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens (valor de `--context` en el ejemplo de despliegue) |
| Tipos de cuantizacion | SiOQ mixed-precision; drafter en 4 bits (`--drafter-bits 4`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor SIOQ0001 v0.8.0, paginas alineadas a 4 KiB, mmap de copia cero, layout_abi=NV_SM70; sin ficheros .safetensors |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del drafter. Se sabe que deriva de incoai/Inkling-2-Mini-DFlash2 (revision 4f9088ea66c21f2b99ed657d1941c306b03e84d2) y que su proposito es la decodificacion especulativa: propone secuencias de tokens candidatos que el modelo objetivo valida en paralelo, de modo que la salida final coincide con la del modelo objetivo (el autor lo describe como lossless). El tag qwen3 del repositorio sugiere una base de la familia Qwen 3, aunque la model card no lo confirma explicitamente.

El empaquetado SiOQ (Silicon-Optimized Quantization) es la innovacion tecnica central: un formato de pesos con mmap de copia cero y kernel stack de precision mixta ajustado por generacion de ISA. En esta variante el layout ABI es NV_SM70 (Volta), lo que implica kernels y disposicion de memoria especificos para esa arquitectura. La cuantizacion del drafter a 4 bits reduce su huella y su coste de memoria, algo critico en un componente que debe ejecutarse junto al modelo objetivo. No se dispone de informacion sobre volumen de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Decodificacion especulativa: genera tokens candidatos para el modelo objetivo unigilby/Inkling-2-Mini-SiOQ-L0-sm70, acelerando la inferencia sin alterar la distribucion de salida.
- Generacion de texto (pipeline text-generation): hereda las capacidades del modelo base incoai/Inkling-2-Mini-DFlash2.
- Rendimiento medido en tareas de codigo y chat sobre V100-32GB.
- Recuperacion en contexto largo: la prueba de needles a 29K tokens supera 3 de 3 casos, con tasas de 1.123 a 1.181 tok/s.
- Suite de calidad de 228 items: 188/228 (82,5%) superados.
- Soporte de tool calling, agentes, vision o audio: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Aceleracion de inferencia en infraestructura Volta existente: el caso principal. En parques con Tesla V100-32GB, el par objetivo+drafter permite pasar de 48,44 a 63,64 tok/s en generacion de codigo, un incremento de aproximadamente el 31%, sin sustituir el hardware.
- Servicio de chat de baja latencia: con 54,37 tok/s en chat a temperatura 1.0 y contexto de 65.536 tokens, es adecuado para asistentes conversacionales multi-turno desplegados en V100.
- Generacion de codigo en pipelines internos: la mayor ganancia medida se da en codigo (63,64 tok/s), por lo que encaja en herramientas de autocompletado o generacion de tests que corren sobre GPU Volta.
- Procesamiento de documentos largos: la prueba de needles a 29K tokens con resultado 3/3 lo hace apto para tareas de recuperacion de informacion en contextos extensos.
- Despliegue con multiples peticiones concurrentes: el ejemplo de arranque usa `--parallel 2`, lo que permite atender dos secuencias simultaneas en una sola V100-32GB.
- Entornos con requisitos de integridad: el repositorio incluye SHA256SUMS, de modo que puede verificarse la integridad de los pesos antes de desplegarlos en produccion.

## Benchmarks y rendimiento

| Metrica | Valor reportado (V100-32GB) |
|---|---|
| Throughput codigo, T=1.0, con drafter (R6c) | 63,64 tok/s |
| Throughput chat, T=1.0, con drafter (R6c) | 54,37 tok/s |
| Throughput chat, R5, con drafter | 58,89 tok/s |
| Throughput codigo sin drafter | 48,44 tok/s |
| Throughput chat sin drafter | 48,36 tok/s |
| Needles a 29K tokens | 3/3 PASS (1.123–1.181 tok/s) |
| Suite de calidad (228 items) | 188/228 (82,5%) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- GPU: exclusivamente NVIDIA Volta con layout NV_SM70; el objetivo declarado es Tesla V100-PCIE-32GB. No funciona en Ampere, Ada ni Hopper sin un repack con el ABI correspondiente.
- VRAM: el contenedor del drafter ocupa 0,92 GiB; debe sumarse la huella del modelo objetivo y la cache KV para el contexto configurado (hasta 65.536 tokens).
- GPU de consumo: no compatible con RTX 4090, RTX 3090 ni similares, al requerir sm_70 y el stack TensorFold.
- Despliegue: exclusivamente mediante `tensorfold-native serve` del repositorio gilby/TensorFold (rama sioq). No hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Throughput: 63,64 tok/s en codigo y 54,37 tok/s en chat con drafter a 4 bits, medidos en V100-32GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-DFlash2-SiOQ-L0-sm70 | no disponible | 65.536 | 63,64 tok/s codigo (V100, con objetivo) | Apache 2.0 | Hugging Face, formato SIOQ |
| incoai/Inkling-2-Mini-DFlash2 (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| unigilby/Inkling-2-Mini-SiOQ-L0-sm70 (objetivo) | no disponible | 65.536 | 48,44 tok/s codigo sin drafter (V100) | Apache 2.0 | Hugging Face, formato SIOQ |

No se dispone de datos de otros drafters especulativos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia de hardware: solo funciona en GPU NVIDIA Volta (sm_70) con el layout ABI NV_SM70; no es portable a otras generaciones sin reempaquetado.
- Dependencia de software: requiere el stack TensorFold y el modelo objetivo emparejado; no es utilizable de forma autonoma ni con herramientas estandar.
- No es un modelo generativo independiente: sin el objetivo unigilby/Inkling-2-Mini-SiOQ-L0-sm70 no produce salida util.
- Idiomas soportados no documentados: no puede confirmarse cobertura multilingue.
- Calidad medida en 82,5% sobre una suite de 228 items, lo que implica que aproximadamente uno de cada seis casos evaluados no se supera.
- Sin datos de sesgos, alucinacion ni comportamiento en dominios sensibles.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion por parte de la comunidad.
- Uso comercial permitido por Apache 2.0, pero conviene verificar la licencia del modelo base incoai/Inkling-2-Mini-DFlash2 antes de desplegar en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/unigilby/Inkling-2-Mini-DFlash2-SiOQ-L0-sm70
- Modelo base: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- Modelo objetivo emparejado: https://huggingface.co/unigilby/Inkling-2-Mini-SiOQ-L0-sm70
- Repositorio TensorFold (rama sioq): https://github.com/gilby/TensorFold/tree/sioq
