# Xylolabs/Qwen3-4B-Instruct-2507-MLX-4bit

## Resumen

Qwen3-4B-Instruct-2507-MLX-4bit es una cuantizacion en 4 bits del modelo Qwen3-4B-Instruct-2507 de Alibaba Qwen, publicada por Xylolabs y empaquetada en formato MLX para su ejecucion en hardware Apple Silicon. El modelo base es un transformer denso de 4.022 millones de parametros (unos 4.000 millones), orientado a generacion de texto conversacional e instrucciones, con licencia Apache 2.0. Esta version cuantizada reduce el peso de los pesos de 8,04 GB en BF16 a 2,32 GB, lo que permite ejecutarlo en Macs con memoria unificada modesta.

La relevancia de esta ficha no esta en el modelo base, sino en el trabajo de cuantizacion: Xylolabs aplica una tecnica de cuantizacion post-entrenamiento con Hessian completo en dos pasadas (OBS) y reajuste de escalas y sesgos, que segun la model card reduce la divergencia KL entre un 26,0 % y un 49,8 % frente a su version RTN anterior, manteniendo el mismo tamano de 2,32 GB. En las tres particiones de evaluacion (WikiText-2, chat y texto reservado) supera a las alternativas de 4 bits de mlx-community y lmstudio-community.

El modelo esta pensado para desarrolladores que quieren ejecutar inferencia local en Mac sin depender de GPU dedicadas ni de servicios en la nube. Al estar basado en Qwen3-4B-Instruct-2507, hereda las capacidades del modelo original (generacion, razonamiento, codigo, soporte multilingue), aunque la cuantizacion a 4 bits introduce una perdida medible de precision que conviene tener en cuenta en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | 4 bits (MLX); el modelo base admite BF16 |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |
| Tamano del repositorio | 2,3 GB |
| Libreria | mlx-lm (version recomendada 0.32.2) |
| Modelo base | Qwen/Qwen3-4B-Instruct-2507 |
| Relacion con el base | quantized |

## Arquitectura y entrenamiento

El modelo base Qwen3-4B-Instruct-2507 es un transformer denso de aproximadamente 4.000 millones de parametros desarrollado por Alibaba Qwen. La informacion proporcionada no detalla la composicion del dataset de entrenamiento, el numero de tokens ni si se aplicaron tecnicas de RLHF o DPO en el modelo original; esos datos deben consultarse en la model card de Qwen/Qwen3-4B-Instruct-2507. La variante aqui descrita no reentrena el modelo: parte de los pesos BF16 de referencia y los cuantiza.

La innovacion tecnica de esta publicacion reside en el proceso de cuantizacion. Xylolabs aplica una cuantizacion post-entrenamiento con optimizacion basada en la matriz Hessiana completa en dos pasadas (OBS, Optimal Brain Surgeon) y un reajuste posterior de escalas y sesgos. Segun la model card, esta actualizacion del 1 de diciembre de 2026 mantiene el tamano en 2,32 GB y reduce la divergencia KL de 0,112426 a 0,061853 en WikiText-2, de 0,103188 a 0,051801 en chat y de 0,074735 a 0,055271 en texto reservado, superando en las tres particiones a la cuantizacion 4-bit-DWQ de mlx-community. La evaluacion se realizo sobre WikiText-2, datos de chat y texto reservado, con particiones de 40/20/20 fragmentos de 512 tokens.

## Capacidades

- Generacion de texto conversacional en formato instruccion, heredada del modelo base Qwen3-4B-Instruct-2507.
- Razonamiento y resolucion de tareas de varios pasos, segun las capacidades del modelo original.
- Generacion de codigo y matematicas, sujeto a la perdida de precision de la cuantizacion a 4 bits.
- Soporte multilingue: la informacion disponible no detalla los idiomas concretos; debe consultarse la model card del modelo base.
- Ejecucion local en hardware Apple Silicon mediante mlx-lm.
- No se dispone de informacion sobre soporte de tool calling, function calling, agentes, vision, audio ni modo thinking en la informacion proporcionada; estas capacidades dependen del modelo base y deben verificarse en su model card.

## Casos de uso

- Inferencia local en Mac para prototipado rapido: con 2,32 GB de pesos, el modelo cabe en Macs con 8 GB de memoria unificada, lo que permite probar flujos conversacionales sin GPU dedicada ni conexion a la nube.
- Asistentes de escritorio integrados en aplicaciones macOS: al ejecutarse con mlx-lm sobre MLX, se puede incorporar generacion de texto en herramientas nativas de Apple sin enviar datos a terceros.
- Generacion de codigo en entornos de desarrollo locales: util para autocompletado o explicacion de fragmentos en editores, aceptando la perdida de precision de la cuantizacion 4 bits frente a BF16.
- Procesamiento por lotes de texto en local: clasificacion, resumen o reescritura de documentos en un portatil Apple, con throughput limitado por el ancho de banda de memoria del chip.
- Educacion y experimentacion: punto de entrada de bajo coste para estudiar tecnicas de cuantizacion y comparar la calidad KL/top-1 frente a otras variantes publicadas.
- Evaluacion de la tecnica OBS de Xylolabs: investigadores pueden reproducir las metricas de la model card y comparar con las alternativas de mlx-community y lmstudio-community en las mismas particiones.
- Chatbot de soporte en prototipos offline: conversaciones multi-turno en entornos sin conectividad, siempre que la longitud de contexto del modelo base sea suficiente para el caso.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de cuantizacion (divergencia KL y acuerdo top-1) frente a los pesos BF16 de referencia, no benchmarks de tareas como MMLU o HumanEval.

| Variante | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Reservado KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| MLX 4-bit (este modelo) | 2,32 GB | 0,061853 | 87,95 % | 0,051801 | 88,94 % | 0,055271 | 88,92 % |
| MLX 8-bit | 4,27 GB | 0,000614 | 98,63 % | 0,000708 | 98,69 % | 0,000567 | 98,96 % |
| lmstudio-community 8-bit | 4,27 GB | 0,001292 | 97,74 % | 0,001812 | 98,06 % | 0,001477 | 97,88 % |
| mlx-community 8-bit | 4,27 GB | 0,001312 | 97,62 % | 0,001657 | 97,82 % | 0,001467 | 98,00 % |
| lmstudio-community 4-bit | 2,26 GB | 0,112474 | 84,35 % | 0,137548 | 84,61 % | 0,115182 | 84,26 % |
| mlx-community 4-bit | 2,26 GB | 0,108920 | 84,54 % | 0,137308 | 84,63 % | 0,115371 | 83,84 % |
| mlx-community 4-bit-DWQ | 2,26 GB | 0,065351 | 89,15 % | 0,094990 | 87,47 % | 0,079780 | 86,80 % |
| BF16 (referencia) | 8,04 GB | — | — | — | — | — | — |

Lectura de los datos: frente a mlx-community 4-bit-DWQ, este modelo obtiene mejor KL en las tres particiones (0,061853 frente a 0,065351 en WikiText-2; 0,051801 frente a 0,094990 en chat; 0,055271 frente a 0,079780 en reservado), con un top-1 ligeramente inferior en WikiText-2 (87,95 % frente a 89,15 %) y superior en chat y reservado. Frente a las variantes 4-bit de mlx-community y lmstudio-community, la mejora en KL es aproximadamente del 43 % al 62 % segun la particion. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 2,32 GB para los pesos en 4 bits, mas overhead de activaciones y cache KV; en la practica, un Mac con 8 GB de memoria unificada es el minimo razonable.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX. No esta pensado para GPU NVIDIA ni CUDA.
- GPU dedicadas (A100, H100, RTX 4090): no aplica; el formato MLX no se ejecuta de forma nativa en CUDA.
- Cabe en GPU de consumo: si, en cualquier Mac con memoria unificada de 8 GB o superior.
- Opciones de despliegue: mlx-lm 0.32.2 (recomendado por el autor) mediante `mlx_lm.generate`; el ecosistema MLX incluye utilidades de servidor compatibles con la API de OpenAI, aunque la model card solo documenta la CLI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-Instruct-2507-MLX-4bit | 4.022 M | no disponible | 4 bits MLX | Apache 2.0 | safetensors MLX | Hugging Face, 237 descargas |
| mlx-community Qwen3-4B-Instruct-2507 4-bit | 4.022 M (base) | no disponible | 4 bits MLX | Apache 2.0 | safetensors MLX | Hugging Face |
| mlx-community Qwen3-4B-Instruct-2507 4-bit-DWQ | 4.022 M (base) | no disponible | 4 bits DWQ | Apache 2.0 | safetensors MLX | Hugging Face |
| Qwen/Qwen3-4B-Instruct-2507 (BF16) | 4.022 M | no disponible | BF16 | Apache 2.0 | safetensors | Hugging Face |

Las tres variantes cuantizadas comparten el mismo modelo base y licencia; la diferencia esta en la tecnica de cuantizacion y en las metricas de fidelidad publicadas. Este modelo lidera en KL en las tres particiones y en top-1 en chat y texto reservado, mientras que la variante DWQ obtiene mejor top-1 en WikiText-2. El BF16 de referencia ocupa 8,04 GB y ofrece la maxima fidelidad, a costa de triplicar el espacio en disco.

## Limitaciones y advertencias

- La cuantizacion a 4 bits introduce perdida de precision: el acuerdo top-1 con BF16 es de aproximadamente el 88 %, no del 100 %; en tareas sensibles a la exactitud (codigo, matematicas, extraccion de datos) conviene validar con conjuntos propios.
- La model card no documenta sesgos del modelo base; al heredar Qwen3-4B-Instruct-2507, arrastra los sesgos de sus datos de entrenamiento, que deben consultarse en la model card original.
- Riesgo de alucinacion inherente a los modelos de lenguaje de 4.000 millones de parametros, potencialmente amplificado por la cuantizacion.
- La longitud de contexto no se especifica en la informacion disponible; no se debe asumir la del modelo base sin verificarla.
- Los idiomas soportados no estan documentados en esta ficha; verificar en la model card de Qwen3-4B-Instruct-2507 antes de desplegar en produccion multilingue.
- Licencia Apache 2.0: permite uso comercial, pero se deben conservar los archivos `LICENSE` y `NOTICE` del repositorio.
- Dependencia de hardware Apple Silicon: no es desplegable en infraestructura CUDA estandar sin conversion previa a otro formato.
- El repositorio tiene muy poca traccion (237 descargas, 1 like) y fue actualizado por ultima vez el 3 de diciembre de 2026; no hay garantia de mantenimiento a largo plazo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio MLX: https://github.com/ml-explore/mlx
- Repositorio de la tecnica de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- CSV de precision por tamano: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-MLX-4bit/blob/main/accuracy-by-size.csv
- Grafico de divergencia KL: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-MLX-4bit/resolve/main/accuracy-kl-dark.png
- Grafico de acuerdo top-1: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-MLX-4bit/resolve/main/accuracy-top1-dark.png
