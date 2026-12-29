# ziemkowski/gemma-4-26B-A4B-it-oQ6e

## Resumen

`ziemkowski/gemma-4-26B-A4B-it-oQ6e` es una cuantizacion en precision mixta del modelo Gemma 4 de Google, en su variante instructiva de 26B de parametros con 4B activos (nomenclatura A4B, propia de una arquitectura de mezcla de expertos). La cuantizacion la ha realizado el usuario ziemkowski con oQ (oMLX v0.8.9), una herramienta de cuantizacion de precision mixta orientada al framework MLX de Apple, y se publica en formato MLX safetensors para ejecucion en hardware Apple Silicon.

El checkpoint resultante almacena 25.806B de pesos logicos en 20.554 GiB, con una media efectiva de 6.842 bits por peso: un 91,36 % de los pesos en 6 bits afines con grupo de 64, un 6,39 % en 8 bits y un 2,25 % en BF16 sin cuantizar. La distribucion incluye 0,570B de parametros de vision (1,061 GiB), lo que indica que el modelo base es multimodal.

Su relevancia es acotada pero practica: no es un lanzamiento oficial, no tiene descargas ni likes registrados en el momento de la consulta y su licencia no esta declarada en la ficha de Hugging Face, por lo que debe tratarse como un artefacto de cuantizacion de terceros cuya idoneidad para produccion depende de verificar la licencia del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (inferida de la nomenclatura A4B y de los parametros activos); detalles de capas y atencion no disponibles |
| Parametros totales | 25,806B en el checkpoint cuantizado (25,236B en el modelo de lenguaje y 0,570B en vision); el recuento no esta verificado |
| Parametros activos | 4B, segun la nomenclatura "A4B" del nombre del repositorio; no verificado |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits afines con grupo de 64 (91,360 %), 8 bits afines con grupo de 64 (6,389 %) y BF16 (2,252 %); media efectiva de 6,842 bits/peso |
| Idiomas soportados | no disponibles |
| Licencia | no disponible (la ficha de Hugging Face no declara licencia) |
| Formato de pesos | safetensors en formato MLX (libreria `mlx`), con almacenamiento por grupos afines |

## Arquitectura y entrenamiento

El checkpoint es una transformacion post-entrenamiento del modelo base, no un entrenamiento nuevo. La cuantizacion se hizo con oQ en oMLX v0.8.9, que aplica precision mixta: la mayor parte de las matrices se guardan en 6 bits con grupo afín de 64, un subconjunto reducido (1,649B de pesos logicos) se conserva en 8 bits y 0,581B permanecen en BF16 sin cuantizar, presumiblemente capas sensibles a la precision. El almacenamiento total es de 20,554 GiB frente a 22.070 GB del repositorio completo.

Del modelo Gemma 4 original no se dispone en la informacion proporcionada de datos sobre composicion del dataset de entrenamiento, numero de tokens, uso de RLHF o DPO, mecanismos de atencion ni innovaciones tecnicas. La nomenclatura "it" indica variante ajustada por instrucciones, y la presencia de un componente de vision de 0,570B confirma capacidad multimodal, pero no hay detalle sobre el encoder visual ni sobre el preprocesado de imagenes.

## Capacidades

- Generacion de texto e instrucciones en la variante "it" del modelo base.
- Procesamiento de vision: el checkpoint conserva 0,570B de parametros de vision en BF16 y 8 bits, por lo que el modelo es multimodal imagen-texto.
- Razonamiento en modo "thinking": no confirmado en la informacion disponible.
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Cuantizacion mixta optimizada para ejecucion en MLX sobre Apple Silicon.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el formato MLX y el almacenamiento de 20,554 GiB permiten cargar el modelo en equipos con memoria unificada de 32 GB o superior, usando `mlx-lm` u `mlx-vlm` sin conversion adicional.
- Prototipado de aplicaciones multimodales en local: al conservar el modulo de vision, sirve para probar pipelines de descripcion de imagenes, extraccion de informacion de capturas o documentos escaneados antes de migrar a un modelo mayor.
- Evaluacion comparativa de cuantizacion: el checkpoint publica la distribucion exacta de bits por componente, lo que permite medir la perdida de calidad frente al Gemma 4 de 26B en BF16 con un metodo reproducible.
- Escenarios con requisitos de privacidad: la ejecucion local en MLX evita enviar datos a APIs externas, adecuado para prototipos sobre documentos internos siempre que se verifique la licencia del modelo base.
- Aplicaciones de asistencia conversacional de un solo usuario en escritorio: la relacion entre 25,8B de parametros totales y 4B activos reduce el coste por token frente a un modelo denso del mismo tamano, lo que favorece la respuesta interactiva en local.
- Banco de pruebas para desarrolladores de herramientas MLX: util para validar versiones de oMLX, comparar el rendimiento de oQ frente a otras cuantizaciones y medir latencia y consumo de memoria en hardware Apple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo documenta la distribucion de bits y el almacenamiento; no hay datos de MMLU, HumanEval, GSM8K ni de evaluaciones multimodales, ni comparaciones frente al modelo sin cuantizar.

## Requisitos de hardware

- VRAM/memoria unificada: el checkpoint ocupa 20,554 GiB en disco (22,070 GB), por lo que la inferencia necesita al menos esa cantidad mas la KV cache y buffers intermedios; en la practica, se recomienda un minimo de 32 GB de memoria unificada.
- GPU compatibles: el formato MLX esta pensado para Apple Silicon (series M1 a M4). No es cargable directamente en CUDA sin reconvertir los pesos, y en GPU NVIDIA no hay datos de soporte.
- GPU de consumo: no cabe en GPUs de consumo con 24 GB de VRAM en su formato actual; seria necesario reconvertir a otro formato y cuantizar de nuevo.
- Opciones de despliegue: `mlx-lm` (texto) y `mlx-vlm` (multimodal) son las vias naturales. vLLM, llama.cpp, Ollama y TGI no consumen pesos MLX sin conversion previa; no hay informacion sobre recetas de conversion publicadas para este checkpoint.
- Latencia y throughput: no disponibles. El modelo declara 4B de parametros activos, lo que en teoria reduce el coste por token frente a un denso de 25,8B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Formato | Licencia | Notas |
|---|---|---|---|---|---|---|
| ziemkowski/gemma-4-26B-A4B-it-oQ6e | 25,806B totales / 4B activos (no verificado) | no disponible | Mixta 6/8/BF16, 6,842 bits/peso | MLX safetensors | no disponible | Cuantizacion de terceros, 0 descargas |
| Gemma 4 26B A4B it (original, presumiblemente BF16) | 25,806B totales / 4B activos | no disponible | Ninguna | Safetensors | no disponible en la informacion | Modelo base del que deriva el checkpoint |
| Otras cuantizaciones GGUF de Gemma 4 26B | 25,806B totales / 4B activos | no disponible | No disponible | GGUF | no disponible en la informacion | No confirmado en la informacion proporcionada |

No se dispone de datos de rendimiento ni de especificaciones del modelo base en la informacion suministrada, por lo que la comparativa con alternativas de la misma categoria (por ejemplo, otros modelos MoE de ~25B) no puede concretarse.

## Limitaciones y advertencias

- Licencia no declarada: la ficha de Hugging Face no indica licencia, por lo que no es posible confirmar las condiciones de uso comercial. La licencia del modelo Gemma original debe verificarse antes de cualquier despliegue.
- Artefacto de terceros: no es una publicacion oficial de Google ni de otro laboratorio; la cuantizacion la ha realizado un usuario individual con oQ v0.8.9, sin evaluacion de calidad publicada.
- Sin datos de degradacion: no hay benchmarks que cuantifiquen la perdida de precision en razonamiento, codigo o vision tras la cuantizacion a 6 bits.
- Riesgo de alucinacion: inherente a los modelos generativos; no se documentan tasas de hecho incorrecto ni mecanismos de mitigacion.
- Cobertura idiomatica desconocida: no se declaran idiomas soportados, lo que impide garantizar un buen rendimiento en castellano.
- Restriccion de plataforma: los pesos en formato MLX no se ejecutan en CUDA ni en CPU convencional sin conversion, lo que limita el despliegue en entornos de servidor.
- Contexto desconocido: sin longitud de contexto declarada no se pueden planificar tareas de documentos largos ni conversaciones multi-turno extensas.
- Repositorio sin traccion: 0 descargas y 0 likes en la fecha de consulta; no hay evidencia de uso en produccion ni de reportes de la comunidad.
- Recuento de parametros sin verificar: la propia ficha advierte de que el alcance del recuento no esta verificado, de modo que las cifras de 25,806B y 4B activos deben tomarse como aproximadas.

## Enlaces

- Hugging Face: https://huggingface.co/ziemkowski/gemma-4-26B-A4B-it-oQ6e
- Herramienta de cuantizacion oQ (oMLX): https://github.com/jundot/omlx
