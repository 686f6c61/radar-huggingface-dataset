# Xylolabs/Ornith-1.5-9B-MLX-8bit

## Resumen

Ornith-1.5-9B-MLX-8bit es una cuantizacion en 8 bits para Apple Silicon, en formato MLX, del modelo base ornith-ai/Ornith-1.5-9B, publicada por Xylolabs. El modelo original pertenece a la familia Qwen 3.5 (segun el tag `qwen3_5` del repositorio) y esta orientado a generacion de texto y uso conversacional. La cuantizacion reduce el peso del repositorio a 9,8 GB, lo que permite ejecutar un modelo de 9B de parametros en equipos Mac con memoria unificada de 16 GB o superior.

La relevancia de esta publicacion radica en que incluye una evaluacion cuantitativa de la perdida de precision frente a la referencia BF16, mediante divergencia KL y acuerdo top-1 en WikiText-2, conversacion y prosa reservada. Con 8 bits, la divergencia KL en WikiText-2 es de 0,002737 y el acuerdo top-1 del 97,41 %, lo que indica una degradacion muy baja respecto al modelo original. Ademas, la model card documenta soporte para decodificacion especulativa MTP en oMLX a partir de la version 0.8.6rc1.

El modelo se distribuye bajo licencia MIT y esta pensado para despliegue local en macOS con la libreria ml-explore/mlx-lm, no para servidores Linux con GPUs NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen 3.5 (tag `qwen3_5`); detalles internos no disponibles |
| Parametros totales | 9B (segun el nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | 32K tokens (segun la tabla de hardware de la model card); 8K en configuraciones de 16 GB de memoria unificada |
| Tipos de cuantizacion | 8 bits MLX (esta publicacion); el autor ofrece tambien variantes de 6, 4 y 3 bits |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | MLX (safetensors), libreria `mlx` |
| Modelo base | ornith-ai/Ornith-1.5-9B (commit `489cb979`) |
| Tamano del repositorio | 9,8 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo base es ornith-ai/Ornith-1.5-9B, etiquetado con la arquitectura `qwen3_5`, lo que lo situa en la familia Qwen 3.5 de Alibaba. No se dispone de detalles sobre el numero de capas, dimensiones ocultas, mecanismo de atencion ni si emplea Mixture of Experts. Tampoco hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica destacable de esta publicacion concreta es la cuantizacion en 8 bits realizada por Xylolabs con su pipeline tensix-bfp-gptq, acompanada de una evaluacion rigurosa de fidelidad frente a BF16. La model card menciona soporte para decodificacion especulativa MTP (multi-token prediction) en oMLX >= 0.8.6rc1, activable mediante `mtp_enabled = true` en la configuracion del modelo, lo que puede mejorar el throughput en inferencia local.

## Capacidades

- Generacion de texto y conversacion multi-turno, segun el pipeline `text-generation` y la etiqueta `conversational`.
- Razonamiento y generacion de codigo: capacidades esperables por su base Qwen 3.5, aunque no se documentan explicitamente en la model card.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el campo de idiomas del repositorio esta vacio.
- Decodificacion especulativa MTP en oMLX >= 0.8.6rc1.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Asistente conversacional local en macOS: el modelo puede ejecutarse con `mlx_lm.generate` o mediante `omlx serve` en un MacBook con 16 GB de memoria unificada, gestionando conversaciones multi-turno con hasta 8K tokens de contexto; en equipos de 24 GB o mas, el contexto sube a 32K.
- Generacion de texto en aplicaciones de escritorio para Apple Silicon: al estar en formato MLX nativo, se integra directamente en apps macOS sin necesidad de capas de traduccion de formatos ni GPUs dedicadas.
- Prototipado rapido de pipelines de generacion de texto en investigacion: la cuantizacion de 8 bits con KL de 0,0027 frente a BF16 permite iterar sobre prompts y evaluaciones sin la penalizacion de memoria del modelo completo.
- Despliegue en entornos con memoria limitada: para equipos con menos de 24 GB, la variante de 8 bits (9,8 GB) es la opcion recomendada por el autor; las variantes de 4 y 3 bits cubren escenarios aun mas restringidos con perdida de precision documentada (KL de 0,046 y 0,172 respectivamente).
- Servidor local de inferencia en Mac Studio: con 64 GB o mas de memoria unificada, el modelo puede servir peticiones concurrentes con 32K de contexto usando `omlx serve --model-dir`, aprovechando la decodificacion especulativa MTP para mejorar el throughput.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye datos de KL y acuerdo top-1 para 3, 4, 6 y 8 bits, lo que permite a un equipo elegir el punto de equilibrio entre memoria y fidelidad para su caso de uso concreto.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de la cuantizacion frente a la referencia BF16 (divergencia KL media y acuerdo top-1 en WikiText-2, chat y prosa reservada). No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

| Cuantizacion | Tamano (GB) | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 9,805 | 0,002737 | 97,41 % | 0,001107 | 98,42 % | 0,001484 | 98,12 % | - |
| Xylolabs MLX 6-bit | 7,566 | 0,005471 | 96,83 % | 0,003193 | 97,86 % | 0,004809 | 97,25 % | 6/7 |
| Xylolabs MLX 4-bit | 5,431 | 0,046265 | 90,18 % | 0,032751 | 92,47 % | 0,046145 | 90,61 % | 6/7 |
| Xylolabs MLX 3-bit | 4,126 | 0,171576 | 81,87 % | 0,137884 | 85,07 % | 0,176864 | 82,12 % | 6/7 |

## Requisitos de hardware

- VRAM/memoria unificada estimada: 9,8 GB de pesos en 8 bits; la model card recomienda 16 GB de memoria unificada como minimo para ejecutar el modelo con 8K de contexto.
- Equipos Apple Silicon recomendados segun la model card:
  - MacBook Air / Mac mini con 16 GB: 8K de contexto.
  - MacBook Pro / Mac mini con 24 GB: 32K de contexto.
  - MacBook Pro con 36 GB, 48 GB o 64 GB: 32K de contexto.
  - Mac Studio con 64 GB, 128 GB o 256 GB: 32K de contexto.
- GPU dedicadas (NVIDIA A100, H100, RTX 4090): no aplica; el formato MLX esta disenado para Apple Silicon. Para GPUs NVIDIA habria que usar el modelo base en otro formato.
- Opciones de despliegue: `mlx_lm.generate` para inferencia puntual; `omlx serve` (oMLX >= 0.8.6rc1) para servidor local con decodificacion especulativa MTP.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Ornith-1.5-9B-MLX-8bit | 9B | 32K (8K con 16 GB) | MLX 8-bit | MIT | Hugging Face, 434 descargas |
| Xylolabs/Ornith-1.5-9B-MLX-4bit | 9B | no disponible | MLX 4-bit | MIT | Hugging Face |
| ornith-ai/Ornith-1.5-9B (base) | 9B | no disponible | BF16 | MIT | Hugging Face |
| Xylolabs/Ornith-1.5-9B-MLX-6bit | 9B | no disponible | MLX 6-bit | MIT | Hugging Face |
| Xylolabs/Ornith-1.5-9B-MLX-3bit | 9B | no disponible | MLX 3-bit | MIT | Hugging Face |

No se dispone de datos de benchmarks de tareas para comparar el rendimiento frente a modelos de la misma categoria (por ejemplo, otros modelos Qwen 3.5 de 9B u otros modelos de 8-9B en MLX).

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al ser una cuantizacion del modelo base, hereda los sesgos de este.
- Riesgo de alucinacion: no cuantificado en la model card; como cualquier modelo de lenguaje de 9B, puede generar contenido plausible pero incorrecto.
- Limitaciones de contexto o idioma: el contexto maximo documentado es de 32K tokens, reducido a 8K en equipos de 16 GB de memoria unificada. No hay informacion sobre idiomas soportados.
- Restricciones de licencia: MIT, permisiva para uso comercial, con la obligacion de incluir el aviso de copyright y la licencia.
- Solo para Apple Silicon: el formato MLX no es portable a GPUs NVIDIA ni a servidores Linux x86; para esos entornos debe usarse el modelo base en otro formato.
- La cuantizacion introduce perdida de precision: aunque en 8 bits es muy baja (KL de 0,0027), las variantes de 4 y 3 bits muestran degradaciones notables (KL de 0,046 y 0,172 respectivamente).
- El recuento de parametros (9B) no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- El modelo tiene 434 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion limitada y poca validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Ornith-1.5-9B-MLX-8bit
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Variante 4-bit: https://huggingface.co/Xylolabs/Ornith-1.5-9B-MLX-4bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Ornith-1.5-9B-MLX-6bit
- Variante 3-bit: https://huggingface.co/Xylolabs/Ornith-1.5-9B-MLX-3bit
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/ornith-1.5-9b-mlx-8bit/
- Libreria ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio del pipeline de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
