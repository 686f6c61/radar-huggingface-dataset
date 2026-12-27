# Xylolabs/Mistral-7B-v0.3-MLX-3bit

## Resumen

Mistral-7B-v0.3-MLX-3bit es una distribucion cuantizada a 3 bits en formato MLX del modelo base Mistral-7B-v0.3 de Mistral AI, publicada por Xylolabs. El modelo original es un transformer decoder-only de 7.300 millones de parametros con vocabulario ampliado a 32.768 tokens respecto a la version 0.2. La cuantizacion a 3 bits reduce el peso del repositorio a 3,5 GB, lo que permite ejecutar inferencia en equipos con Apple Silicon y memoria unificada limitada.

La relevancia de esta ficha radica en que ofrece una alternativa de bajo consumo de memoria para desplegar un modelo de 7B en portatiles y equipos de sobremesa Mac, a cambio de una degradacion medible en calidad frente a la referencia BF16. Xylolabs publica metricas de divergencia KL y acuerdo top-1 frente al modelo en BF16 para distintas cuantizaciones (3, 4, 6 y 8 bits), lo que facilita la eleccion segun el presupuesto de memoria.

El repositorio tiene 1.006 descargas y 0 likes en el momento de la consulta. La libreria declarada es mlx y la licencia es Apache 2.0. No se dispone de datos sobre idiomas soportados declarados explicitamente en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Mistral-7B-v0.3) |
| Parametros totales | 7.300 millones (modelo base); recuento del repo sin verificar |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | 3 bits (MLX); el autor publica tambien variantes de 4, 6 y 8 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX + safetensors; tamano del repo 3,5 GB |

## Arquitectura y entrenamiento

El modelo subyacente es Mistral-7B-v0.3, un transformer decoder-only con atencion completa, derivado de Mistral-7B-v0.2 y con el vocabulario ampliado a 32.768 tokens. Esta version cuantizada ha sido convertida y cuantizada por Xylolabs a 3 bits para el framework MLX de Apple, que ejecuta operaciones sobre las GPU de Apple Silicon mediante Metal.

La model card no detalla el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO). Tampoco se especifica el metodo exacto de cuantizacion empleado por Xylolabs (por ejemplo, cuantizacion uniforme con escala o grupos). Si se documentan metricas de degradacion frente a la referencia BF16: divergencia KL en WikiText-2 de 0,057627, en un conjunto de chat de 0,044853 y en un conjunto held-out de 0,040110, con acuerdo top-1 del 89,64 %, 90,94 % y 90,55 % respectivamente. El autor indica que esta variante es para uso con memoria limitada, por debajo de 4,5 bits por peso.

## Capacidades

- Generacion de texto autoregresiva sobre el modelo base Mistral-7B-v0.3.
- Herramientas de ejecucion mediante mlx-lm (`mlx_lm.generate`).
- Inferencia local en Apple Silicon con GPU Metal.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extenso en la informacion disponible.
- Las capacidades multilingues no estan detalladas en la model card.

## Casos de uso

- Inferencia local en portatiles Mac con memoria unificada limitada: el modelo pesa 3,5 GB, lo que permite cargarlo en equipos con 8 GB o 16 GB de memoria unificada y dejar margen para el sistema operativo y el contexto.
- Prototipado rapido de aplicaciones de generacion de texto en entornos de desarrollo con Apple Silicon, usando `mlx_lm.generate` sin necesidad de GPU dedicada.
- Evaluacion comparativa de cuantizacion en pipelines de investigacion: el autor publica metricas KL frente a BF16, lo que permite integrar el modelo en experimentos sobre impacto de la precision en la calidad.
- Generacion de texto en herramientas de escritorio para macOS: el modelo puede embeberse en aplicaciones nativas mediante mlx-lm para redaccion asistida, resumen o completado de texto.
- Experimentos pedagogicos sobre cuantizacion de LLM: el rango de variantes de 3 a 8 bits publicadas por el mismo autor facilita demostrar el compromiso memoria-calidad con datos medibles.
- Servicios de bajo caudal en entornos sin GPU NVIDIA: la cuantizacion de 3 bits reduce el coste de memoria frente a BF16, adecuada para cargas ligeras y no criticas donde la calidad degradada es aceptable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor publica metricas de fidelidad de cuantizacion frente a la referencia BF16:

| Variante | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit | 3,53 GB | 0,057627 | 89,64 % | 0,044853 | 90,94 % | 0,040110 | 90,55 % | 7/7 |
| Xylolabs MLX 4-bit | 4,20 GB | 0,017594 | 93,20 % | 0,012895 | 94,82 % | 0,016213 | 93,12 % | no disponible |
| Xylolabs MLX 6-bit | 6,07 GB | 0,001082 | 98,26 % | 0,000843 | 98,76 % | 0,000899 | 98,35 % | 6/7 |
| Xylolabs MLX 8-bit | 7,70 GB | 0,000534 | 98,74 % | 0,000475 | 99,06 % | 0,000659 | 98,86 % | no disponible |

## Requisitos de hardware

- VRAM/memoria estimada: 3,5 GB de pesos en disco y en memoria unificada o VRAM, mas el espacio necesario para valores intermedios y la cache KV.
- GPU recomendadas: Apple Silicon con GPU Metal (serie M) al estar en formato MLX; no se documenta compatibilidad con GPU NVIDIA o AMD en la informacion disponible.
- Cabida en hardware de consumo: si, cabe en equipos Mac con 8 GB o 16 GB de memoria unificada, segun el contexto de generacion.
- Opciones de despliegue: mlx-lm (`mlx_lm.generate` y API de Python); el modelo no esta en formato GGUF, por lo que no es directamente desplegable en llama.cpp ni Ollama sin conversion previa.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tamano | Cuantizacion | Calidad frente a BF16 (WikiText-2 top-1) | Licencia | Compatible con GGUF/Ollama |
|---|---:|---|---:|---|---|
| Xylolabs MLX 3-bit | 3,53 GB | 3 bits | 89,64 % | Apache 2.0 | No (MLX) |
| Xylolabs MLX 4-bit | 4,20 GB | 4 bits | 93,20 % | Apache 2.0 | No (MLX) |
| Xylolabs MLX 8-bit | 7,70 GB | 8 bits | 98,74 % | Apache 2.0 | No (MLX) |

No se dispone de datos comparativos con cuantizaciones GGUF de Mistral-7B-v0.3 en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 3 bits introduce una degradacion notable frente a BF16: el acuerdo top-1 cae al 89,64 % en WikiText-2, frente al 98,74 % de la version de 8 bits. El propio autor recomienda esta variante solo para entornos con memoria limitada.
- La model card del modelo base advierte de que no incluye mecanismos de moderacion; no es adecuado desplegarlo en entornos que requieran salidas filtradas sin capas adicionales.
- El modelo base es una version preentrenada sin ajuste instruccional; el comportamiento conversacional depende del prompt y no esta optimizado como asistente.
- La model card no detalla sesgos conocidos ni tasas de alucinacion.
- El recuento de parametros del repo no esta verificado y no debe usarse para inferir tamano de pesos o VRAM.
- La cuantizacion esta orientada a MLX y Apple Silicon; no se documenta compatibilidad con otras plataformas.
- La licencia Apache 2.0 permite uso comercial con las obligaciones habituales de atribucion y avisos, pero conviene revisar el fichero LICENSE del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-MLX-3bit
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-v0.3
- Variante 4 bits: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-MLX-4bit
- Variante 6 bits: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-MLX-6bit
- Variante 8 bits: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-MLX-8bit
- Guia de ejecucion: https://modelzoo.xylolabs.com/m/mistral-7b-v0.3-mlx-3bit/
- mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio Xylolabs tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- mistral-inference: https://github.com/mistralai/mistral-inference
- Metricas completas: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-MLX-3bit/blob/main/BENCHMARKS.md
