# Xylolabs/Qwen3-4B-SafeRL-MLX-8bit

## Resumen

Qwen3-4B-SafeRL-MLX-8bit es una cuantizacion de 8 bits en formato MLX del modelo Qwen/Qwen3-4B-SafeRL, publicada por Xylolabs. Se trata de una version optimizada para ejecucion local en Apple Silicon (chips M1, M2, M3, M4 y superiores) mediante la libreria MLX y, en concreto, a traves de mlx-lm. La cuantizacion reduce el peso del modelo a aproximadamente 4,27 GB en disco, permitiendo su despliegue en equipos con 16 GB de memoria unificada o mas.

El modelo base Qwen3-4B-SafeRL es un modelo de 4.000 millones de parametros de la familia Qwen3, ajustado con tecnicas de aprendizaje por refuerzo orientadas a seguridad (SafeRL). La variante MLX-8bit conserva un rendimiento muy cercano al de la referencia en BF16: la divergencia KL media en WikiText-2 es de 0,002046 y la coincidencia top-1 del token alcanza el 97,74 % segun la model card.

La relevancia actual radica en que ofrece una opcion de cuantizacion de alta fidelidad para Macs, con una ventana de contexto de 32K segun la informacion del autor, licencia Apache 2.0 y una integracion sencilla mediante un unico comando de `mlx_lm.generate`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3) |
| Parametros totales | Aproximadamente 4.000 millones (modelo base Qwen3-4B; recuento no verificado) |
| Parametros activos | No disponible (no es MoE segun la informacion del modelo) |
| Longitud de contexto | 32K (segun la tabla de hardware de la model card) |
| Tipos de cuantizacion | 8 bits (MLX); el autor publica tambien variantes de 6 bits, 4 bits y 3 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo subyacente pertenece a la familia Qwen3, con arquitectura transformer de aproximadamente 4.000 millones de parametros. El ajuste SafeRL del modelo base implica un proceso de aprendizaje por refuerzo orientado a reducir comportamientos no deseados y mejorar la seguridad de las respuestas. No se dispone en la informacion proporcionada de datos concretos sobre el numero de tokens de entrenamiento, la composicion del dataset ni los metodos exactos de alineacion empleados en el modelo base.

La contribucion especifica de Xylolabs es la cuantizacion a 8 bits con el framework MLX de Apple, disenada para Apple Silicon. Segun la model card, la cuantizacion de 8 bits mantiene una divergencia KL media frente a la referencia BF16 de 0,002046 en WikiText-2 (97,74 % de coincidencia top-1), 0,001606 en datos de chat (98,28 % top-1) y 0,002007 en prosa reservada (97,58 % top-1). El autor publica tambien una variante de 6 bits con tamano de 3,366 GB y KL de 0,004809, y variantes de 4 y 3 bits por debajo de 4,5 bits por peso.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline text-generation, etiqueta conversational).
- Razonamiento y seguimiento de instrucciones propios de la familia Qwen3, incluyendo modo de pensamiento si el modelo base lo expone (no confirmado en la informacion disponible).
- Generacion de codigo y matematicas, heredadas del modelo base Qwen3.
- Soporte de etiquetas think del modelo base Qwen3 (la model card no detalla su manejo en la variante MLX).
- Ejecucion local en Apple Silicon mediante MLX y mlx-lm.
- Idiomas: no disponibles en la informacion proporcionada (el modelo base Qwen3 suele ser multilingue, pero no se confirma aqui).
- Tool calling y soporte de agentes: no confirmado en la informacion disponible.
- Vision y audio: no soportados (modelo de texto).

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede gestionar conversaciones multi-turno con hasta 32K tokens de contexto en equipos con 16 GB de memoria unificada, sin enviar datos a la nube.
- Generacion de codigo en entornos de desarrollo en Apple Silicon: al integrarse con mlx-lm, puede usarse para autocompletar, refactorizar o explicar codigo en editores locales y pipelines de desarrollo.
- Prototipado de aplicaciones de IA en Mac sin GPU dedicada: permite a desarrolladores probar prompts, evaluar ajustes y depurar respuestas antes de pasar a modelos mayores en servidor.
- Atencion al cliente automatizada en local: gracias a su ajuste SafeRL, es adecuado para asistentes con requisitos de seguridad en las respuestas y despliegue privado en equipos Apple.
- Analisis y resumen de documentos largos: la ventana de 32K permite procesar informes, contratos o articulos extensos completos en una sola pasada.
- Investigacion academica y evaluacion de cuantizaciones: la model card publica divergencias KL y tasas de coincidencia top-1 frente a BF16, lo que lo hace util como referencia para estudios sobre cuantizacion en MLX.
- Educacion y tutoria en local: puede ejecutarse en portatiles sin conexion para explicar conceptos, resolver ejercicios matematicos y apoyar el aprendizaje de programacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor si publica metricas de fidelidad de cuantizacion frente a la referencia BF16:

| Cuantizacion | Tamano (GB) | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 4,274 | 0,002046 | 97,74 % | 0,001606 | 98,28 % | 0,002007 | 97,58 % | No disponible |
| Xylolabs MLX 6-bit | 3,366 | 0,004809 | 96,97 % | 0,004280 | 97,65 % | 0,004101 | 97,15 % | 7/7 |
| Xylolabs MLX 4-bit | 2,318 | 0,064354 | 88,68 % | 0,061976 | 90,41 % | 0,066913 | 88,16 % | 6/7 |
| Xylolabs MLX 3-bit | 1,713 | 0,244273 | 80,23 % | 0,210908 | 82,47 % | 0,220540 | 79,49 % | 6/7 |

La variante de 8 bits presenta la menor divergencia KL y la mayor coincidencia top-1 del conjunto evaluado.

## Requisitos de hardware

- VRAM/memoria unificada: aproximadamente 4,3 GB en disco para los pesos; la model card indica compatibilidad con equipos desde 16 GB de memoria unificada para contexto de 32K.
- GPU recomendadas: exclusivamente Apple Silicon (MacBook Air, MacBook Pro, Mac mini, Mac Studio con chips de la serie M).
- Cabe en GPU consumer: si, en cualquier Mac con Apple Silicon y 16 GB o mas de memoria unificada.
- Opciones de despliegue: MLX y mlx-lm (`mlx_lm.generate`); no es compatible directamente con llama.cpp, vLLM ni TGI por el formato MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Contexto soportado segun hardware: 32K en todos los equipos listados en la model card (desde 16 GB hasta 256 GB).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento frente a BF16 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Qwen3-4B-SafeRL-MLX-8bit | ~4B | 32K | KL 0,002046 en WikiText-2 | Apache 2.0 | Hugging Face (MLX) |
| Xylolabs Qwen3-4B-SafeRL-MLX-6bit | ~4B | 32K | KL 0,004809 en WikiText-2 | Apache 2.0 | Hugging Face (MLX) |
| Xylolabs Qwen3-4B-SafeRL-MLX-4bit | ~4B | 32K | KL 0,064354 en WikiText-2 | Apache 2.0 | Hugging Face (MLX) |
| Qwen/Qwen3-4B-SafeRL (BF16) | ~4B | 32K (segun modelo base) | Referencia | Apache 2.0 | Hugging Face |

Los datos de rendimiento en tareas estandar (MMLU, HumanEval, GSM8K) de estas variantes no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion de 8 bits introduce una pequena degradacion frente a BF16 (KL de 0,002046 en WikiText-2), apreciable en tareas de alta precision.
- Solo funciona en Apple Silicon con MLX; no es ejecutable en GPU NVIDIA ni en formatos GGUF, vLLM o TGI.
- Los datos sobre idiomas soportados no estan disponibles en la informacion proporcionada; no se puede confirmar el rendimiento multilingue.
- No se han publicado resultados de benchmarks estandar ni evaluaciones de seguridad independientes de esta variante cuantizada.
- El ajuste SafeRL no elimina el riesgo de alucinacion ni de respuestas inapropiadas; en produccion conviene anadir filtros y validacion.
- El modelo tiene 0 likes y 239 descargas en el momento de la consulta, lo que indica una adopcion limitada y poca validacion comunitaria.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen/Qwen3-4B-SafeRL.
- El contexto de 32K depende de la memoria unificada disponible; con prompts muy largos en equipos de 16 GB puede haber presion de memoria.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-SafeRL-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-SafeRL
- Variante 6 bits: https://huggingface.co/Xylolabs/Qwen3-4B-SafeRL-MLX-6bit
- Variante 4 bits: https://huggingface.co/Xylolabs/Qwen3-4B-SafeRL-MLX-4bit
- Variante 3 bits: https://huggingface.co/Xylolabs/Qwen3-4B-SafeRL-MLX-3bit
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-4b-saferl-mlx-8bit/
- Repositorio ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio Xylolabs tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
