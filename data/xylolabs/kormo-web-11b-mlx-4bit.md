# Xylolabs/KORMo-Web-11B-MLX-4bit

## Resumen
KORMo-Web-11B-MLX-4bit es una cuantizacion en 4 bits del modelo KORMo-VL/KORMo-Web-11B (un decoder de estilo Llama de 10,76B parametros), realizada por Xylolabs y empaquetada en formato MLX para su uso con la libreria `mlx-lm`. El modelo resultante es de solo texto: aunque el modelo base es un modelo vision-lenguaje (`pipeline_tag: image-text-to-text`), los pesos publicados en este repositorio corresponden unicamente al decodificador de lenguaje, cuantizado a 4 bits y con un tamano de repositorio de 6,6 GB.

La relevancia practica de esta ficha radica en que ofrece una version compacta y ejecutable en hardware Apple Silicon (MLX) de un modelo de ~11B orientado a coreano e ingles, con una fidelidad documentada frente a la version BF16 mediante metricas de divergencia KL y acuerdo top-1 sobre WikiText-2, conversacion y textos largos. La licencia Apache 2.0 heredada del modelo base permite uso comercial sin las restricciones habituales de otros modelos de su clase.

El modelo se publica bajo el identificador `Xylolabs/KORMo-Web-11B-MLX-4bit`, con 508 descargas registradas en el momento de redactar esta ficha y fecha de actualizacion de 24 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder de estilo Llama (pesos de solo texto; el modelo base es vision-lenguaje) |
| Parametros totales | 10,76B (segun descripcion del propietario del repositorio; recuento no verificado por Hugging Face) |
| Parametros activos | no disponible (no es un MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits en formato MLX |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento
El modelo es un decodificador transformer de estilo Llama con 10,76B parametros, del que se han publicado los pesos de solo texto cuantizados a 4 bits en formato MLX. La cuantizacion se ha realizado dentro del ecosistema MLX de Apple (`library_name: mlx`), lo que permite su ejecucion sobre Apple Silicon a traves de `mlx-lm`. El repositorio declara el modelo base `KORMo-VL/KORMo-Web-11B` con la relacion `quantized`, y el pipeline original es `image-text-to-text`, si bien la cuantizacion publicada no incluye componentes de vision y funciona como modelo de texto puro.

No se han proporcionado datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni el proceso de alineamiento (RLHF/DPO). La unica informacion de calidad de la cuantizacion es la tabla de fidelidad frente a BF16: para la variante 4-bit se reporta una divergencia KL de 0,048169 y un acuerdo top-1 del 90,309 % en WikiText-2; 0,101587 de KL y 90,059 % en chat; y 0,037632 de KL y 91,113 % en texto largo. Como referencia, la version 8-bit del mismo autor alcanza acuerdos top-1 superiores al 98,74 % en las tres tareas con 11,43 GB de peso.

## Capacidades
- Generacion de texto conversacional en coreano e ingles.
- Generacion autoregresiva con el muestreo y parametros de decodificacion soportados por `mlx-lm`.
- Sistema de chat: la model card documenta explicitamente el uso via `mlx_lm.chat`, lo que implica compatibilidad con plantillas de conversacion.
- Inferencia local en Apple Silicon sin dependencias CUDA.
- Capacidades de vision: no disponibles en estos pesos; aunque el modelo base es vision-lenguaje, esta cuantizacion contiene solo los pesos de lenguaje.
- Tool calling / function calling: no documentado en la informacion disponible.
- Razonamiento multi-paso o modo de pensamiento: no documentado.

## Casos de uso
- Asistente conversacional local en coreano e ingles sobre Mac: usando `mlx_lm.chat` el modelo puede gestionar diálogos multi-turno completamente en local, sin conexion a servicios externos, aprovechando la cuantizacion 4-bit para reducir la huella en memoria.
- Prototipado y evaluacion de aplicaciones en Apple Silicon: el modelo permite experimentar con un LLM de ~11B en un Mac antes de decidir el despliegue en un entorno productivo con GPU dedicada, gracias a que las metricas de fidelidad frente a BF16 (top-1 alrededor del 90 %) son conocidas y acotadas.
- Generacion de contenido en coreano e ingles en herramientas de escritorio: integrable mediante `mlx-lm` en aplicaciones locales de escritura, resumen o traduccion entre ambos idiomas, donde la ausencia de dependencias CUDA simplifica la distribucion.
- Analisis de textos largos enローカル: la model card reporta la mejor fidelidad de cuantizacion en la tarea de texto largo (KL 0,037632, top-1 91,113 %), lo que la hace adecuada para resumen y extraccion sobre documentos extensos cuando se ejecuta en local.
- Backends de chat con requisitos de privacidad: para organizaciones que no pueden enviar datos a APIs externas, ofrece un modelo enormedio de ~11B con pesos descargables y licencia permisiva Apache 2.0 para su despliegue interno.
- Evaluacion comparativa de esquemas de cuantizacion: al publicarse junto a versiones 8-bit y metrizaciones de fidelidad documentadas, sirve como referencia para estudiar el equilibrio entre calidad y tamano de pesos en inferencia local.

## Benchmarks y rendimiento
La model card proporciona resultados de fidelidad de cuantizacion frente a BF16, no benchmarks de tareas estandar como MMLU o HumanEval.

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Texto largo KL | Texto largo top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 6,56 GB | 0,048169 | 90,309 % | 0,101587 | 90,059 % | 0,037632 | 91,113 % |
| Xylolabs MLX 8-bit | 11,43 GB | 0,000651 | 98,740 % | 0,001227 | 98,804 % | 0,000587 | 98,900 % |

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otras tareas de evaluacion).

## Requisitos de hardware
- VRAM/unified memory estimada para inferencia: aproximadamente 6,6-8 GB de memoria unificada para los pesos en 4 bits segun el tamano del repositorio (6,6 GB), mas overhead de activaciones y KV cache no documentado.
- GPU recomendadas: Apple Silicon con memoria unificada suficiente (los chips M-series con 16 GB o mas pueden alojar los pesos con margen); no aplica CUDA (H100/A100) porque el formato es MLX.
- Coloca en constructor GPU, no en profesional:Dado que el formato es MLX, no se ha documentado el despliegue en GPU discretas de NVIDIA o AMD; si cabe en Mac con 16 GB o mas y probablemente en modelos con 8-12 GB de memoria unificada si se reduce el contexto.
- Opciones de despliegue: `mlx-lm` (comandos `mlx_lm.generate` y `mlx_lm.chat`, version recomendada 0.32.2); no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/KORMo-Web-11B-MLX-4bit | 10,76B | no disponible | KL 0,048 / top-1 90,3 % en WikiText-2 frente a BF16 | Apache 2.0 | Hugging Face, formato MLX |
| Xylolabs/KORMo-Web-11B-MLX-8bit | 10,76B | no disponible | KL 0,00065 / top-1 98,74 % en WikiText-2 frente a BF16 | Apache 2.0 | Hugging Face, formato MLX |
| KORMo-VL/KORMo-Web-11B (base) | 10,76B | no disponible | referencia BF16 para la cuantizacion | Apache 2.0 | Hugging Face, vision-lenguaje |

No se dispone de datos en la informacion proporcionada sobre otros modelos de la misma categoria (tamano o tarea) para realizar una comparativa de rendimiento entre familias.

## Limitaciones y advertencias
- Solo texto: la cuantizacion no incluye la torre de vision del modelo base, por lo que no puede procesar imagenes aunque el pipeline declarado sea `image-text-to-text`.
- Cuantizacion agresiva: la perdida de calidad frente a BF16 es apreciable (top-1 del 90,3 % en WikiText-2 frente a 98,7 % en 8-bit); para tareas sensibles a la precision puede ser preferible la variante 8-bit.
- Idiomas limitados: la model card solo declara coreano e ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- Riesgo de alucinacion: no se documentan evaluaciones de veracidad ni tasas de alucinacion.
- Licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar el LICENSE del repositorio y las condiciones del modelo base.
- Entorno de ejecucion restringido: requiere `mlx-lm` y hardware Apple Silicon; no se documenta compatibilidad con ecosistemas CUDA ni con servidores de inferencia de produccion como vLLM.
- Numero de parametros no verificado por la plataforma y ausencia de documentacion sobre contexto maximo, tokens de entrenamiento y proceso de alineamiento.
- Fecha de sustitucion de pesos en el changelog (2026-12-02) sugiere que derivados previos pueden no ser equivalentes.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Xylolabs/KORMo-Web-11B-MLX-4bit
- Modelo base: https://huggingface.co/KORMo-VL/KORMo-Web-11B
- Variante 8-bit: https://huggingface.co/Xylolabs/KORMo-Web-11B-MLX-8bit
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/kormo-web-11b-mlx-4bit/
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de utilidades de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Metricas completas (BENCHMARKS.md): https://huggingface.co/Xylolabs/KORMo-Web-11B-MLX-4bit/blob/main/BENCHMARKS.md
