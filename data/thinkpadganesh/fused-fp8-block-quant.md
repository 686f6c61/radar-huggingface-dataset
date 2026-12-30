# thinkpadganesh/fused-fp8-block-quant

## Resumen

`fused-fp8-block-quant` es un repositorio de kernels, no un modelo de lenguajes. Lo publica el usuario `thinkpadganesh` en Hugging Face y contiene un kernel Triton de cuantizacion dinamica FP8 por bloques, fusionado en una sola pasada, que opera en tres modos: inferencia, entrenamiento y `torch.compile(fullgraph=True)`. El objetivo es acelerar la conversion de activaciones y pesos a FP8 con escalas por bloque, una operacion critica en el despliegue de modelos MoE de gran tamano como DeepSeek-V3, Qwen3 o Llama-4.

El kernel se ha construido con la herramienta `kernel-factory` del propio autor y publica benchmarks medidos en una NVIDIA L4 con HBM "cold" y un barrido de L2 de 256 MB. En esos resultados se reporta una aceleracion de 11,9x a 12,6x frente a la implementacion eager, con un ancho de banda maximo del 74,2 % al 76,2 %. El repositorio registra 0 descargas y 0 likes, sin licencia declarada.

Su relevancia es practica: la cuantizacion FP8 por bloques es el mecanismo que permite ejecutar modelos de cientos de miles de millones de parametros en GPUs asequibles, y un kernel fusionado de Triton reduce la sobrecarga de memoria frente a implementaciones separadas. No es, sin embargo, un artefacto de pesos: no tiene parametros, ni contexto, ni idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Kernel Triton (no es un modelo neuroral; no hay arquitectura de red) |
| Parametros totales | no disponible (no aplica: es un kernel, no un modelo de pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantizacion | FP8 por bloques, dinamica y fusionada (escala por bloque calculada en el kernel) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (repositorio de codigo de kernel, no de pesos) |
| Libreria | kernels (Hugging Face) |
| Tags | kernels, triton, pytorch, region:us |
| Modos de ejecucion | Inferencia, entrenamiento y `torch.compile(fullgraph=True)` |
| Herramienta de generacion | kernel-factory |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

No hay entrenamiento: el artefacto es un kernel escrito en Triton, no un modelo entrenado. El kernel implementa la cuantizacion dinamica FP8 por bloques con fusion de operaciones, de modo que el calculo de escalas por bloque y la conversion a FP8 ocurren en una unica pasada de memoria en lugar de en pasadas sucesivas. Ese patron es el que usan los modelos MoE de ultima generacion para comprimir activaciones antes de las multiplicaciones de matrices en FP8.

Se ofrecen tres caminos de ejecucion: un modo de inferencia orientado a minimizar latencia, un modo de entrenamiento que mantiene el flujo de gradientes y un modo compatible con `torch.compile(fullgraph=True)`, que permite integrar el kernel en un grafo capturado sin romper la compilacion. El kernel se genera mediante `kernel-factory`, un proyecto del propio autor para producir kernels Triton de forma sistematica. No se dispone de datos sobre el numero de tokens de entrenamiento, composicion de dataset ni tecnicas de alineacion (RLHF/DPO), porque no hay modelo entrenado.

## Capacidades

- Cuantizacion FP8 por bloques fusionada en una sola pasada de memoria.
- Tres modos de ejecucion: inferencia, entrenamiento y `torch.compile(fullgraph=True)`.
- Compatibilidad con cargas de trabajo de modelos MoE de gran tamano: en los benchmarks se usan formas asociadas a DeepSeek-V3 (4096x7168) y Qwen3 (4096x4096).
- Aceleracion sobre la implementacion eager: 12,6x en el caso DeepSeek-V3 y 11,9x en el caso Qwen3.
- Uso de ancho de banda de memoria del 76,2 % y 74,2 % respectivamente sobre una L4 (limite teorico de HBM).
- No genera texto, no razona, no soporta tool calling, no es multimodal y no tiene capacidades multilingues: es infraestructura numerica.

## Casos de uso

- Despliegue de DeepSeek-V3 o variantes FP8: el kernel reduce a 0,389 ms la cuantizacion de un tensor de 4096x7168 en bfloat16 sobre una L4, lo que abarata el coste por capa durante la inferencia y permite mantener el flujo FP8 en produccion.
- Inferencia de Qwen3 con pesos cuantizados: con 0,228 ms por operacion de 4096x4096 en L4, es adecuado para servicios con muchas peticiones concurrentes donde la conversion de activaciones deja de ser el cuello de botella.
- Integracion en grafos `torch.compile(fullgraph=True)`: al no romper la compilacion en modo grafo completo, se puede incrustar en pipelines ya capturados sin recurrir a fallbacks eager, lo que reduce el coste de sincronizacion host-device.
- Entrenamiento con precision mixta FP8: el modo de entrenamiento permite usar el kernel en pasos de forward con activaciones a FP8 por bloques, manteniendo el calculo de gradientes en precision suficiente.
- Servidores con GPUs de perfil bajo como la L4: al alcanzar entre el 74 % y el 76 % del ancho de banda de HBM, el kernel escala bien en hardware con menos memoria y menos recursos que una H100, util para nodos de inferencia economicos.
- Investigacion en kernels: el codigo generado con `kernel-factory` sirve como base reproducible para estudiar el efecto de estrategias de bloque, fusion y barridos de L2 en el rendimiento de cuantizacion FP8.

## Benchmarks y rendimiento

Los datos publicados por el autor en la model card, medidos en NVIDIA L4 con HBM "cold" y un barrido de L2 de 256 MB, entrada en bfloat16:

| Carga de trabajo | Eager | Inferencia | Compile (`fullgraph`) | Ancho de banda maximo |
|---|---:|---:|---:|---:|
| `deepseek_v3_4096x7168` | 4,916 ms | 0,389 ms (12,6x) | 0,390 ms (12,6x) | 76,2 % |
| `qwen3_4096x4096` | 2,726 ms | 0,228 ms (11,9x) | 0,228 ms (11,9x) | 74,2 % |

No se han publicado resultados de benchmarks en la informacion disponible mas alla de los anteriores. No hay comparacion con otros kernels (por ejemplo, implementaciones de FlashAttention o de cuantizacion de terceros) ni resultados en otras GPUs.

## Requisitos de hardware

- GPU medida: NVIDIA L4, con barrido de L2 de 256 MB y HBM en frio. Es el unico hardware con datos publicados.
- VRAM estimada: no disponible. Es un kernel de cuantizacion, su consumo depende de la forma del tensor que procesa; en los benchmarks se usan matrices de 4096x7168 y 4096x4096 en bfloat16 (del orden de decenas de MB por tensor).
- GPU recomendadas: no disponibles mas alla de la L4 documentada. El kernel usa Triton, por lo que deberia funcionar en GPUs NVIDIA con soporte de FP8; no se documenta compatibilidad con AMD, Intel ni Apple.
- Cabe en GPU de consumo: no confirmado. Las formas de benchmark (4096x7168) son asequibles en tarjetas de 16-24 GB, pero no hay datos de rendimiento para RTX 4090, 4080 ni similares.
- Despliegue: se ejecuta como kernel de PyTorch, directamente en scripts de inferencia o entrenamiento, y es compatible con `torch.compile(fullgraph=True)`. No se documenta integracion con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y rendimiento: 0,389 ms y 0,228 ms por operacion en L4 segun los benchmarks; throughput no publicado.

## Comparativa con modelos similares

No hay en el repositorio comparacion con otras implementaciones de cuantizacion FP8 por bloques, y no se dispone de modelos comparables en la informacion proporcionada.

| Alternativa | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `fused-fp8-block-quant` | no aplica (kernel) | no aplica | 11,9x-12,6x frente a eager en L4 | no disponible | 0 descargas, 0 likes, repoquito publico en HF |
| Otras implementaciones de cuantizacion FP8 | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El repositorio no declara licencia, por lo que su uso comercial o su redistribucion no estan permitidos de forma explicita y requieren contacto con el autor.
- No es un modelo: no presenta sesgos de idioma ni de datos de entrenamiento porque no hay entrenamiento, pero tampoco resuelve ninguna tarea de generacion.
- Riesgo de alucinacion no aplica; el riesgo real es de correccion numerica: no se publican tests de tolerancia ni comparacion de precision frente a la cuantizacion de referencia.
- Los benchmarks se han medido unicamente en una NVIDIA L4 con L2 de 256 MB y HBM en frio; el comportamiento en H100, A100, RTX 4090 o grafos de mayor tamano no esta documentado.
- El paquete tiene 0 descargas y 0 likes, y una fecha de creacion en 2026, por lo que no hay evidencia de uso en produccion ni de mantenimiento continuado.
- El modo `torch.compile(fullgraph=True)` implica una compilacion inicial que puede no ser adecuada para cargas de trabajo de una sola ejecucion.
- La disponibilidad de FP8 en Triton depende del modelo de GPU y de la version de PyTorch; no se documentan las versiones minimas soportadas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/thinkpadganesh/fused-fp8-block-quant
- `kernel-factory` (repo del autor, citado en la model card): https://github.com/gan3sh500/kernel-factory
- No se han encontrado papers, blogs, demos ni otros repositorios adicionales en la informacion proporcionada.
