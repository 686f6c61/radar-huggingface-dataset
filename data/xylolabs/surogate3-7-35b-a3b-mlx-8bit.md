# Xylolabs/Surogate3.7-35B-A3B-MLX-8bit

## Resumen

Surogate3.7-35B-A3B-MLX-8bit es una cuantizacion en 8 bits para Apple Silicon (framework MLX) del modelo surogate/Surogate3.7-35B-A3B, publicada por Xylolabs. El modelo base emplea una arquitectura de mezcla de expertos dispersa (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, segun indica la nomenclatura "35B-A3B". El pipeline declarado es image-text-to-text, de modo que el modelo maneja entradas que combinan imagen y texto.

La ficha resulta relevante para desarrolladores que trabajen en entornos macOS y necesiten ejecutar localmente un modelo multimodal de gran tamano sin GPU dedicada. La cuantizacion emplea cuantizacion afin de 8 bits con grupo de 64 (g=64) y normas, escalas y sesgos en BF16. Frente a la referencia BF16, el autor reporta una divergencia KL media de 0,01269 y un 95,15% de acuerdo top-1 en WikiText-2, y una divergencia KL de 0,01456 y un 95,72% de acuerdo top-1 en prosa held-out.

El repositorio ocupa 36,83 GB, lo que exige al menos 64 GB de memoria unificada en equipos Apple Silicon segun la tabla de hardware del autor. El modelo se distribuye bajo licencia Apache 2.0, lo que permite uso comercial y modificaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) dispersa, tipo qwen3_5_moe segun las etiquetas del repositorio |
| Parametros totales | 35.000 millones (35B, segun la nomenclatura; recuento no verificado) |
| Parametros activos | 3.000 millones aproximadamente (A3B, segun la nomenclatura) |
| Longitud de contexto | 32K tokens, segun la tabla de hardware del autor |
| Tipos de cuantizacion | 8 bits afin con grupo de 64 (g=64) y normas, escalas y sesgos en BF16; existe tambien una version MLX de 4 bits (OBS) |
| Idiomas soportados | no disponible (no declarados en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX |
| Tamano del repositorio | 36,83 GB |
| Modalidad de entrada | Imagen y texto (pipeline image-text-to-text) |
| Libreria | mlx (mlx-lm) |
| Modelo base | surogate/Surogate3.7-35B-A3B (revision 29246e71) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos del tipo qwen3_5_moe, segun las etiquetas publicadas en el repositorio. La nomenclatura 35B-A3B indica 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, lo que permite mantener un coste de inferencia reducido respecto a un transformer denso del mismo tamano. El pipeline image-text-to-text confirma la capacidad de procesar imagenes y texto conjuntamente.

No hay informacion publicada sobre los datos de entrenamiento del modelo base: no se indica el numero de tokens, la composicion del corpus, ni si se aplico RLHF, DPO o alguna otra fase de alineamiento. La cuantizacion realizada por Xylolabs es de 8 bits afin con grupo de 64, manteniendo normas, escalas y sesgos en BF16. El autor reporta las metricas de fidelidad frente a la referencia BF16 en WikiText-2 (divergencia KL media de 0,01269 y 95,15% de acuerdo top-1) y en prosa held-out (divergencia KL de 0,01456 y 95,72% de acuerdo top-1). El repositorio tambien incluye las curvas de accuracy-mean-kl y accuracy-top1, ademas de un archivo BENCHMARKS.md con los rivales comparados.

## Capacidades

- Generacion de texto conversacional multirrol.
- Comprension de imagenes y texto combinados (pipeline image-text-to-text).
- Razonamiento con ventana de contexto de 32K tokens.
- Compatible con el ecosistema mlx-lm, incluida la generacion por linea de comandos.
- La model card sugiere integracion con agentes de programacion, aunque no detalla soporte especifico de tool calling.
- Soporte de cuantizacion alternativa en 4 bits mediante el repositorio Xylolabs/Surogate3.7-35B-A3B-MLX-4bit.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente conversacional local en macOS: el modelo puede ejecutarse con mlx-lm en MacBook Pro o Mac Studio con 64 GB de memoria unificada, gestionando conversaciones multi-turno con una ventana de contexto de 32K tokens sin depender de la nube.
- Analisis de imagenes con preguntas en lenguaje natural: gracias al pipeline image-text-to-text, se puede usar para describir imagenes, extraer informacion de capturas o documentar graficos dentro de aplicaciones de escritorio.
- Prototipado de agentes en Apple Silicon: la model card proporciona una instruccion para que un agente de programacion ejecute el modelo con mlx-lm, lo que facilita su integracion en flujos de desarrollo locales.
- Investigacion sobre cuantizacion de MoE: el repositorio incluye metricas de divergencia KL y acuerdo top-1 frente a la referencia BF16, utiles para evaluar el compromiso entre precision y tamano en arquitecturas MoE.
- Despliegue privado en entornos sin conexion: al ejecutarse localmente en memoria unificada, es adecuado para escenarios con requisitos de privacidad donde los datos no pueden salir del equipo.
- Evaluacion comparativa de variantes cuantizadas: la disponibilidad de versiones de 8 bits (36,83 GB) y 4 bits (21,39 GB) permite seleccionar el equilibrio entre calidad y huella de memoria segun el hardware disponible.
- Generacion de codigo en tareas conversacionales: al heredar las capacidades del modelo base tipo qwen3_5_moe, puede utilizarse como asistente de programacion en el terminal via mlx_lm.generate.

## Benchmarks y rendimiento

Las unicas metricas publicadas en la informacion disponible son las de fidelidad de la cuantizacion frente a la referencia BF16:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit (afin g=64, BF16 en normas/escalas/sesgos) | 36,83 GB | 0,01269 | 95,15% | 0,01456 | 95,72% |
| Xylolabs MLX 4-bit (OBS) | 21,39 GB | 0,02667 | 93,07% | 0,04180 | 92,94% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Memoria unificada: el autor indica que la version de 8 bits cabe en MacBook Pro y Mac Studio con 64 GB, Mac Studio con 128 GB y Mac Studio Ultra con 256 GB.
- Contexto maximo con estas configuraciones: 32K tokens, segun la tabla de hardware del autor.
- GPU recomendadas: exclusivamente Apple Silicon (MLX); no se ofrece soporte para GPU NVIDIA en este repositorio.
- Opcion alternativa: la version MLX 4-bit ocupa 21,39 GB, por lo que reduce el requisito de memoria unificada frente a los 36,83 GB de la version de 8 bits.
- Despliegue: mlx-lm (instalacion con pip install -U mlx-lm y ejecucion con mlx_lm.generate). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Surogate3.7-35B-A3B-MLX-8bit | 35B totales, ~3B activos (nomenclatura) | 32K | 8 bits MLX | Apache 2.0 | Hugging Face, 310 descargas |
| Xylolabs/Surogate3.7-35B-A3B-MLX-4bit | 35B totales, ~3B activos (nomenclatura) | no disponible | 4 bits MLX (OBS) | Apache 2.0 | Hugging Face, 21,39 GB |
| surogate/Surogate3.7-35B-A3B (base) | 35B totales, ~3B activos (nomenclatura) | no disponible | BF16 | no disponible | Hugging Face |

No se dispone de datos de rendimiento en tareas que permitan comparar con modelos de terceros de la misma categoria.

## Limitaciones y advertencias

- La cuantizacion de 8 bits introduce una divergencia frente a la referencia BF16: 0,01269 de KL media y 95,15% de acuerdo top-1 en WikiText-2, lo que implica aproximadamente un 5% de tokens con prediccion distinta en ese conjunto.
- No se han publicado datos sobre sesgos, idiomas soportados ni evaluaciones de seguridad.
- Riesgo de alucinacion: no hay informacion especifica; se aplican las precauciones habituales de modelos generativos.
- La ventana de contexto de 32K es menor que la de algunos modelos contemporaneos de contexto extendido.
- La cuantizacion esta ligada al formato MLX, por lo que el modelo solo es ejecutable en Apple Silicon; no es portable a CUDA sin reconversion.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion.
- Para produccion, verificar el comportamiento del modelo en el dominio concreto antes de desplegar, dado que no existen benchmarks de tareas publicados.
- Los datos de parametros derivados de la nomenclatura (35B-A3B) no estan verificados por el autor del repositorio de cuantizacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Surogate3.7-35B-A3B-MLX-8bit
- Repositorio de la variante 4 bits: https://huggingface.co/Xylolabs/Surogate3.7-35B-A3B-MLX-4bit
- Modelo base: https://huggingface.co/surogate/Surogate3.7-35B-A3B
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/surogate3.7-35b-a3b-mlx-8bit/
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
