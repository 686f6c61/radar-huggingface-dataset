# Xylolabs/KORMo-Web-11B-MLX-8bit

## Resumen

KORMo-Web-11B-MLX-8bit es una version cuantizada a 8 bits en formato MLX de KORMo-VL/KORMo-Web-11B, un modelo de lenguaje de 10,76 mil millones de parametros con arquitectura decoder estilo Llama. La publica Xylolabs mediante su pipeline de cuantizacion Tensix BFP-GPTQ y esta pensada para ejecutarse en Apple Silicon con la libreria `mlx-lm`.

Aunque el modelo base es multimodal (image-text-to-text), esta version contiene unicamente los pesos de lenguaje en MLX, orientados a inferencia de texto con `mlx-lm` en Apple Silicon. El modelo esta especializado en coreano e ingles (etiquetas `ko`, `en`) y se distribuye bajo licencia Apache 2.0, con un repositorio de 11,4 GB.

Es relevante ahora porque demuestra que la cuantizacion 8 bits en MLX mantiene una fidelidad casi identica al BF16 sobre modelos de ~11B: la divergencia KL frente a BF16 en WikiText-2 es de 0,00065, con un acuerdo de top-1 del 98,74% en WikiText-2, 98,80% en conversacion y 98,90% en textos largos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder estilo Llama (10,76B), formato MLX |
| Parametros totales | 10,76 mil millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit en MLX (existe version 4-bit del mismo autor) |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en MLX (libreria `mlx`) |

## Arquitectura y entrenamiento

El modelo base es KORMo-VL/KORMo-Web-11B, un decoder estilo Llama de 10,76 mil millones de parametros. La version de Xylolabs es una cuantizacion 8 bits de los pesos de lenguaje, producida con su pipeline Tensix BFP-GPTQ, que conserva el formato MLX para ejecucion con `mlx-lm`. No se proporciona informacion sobre el dataset de entrenamiento, el numero de tokens, la composicion de datos ni si hubo etapas de RLHF o DPO.

La innovacion tecnica destacable de esta ficha es la fidelidad de la cuantizacion 8 bits: frente a BF16, mantiene un acuerdo top-1 superior al 98,7% en las tres categorias evaluadas (WikiText-2, conversacion y texto largo) con una penalizacion de tamano moderada: 11,43 GB en 8-bit frente a 6,56 GB en la version 4-bit.

## Capacidades

- Generacion de texto y respuesta conversacional en coreano e ingles.
- Razonamiento y asistencia general de lenguaje (evaluado en WikiText-2, chat y texto largo).
- Soporte de conversacion multi-turno mediante `mlx_lm.chat`.
- Inferencia local en Apple Silicon via MLX.
- Nota: aunque el modelo base es image-text-to-text, esta version cuantizada contiene solo los pesos de lenguaje; no incluye capacidades de vision.
- Tool calling, function calling y comportamiento de agente: no disponible en la informacion proporcionada.

## Casos de uso

- Asistencia conversacional local en macOS: usar `mlx_lm.chat` para mantener conversaciones multi-turno en coreano e ingles ejecutando el modelo en un Mac con Apple Silicon, sin enviar datos a la nube.
- Generacion de texto en aplicaciones Apple Silicon: integrar `mlx-lm` en una app nativa de macOS para autocompletado o redaccion en coreano, aprovechando la fidelidad del 8-bit (98,74% top-1 en WikiText-2) para resultados cercanos a BF16 con menor huella de memoria.
- Evaluacion y prototipado de cuantizacion: usar los datos de KL y top-1 frente a BF16 para comparar estrategias de cuantizacion (8-bit vs 4-bit) en un modelo de ~11B antes de decidir despliegues en produccion.
- Procesamiento de documentos largos en coreano: con la evaluacion de texto largo (98,90% top-1, KL 0,00059 frente a BF16), es adecuado para resumir o extraer informacion de documentos extensos cuando el contexto lo permita.
- Desarrollo local sin GPU discreta: ejecutar un modelo de 11B en un Mac con memoria unificada suficiente, evitando el coste de una GPU dedicada y manteniendo una latencia razonable por la optimizacion de MLX.
- Privacidad para datos sensibles: al ejecutarse completamente en local, es apto para procesar textos confidenciales en coreano o ingles sin salida de red.

## Benchmarks y rendimiento

Evaluacion de fidelidad frente a BF16 (modelo cuantizado vs BF16 base):

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Long-text KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 11,43 GB | 0,00065 | 98,74% | 0,00123 | 98,80% | 0,00059 | 98,90% |
| Xylolabs MLX 4-bit | 6,56 GB | 0,04817 | 90,31% | 0,10159 | 90,06% | 0,03763 | 91,11% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Tamano de pesos: 11,43 GB en 8-bit (frente a 6,56 GB en la version 4-bit).
- Entorno objetivo: Apple Silicon (formato MLX); no se proporcionan estimaciones de VRAM para GPU NVIDIA.
- Opciones de despliegue: `mlx-lm` (version 0.32.2 en la guia), comandos `mlx_lm.generate` y `mlx_lm.chat`.
- Memoria: requiere al menos el tamano del repositorio (11,4 GB) mas espacio para estado y cache de contexto; no se especifica la longitud de contexto ni el margen adicional.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs MLX 8-bit (este) | 10,76B | 8-bit MLX | no disponible | Apache 2.0 | 11,43 GB, 98,74% top-1 en WikiText-2 |
| Xylolabs MLX 4-bit | 10,76B | 4-bit MLX | no disponible | Apache 2.0 | 6,56 GB, 90,31% top-1 en WikiText-2 |
| KORMo-VL/KORMo-Web-11B | 10,76B | BF16 (base) | no disponible | Apache 2.0 | Modelo base multimodal; la version de este ficha solo incluye texto |

No se dispone de comparativa frente a otros modelos de la misma categoria fuera de la familia KORMo.

## Limitaciones y advertencias

- Esta version solo contiene pesos de lenguaje: aunque el pipeline base es image-text-to-text, no incluye capacidad de vision.
- Idiomas soportados limitados a coreano e ingles; el rendimiento en otros idiomas no esta garantizado.
- No se ha publicado informacion sobre sesgos, riesgo de alucinacion ni evaluaciones de seguridad.
- La longitud de contexto no esta documentada; debe verificarse antes de usarla en tareas que dependan de ventanas largas.
- Requiere Apple Silicon para ejecucion nativa con MLX; no es directamente ejecutable en GPUs NVIDIA sin conversion de formato.
- Aunque mantiene alta fidelidad (KL 0,00065 en WikiText-2), sigue existiendo una divergencia minima frente a BF16 que puede afectar a tareas sensibles; la licencia Apache 2.0 permite uso comercial con atribucion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/KORMo-Web-11B-MLX-8bit
- Modelo base: https://huggingface.co/KORMo-VL/KORMo-Web-11B
- Version 4-bit: https://huggingface.co/Xylolabs/KORMo-Web-11B-MLX-4bit
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/kormo-web-11b-mlx-8bit/
- ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Pipeline del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
