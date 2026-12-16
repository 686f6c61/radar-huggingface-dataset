# radiofreefuture/Qwen3.5-9B-heretic-v2-oQ5e

## Resumen

Qwen3.5-9B-heretic-v2-oQ5e es una cuantizacion mixta en formato MLX del modelo Qwen3.5-9B, una variante "heretic" (presumiblemente con ajustes de alineacion o desbloqueo de capacidades) del modelo Qwen3.5 de 9B parametros desarrollado por Alibaba Qwen. El checkpoint ha sido publicado por el usuario radiofreefuture y esta empaquetado especificamente para su ejecucion en Apple Silicon mediante la libreria MLX, con una cuantizacion de precision mixta realizada con oMLX v0.8.6rc2.

El modelo contiene 8.954B de pesos logicos almacenados en 5.942 GiB, con un promedio efectivo de 5.700 bits por peso. La mayor parte de los tensores (80.564%) usa cuantizacion afina de 5 bits con grupo 64, mientras que un 19.183% se mantiene en 6 bits y una fraccion minima en 8 bits o BF16. Esta distribucion busca preservar la calidad de las capas mas sensibles mientras reduce el tamano total del checkpoint a 6.4 GB.

Su relevancia radica en que permite ejecutar un modelo de casi 9B parametros en equipos Apple con memoria unificada moderada, manteniendo una precision superior a una cuantizacion uniforme de 4 bits. No obstante, la informacion publicada es muy limitada: no se documentan licencia, idiomas, benchmarks ni detalles del proceso de entrenamiento o del ajuste "heretic".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5; detalles no disponibles) |
| Parametros totales | 8.954B (pesos logicos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: affine 5-bit (grupo 64), affine 6-bit (grupo 64), affine 8-bit (grupo 64), BF16; promedio 5.700 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

La model card no proporciona informacion sobre la arquitectura interna, el numero de capas, la dimension del modelo, el mecanismo de atencion ni si emplea tecnicas como atencion lineal o mezcla de expertos. Por el nombre y el tamano (8.954B parametros logicos), se trata presumiblemente de un transformer denso de la familia Qwen3.5, pero no hay datos oficiales en la informacion disponible que lo confirmen.

Tampoco se documentan los datos de entrenamiento, el numero de tokens, la composicion del dataset ni si hubo fases de RLHF, DPO u otro ajuste por preferencias. El sufijo "heretic" sugiere que el modelo base ha sido modificado para reducir rechazos o restricciones de alineacion, pero no se especifica la metodologia. La unica innovacion tecnica documentada es la cuantizacion mixta con oMLX v0.8.6rc2, que asigna precisiones distintas segun la sensibilidad de cada tensor.

## Capacidades

- Generacion de texto autoregresiva en el formato propio de la familia Qwen3.5.
- Razonamiento y generacion de codigo: capacidades esperables en un modelo Qwen3.5 de 9B, aunque no verificadas en la informacion disponible.
- Soporte de tool calling y function calling: no disponible en la documentacion.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.
- Ejecucion nativa en Apple Silicon mediante MLX.

## Casos de uso

- Inferencia local en Mac con memoria unificada: el checkpoint de 5.942 GiB permite cargar el modelo en equipos Apple con 16 GB o mas de RAM unificada, usando MLX como runtime nativo.
- Prototipado de asistentes conversacionales en local: util para desarrolladores que quieren evaluar el comportamiento de un Qwen3.5 de 9B sin depender de APIs externas ni de GPUs dedicadas.
- Generacion de codigo en entornos de desarrollo sobre macOS: al ejecutarse con MLX, puede integrarse en herramientas locales de autocompletado o revision de codigo.
- Investigacion sobre alineacion y comportamiento: la variante "heretic" es relevante para estudiar como cambia el comportamiento del modelo al modificar su ajuste de seguridad, siempre que se respete la licencia del modelo base.
- Evaluacion comparativa de cuantizaciones: el checkpoint sirve para medir la perdida de calidad de una cuantizacion mixta de 5.700 bits frente al modelo original en BF16.
- Despliegue de bajo coste en estaciones de trabajo Apple: para tareas de resumen, clasificacion o generacion de texto donde no se requiere maxima precision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 6 GB solo para los pesos; con overhead de contexto y KV cache, se recomienda un minimo de 8-12 GB de memoria unificada.
- GPU recomendadas: equipos Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con memoria unificada suficiente. No es un formato pensado para GPUs NVIDIA.
- Cabe en consumer GPU: si, en Apple Silicon con 16 GB o mas de memoria unificada; no aplica a GPUs NVIDIA por el formato MLX.
- Opciones de despliegue: MLX (libreria nativa), oMLX; no es compatible directamente con vLLM, llama.cpp, Ollama ni TGI sin conversion previa.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-heretic-v2-oQ5e | 8.954B | no disponible | MLX safetensors | no disponible | Hugging Face (0 descargas) |
| Qwen3.5-9B (base) | ~9B | no disponible | safetensors | no disponible | presumiblemente en Hugging Face |
| Qwen3-8B | ~8B | 32K-128K segun variante | safetensors, GGUF | Apache 2.0 en versiones abiertas | Hugging Face |
| Llama 3.1 8B | 8.03B | 128K | safetensors, GGUF | Llama 3.1 Community License | Hugging Face |

La comparativa con el modelo base Qwen3.5-9B y con Qwen3-8B es aproximada, ya que no se dispone de datos verificados de contexto, licencia ni benchmarks para esta variante concreta.

## Limitaciones y advertencias

- La licencia no esta especificada en la informacion disponible; antes de un uso comercial es imprescindible verificar la licencia del modelo base Qwen3.5-9B.
- El sufijo "heretic" indica una modificacion del ajuste de alineacion; el modelo puede producir contenido que el modelo original rechazaria, con implicaciones legales y de seguridad.
- No hay benchmarks publicados que permitan estimar la perdida de calidad frente al modelo en BF16.
- El formato MLX limita su despliegue a entornos Apple Silicon; no es directamente compatible con ecosistemas CUDA.
- La cuantizacion mixta de 5.700 bits introduce error numerico acumulado, especialmente en tareas de razonamiento largo o generacion de codigo preciso.
- No se documentan idiomas soportados ni longitud de contexto; el comportamiento multilingue y en contextos largos es desconocido.
- El repositorio tiene 0 descargas y 0 likes, lo que indica que no ha sido validado por la comunidad.
- Riesgo de alucinacion inherente a modelos de 9B, agravado por la cuantizacion.

## Enlaces

- Hugging Face: https://huggingface.co/radiofreefuture/Qwen3.5-9B-heretic-v2-oQ5e
- Repositorio oMLX: https://github.com/jundot/omlx
