# NeuralNotwerk/Intern-Decision-0.8B-Glint-d1q

## Resumen

Intern-Decision-0.8B-Glint-d1q es una conversion cuantizada del modelo internlm/Intern-Decision-0.8B realizada por el usuario NeuralNotwerk para el servidor de decision Glint Decision Server (`gds`). El modelo original es un modelo de decision de 0,8B parametros disenado para responder preguntas tipadas (`noul`, `choice`, `score`) sobre un estado, y esta version lo reempaqueta en los formatos `d1q` (enteros y flotantes pequenos) que consume dicho servidor.

La conversion afecta a 150 matrices del tronco (almacenadas como 156 lineares enteros) re-codificadas como codigos de 8 y 4 bits, usando GPTQ sobre estadisticas de activacion de peticiones reales y busqueda de escalas. Se trata de una version solo de texto: la torre de vision y el proyector quedan excluidos. El repositorio pesa 10,3 GB e incluye multiples variantes (w8a8, w8a8e, w4a8, int4, int4-all, fp8, NVFP4).

Su relevancia es acotada: no es un modelo generalista, sino un artefacto de despliegue para un servidor concreto que ejecuta matrices enteras sobre hardware Intel, AMD, NVIDIA o CPU. Solo funciona dentro de Glint y no como modelo de Hugging Face estandar. El autor marca varias de las variantes como "fuera de nuestros limites" en fidelidad respecto al modelo float32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer cuantizado (derivado de Intern-Decision-0.8B) |
| Parametros totales | 0,8B (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 x int8 (w8a8, w8a8e), int4 x int8 (w4a8), int4 x int4 selectivo (int4), int4 x int4 completo (int4-all), FP8 E4M3, NVFP4 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato propietario `d1q` |

## Arquitectura y entrenamiento

El modelo base Intern-Decision-0.8B tiene 0,8B parametros y esta orientado a tareas de clasificacion y decision con salidas tipadas. Esta version no se entrena desde cero: es una re-codificacion de pesos mediante GPTQ, donde cada codigo de peso se resuelve contra estadisticas de activacion de peticiones reales y las escalas se obtienen por busqueda sobre esas mismas estadisticas, evitando el redondeo simple. Para las entradas, los ficheros enteros usan un factor de paso calibrado por matriz; los ficheros flotantes derivan el paso de fila del valor maximo en tiempo de ejecucion.

La estructrura de cuantizacion distingue matrices criticas: en la variante `int4` solo el 7% del trabajo de multiplicacion y el 2% del fichero son int4 x int4 (feed-forward L19-L22 y entrada feed-forward L20-L22), mientras que el 93% restante permanece en int8 x int8. La exclusion de la torre de vision y el proyector confirma que es una build exclusivamente textual. La model card reporta las cifras de fidelidad como desviacion media, percentil 99 y maximo frente al modelo float32 sobre 264 respuestas evaluadas.

## Capacidades

- Clasificacion de texto en preguntas tipadas: `noul` (si/no), `choice` (seleccion entre opciones) y `score` (puntuacion).
- Decision sobre un estado suministrado como contexto de la peticion.
- Ejecucion en matrices enteras nativas de hardware Intel (SYCL), AMD (HIP), NVIDIA (CUDA hasta Ada) y CPU.
- Soporte parcial en Vulkan (shader aritmetico) y Metal.
- Ejecucion en NPU Rockchip RK3588 en algunas variantes.
- No dispone de vision, tool calling, agentes ni capacidades multilingues documentadas.
- Solo ejecuta dentro del servidor Glint Decision Server (`gds`); no es un modelo utilizable con transformers, vLLM u Ollama.

## Casos de uso

- Clasificacion binaria en pipelines de produccion: el modelo responde preguntas `noul` sobre el estado de una peticion y puede embeberse en microservicios que necesiten decisiones si/no con baja latencia.
- Seleccion de opciones en enrutamiento: con preguntas `choice` puede elegir entre alternativas (por ejemplo, categorias o rutas de procesamiento) dentro del servidor Glint.
- Puntuacion de candidatos: con preguntas `score` puede asignar valores ordenables a textos, util para ranking ligero en recuperacion.
- Despliegue en CPU: las variantes w8a8 reportan 352-265 tokens/s en CPU, lo que permite servir el modelo en entornos sin GPU dedicada.
- Despliegue en GPU Intel o AMD: SYCL y HIP alcanzan entre 6.300 y 15.300 tokens/s, adecuado para servicios de clasificacion de alto volumen en hardware no NVIDIA.
- Despliegue en NVIDIA: CUDA hasta Ada reporta 23.373-23.737 tokens/s, la mayor cifra documentada, apta para peticiones masivas de clasificacion.
- Evaluacion de fidelidad de cuantizacion: el repositorio incluye todas las variantes con metricas de desviacion, util para elegir el equilibrio tamano/fidelidad para un despliegue concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo proporciona metricas de fidelidad frente al modelo float32 sobre 264 respuestas evaluadas:

| Variante | Tamano | Desviacion media / p99 / max | Respuestas cambiadas | Estado |
|---|---|---|---|---|
| w8a8 | 1,01 GB | 0,0129 / 0,045 / 0,064 | 9 (3,4%) | fuera de limites |
| w8a8e | 1,01 GB | 0,0096 / 0,036 / 0,042 | 8 (3,0%) | fuera de limites |
| w4a8 | 0,76 GB | 0,0431 / 0,135 / 0,204 | 20 (7,6%) | fuera de limites |
| int4 | 0,99 GB | 0,0155 / 0,048 / 0,063 | 7 (2,7%) | fuera de limites |
| int4-all | 0,76 GB | 0,1190 / 0,320 / 0,360 | 83 (31,4%) | no recomendado |

Throughput medido (tokens/s) por plataforma, variante w8a8:

| Plataforma | Throughput |
|---|---|
| CPU | 352 |
| SYCL (Intel) | 15.295 |
| HIP (AMD) | 15.350 |
| CUDA (NVIDIA hasta Ada) | 23.373 |
| Vulkan Intel | 7.614 |
| Vulkan AMD | 6.336 |
| Vulkan NVIDIA | 8.341 |
| CUDA Blackwell (NVFP4) | no probado |
| Metal (Apple) | no probado |

## Requisitos de hardware

- VRAM estimada: entre 0,76 GB (variantes int4 y int4-all) y 1,01 GB (w8a8, w8a8e, fp8) por fichero, sin contar el runtime del servidor Glint.
- GPU recomendadas: NVIDIA CUDA hasta Ada (mejor throughput documentado, 23.373 tokens/s), NVIDIA Blackwell solo para NVFP4 (no probado), Intel (SYCL, 15.295 tokens/s), AMD (HIP, 15.350 tokens/s).
- Cabe en cualquier GPU consumer con al menos 8 GB de memoria; tambien en iGPUs Intel y AMD via Vulkan con rendimiento inferior (6.300-8.300 tokens/s).
- CPU: funciona con rendimiento bajo (352 tokens/s en w8a8).
- Despliegue: exclusivamente mediante Glint Decision Server (`gds`); no compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia: no disponible; solo se reporta throughput.

## Comparativa con modelos similares

No disponible. El modelo no tiene equivalentes directos publicados en la informacion proporcionada, ya que las variantes `d1q` son especificas del servidor Glint. Como referencia del modelo base, Intern-Decision-0.8B comparte licencia Apache 2.0 y tamano de 0,8B, pero no se dispone de datos de comparativa con otros modelos de clasificacion de ese tamano.

## Limitaciones y advertencias

- El modelo solo funciona dentro de Glint Decision Server (`gds`); no es utilizable desde transformers ni otros runtimes.
- Es una build solo de texto: la torre de vision y el proyector quedaron excluidos.
- Todas las variantes estan marcadas como "fuera de nuestros limites" de desviacion respecto al float32, salvo `int4-all`, marcada explícitamente como "no recomendada" (31,4% de respuestas cambiadas).
- NVFP4 no se ha probado en hardware Blackwell; su correcto funcionamiento no esta verificado.
- No se han documentado idiomas soportados ni longitud de contexto.
- El modelo es una re-codificacion, no un ajuste fino: hereda los sesgos y limitaciones del base Intern-Decision-0.8B, que no se detallan en la informacion disponible.
- Riesgo de alucinacion no documentado en la model card; al ser un modelo de clasificacion de 0,8B, se recomienda validar salidas en produccion.
- Varias combinaciones hardware/formato no se han probado (CUDA Blackwell, Metal, Rockchip en la mayoria de variantes).
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones adicionales, salvo las obligatorias de la licencia.

## Enlaces

- Hugging Face: https://huggingface.co/NeuralNotwerk/Intern-Decision-0.8B-Glint-d1q
- Modelo base: https://huggingface.co/internlm/Intern-Decision-0.8B
- Repositorio Glint Decision Server: https://github.com/NeuralNotwerk/Glint-Decision-Server
