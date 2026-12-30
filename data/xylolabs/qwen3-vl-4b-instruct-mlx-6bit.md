# Xylolabs/Qwen3-VL-4B-Instruct-MLX-6bit

## Resumen

Qwen3-VL-4B-Instruct-MLX-6bit es una cuantizacion a 6 bits en formato MLX del modelo multimodal Qwen3-VL-4B-Instruct, publicado por Xylolabs. Qwen3-VL es la generacion mas reciente de la familia de modelos vision-lenguaje de Alibaba Qwen y esta disenada para tareas de comprension de imagen y video junto con generacion de texto, con mejoras en percepcion espacial, OCR, razonamiento multimodal y uso como agente visual. La version de 4B parametros es la variante densa mas pequena de la gama, pensada para despliegue en equipos con recursos limitados.

La aportacion concreta de esta release es la conversion y cuantizacion a 6 bits para el framework MLX de Apple, con el objetivo de ejecutar el modelo en hardware Apple Silicon (chips de la serie M) reduciendo el peso en disco y la memoria necesaria frente a la referencia BF16. El repositorio ocupa 3,4 GB y la model card reporta metricas de fidelidad frente al modelo BF16 de referencia, con una divergencia KL media de 0,003875 en WikiText-2 y un 97,84 % de acuerdo top-1.

Su relevancia actual radica en que permite desplegar localmente un modelo vision-lenguaje de 4B con licencia Apache 2.0 en un portatil o un Mac de sobremesa, sin depender de servicios en la nube, manteniendo capacidades de OCR multilingue, grounding espacial y comprension de video que en generaciones anteriores requerian modelos de mayor tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal vision-lenguaje (Qwen3-VL, variante densa); encoder de vision ViT con fusion DeepStack y Interleaved-MRoPE |
| Parametros totales | 4B (denominacion del modelo base; no verificado) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 256K tokens nativos, ampliable a 1M segun la model card del modelo base |
| Tipos de cuantizacion | 6 bits (MLX), con variantes hermanas de 4 y 8 bits publicadas por el mismo autor |
| Idiomas soportados | No disponible (OCR documentado en 32 idiomas segun la model card del modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato MLX (libreria `mlx`) |
| Tamano del repositorio | 3,4 GB (archivo de cuantizacion de 3,44 GB) |
| Modelo base | Qwen/Qwen3-VL-4B-Instruct (revision `ebb281ec70b0`) |
| Pipeline | image-text-to-text |
| Descargas / likes | 322 descargas, 0 likes |
| Fecha de creacion / actualizacion | 2026-12-07 / 2026-12-28 |

## Arquitectura y entrenamiento

El modelo base Qwen3-VL-4B-Instruct emplea una arquitectura transformer multimodal que combina un encoder de vision con un backbone de lenguaje denso de 4B parametros. La model card del modelo base destaca tres innovaciones tecnicas: Interleaved-MRoPE, que asigna frecuencias completas a lo largo de las dimensiones temporal, de anchura y de altura para mejorar el razonamiento sobre videos largos; DeepStack, que fusiona caracteristicas de multiples niveles del ViT para capturar detalles finos y mejorar la alineacion imagen-texto; y Text-Timestamp Alignment, que sustituye a T-RoPE para localizar eventos con marcas temporales precisas en video.

El modelo se distribuye en variantes Instruct y Thinking (esta ultima con razonamiento aumentado). La informacion disponible no especifica el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco detalla los datos de entrenamiento de la cuantizacion: la model card de Xylolabs solo indica que los pesos se convirtieron y cuantizaron desde Qwen/Qwen3-VL-4B-Instruct, y reporta metricas de fidelidad (KL y acuerdo top-1) frente a la referencia BF16 en tres conjuntos: WikiText-2, datos de chat y un conjunto held-out.

## Capacidades

- Generacion de texto y comprension multimodal de imagen y video.
- Razonamiento visual avanzado, con enfasis en disciplinas STEM y matematicas segun la model card del modelo base.
- Percepcion espacial: juicio de posiciones de objetos, puntos de vista y oclusiones, con grounding 2D y 3D para IA encarnada.
- Agente visual: reconocimiento de elementos de interfaz en GUI de escritorio y movil, invocacion de herramientas y finalizacion de tareas.
- Generacion de codigo visual: creacion de diagramas Draw.io y codigo HTML/CSS/JS a partir de imagenes o videos.
- OCR en 32 idiomas, con robustez declarada frente a baja luz, desenfoque e inclinacion, y mejor manejo de caracteres raros o antiguos y jerga tecnica.
- Parseo de estructura de documentos largos.
- Comprension de video de larga duracion con indexacion temporal a nivel de segundo.
- Comprension de texto equiparable a LLM puros, segun la model card.
- Soporte de conversacion multi-turno (pipeline conversacional).

## Casos de uso

- Atencion al cliente con soporte de imagenes: el modelo puede recibir capturas de pantalla o fotos de productos y responder en conversaciones multi-turno gracias a su ventana de contexto nativa de 256K tokens, integrandose en un backend de chat sin enviar datos a terceros.
- Digitalizacion de documentos con OCR multilingue: extraccion de texto de facturas, formularios o documentos historicos en 32 idiomas, con parseo de estructura de documentos largos, ejecutable en local en un Mac.
- Automatizacion de agentes GUI: reconocimiento de botones, campos y controles en capturas de escritorio o movil para generar acciones de automatizacion; el modelo base esta explicitamente orientado a operar interfaces PC y movil.
- Analisis de video largo: indexacion y localizacion de eventos con marcas temporales en videos de horas de duracion, util para supervision de contenido, analisis de reuniones o revision de grabaciones.
- Generacion de prototipos de interfaz desde diseno: a partir de una imagen o maqueta, el modelo genera HTML, CSS, JavaScript o diagramas Draw.io, acelerando el flujo de diseno a codigo.
- Revision de calidad en linea de produccion: deteccion de defectos visuales en fotos de producto o inspeccion industrial mediante grounding 2D, con despliegue local en hardware Apple Silicon para evitar latencia de red.
- Asistencia STEM con razonamiento visual: resolucion de problemas de matematicas o ciencias a partir de diagramas y enunciados fotografiados, aprovechando el enfasis del modelo base en razonamiento multimodal.

## Benchmarks y rendimiento

La informacion disponible solo incluye metricas de fidelidad de la cuantizacion frente a la referencia BF16 del modelo base, no resultados de benchmarks estandar (MMLU, HumanEval, etc.):

| Variante | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 6-bit (esta) | 3,44 GB | 0,003875 | 97,84 % | 0,002506 | 97,84 % | 0,002732 | 97,43 % |
| Xylolabs MLX 8-bit | 4,27 GB | 0,002275 | 98,22 % | 0,001722 | 98,20 % | 0,003709 | 97,69 % |
| Xylolabs MLX 4-bit | 2,32 GB | 0,056242 | 88,06 % | 0,054782 | 89,84 % | 0,057289 | 88,00 % |

La referencia de comparacion es el modelo BF16 original. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Entorno objetivo: Apple Silicon con el framework MLX; el modelo se distribuye en formato MLX y esta pensado para ejecutarse en chips de la serie M de Apple, no en GPU NVIDIA.
- Memoria: el archivo de pesos ocupa 3,44 GB; a esa cifra hay que sumar cabeceras del runtime MLX, el procesador de vision y la cache KV, que crece con el contexto. No se proporcionan cifras oficiales de memoria total en la informacion disponible.
- Cabe en equipos consumer: si, en Mac con Apple Silicon con memoria unificada suficiente; no se dispone de requisitos minimos documentados por el autor.
- Opciones de despliegue: `mlx-lm` (comando `mlx_lm.generate --model Xylolabs/Qwen3-VL-4B-Instruct-MLX-6bit`), con la guia de ejecucion del Model Zoo de Xylolabs; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento de cuantizacion |
|---|---:|---|---|---|---|
| Xylolabs/Qwen3-VL-4B-Instruct-MLX-6bit | 4B | 256K (hasta 1M) | Apache 2.0 | Safetensors MLX, 6 bits | KL WikiText-2 0,003875; top-1 97,84 % |
| Xylolabs/Qwen3-VL-4B-Instruct-MLX-8bit | 4B | 256K (hasta 1M) | Apache 2.0 | Safetensors MLX, 8 bits | KL WikiText-2 0,002275; top-1 98,22 %; 4,27 GB |
| Xylolabs/Qwen3-VL-4B-Instruct-MLX-4bit | 4B | 256K (hasta 1M) | Apache 2.0 | Safetensors MLX, 4 bits | KL WikiText-2 0,056242; top-1 88,06 %; 2,32 GB |
| Qwen/Qwen3-VL-4B-Instruct | 4B | 256K (hasta 1M) | Apache 2.0 | Safetensors BF16 | Referencia; sin cuantizar |

No hay comparativas con modelos de otras familias en la informacion disponible.

## Limitaciones y advertencias

- La cuantizacion a 6 bits introduce perdida de precision frente a BF16, cuantificada en las metricas KL y top-1 de la model card; no se proporcionan evaluaciones sobre tareas downstream para medir el impacto real.
- El modelo esta empaquetado exclusivamente en formato MLX: no puede cargarse directamente con transformers estandar, vLLM o llama.cpp, lo que limita su uso a entornos Apple Silicon o herramientas compatibles con MLX.
- Los pesos son una conversion de terceros (Xylolabs), no una release oficial de Qwen; conviene verificar la integridad de los archivos antes de usarlos en produccion.
- Los idiomas soportados no estan documentados en la informacion disponible; la model card del modelo base solo confirma OCR en 32 idiomas, no cobertura de generacion en todos ellos.
- Riesgo de alucinacion en tareas de OCR y grounding: no se han publicado metricas de hallucinacion ni evaluaciones de robustez independientes.
- La informacion disponible no detalla el numero de tokens de entrenamiento ni la composicion del dataset, lo que dificulta evaluar sesgos conocidos.
- La licencia Apache 2.0 permite uso comercial con atribucion; no se documentan restricciones adicionales del autor de la cuantizacion.
- Los recuentos de parametros del repositorio aparecen sin verificar y no deben usarse para inferir el tamano real de los pesos ni los requisitos de memoria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Variante 8 bits: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-MLX-8bit
- Variante 4 bits: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-MLX-4bit
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-vl-4b-instruct-mlx-6bit/
- Biblioteca MLX-LM: https://github.com/ml-explore/mlx-lm
- Repositorio de referencia de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Qwen Chat: https://chat.qwenlm.ai/
- Papers referenciados: arxiv:2505.09388, arxiv:2502.13923, arxiv:2409.12191, arxiv:2308.12966
