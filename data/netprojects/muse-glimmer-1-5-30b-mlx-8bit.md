# netprojects/Muse-Glimmer-1.5-30B-MLX-8bit

## Resumen

Muse-Glimmer-1.5-30B-MLX-8bit es una cuantizacion de 8 bits en formato MLX del modelo multimodal Muse-Glimmer-1.5-30B de Meta, publicada por el usuario netprojects para su ejecucion en Macs con Apple Silicon. El modelo original es un transformer denso de 30.000 millones de parametros orientado a programacion y tareas de agente, con una ventana de contexto de 1 millon de tokens y esfuerzo de razonamiento ajustable. Esta build conserva el codificador de vision en bfloat16 y cuantiza el resto de pesos con cuantizacion afina de grupo 64, lo que permite procesar entradas de imagen y texto y ejecutar llamadas a herramientas.

La relevancia de esta publicacion radica en que traslada un modelo de 30B a hardware de consumo de Apple sin renunciar apenas a fidelidad: segun las mediciones del autor, el modelo 8-bit elige el mismo siguiente token que la version BF16 original el 97,1% de las veces sobre documentos y el 99,1% sobre respuestas propias del modelo, con una divergencia KL de 0,011. El repo ocupa 33,5 GB y requiere un Mac con 64 GB de memoria unificada o mas, situandose como la opcion de mayor fidelidad dentro de la familia de builds MLX que el mismo autor distribuye para distintos niveles de memoria (desde 2 bits hasta 8 bits).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (texto + vision), segun la model card del autor de la build |
| Parametros totales | 30B (segun el nombre del modelo base; recuento no verificado) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1M tokens (segun la model card) |
| Tipos de cuantizacion | 8-bit MLX con cuantizacion afina de grupo 64; codificador de vision en bfloat16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (libreria mlx, pipeline image-text-to-text) |

## Arquitectura y entrenamiento

El modelo base, Muse-Glimmer-1.5-30B de Meta, es un transformer denso de 30.000 millones de parametros disenado para tareas de codigo y flujos de agente, con esfuerzo de razonamiento configurable y una ventana de contexto de hasta 1 millon de tokens. La version 1.5 introduce un cambio en el orden en que se leen las posiciones de imagen respecto a la version 1.0, motivo por el cual esta build requiere una version concreta de MLX-VLM que lo soporta. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

Esta build concreta es una conversion directa a 8 bits de los pesos de precision completa de Meta mediante cuantizacion afina con tamano de grupo 64, manteniendo el codificador de vision en bfloat16 para no degradar la entrada de imagen. Segun el autor, la fidelidad respecto al modelo BF16 es alta: 99,1% de coincidencia de siguiente token sobre las propias respuestas del modelo y 97,1% sobre documentos de prosa, codigo, matematicas y otros idiomas, con una divergencia KL de 0,011. En GSM8K (200 preguntas, decodificacion greedy, sin razonamiento privado) obtiene 193/200 aciertos, el mismo resultado que las builds de 6, 5 y 4 bits.

## Capacidades

- Generacion de texto conversacional en formato chat.
- Comprension de imagenes y texto combinados (pipeline image-text-to-text).
- Razonamiento con esfuerzo ajustable mediante el parametro `reasoning_effort` (por ejemplo, `"low"`).
- Generacion de codigo y tareas de programacion.
- Matematicas: el autor reporta 193/200 en GSM8K con decodificacion greedy.
- Soporte de tool calling / function calling, verificado por el autor en las pruebas de cada build.
- Capacidades de agente y razonamiento multi-paso, orientadas al caso de uso declarado del modelo base.
- Capacidades multilingues: no se detallan los idiomas soportados.
- Modo de razonamiento interno con etiquetas think (mencionado en la model card como "private reasoning").

## Casos de uso

- Asistente de programacion local en Mac: el modelo puede generar y revisar codigo en un entorno sin conexion gracias a su ventana de 1M tokens, que permite cargar repositorios completos o ficheros extensos en el contexto y mantener conversaciones largas sobre el codigo.
- Agente autonomo con herramientas: el soporte de tool calling y el razonamiento multi-paso permiten construir agentes que consulten APIs, ejecuten comandos o encadenen llamadas a funciones, con el nivel de esfuerzo de razonamiento ajustable segun la tarea.
- Analisis de documentos e imagenes combinados: al aceptar entrada de imagen y texto, sirve para extraer informacion de capturas, diagramas o documentos escaneados y responder preguntas sobre ellos en una misma conversacion.
- Atencion al cliente automatizada: la ventana de 1M tokens permite gestionar conversaciones multi-turno con historial extenso y contexto de producto o politicas sin truncar.
- Razonamiento matematico y resolucion de problemas: con 193/200 en GSM8K, es adecuado para tutoria o resolucion asistida de problemas aritmeticos y de varios pasos en local.
- Procesamiento por lotes de textos largos en estacion de trabajo: el autor midio 13.845 posiciones de token de prosa, codigo, matematicas y otros idiomas con una divergencia KL de 0,011 frente al BF16, lo que respalda su uso en tareas de analisis documental donde la fidelidad al modelo original es critica.
- Prototipado de pipelines de vision-lenguaje en Apple Silicon: al integrarse con MLX-VLM, permite desarrollar y depurar aplicaciones multimodales en un MacBook antes de desplegar en infraestructura mayor.

## Benchmarks y rendimiento

Datos publicados por el autor de la build (MacBook Pro M5 Max de 128 GB, comparados con la version BF16 de Meta ejecutada en MLX):

| Metrica | 8-bit (esta build) | 6-bit LayerFit | 4-bit LayerFit | 4-bit INT4 de Meta |
|---|---|---|---|---|
| Mismo siguiente token (respuestas propias) | 99,1% | 98,1% | 94,0% | 93,3% |
| Mismo siguiente token (documentos) | 97,1% | 95,4% | 88,4% | 84,4% |
| KL en documentos (menor es mejor) | 0,011 | 0,021 | 0,086 | 0,133 |
| GSM8K (200 preguntas) | 193/200 | 193/200 | 193/200 | 194/200 |
| Memoria pico en las pruebas | 34,6 GB | 25,6 GB | 18,8 GB | 17,9 GB |
| Tamano de la build | 33,4 GB | 24,3 GB | 17,4 GB | 16,5 GB |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, etc.) del modelo base ni de esta build.

## Requisitos de hardware

- Memoria: la build ocupa 33,4 GB y el autor midio 34,6 GB de memoria pico; se recomienda un Mac con 64 GB de memoria unificada o mas (la tabla del autor asigna esta build a equipos de "64 GB and up").
- GPU: disenada para Apple Silicon mediante MLX; el autor midio en un MacBook Pro M5 Max de 128 GB. No es compatible con GPU NVIDIA/AMD en su forma actual.
- Encaje en GPU de consumo: no aplica a GPUs de consumo tradicionales; en Apple Silicon cabe en equipos de 64 GB o mas. Para Macs de 16 a 48 GB el autor ofrece builds alternativas de 2 a 6 bits (de 7,5 GB a 24,3 GB).
- Despliegue: MLX-VLM con una version concreta del repositorio de Blaizzy (commit fe418e09), instalando tambien torch y torchvision para el procesador de imagen. Existe una version GGUF para llama.cpp publicada por el mismo autor.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-MLX-8bit (esta build) | 30B | 1M tokens | MLX safetensors | Apache 2.0 | Hugging Face, 1.223 descargas |
| Muse-Glimmer-1.5-30B (BF16 de Meta) | 30B | 1M tokens | BF16 | Apache 2.0 | Hugging Face (modelo base) |
| Muse-Glimmer-1.5-30B-LayerFit-MLX-6bit | 30B | 1M tokens | MLX safetensors | Apache 2.0 | Hugging Face (mismo autor) |
| Muse-Glimmer-1.5-30B-GGUF | 30B | 1M tokens | GGUF | Apache 2.0 | Hugging Face (mismo autor) |

Las alternativas de la misma familia se diferencian en tamano y fidelidad: la build de 6 bits ocupa 24,3 GB con un 98,1% de coincidencia de siguiente token, mientras que esta de 8 bits ocupa 33,4 GB con un 99,1%. No se dispone de datos sobre otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Exclusiva de Apple Silicon: requiere MLX y una version concreta de MLX-VLM (commit fe418e09); no funciona en GPUs NVIDIA ni en entornos Linux estandar sin conversion previa.
- Dependencia de version: la version 1.5 lee las posiciones de imagen en un orden distinto a la 1.0, por lo que versiones antiguas de MLX-VLM produciran resultados incorrectos con imagenes.
- Parche pendiente: el autor menciona un arreglo para un token de inicio duplicado en los prompts, integrado en MLX-VLM (PR #3026) pero aun no incluido en una release estable.
- Memoria elevada: con 34,6 GB de pico, no cabe en Macs de menos de 64 GB; para equipos mas pequenos hay que recurrir a builds de menor bit depth con perdida de fidelidad.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de alucinacion; como todo modelo generativo, puede producir contenido incorrecto, especialmente en tareas de razonamiento largo.
- Idiomas: no se detalla la lista de idiomas soportados, por lo que el rendimiento multilingue no esta verificado.
- Recuento de parametros no verificado: el tamano de 30B proviene del nombre del modelo base y la propia ficha advierte de que el recuento no esta verificado.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar los terminos del modelo base de Meta por si imponen condiciones adicionales.
- La cuantizacion de 8 bits introduce una divergencia minima pero no nula respecto al BF16 (2,9% de tokens distintos sobre documentos), relevante en tareas de alta precision.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-MLX-8bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Builds alternativas del autor: https://huggingface.co/netprojects
- Version GGUF para llama.cpp: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-GGUF
- Vision add-on para builds solo texto: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-Vision-MLX
- Repositorio MLX-VLM (version probada): https://github.com/Blaizzy/mlx-vlm
- Pull request con el arreglo del token de inicio duplicado: https://github.com/Neywa-Labs/mlx-vlm/pull/3026
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
