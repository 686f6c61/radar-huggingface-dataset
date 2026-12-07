# Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-MLX-4bit

## Resumen

NVIDIA-Nemotron-3-Nano-30B-A3B-MLX-4bit es una cuantizacion en 4 bits del modelo nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16, publicada por Xylolabs y optimizada para ejecutarse sobre Apple Silicon mediante la libreria MLX. No se trata de un modelo entrenado desde cero, sino de una distribucion de pesos comprimidos que busca hacer viable en equipos de sobremesa y portatiles Mac un modelo de aproximadamente 31.600 millones de parametros totales con arquitectura Nemotron-H (hibrida, con componentes de estado recurrente y atencion). El modelo base pertenece a la familia Nemotron 3 Nano de NVIDIA, orientada a generacion de texto y conversacion.

La relevancia de esta ficha radica en que permite desplegar localmente un modelo de gran tamano en hardware de consumo con memoria unificada, sin depender de GPUs dedicadas. La cuantizacion emplea una estrategia mixta (4/6/8 bits con calibracion OBS basada en Hessiano), lo que reduce el peso del repositorio a 18,9 GB frente a los 33,56 GB de la variante de 8 bits del mismo autor. El autor reporta una divergencia KL media de 0,029 frente a la referencia BF16 en WikiText-2, con una tasa de coincidencia top-1 del 93,01 %, lo que indica una degradacion acotada pero medible respecto al modelo original.

La informacion publicada por el autor se centra en el proceso de cuantizacion y en los requisitos de hardware; no incluye detalles sobre el entrenamiento del modelo base, los datos utilizados ni los benchmarks de capacidad (MMLU, HumanEval, GSM8K). Por tanto, esta ficha distingue explicitamente entre los datos verificables de la model card y los aspectos que quedan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron-H (hibrida; etiqueta `nemotron_h` en Hugging Face) |
| Parametros totales | 31.577.935.872 (~31,6 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | 32K (segun la tabla de hardware del autor) |
| Tipos de cuantizacion | 4 bits mixta 4/6/8 bits, afin grupal g=64, calibracion OBS (Hessiano), normas/escalas/sesgos en BF16 |
| Idiomas soportados | no disponible |
| Licencia | other (heredada del modelo base; consultar terminos de NVIDIA) |
| Formato de pesos | safetensors (formato MLX), libreria `mlx` |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura Nemotron-H, identificada en las etiquetas del repositorio como `nemotron_h`. Se trata de una arquitectura hibrida que combina mecanismos de atencion con capas de estado recurrente, un diseno orientado a reducir el coste computacional y de memoria en contextos largos frente a un transformer denso convencional. El modelo cuenta con aproximadamente 31,6 mil millones de parametros totales. La model card no especifica cuantos parametros permanecen activos por token, por lo que no es posible confirmar si se trata de una variante con mezcla de expertos (MoE) o de un modelo denso.

Esta publicacion concreta no incluye entrenamiento adicional: es una cuantizacion del checkpoint BF16 `nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16` (revision `bf77c317`). El proceso de compresion aplica una cuantizacion afin mixta de 4, 6 y 8 bits con tamanos de grupo de 64, calibrada mediante el metodo OBS (Optimal Brain Surgeon) basado en la matriz de Hessiano, manteniendo normas, escalas y sesgos en BF16. El autor no detalla el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno, segun la etiqueta `conversational` del repositorio.
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base Nemotron 3 Nano; no se detallan en la model card.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el autor no declara idiomas soportados.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Mac con memoria unificada: el modelo cabe en equipos de 36 GB o mas (MacBook Pro, Mac mini, Mac Studio) con contexto de 32K, lo que permite ejecutar un modelo de ~31,6 mil millones de parametros sin GPU dedicada ni conexion a la nube.
- Prototipado y desarrollo offline: investigadores pueden iterar sobre prompts y flujos conversacionales en local usando `mlx_lm.generate`, sin coste de API ni envio de datos a terceros.
- Procesamiento de documentos largos: la ventana de 32K admite resumenes y extraccion de informacion sobre articulos, informes o transcripciones de extension media en un solo paso.
- Asistentes conversacionales privados: al ejecutarse en el dispositivo, resulta adecuado para entornos donde la confidencialidad impide usar servicios en la nube.
- Evaluacion comparativa de cuantizaciones: sirve como referencia practica para medir el impacto de la cuantizacion 4-bit frente a la variante 8-bit del mismo autor mediante las metricas KL y top-1 publicadas.
- Educacion e investigacion sobre cuantizacion: el repositorio documenta la metodologia OBS y las metricas de fidelidad, lo que lo convierte en un caso de estudio reproducible para tecnicas de compresion.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de la cuantizacion frente a la referencia BF16, no benchmarks de capacidad (MMLU, HumanEval, GSM8K). Se reproducen a continuacion:

| Variante | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit OBS | 18,87 GB | 0,029054 | 93,01 % | 0,030982 | 92,62 % |
| Xylolabs MLX 8-bit | 33,56 GB | 0,016924 | 95,45 % | 0,008020 | 96,11 % |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 18,9 GB; el autor indica que cabe en equipos Apple Silicon con 36 GB de memoria unificada o mas.
- GPU recomendadas: Apple Silicon (serie M) con memoria unificada; el autor lista MacBook Pro, Mac mini, Mac Studio y Mac Studio Ultra. No se mencionan GPUs NVIDIA o AMD.
- Cabe en consumer GPU: no aplica directamente; esta optimizado para Apple Silicon, no para GPUs dedicadas. En Mac de 36 GB ya es viable.
- Opciones de despliegue: `mlx_lm` (comando `mlx_lm.generate`); no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Nemotron-3-Nano-30B-A3B MLX 4-bit | ~31,6 B | 32K | MLX safetensors | other | Hugging Face |
| Xylolabs Nemotron-3-Nano-30B-A3B MLX 8-bit | ~31,6 B | 32K | MLX safetensors | other | Hugging Face |
| nvidia Nemotron-3-Nano-30B-A3B BF16 (base) | ~31,6 B | no disponible | safetensors BF16 | other | Hugging Face |

Las tres variantes comparten el mismo modelo base; difieren en precision y tamano. No se dispone de datos de rendimiento de capacidad para comparar con modelos de otras familias.

## Limitaciones y advertencias

- La cuantizacion 4-bit introduce degradacion medible: divergencia KL de 0,029 y coincidencia top-1 del 93,01 % frente a BF16 en WikiText-2, lo que puede traducirse en errores en tareas sensibles a la precision.
- No hay informacion sobre sesgos del modelo base ni sobre alucinacion; deben evaluarse antes de un uso en produccion.
- El autor no declara idiomas soportados; el rendimiento en castellano no esta verificado.
- La licencia es "other" y se hereda del modelo base de NVIDIA; es imprescindible revisar los terminos originales antes de cualquier uso comercial.
- El modelo esta empaquetado para MLX y Apple Silicon; no es directamente portable a otros runtimes sin conversion.
- La model card no documenta tool calling, agentes ni capacidades multimodales; no deben asumirse.
- El repositorio tiene un numero bajo de descargas (68) y cero likes en el momento de la consulta, lo que limita la validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-MLX-4bit
- Variante 8-bit del mismo autor: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-MLX-8bit
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16
- Repositorio de la herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md (referenciado en la model card): https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-MLX-4bit/blob/main/BENCHMARKS.md
