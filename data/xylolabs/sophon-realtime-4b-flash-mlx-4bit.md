# Xylolabs/Sophon-Realtime-4B-Flash-MLX-4bit

## Resumen

Sophon-Realtime-4B-Flash-MLX-4bit es una cuantizacion en 4 bits para Apple Silicon MLX del modelo base adventists-ai/Sophon-Realtime-4B-Flash, publicada por Xylolabs. Se distribuye en formato MLX con pesos safetensors cuantizados en precision mixta (4/6/8 bits con grupos de 64 y afines, y normas, escalas y sesgos en BF16), con un tamano de repositorio de 2,3 GB. Su pipeline declarado es text-generation con orientacion conversacional.

El modelo resuelve el problema de ejecutar un modelo de aproximadamente 4.000 millones de parametros en equipos Mac con memoria unificada moderada (desde 16 GB), manteniendo una fidelidad frente a la referencia BF16 de aproximadamente el 89 % de acuerdo top-1 en WikiText-2 y prose retenida. Conviene senalar que la model card indica explicitamente que la longitud de contexto soportada por la cuantizacion es de 32K en todos los perfiles de hardware listados.

Es relevante ahora porque los modelos conversacionales de 4B requieren despliegues locales con baja latencia y memoria contenida en portatiles y mini-PC con Apple Silicon. La publicacion incluye metricas cuantitativas de divergencia KL y acuerdo top-1 frente al modelo BF16, lo que permite evaluar de forma objetiva el coste de la cuantizacion 4-bit frente a la variante 8-bit del mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer (familia qwen3, segun tags), modelo base adventists-ai/Sophon-Realtime-4B-Flash |
| Parametros totales | aproximadamente 4B (segun nombre del modelo; no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 32K |
| Tipos de cuantizacion | affine mixta 4-bit/6-bit/8-bit con grupos de 64, normas, escalas y sesgos en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (cuantizado) |

## Arquitectura y entrenamiento

El modelo del que deriva la cuantizacion es Sophon-Realtime-4B-Flash de adventists-ai, etiquetado con la arquitectura qwen3, y la cuantizacion emplea la libreria MLX de Apple junto a un esquema de precision mixta. Segun la model card, los pesos se cuantizan con affine de grupo 64 combinando capas a 4, 6 y 8 bits, mientras que las normas, escalas y sesgos se mantienen en BF16. El autor no detalla el entrenamiento del modelo base (tokens, composicion del dataset, uso de RLHF o DPO) en la informacion disponible.

La innovacion destacable es el esquema de cuantizacion de Xylolabs, que reporta metricas de fidelidad frente a BF16 sobre WikiText-2 y texto en prosa retenida, tanto de divergencia KL como de acuerdo top-1. Ademas, el modelo incluye una variante 8-bit (Xylolabs/Sophon-Realtime-4B-Flash-MLX-8bit) para comparar la perdida de calidad a coste de memoria.

## Capacidades

- Generacion de texto en modo conversacional (pipeline text-generation).
- Razonamiento y respuesta multi-turno si el modelo base lo admite; no hay detalle explicito en la informacion disponible.
- Ejecucion local en Apple Silicon mediante MLX.
- Soporte de cuantizacion mixta orientada a reducir memoria manteniendo calidad.
- Capacidades multilingues: no disponibles.
- Tool calling, agentes, vision, audio o modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Asistentes conversacionales locales en Mac: el modelo puede ejecutarse en MacBook Air o Mac mini de 16 GB con contexto de 32K, lo que permite mantener conversaciones largas sin salir del equipo.
- Prototipado de chatbots en portatiles: con un repo de 2,3 GB y la CLI de mlx_lm, se puede lanzar un asistente de desarrollo en minutos en hardware Apple Silicon.
- Procesado de documentos de hasta 32K tokens en local: resumenes y extraccion de informacion sobre contratos o textos tecnicos sin depender de la nube.
- Asistencia de codigo en editor local: aunque no se documenta tool calling, el modelo puede utilizarse como generador de texto asistido en flujos de desarrollo con MLX.
- Evaluacion comparativa de cuantizaciones: investigadores pueden medir divergencia KL y acuerdo top-1 frente a BF16 y frente a la variante 8-bit para decidir el equilibrio memoria/calidad.
- Despliegue embebido en aplicaciones macOS: integracion via mlx_lm en apps nativas o servicios locales con baja huella de memoria (2,3 GB en disco, encaje desde 16 GB de memoria unificada).
- Demonstraciones offline y educativas: el modelo permite ensenar inferencia de LLM sin infraestructura GPU dedicada, usando un solo ordenador Apple.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de la cuantizacion frente al modelo BF16 de referencia:

| Cuantizacion | Tamano | KL WikiText-2 | Top-1 WikiText-2 | KL held-out | Top-1 held-out |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit OBS (4/6/8-bit mixta, g=64, normas/escalas/sesgos BF16) | 2,32 GB | 0,050297 | 88,89 % | 0,055977 | 89,49 % |
| Xylolabs MLX 8-bit | 4,27 GB | 0,0014254 | 97,81 % | 0,0014369 | 98,25 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Memoria: 2,3 GB de tamano de repositorio; encaje en Apple Silicon desde 16 GB de memoria unificada segun la model card.
- Contexto soportado: 32K en todos los perfiles de hardware recomendados por el autor.
- Cualquier Mac con 16 GB o mas: MacBook Air, Mac mini, MacBook Pro, Mac Studio y Mac Studio Ultra.
- GPU dedicadas (NVIDIA, AMD) y CUDA: no aplica, el formato es MLX para Apple Silicon.
- Despliegue: libreria mlx y mlx_lm (CLI `mlx_lm.generate`).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Sophon-Realtime-4B-Flash-MLX-4bit | ~4B | 32K | MLX safetensors 4-bit mixto | Apache 2.0 | 319 descargas, 1 like |
| Xylolabs/Sophon-Realtime-4B-Flash-MLX-8bit | ~4B | no disponible | MLX safetensors 8-bit | no disponible | enlazada en la model card |
| adventists-ai/Sophon-Realtime-4B-Flash (base) | ~4B | no disponible | no disponible (referencia BF16) | no disponible | origen de la cuantizacion |

## Limitaciones y advertencias

- La cuantizacion 4-bit introduce perdida de calidad medible: acuerdo top-1 del 88,89 % frente a BF16 en WikiText-2 y 89,49 % en held-out, muy inferior al 97,8-98,2 % de la variante 8-bit.
- No se documentan los datos de entrenamiento ni sesgos conocidos del modelo base.
- No se especifican los idiomas soportados; el rendimiento fuera de ingles es desconocido.
- Solo se ejecuta en Apple Silicon con MLX; no es portable a vLLM, llama.cpp, Ollama o TGI.
- La etiqueta "realtime" del nombre puede sugerir optimizacion para baja latencia, pero no se proporcionan cifras de latencia o throughput.
- Licencia Apache 2.0 declarada en la model card; conviene revisar la licencia del modelo base adventists-ai/Sophon-Realtime-4B-Flash antes de uso comercial.
- El recuento de parametros no esta verificado por el autor y no debe inferirse de los tamanos de peso.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Sophon-Realtime-4B-Flash-MLX-4bit
- Variante 8-bit: https://huggingface.co/Xylolabs/Sophon-Realtime-4B-Flash-MLX-8bit
- Modelo base: https://huggingface.co/adventists-ai/Sophon-Realtime-4B-Flash
- Guia de uso (Model Zoo): https://modelzoo.xylolabs.com/m/sophon-realtime-4b-flash-mlx-4bit/
- Repositorio de mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: https://huggingface.co/Xylolabs/Sophon-Realtime-4B-Flash-MLX-4bit/blob/main/BENCHMARKS.md
