# zihaoxuan95/randomllm

## Resumen

RandomLLM v1 es un conjunto de checkpoints de inferencia publicado por el usuario zihaoxuan95 en Hugging Face, asociado al trabajo *RandomLLM: How Little Randomness Does a Strong Lottery Ticket Need?*. El paquete reúne 16 modelos RandomLLM, cuatro baselines TicketLLM y cuatro baselines LLaMA densos, repartidos en cuatro escalas de tamano (0,110B, 0,335B, 0,7B/0,729B y 3B) con rangos 1, 2, 4 y 8 para las variantes RandomLLM.

El modelo aborda la pregunta de hasta que punto la aleatoriedad en la inicializacion de una red permite obtener un "strong lottery ticket" eficiente, es decir, una subred enmascarada a 2 bits que iguale o se acerque al rendimiento de un modelo denso del mismo presupuesto. Por eso la publicacion incluye tanto densos LLaMA como baselines TicketLLM y las variantes RandomLLM con distintos rangos, permitiendo comparar directamente el efecto del rango en la mascara.

Es relevante ahora porque propone una via de compresion basada en mascaras empaquetadas a 2 bits y una fuente aleatoria compartida en FP32, en lugar de cuantizacion clasica o poda tradicional. El repositorio ocupa 40,04 GB y requiere el codigo y el entorno Composer/LLM Foundry del autor para cargar cada checkpoint individual mediante su manifiesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer estilo LLaMA (denso, TicketLLM con mascaras y RandomLLM con mascaras aleatorias compartidas) |
| Parametros totales | Cuatro escalas: 0,110B, 0,335B, 0,7B (configuracion 0,729B) y 3B |
| Parametros activos | No es MoE; no disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Mascaras empaquetadas a 2 bits; pesos y fuente aleatoria compartida en FP32 en inferencia; autocast BF16 soportado |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | PyTorch (`model.pt` para densos, `packed.pt` para enmascarados, `pure-delta.pt` para pruebas historicas en BF16 puro); sin safetensors ni GGUF |

## Arquitectura y entrenamiento

La familia se basa en un transformer tipo LLaMA disponible en cuatro escalas (0,110B, 0,335B, 0,7B —configurada internamente como 0,729B— y 3B). Sobre esa base se definen dos variantes enmascaradas: TicketLLM, que aprende una mascara a 2 bits sobre los pesos, y RandomLLM, que anade una fuente aleatoria compartida en FP32 y materializa los pesos efectivos combinando esa fuente con las mascaras empaquetadas. Las variantes RandomLLM se publican con rangos 1, 2, 4 y 8, lo que permite estudiar como escala el rendimiento al aumentar el rango de la representacion.

El proceso de carga verifica hashes de archivo, reconstruye la fuente aleatoria compartida en FP32 y materializa los pesos efectivos usando las mascaras empaquetadas a 2 bits, ejecutando la operacion lineal original durante la inferencia. Los archivos empaquetados omiten las puntuaciones flotantes de las mascaras, por lo que el consumo de memoria en GPU incluye los pesos ya expandidos. No se detallan en la model card el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO. Para ejecuciones historicas de perplejidad en BF16 puro existen archivos `pure-delta.pt` para 3B-r2, 3B-r4 y 3B-r8 con `pure=True` y tamano de lote 2.

## Capacidades

- Modelado de lenguaje autorregresivo y evaluacion de perplejidad en las cuatro escalas publicadas.
- Inferencia sobre subredes enmascaradas a 2 bits con materializacion en tiempo de carga de los pesos efectivos.
- Comparacion controlada entre denso LLaMA, TicketLLM y RandomLLM con rangos 1, 2, 4 y 8.
- Ejecucion en FP32 con autocast BF16 en GPU CUDA (`torch.set_float32_matmul_precision("highest")`).
- Integracion con el entorno Composer y LLM Foundry del autor para construir modelos frescos con las configuraciones YAML.
- No se documentan capacidades de tool calling, agentes, vision, audio, modo de razonamiento con etiquetas think ni multilingueismo especifico.

## Casos de uso

- Investigacion sobre lottery tickets: reproduccion de los experimentos del paper para comprobar como varia la perplejidad segun el rango (1, 2, 4, 8) en cada escala.
- Estudios de compresion de modelos: comparacion del almacenamiento de mascaras a 2 bits frente a pesos densos para analizar el coste real de materializacion en memoria.
- Validacion de pipelines de carga: uso de `mask_io.load_v1` y `manifest.json` para descargar un unico checkpoint con `snapshot_download` y verificar la integridad por hash.
- Evaluacion de perplejidad en BF16: ejecucion de los checkpoints 3B-r2, 3B-r4 y 3B-r8 con `pure=True`, `pure-delta.pt` y lote 2 para replicar las curvas historicas.
- Docencia y formacion en eficiencia: analisis practico del intercambio entre rango de la representacion aleatoria, memoria ocupada y calidad del modelo en escalas de 0,110B a 3B.
- Experimentacion con subredes: extraccion y construccion de redes frescas con las configuraciones YAML y los overlays de TicketLLM o RandomLLM para probar variantes del metodo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El paquete completo ocupa 40,04 GB, pero la carga por checkpoint individual mediante `manifest.json` reduce el espacio necesario.
- La inferencia requiere GPU CUDA; el ejemplo de la model card ejecuta un 0,335B rango 4 en un unico dispositivo CUDA.
- La fuente aleatoria compartida se reconstruye en FP32 y la memoria en GPU incluye los pesos efectivos expandidos, por lo que el consumo supera al de las mascaras empaquetadas a 2 bits.
- No se ofrecen cifras de VRAM por escala ni recomendaciones de GPU concretas (A100, H100, RTX 4090, etc.) en la informacion disponible.
- No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; el soporte se limita al codigo del autor y al entorno Composer/LLM Foundry.
- No se proporcionan datos de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RandomLLM (0,110B / 0,335B / 0,7B / 3B, rangos 1-8) | 0,110B, 0,335B, 0,729B, 3B enmascarados | No disponible | No publicado | No disponible | Hugging Face, carga manual via `manifest.json` |
| TicketLLM (baseline del mismo repositorio) | 0,110B, 0,335B, 0,7B, 3B enmascarados | No disponible | No publicado | No disponible | Mismo repositorio |
| LLaMA denso (baseline del mismo repositorio) | 0,110B, 0,335B, 0,7B, 3B | No disponible | No publicado | No disponible | Mismo repositorio |

No hay datos comparativos frente a otros modelos publicos en la informacion proporcionada; los unicos puntos de comparacion documentados son los baselines TicketLLM y LLaMA incluidos en el propio repositorio.

## Limitaciones y advertencias

- No hay informacion sobre sesgos ni tareas downstream evaluadas aparte de las pruebas de perplejidad.
- Riesgo de alucinacion no evaluado; el modelo es un artefacto de investigacion sin datos de seguridad.
- Licencia no especificada: no se puede confirmar si permite uso comercial, por lo que requiere contacto con el autor antes de cualquier despliegue productivo.
- No hay informacion de idiomas, contexto maximo ni tokenizador; se asume la configuracion LLaMA del codigo del autor, sin confirmarse.
- Depende estrechamente del codigo del autor (`mask_io.py`, rama concreta del repositorio) y de un entorno Composer/LLM Foundry; no es un checkpoint autocontenido en formatos estandar como safetensors o GGUF.
- Los archivos `packed.pt` omiten las puntuaciones flotantes de las mascaras, por lo que no sirven para reanudar entrenamiento; para eso deben conservarse los checkpoints originales.
- El modo `pure=True` solo esta indicado para las pruebas historicas de perplejidad con lote 2; no se recomienda para tareas downstream.
- El repositorio no tiene descargas ni informacion de pipeline, lo que complica la verificacion independiente del rendimiento real.

## Enlaces

- Hugging Face: https://huggingface.co/zihaoxuan95/randomllm
- Codigo RandomLLM v1: https://github.com/zihaoxuan/randomllm/tree/184a8117943321bc282ab777dc7325ec5ff7a6d4
- Manifiesto de archivos: https://huggingface.co/zihaoxuan95/randomllm/blob/main/manifest.json
