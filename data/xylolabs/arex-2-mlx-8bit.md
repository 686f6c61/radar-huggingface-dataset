# Xylolabs/AREX-2-MLX-8bit

## Resumen

AREX-2-MLX-8bit es una cuantizacion en 8 bits del modelo multimodal BAAI/AREX-2, publicada por Xylolabs para su ejecucion en Apple Silicon mediante la libreria MLX. El modelo original es un modelo de imagen-a-texto conversacional (pipeline `image-text-to-text`) basado en la arquitectura `qwen3_5`, y esta version preserva el comportamiento del modelo en BF16 con una divergencia KL media de 0,0016 sobre WikiText-2 y una tasa de acuerdo top-1 del 98,42 %.

La relevancia de esta ficha radica en que permite ejecutar un modelo multimodal de gran tamano en hardware de consumo de Apple (MacBook Pro, Mac mini, Mac Studio) sin GPU dedicada, con un peso en disco de 28,58 GB y soporte de contexto de hasta 32K tokens segun la tabla de hardware del autor. La cuantizacion emplea cuantizacion afin de 8 bits con grupo de 64 y normas, escalas y sesgos en BF16, lo que reduce el error de cuantizacion frente a esquemas mas agresivos como el 4-bit OBS del mismo autor (KL de 0,0239 en WikiText-2).

El modelo se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial, y se integra en el ecosistema `ml-explore/mlx-lm` mediante el comando `mlx_lm.generate`. No se dispone de informacion publica sobre el numero de parametros, los datos de entrenamiento ni los idiomas soportados en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (transformer multimodal imagen-texto) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 32K tokens (segun tabla de hardware del autor) |
| Tipos de cuantizacion | 8-bit affine con grupo g=64; normas, escalas y sesgos en BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria mlx) |

## Arquitectura y entrenamiento

El modelo base BAAI/AREX-2 emplea la arquitectura `qwen3_5`, etiquetada en el repositorio como `qwen3_5` y con pipeline `image-text-to-text`, lo que indica un modelo multimodal capaz de procesar imagenes y texto de forma conversacional. Esta version concreta es una cuantizacion post-entrenamiento en 8 bits realizada con cuantizacion afin por grupos de 64 elementos, manteniendo las normas, escalas y sesgos en BF16 para preservar la precision numerica en las capas mas sensibles. El proceso de cuantizacion no requiere reentrenamiento y se aplica sobre los pesos del checkpoint `d4e3502f` de BAAI/AREX-2.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni innovaciones tecnicas especificas del modelo base en la informacion proporcionada. La unica innovacion documentada por el autor de la cuantizacion es el esquema de cuantizacion afin con grupo de 64 y parametros de normalizacion en BF16, que logra una divergencia KL media de 0,001616 frente a la referencia BF16 en WikiText-2.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y otros idiomas no especificados.
- Procesamiento de imagenes y texto (pipeline `image-text-to-text`), permitiendo preguntas y respuestas sobre imagenes.
- Razonamiento y generacion de codigo: capacidades inferidas de la arquitectura qwen3_5, aunque no documentadas explicitamente en la model card.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo de razonamiento extendido (etiquetas think): no disponible en la informacion proporcionada.
- Capacidades de vision: si, por el pipeline `image-text-to-text`.

## Casos de uso

- Asistente multimodal en escritorio Apple: ejecutar el modelo localmente en un MacBook Pro o Mac Studio con 48 GB o mas de memoria unificada para responder preguntas sobre imagenes y documentos sin enviar datos a la nube, aprovechando la cuantizacion 8-bit que mantiene el 98,42 % de acuerdo top-1 con el modelo BF16.
- Analisis de capturas y documentos tecnicos: el modelo puede recibir una imagen de un diagrama o captura de pantalla y generar descripciones o respuestas textuales, util en flujos de soporte tecnico donde la privacidad de los datos es critica.
- Generacion de codigo asistida en local: integrar el modelo en editores o scripts mediante `mlx_lm.generate` para autocompletar o explicar fragmentos de codigo en entornos de desarrollo con Apple Silicon, sin depender de APIs externas.
- Prototipado de aplicaciones conversacionales multimodales: usar el modelo como backend en fase de desarrollo para validar flujos de chat con imagenes antes de migrar a un despliegue en servidor con GPU dedicada, gracias a la compatibilidad con la libreria MLX y el formato safetensors.
- Evaluacion de calidad de cuantizacion: emplear esta version 8-bit como referencia intermedia frente a la version 4-bit OBS del mismo autor para medir el impacto de la cuantizacion en tareas concretas, usando las metricas KL y top-1 publicadas como linea base.
- Investigacion en modelos multimodales en hardware de consumo: reproducir experimentos de vision-lenguaje en Mac Studio con 128 GB o 256 GB de memoria unificada, donde el modelo cabe con contexto de 32K tokens, facilitando la investigacion sin acceso a clusters de GPU.
- Despliegue en entornos air-gapped: al ser un modelo con licencia Apache 2.0 y pesos locales en safetensors, puede instalarse en redes aisladas para tareas de analisis de imagenes y texto sin conexion a internet.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de cuantizacion frente a la referencia BF16 en WikiText-2 y en prosa reservada (held-out):

| Modelo | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit (8-bit affine g=64, BF16 norms/scales/biases) | 28,58 GB | 0,001616 | 98,42 % | 0,001663 | 98,80 % |
| Xylolabs MLX 4-bit (OBS) | 15,49 GB | 0,023979 | 93,31 % | 0,047571 | 92,84 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las metricas anteriores miden unicamente la divergencia respecto al modelo BF16, no el rendimiento absoluto del modelo en tareas.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 28,58 GB de pesos en disco; el autor indica que el modelo cabe en equipos con 48 GB, 64 GB, 128 GB y 256 GB de memoria unificada con contexto de 32K tokens.
- GPU recomendadas: Apple Silicon con memoria unificada de 48 GB o superior (MacBook Pro, Mac mini, Mac Studio, Mac Studio Ultra). No se documenta soporte para GPU NVIDIA o AMD en esta version MLX.
- Cabe en GPU de consumo: si, en equipos Apple con 48 GB o mas de memoria unificada; no se indica compatibilidad con RTX 4090 u otras GPU de consumo convencionales por el formato MLX.
- Opciones de despliegue: `ml-explore/mlx-lm` mediante `mlx_lm.generate --model Xylolabs/AREX-2-MLX-8bit --prompt "Hello"`. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI para este formato.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/AREX-2-MLX-8bit | no disponible | 32K | KL 0,001616 en WikiText-2; top-1 98,42 % | apache-2.0 | Hugging Face, libreria MLX |
| Xylolabs/AREX-2-MLX-4bit | no disponible | no disponible | KL 0,023979 en WikiText-2; top-1 93,31 % | apache-2.0 | Hugging Face, libreria MLX |
| BAAI/AREX-2 (BF16) | no disponible | no disponible | Referencia BF16 | apache-2.0 | Hugging Face |

No se dispone de datos de parametros ni de contexto de los modelos comparados en la informacion proporcionada. La comparativa se limita a las metricas de fidelidad de cuantizacion publicadas por el autor.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion proporcionada; al ser una cuantizacion del modelo base, hereda los sesgos de BAAI/AREX-2.
- Riesgo de alucinacion: no se han publicado evaluaciones de alucinacion para esta version; la cuantizacion 8-bit introduce una divergencia KL de 0,0016 frente al BF16, lo que puede provocar diferencias menores en generaciones largas.
- Limitaciones de contexto o idioma: el contexto maximo documentado es de 32K tokens segun la tabla de hardware del autor; los idiomas soportados no estan disponibles en la informacion proporcionada.
- Restricciones de licencia: licencia Apache 2.0, que permite uso comercial con atribucion y sin restricciones copyleft; no se documentan restricciones adicionales.
- Caveats para produccion: el modelo esta empaquetado exclusivamente para MLX y Apple Silicon, por lo que no es directamente desplegable en infraestructura NVIDIA o AMD sin reconversion; el tamano de 28,58 GB exige al menos 48 GB de memoria unificada para contexto de 32K; no se han publicado benchmarks de tareas que permitan validar su rendimiento en aplicaciones concretas.
- La informacion de parametros del repositorio no esta verificada y no debe usarse para inferir tamano de pesos ni VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/AREX-2-MLX-8bit
- Modelo base: https://huggingface.co/BAAI/AREX-2
- Version 4-bit: https://huggingface.co/Xylolabs/AREX-2-MLX-4bit
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/arex-2-mlx-8bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
