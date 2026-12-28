# Xylolabs/gemma-4-12B-MLX-4bit

## Resumen

Xylolabs/gemma-4-12B-MLX-4bit es una cuantizacion a 4 bits de los pesos de texto del modelo Google DeepMind Gemma 4 12B Unified, empaquetada en formato MLX para su ejecucion con `mlx-lm`, la libreria de Apple para inferencia en silicio Apple. Xylolabs ha realizado la conversion y la cuantizacion; el modelo base pertenece a la familia Gemma 4 de Google DeepMind, un modelo multimodal (texto, imagen, audio y video) de arquitectura sin encoder externo, con ventana de contexto de hasta 256K tokens y soporte de mas de 140 idiomas.

El modelo resuelve un problema concreto: ejecutar localmente un modelo de 12B en un Mac con memoria unificada reducida, recortando el peso del fichero un 45% respecto a los pesos de 8 bits (6.896 GB frente a 12.652 GB) con una perdida de fidelidad medida del 0,0553 de KL medio frente a BF16 y un 91,0% de acuerdo Top-1 en WikiText-2. Es relevante porque permite desplegar razonamiento, codigo y tool calling nativos de Gemma 4 en portatiles y equipos de sobremesa con Apple Silicon sin servidor dedicado ni GPU discreta.

El modelo es solo de generacion de texto dentro de la libreria MLX: la cuantizacion se aplica a los pesos de texto del modelo base, por lo que las capacidades de vision y audio de Gemma 4 12B no estan garantizadas en este paquete.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de la familia Gemma 4 Unified, segun el modelo base `google/gemma-4-12B` (tipo `gemma4_unified`) |
| Parametros totales | 12B segun el nombre y el modelo base; el numero de parametros del repositorio figuras como no verificado en el recuento de Hugging Face |
| Parametros activos | No aplica: el modelo base es denso, no MoE |
| Longitud de contexto | 256K tokens segun la documentacion de la familia Gemma 4 (los modelos medios soportan 256K) |
| Tipos de cuantizacion | 4 bits (menos de 4,5 bits por peso segun la model card) |
| Idiomas soportados | Mas de 140 idiomas segun Gemma 4; el campo de idiomas del repositorio figura como no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato MLX (6.896 GB; tamano del repo 6.9 GB) |

Datos adicionales: proyecto `Xylolabs/gemma-4-12B-MLX-4bit`, libreria `mlx`, pipeline `text-generation`, public劍do el 2026-12-01 y actualizado el 2026-12-28, con 567 descargas y 0 likes en el momento de la consulta.

## Arquitectura y entrenamiento

Gemma 4 12B forma parte de la familia Gemma 4 de Google DeepMind, que combina arquitecturas densas y Mixture-of-Experts en cinco tamanos (E2B, E4B, 12B, 26B A4B y 31B). El modelo 12B es el tamano medio denso y destaca por un enfoque "unified" o sin encoder: procesa texto, imagen, audio y video de forma nativa dentro del propio modelo, sin codificadores separados, lo que reduce el tamano de despliegue y facilita la ejecucion local en dispositivos de consumo. La familia incorpora razonamiento con modos de pensamiento configurables, soporte nativo del rol `system` y una ventana de contexto de 256K en los modelos medios.

La model card no detalla la composicion del dataset de preentrenamiento, el numero de tokens, las tecnicas de alineacion (RLHF, DPO u otras) ni innovaciones concretas de atencion del modelo base; esos datos quedan remitidos al informe tecnico de Gemma 4 (arXiv:2607.02770), no disponible en la informacion proporcionada. Xylolabs solo documenta el proceso de cuantizacion: convierte los pesos de texto a 4 bits con menos de 4,5 bits por peso efectivos.

La validacion de la cuantizacion se realiza midiendo la divergencia KL media y el acuerdo Top-1 frente a los pesos MLX BF16 del modelo base sobre tres corpus (WikiText-2, chat y texto reservado):

| Fichero | Tamano (GB) | KL medio | KL WikiText-2 | KL chat | KL reservado | Top-1 medio |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit | 5.978 | 0.1692 | 0.1794 | 0.1192 | 0.2089 | 85.2% |
| Xylolabs MLX 4-bit | 6.896 | 0.0553 | 0.0542 | 0.0363 | 0.0754 | 91.0% |
| Xylolabs MLX 6-bit | 10.107 | 0.0060 | 0.0052 | 0.0037 | 0.0090 | 96.9% |
| Xylolabs MLX 8-bit | 12.652 | 0.0046 | 0.0043 | 0.0026 | 0.0068 | 97.6% |

## Capacidades

- Generacion de texto en mas de 140 idiomas segun la documentacion de la familia Gemma 4.
- Razonamiento con modos de pensamiento configurables, heredado del modelo base; la model card no detalla si la cuantizacion preserva todas las variantes.
- Generacion de codigo y capacidades agenticas mejoradas, con soporte nativo de function calling segun Google DeepMind.
- Soporte nativo del rol `system` para conversaciones mas estructuradas.
- En el modelo base, entrada multimodal de imagen, video y audio (audio nativo en los modelos E2B, E4B y 12B) con generacion de texto.
- En este paquete, la cuantizacion cubre los pesos de texto y la libreria declarada es `mlx` para inferencia de texto, por lo que la entrada multimodal no esta documentada en este repositorio.

## Casos de uso

- Ejecucion local en Mac con Apple Silicon: con 6,896 GB de pesos en 4 bits, el modelo cabe en equipos con 16-32 GB de memoria unificada y permite asistencia de escritura, resumen y preguntas y respuestas sin conexion a la nube.
- Programacion asistida en el editor con `mlx-lm`: el paquete se integra como modelo de generacion de texto en herramientas locales que consumen la API de `mlx-lm`, usando las capacidades de codigo y function calling del modelo base.
- Automatizacion de agentes en local: el modelo base soporta razonamiento multi-paso y tool calling nativo, adecuado para prototipos de agentes que ejecutan herramientas locales sin enviar datos a terceros.
- Prototipado rapido en investigacion: el tamaño reducido del fichero (6,9 GB) permite iterar sobre prompts, temperaturas y plantillas de chat en portatiles, comparando comportamiento con las versiones de 6 y 8 bits del mismo autor.
- Generacion de texto multilingue: la ventana de 256K tokens del modelo base y el soporte de mas de 140 idiomas permiten tareas de traduccion, resumen y clasificacion documental de documentos largos en equipos locales.
- Analisis y documentacion tecnica: los pesos de texto del modelo base pueden usarse para redactar resumenes de codigo, notas de version o documentacion a partir de ficheros de repositorio introducidos en el prompt.
- Base para despliegues en entornos controlados: la licencia Apache 2.0 permite redistribucion y uso comercial del paquete cuantizado, algo util en productos que deben ejecutarse completamente en el dispositivo del usuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La unica evaluacion presente en la model card es la fidelidad de la cuantizacion frente a BF16, ya recogida en la seccion de arquitectura y entrenamiento: KL medio de 0,0553 y Top-1 medio del 91,0% para la variante de 4 bits. No hay datos de latencia ni de throughput en la informacion proporcionada.

## Requisitos de hardware

- VRAM o memoria unificada estimada: al menos el tamano de los pesos (6,896 GB) mas el espacio de claves y valores de la atencion, que crece con la longitud de contexto; con 8.192 tokens de contexto se recomienda un minimo de 10-12 GB de memoria unificada, y 16 GB o mas si se usan contextos largos.
- Hardware objetivo: silicio Apple (serie M) con soporte de Metal y `mlx-lm`, segun la libreria del repositorio; no hay soporte documentado para CUDA en este paquete.
- GPU recomendadas: equipos Apple M1/M2/M3/M4 con 16 GB o mas de memoria unificada; modelos con 32 GB permiten contextos mas largos y menos presion de memoria.
- Despliegue: `mlx-lm` version 0.32.2 exacta segun la model card, con el comando `mlx_lm.generate --model Xylolabs/gemma-4-12B-MLX-4bit --prompt "..."`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, al ser pesos en formato MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tamano en disco | Cuantizacion | KL medio | Top-1 medio | Licencia | Plataforma |
|---|---:|---|---:|---:|---|---|
| Xylolabs gemma-4-12B-MLX-4bit | 6.896 GB | 4 bits (<4,5 bits/peso) | 0.0553 | 91.0% | Apache 2.0 | MLX (Apple) |
| Xylolabs gemma-4-12B-MLX-3bit | 5.978 GB | 3 bits (<4,5 bits/peso) | 0.1692 | 85.2% | Apache 2.0 | MLX (Apple) |
| Xylolabs gemma-4-12B-MLX-6bit | 10.107 GB | 6 bits | 0.0060 | 96.9% | Apache 2.0 | MLX (Apple) |
| Xylolabs gemma-4-12B-MLX-8bit | 12.652 GB | 8 bits | 0.0046 | 97.6% | Apache 2.0 | MLX (Apple) |

La comparativa con modelos de otras familias o formatos (GGUF, safetensors en BF16) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce una perdida medible de fidelidad: KL medio de 0,0553 y un 8,9% de desacuerdo Top-1 frente a BF16; en tareas sensibles a la precision (codigo, matematicas, tool calling) conviene validar la salida antes de usarla en produccion.
- Los pesos de texto han sido cuantizados; las entradas de imagen, audio y video del modelo base no estan documentadas en este paquete y no se garantiza su funcionamiento con `mlx-lm`.
- El modelo esta pensado para `mlx-lm` en Apple Silicon; no hay soporte declarado para CUDA ni para motores de inferencia Linux.
- La model card no proporciona detalles sobre sesgos, idiomas concretos ni datos de entrenamiento; los sesgos del modelo base son los de Gemma 4 y no se han evaluado tras la cuantizacion.
- Riesgo de alucinacion propio de los modelos de lenguaje: conviene usar modos de pensamiento y verificacion en tareas factuelles.
- El tamano del repositorio (6,9 GB) y la cuantizacion a 4 bits limitan la precision frente a los pesos originales; para tareas de alta exigencia el autor ofrece las variantes de 6 y 8 bits.
- El recuento de parametros del repositorio no esta verificado segun los metadatos de Hugging Face; el tamano nominal de 12B procede del nombre y del modelo base.
- Licencia Apache 2.0: permite uso comercial y redistribucion, pero conviene revisar el fichero NOTICE del repositorio por las atribuciones de la conversion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-12B-MLX-4bit
- Guia de ejecucion del Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/gemma-4-12b-mlx-4bit/
- Repositorio de herramientas de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Modelo base: https://huggingface.co/google/gemma-4-12B
- Coleccion Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento de Gemma 4 12B: https://blog.google/innovation-and-ai/technology/developers-tools/introducing-gemma-4-12B/
- Documentacion de Gemma: https://ai.google.dev/gemma/docs/core
- Informe tecnico (arXiv:2607.02770): https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
