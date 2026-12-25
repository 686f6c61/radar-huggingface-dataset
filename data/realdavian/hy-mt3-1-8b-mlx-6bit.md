# realDavian/Hy-MT3-1.8B-mlx-6bit

## Resumen

Hy-MT3-1.8B-mlx-6bit es una conversion comunitaria, no oficial, del modelo de traduccion Hy-MT3-1.8B de Tencent al formato MLX de Apple Silicon, cuantizada a 6 bits. La publica el usuario realDavian en Hugging Face y su proposito es ejecutar un modelo de traduccion de 1.800 millones de parametros en equipos con chip de Apple, reduciendo el peso del repositorio de 3,6 GB a 1,5 GB. No se ha reentrenado ningun parametro: la conversion parte de la revision `3e6f986e50bc409f31168973183bf653b236174d` del modelo original y solo transforma pesos, configuracion y tokenizador.

Es relevante porque permite inferencia local de traduccion en macOS con el runtime MLX, sin GPU dedicada y con una huella de memoria muy contenida. Al tratarse de una cuantizacion de un modelo base de terceros, las capacidades, los idiomas y los limites reales son los del modelo de Tencent; esta ficha solo puede describir con precision lo que documenta la tarjeta de la conversion, y deja como no disponibles los datos que no se han publicado (idiomas, contexto, resultados de benchmarks).

El modelo emplea la arquitectura etiquetada como `hunyuan_v1_dense`, es decir, un transformer denso sin mezcla de expertos, con licencia Apache 2.0 heredada del original. El repositorio tiene un tamano de 1,5 GB, 0 descargas y 0 me gusta en el momento de la consulta, y se creo el 25 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `hunyuan_v1_dense` (transformer denso) |
| Parametros totales | 1,8 B (segun el nombre del modelo; recuento sin verificar) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits, cuantizacion afin con group size 64 (formato MLX) |
| Idiomas soportados | no disponible (remite a la tarjeta del modelo original) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX |
| Libreria | mlx |
| Tarea (pipeline) | translation |
| Modelo base | tencent/Hy-MT3-1.8B (relacion: quantized) |
| Revision convertida | 3e6f986e50bc409f31168973183bf653b236174d |
| Tamano del repositorio | 1,5 GB (frente a 3,6 GB del original) |

## Arquitectura y entrenamiento

La arquitectura declarada en los metadatos es `hunyuan_v1_dense`, un transformer denso de la familia Hunyuan de Tencent, con aproximadamente 1.800 millones de parametros. Al ser un modelo denso, todos los parametros participan en cada paso de inferencia, lo que simplifica el despliegue y el calculo de requisitos de memoria frente a alternativas MoE.

No hubo entrenamiento en esta publicacion: la tarjeta indica explicitamente que los pesos se convirtieron al formato MLX y se cuantizaron a 6 bits con cuantizacion afin y tamano de grupo 64, que la configuracion se amplio para reflejarlo y que los ficheros del tokenizador se regeneraron durante la conversion. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO ni sobre innovaciones tecnicas del modelo original, ya que la tarjeta remite a la del modelo de Tencent para esos detalles.

## Capacidades

- Traduccion automatica: es la tarea declarada del pipeline (`translation`).
- Generacion de texto en la medida en que el modelo base la soporte, segun la tarjeta del modelo original (no detallado aqui).
- Ejecucion en Apple Silicon mediante MLX, con pesos ya convertidos y cuantizados a 6 bits.
- Soporte de tool calling o function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles (la tarjeta remite a la documentacion del modelo original).
- Capacidades de vision o audio: no disponible.

## Casos de uso

- Traduccion local en macOS: ejecutar el modelo con MLX en un Mac con chip de Apple para traducir textos de forma offline, sin enviar contenido a servicios en la nube. La cuantizacion a 6 bits reduce el peso a 1,5 GB, lo que hace viable mantenerlo cargado en memoria en equipos de consumo.
- Traduccion de documentacion tecnica en un flujo de desarrollo: integrar el modelo en scripts o herramientas locales que traduzcan ficheros Markdown, cadenas de recursos o comentarios antes de un commit, aprovechando que el runtime MLX ofrece una API en Python para inferencia local.
- Prototipado rapido de funciones de traduccion: servir el modelo en una aplicacion de escritorio o en un servicio HTTP local para validar la calidad de traduccion de un dominio concreto antes de decidir un despliegue en produccion con el modelo original de mayor precision.
- Traduccion en entornos con restricciones de privacidad: procesar contratos, notas internas o correos que no pueden salir de la organizacion, usando un modelo con licencia Apache 2.0 que puede ejecutarse completamente en local.
- Evaluacion comparativa de cuantizaciones: usar esta variante de 6 bits como referencia frente al modelo original en bfloat16 o frente a otras cuantizaciones para medir la perdida de calidad en BLEU, COMET o chrF en el idioma y dominio objetivo.
- Educacion e investigacion sobre cuantizacion: analizar el impacto de la cuantizacion afin con group size 64 en un modelo de traduccion denso de 1,8 B, reutilizando la configuracion y el tokenizador incluidos en el repositorio.
- Traduccion por lotes de catalogos o fichas de producto: ejecutar inferencia por lotes en un Mac de sobremesa con memoria unificada para procesar volumenes moderados de texto sin coste por token.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta de la conversion no incluye metricas de calidad de traduccion ni comparaciones con el modelo original en otra precision; cualquier evaluacion de BLEU, COMET, chrF o MMLU deberia obtenerse ejecutando el modelo y consultando la tarjeta de `tencent/Hy-MT3-1.8B`.

## Requisitos de hardware

- Memoria: el repositorio ocupa 1,5 GB en disco para los pesos cuantizados a 6 bits. La tarjeta no publica una cifra de VRAM ni de memoria unificada necesaria en tiempo de ejecucion, por lo que no disponible como dato verificado.
- Plataforma: el formato MLX esta pensado para Apple Silicon (serie M de Apple). No es un formato portable a CUDA sin una nueva conversion.
- GPU recomendadas: las GPU de Apple integradas en los chips de la serie M; no aplica para A100, H100 ni RTX 4090 con este formato.
- Cabida en GPU de consumo: si, en equipos Apple Silicon con memoria unificada suficiente para los 1,5 GB de pesos mas el overhead del runtime y las activaciones; la cifra exacta no esta publicada.
- Opciones de despliegue: MLX (libreria `mlx` de Apple), con los ficheros de modelo y tokenizador incluidos en el repositorio. No se distribuye en GGUF, por lo que llama.cpp u Ollama requeririan una conversion adicional.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| realDavian/Hy-MT3-1.8B-mlx-6bit | 1,8 B (sin verificar) | no disponible | MLX safetensors, 6 bits | Apache 2.0 | Conversion comunitaria para Apple Silicon, 1,5 GB |
| tencent/Hy-MT3-1.8B | 1,8 B (sin verificar) | no disponible | safetensors de origen | Apache 2.0 | Modelo original de Tencent, 3,6 GB, sin cuantizar para MLX |
| Otras alternativas de traduccion local | no disponible | no disponible | no disponible | no disponible | No se ha proporcionado informacion de modelos comparables |

## Limitaciones y advertencias

- Es una conversion no oficial de Tencent: la tarjeta indica explicitamente que no es una publicacion oficial del autor del modelo original.
- La cuantizacion a 6 bits puede introducir perdida de calidad respecto al modelo en su precision original; no se publican metricas que cuantifiquen esa degradacion.
- Solo se han modificado pesos, configuracion y tokenizador; no hay reentrenamiento ni ajuste, por lo que los sesgos y errores del modelo base se heredan integramente.
- Riesgo de alucinacion en traduccion: no se documenta en la informacion disponible; debe evaluarse en el dominio de uso concreto.
- Idiomas soportados, longitud de contexto y limites de la ventana no estan publicados en esta tarjeta; se remite a la del modelo original.
- Licencia Apache 2.0, con copyright de Tencent (2026): permite uso comercial y modificacion siempre que se mantenga el aviso de licencia y se documenten los cambios, tal como hace la propia tarjeta.
- Formato exclusivo para MLX: no es directamente utilizable en CUDA, rostros de servidores con GPU NVIDIA ni en stacks de inferencia como vLLM o TGI sin una nueva conversion.
- Repositorio sin adopcion publicada (0 descargas y 0 me gusta en el momento de la consulta): no hay evidencia externa de uso en produccion ni de validacion independiente.
- El recuento de parametros del modelo no esta verificado; el tamano de 1,8 B procede del nombre y de los metadatos del modelo base.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/realDavian/Hy-MT3-1.8B-mlx-6bit
- Modelo base: https://huggingface.co/tencent/Hy-MT3-1.8B
- MLX: https://github.com/ml-explore/mlx
- Revision convertida del modelo base: `3e6f986e50bc409f31168973183bf653b236174d`
