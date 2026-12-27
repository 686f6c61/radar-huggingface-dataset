# Xylolabs/Qwen2.5-14B-Instruct-MLX-8bit

## Resumen
Xylolabs/Qwen2.5-14B-Instruct-MLX-8bit es una cuantizacion en 8 bits para Apple MLX del modelo Qwen2.5-14B-Instruct, desarrollado originalmente por Alibaba Qwen. Xylolabs empaqueta los pesos en formato MLX safetensors para su ejecucion nativa en Apple Silicon mediante la libreria mlx-lm, con pesos de 8 bits por grupo de 64 y normas, escalas y sesgos en BF16.

El modelo resuelve el problema de ejecutar un LLM de 14 mil millones de parametros en equipos Mac con memoria unificada limitada, manteniendo una fidelidad numerica alta respecto a la referencia BF16. Segun la model card, la cuantizacion 8-bit alcanza una divergencia KL media de 0,001753 y un acuerdo top-1 del 97,45 % frente a la referencia BF16 en WikiText-2, con un tamano de 15,69 GB.

Es relevante ahora porque permite desplegar localmente en MacBook, Mac mini y Mac Studio un modelo conversacional de la familia Qwen2.5 con ventana de contexto de hasta 32K tokens, sin depender de CUDA ni de servicios en la nube. El repositorio cuenta con 315 descargas y no tiene likes, lo que indica un uso emergente en la comunidad Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso Qwen2 (base Qwen/Qwen2.5-14B-Instruct) |
| Parametros totales | 14B (segun la denominacion del modelo base; recuento no verificado en el repo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 32K tokens segun la tabla de hardware de la model card |
| Tipos de cuantizacion | 8-bit affine con group size 64, normas/escalas/sesgos en BF16 |
| Idiomas soportados | no disponible en la informacion proporcionada (heredados de Qwen2.5: multilingue) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento
El modelo base Qwen/Qwen2.5-14B-Instruct es un transformer denso de la familia Qwen2, con 14B parametros y entrenamiento de instrucciones conversacionales realizado por Alibaba Qwen. La model card del autor no detalla datos de entrenamiento (numero de tokens, composicion del dataset, RLHF/DPO), por lo que estos datos figuran como no disponibles en la informacion proporcionada.

La innovacion de esta ficha es la cuantizacion: Xylolabs aplica una cuantizacion 8-bit affine con group size 64 sobre los pesos del modelo base (commit `cf98f3b3`), manteniendo normas, escalas y sesgos en BF16. La model card reporta divergencia KL media y acuerdo top-1 frente a la referencia BF16 en WikiText-2 y prosa reservada, y empareja esta variante 8-bit con una 4-bit (OBS) del mismo modelo para comparativa de precision y tamano.

## Capacidades
- Generacion de texto conversacional en el formato instruct del modelo base Qwen2.5.
- Razonamiento de multiples pasos y resolucion de problemas, heredado del modelo base.
- Generacion y comprension de codigo, segun las capacidades de Qwen2.5-14B-Instruct.
- Matematicas y tareas de conocimiento general del base model.
- Soporte multilingue (heredado del base model; la model card no lista idiomas concretos).
- Ejecucion local en Apple Silicon mediante mlx-lm, sin GPU CUDA.
- Contexto largo de hasta 32K tokens en equipos con 36 GB o mas de memoria unificada.

## Casos de uso
- Asistente conversacional local en MacBook Pro: ejecutar un chatbot en mlx-lm con 8K de contexto en 24 GB de memoria unificada, util para usuarios que priorizan privacidad y no quieren enviar datos a servicios en la nube.
- Generacion de codigo en estaciones de trabajo Apple Silicon: integrar el modelo en flujos de autocompletado o revision de codigo usando mlx-lm como backend local, aprovechando las capacidades de programacion de Qwen2.5-14B-Instruct.
- Analisis de documentos largos en Mac Studio: con 32K de contexto en configuraciones de 48 GB o mas, procesar informes, contratos o documentacion tecnica sin dividir manualmente el texto.
- Prototipado de agentes conversacionales: el modelo puede actuar como cerebro de agentes locales en macOS, con inferencia totalmente offline y sin coste por token.
- Investigacion y experimentacion academica: comparar precision 8-bit frente a BF16 y 4-bit usando las metricas KL y top-1 reportadas, sin necesidad de infraestructura CUDA.
- Despliegue en Mac mini como servidor de desarrollo: atender peticiones de generacion de texto en una red local con 24 GB de memoria unificada y 8K de contexto.
- Evaluacion de calidad de cuantizacion: usar la pareja 8-bit/4-bit del autor para estudiar el compromiso entre tamano (15,69 GB frente a 8,54 GB) y fidelidad numerica.

## Benchmarks y rendimiento
La model card reporta metricas de fidelidad de cuantizacion frente a la referencia BF16:

| Quant | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 15,69 GB | 0,001753 | 97,45 % | 0,000887 | 98,16 % |
| Xylolabs MLX 4-bit (OBS) | 8,54 GB | 0,070046 | 90,07 % | 0,020581 | 94,17 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- Memoria unificada: 24 GB para 8K de contexto; 36 GB o mas para 32K de contexto (segun la tabla de la model card).
- Equipos validados: MacBook Pro, Mac mini (24-48 GB), Mac Studio (48-128 GB) y Mac Studio Ultra (256 GB).
- No cabe en GPU consumer CUDA (RTX, A100, H100): el formato y la libreria son exclusivos de Apple Silicon via MLX.
- Despliegue: mlx-lm (`mlx_lm.generate --model Xylolabs/Qwen2.5-14B-Instruct-MLX-8bit --prompt "Hello"`). No hay soporte indicado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-14B-Instruct-MLX-8bit | 14B (base) | hasta 32K | 15,69 GB | Apache-2.0 | Hugging Face, MLX |
| Xylolabs/Qwen2.5-14B-Instruct-MLX-4bit | 14B (base) | no disponible | 8,54 GB | Apache-2.0 | Hugging Face, MLX |
| Qwen/Qwen2.5-14B-Instruct (BF16) | 14B | 32K+ (base) | no disponible en esta ficha | Apache-2.0 | Hugging Face |

La ventaja de la variante 8-bit frente a la 4-bit es una fidelidad numerica muy superior (KL 0,001753 frente a 0,070046 en WikiText-2) a cambio de casi el doble de tamano. Frente a la referencia BF16, reduce el peso para que quepa en Mac de 24 GB con contexto de 8K.

## Limitaciones y advertencias
- Sesgos conocidos del modelo base Qwen2.5: no detallados en la informacion proporcionada.
- Riesgo de alucinacion inherente a modelos de 14B en tareas abiertas; no se han publicado evaluaciones de fiabilidad en esta ficha.
- Idiomas soportados no especificados en el repositorio; la calidad multilingue depende del modelo base.
- Contexto efectivo limitado a 8K en equipos de 24 GB de memoria unificada; 32K requiere 36 GB o mas.
- Exclusivo para Apple Silicon con MLX; no es ejecutable en CUDA ni en CPU convencional sin conversion adicional.
- Licencia Apache-2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base Qwen2.5-14B-Instruct.
- El recuento de parametros no esta verificado en el repositorio; el tamano del repo (15,7 GB) corresponde a los pesos cuantizados, no al modelo en BF16.
- Repositorio con 315 descargas y 0 likes: ecosistema de soporte y validacion comunitaria limitados.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
- Variante 4-bit: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-MLX-4bit
- Guia Model Zoo: https://modelzoo.xylolabs.com/m/qwen2.5-14b-instruct-mlx-8bit/
- mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio Xylolabs tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
