# Xylolabs/gemma-4-31B-it-MLX-6bit

## Resumen

Xylolabs/gemma-4-31B-it-MLX-6bit es una cuantizacion en 6 bits del modelo google/gemma-4-31B-it, convertida al formato MLX para su ejecucion con la libreria mlx-lm en hardware de Apple (silicio Apple). El modelo original lo desarrolla Google DeepMind dentro de la familia Gemma 4, que incluye variantes densas y Mixture-of-Experts en cinco tamanos (E2B, E4B, 12B, 26B A4B y 31B). Esta version concreta es solo texto, aunque el modelo base es multimodal.

La relevancia de esta ficha radica en que ofrece una version cuantizada a 6 bits con un peso de 24,943 GB, un equilibrio intermedio entre la variante 8-bit (32,617 GB) y la 4-bit (17,974 GB), manteniendo un 97,676% de coincidencia top-1 con BF16 y una divergencia KL de chat-template de 0,007726. Esto permite desplegar un modelo de 31B en equipos con memoria unificada limitada sin renunciar apenas a precision frente al modelo original.

La arquitectura subyacente de Gemma 4 emplea atencion hibrida que intercala atencion local de ventana deslizante con atencion global completa, con una ventana de contexto de hasta 256K tokens en los modelos medianos y soporte para mas de 140 idiomas. El modelo esta publicado bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion hibrida (sliding window local + global completa), variante densa de la familia Gemma 4 |
| Parametros totales | 31B (segun la nomenclatura del modelo base; no se ha verificado el recuento exacto) |
| Parametros activos | No aplica (variante densa, no MoE) |
| Longitud de contexto | Hasta 256K tokens en el modelo base (segun la model card) |
| Tipos de cuantizacion | 6-bit MLX (con OBS y reconstruccion por bloques); disponibles tambien 8-bit, 4-bit y 3-bit del mismo autor |
| Idiomas soportados | Mas de 140 idiomas en el modelo base; no disponible detalle especifico para esta cuantizacion |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (libreria mlx-lm) |
| Tamano del repo | 25,0 GB |
| Tamano de pesos citado | 24,943 GB |
| Libreria requerida | mlx-lm 0.32.2 |
| Modelo base | google/gemma-4-31B-it |

## Arquitectura y entrenamiento

El modelo base Gemma 4-31B-it es un transformer denso de Google DeepMind con un mecanismo de atencion hibrido que intercala atencion local de ventana deslizante y atencion global completa, asegurando que la ultima capa sea siempre global. Esta combinacion reduce el coste de memoria en contextos largos manteniendo la capacidad de razonamiento sobre secuencias extensas. El modelo original se publica en variantes preentrenada e instruction-tuned, y esta ultima es la utilizada como base para la cuantizacion (sufijo `-it`).

La cuantizacion la realiza Xylolabs mediante conversion a MLX y cuantizacion a 6 bits con OBS (Optimal Brain Surgeon) y reconstruccion por bloques, segun indica el archivo NOTICE del repositorio. No se dispone en la informacion proporcionada de detalles sobre el dataset de entrenamiento del modelo base, el numero de tokens utilizados, la composicion de los datos ni si se aplicaron tecnicas de RLHF o DPO. El modelo base incorpora modos de razonamiento configurables (etiquetas think), aunque esta version cuantizada conserva las capacidades del base al ser solo una conversion de pesos.

## Capacidades

- Generacion de texto conversacional con soporte nativo del rol `system` en la plantilla de chat.
- Razonamiento con modos de pensamiento configurables (etiquetas think heredadas del modelo base).
- Generacion de codigo y capacidades mejoradas en benchmarks de programacion segun la model card de Gemma 4.
- Soporte nativo de function calling y tool calling, orientado a flujos de agentes autonomos.
- Capacidades de razonamiento multi-paso para agentes.
- Multilingue con soporte declarado de mas de 140 idiomas en el modelo base.
- Capacidad multimodal en el modelo base (imagen y video; audio solo en E2B, E4B y 12B), pero esta cuantizacion es solo texto segun el autor.
- Contexto largo de hasta 256K tokens, util para documentos extensos y conversaciones persistentes.
- Ejecucion en Apple silicon mediante mlx-lm, con integracion en el flujo de trabajo de la libreria.

## Casos de uso

- Asistencia de programacion local en macOS: el modelo puede ejecutarse con `mlx_lm.chat` en equipos Apple con memoria unificada suficientemente amplia, ofreciendo generacion de codigo y soporte de function calling sin depender de la nube.
- Agentes autonomos en estaciones de trabajo: gracias al soporte nativo de tool calling y al contexto de hasta 256K tokens, puede orquestar cadenas de llamadas a herramientas en pipelines internos.
- Analisis de documentos largos: la ventana de 256K tokens permite procesar informes, expedientes o bases de codigo extensas en una sola pasada, con una perdida minima de precision respecto a BF16 (97,676% top-1).
- Razonamiento tecnico asistido: con los modos de pensamiento configurables, resulta adecuado para tareas de depuracion, revision de arquitectura o resolucion de problemas matematicos paso a paso.
- Traduccion y atencion multilingue: los mas de 140 idiomas del modelo base lo hacen util para soporte a clientes en varios idiomas o localizacion de contenidos, aunque la cuantizacion no documenta evaluaciones por idioma especificas.
- Prototipado de aplicaciones de IA en portatiles Apple: es la variante intermedia recomendada cuando no se dispone de memoria para la version 8-bit pero se requiere mas fidelidad que la 4-bit.
- Automatizacion de flujos de trabajo con rol de sistema: el soporte nativo del rol `system` permite definir instrucciones persistentes en aplicaciones de asistente personal o copiloto de escritorio.

## Benchmarks y rendimiento

Datos de fidelidad de la cuantizacion medidos en NVIDIA H200 con mlx-lm frente al modelo MLX BF16, sobre conversaciones en ingles y coreano con la plantilla de chat:

| Cuantizacion | Tamano | KL chat-template | Top-1 | Respuestas |
|---|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 32,617 GB | 0,003032 | 98,360% | 7/7 |
| **Xylolabs MLX 6-bit** | **24,943 GB** | **0,007726** | **97,676%** | **7/7** |
| Xylolabs MLX 4-bit | 17,974 GB | 0,061549 | 92,135% | 7/7 |
| Xylolabs MLX 3-bit | 14,726 GB | 0,215754 | 84,779% | 7/7 |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) para esta cuantizacion concreta. Los datos de la tabla anterior miden unicamente la fidelidad respecto al modelo BF16.

## Requisitos de hardware

- Memoria: el repositorio ocupa 25,0 GB y el autor cita 24,943 GB de pesos; para inferencia en Apple silicon se requiere memoria unificada suficiente para cargar los pesos mas la cache KV del contexto, por lo que se recomienda al menos 32 GB de memoria unificada, y 48-64 GB para contextos largos (hasta 256K tokens).
- Hardware objetivo: chips Apple silicon (series M1, M2, M3, M4 y superiores) mediante mlx-lm; el autor valido fidelidad en NVIDIA H200 con mlx-lm, pero el uso previsto es MLX.
- No cabe en GPU consumer con 16 GB o menos; en tarjetas de 24 GB (p. ej. RTX 4090) el margen para cache KV es muy limitado y el formato MLX no esta orientado a CUDA.
- Opciones de despliegue: mlx-lm 0.32.2 (comandos `mlx_lm.generate` y `mlx_lm.chat`). No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / tamano | Licencia | Fidelidad / notas |
|---|---|---|---|---|---|
| Xylolabs MLX 8-bit | 31B | 256K | MLX, 32,617 GB | Apache 2.0 | KL 0,003032; top-1 98,360% |
| **Xylolabs MLX 6-bit** | **31B** | **256K** | **MLX, 24,943 GB** | **Apache 2.0** | **KL 0,007726; top-1 97,676%** |
| Xylolabs MLX 4-bit | 31B | 256K | MLX, 17,974 GB | Apache 2.0 | KL 0,061549; top-1 92,135% |
| Xylolabs MLX 3-bit | 31B | 256K | MLX, 14,726 GB | Apache 2.0 | KL 0,215754; top-1 84,779%; recomendado solo para memoria muy limitada |
| google/gemma-4-31B-it (BF16) | 31B | 256K | Safetensors, referencia | Apache 2.0 | Referencia de fidelidad; mayor tamano y consumo de memoria |

La comparativa se limita a las variantes del mismo autor y al modelo base, ya que no se dispone de datos de modelos externos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 6 bits introduce una degradacion medible respecto a BF16 (KL 0,007726, top-1 97,676%), aunque menor que en las variantes 4-bit y 3-bit; en tareas sensibles a precision conviene validar en el caso de uso concreto.
- Esta version es solo texto: no conserva las capacidades multimodales (imagen, video, audio) del modelo base Gemma 4.
- No se documentan evaluaciones de sesgo, toxicidad o alucinacion especificas para esta cuantizacion; al ser un modelo de 31B con contexto largo, persisten los riesgos habituales de alucinacion en generacion abierta.
- El rendimiento multilingue de la cuantizacion solo se valido en ingles y coreano segun la model card; para los mas de 140 idiomas del modelo base no hay datos publicados.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Gemma 4 tiene su propia licencia (enlazada en la model card como Apache 2.0); conviene revisar los terminos de uso de Gemma 4 para productos derivados.
- Dependencia estricta de mlx-lm 0.32.2 y de hardware Apple silicon; no es portable directamente a CUDA sin reconversion.
- El recuento de parametros de 31B proviene de la nomenclatura del modelo base y no ha sido verificado en esta cuantizacion, segun advierte la propia ficha de Hugging Face.
- El tamano del repo (25,0 GB) y de pesos (24,943 GB) exigen equipos con memoria unificada alta; en configuraciones de 32 GB el espacio para cache KV es reducido.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-31B-it-MLX-6bit
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Variante 8-bit: https://huggingface.co/Xylolabs/gemma-4-31B-it-MLX-8bit
- Variante 4-bit: https://huggingface.co/Xylolabs/gemma-4-31B-it-MLX-4bit
- Variante 3-bit: https://huggingface.co/Xylolabs/gemma-4-31B-it-MLX-3bit
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/gemma-4-31b-it-mlx-6bit/
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de herramientas de cuantizacion Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Coleccion Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento de Gemma 4: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion de Gemma: https://ai.google.dev/gemma/docs/core
- Informe tecnico (arXiv): https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Pagina de modelos Gemma en Google DeepMind: https://deepmind.google/models/gemma/
