# Xylolabs/gemma-4-E2B-MLX-3bit

## Resumen

Xylolabs/gemma-4-E2B-MLX-3bit es una cuantizacion de 3 bits en formato MLX del modelo google/gemma-4-E2B, publicada por Xylolabs. El objetivo es ofrecer una version de muy bajo peso (2,542 GB) que pueda ejecutarse en equipos Apple con memoria unificada limitada, como un MacBook Air o un Mac mini de 8 GB, donde las variantes de 4, 6 y 8 bits no caben con holgura. La cuantizacion se ha realizado con OBS/GPTQ sobre los pesos de texto del modelo base.

El paquete incluye unicamente los pesos de texto: las torres de vision y audio del modelo original se han omitido, por lo que esta variante solo sirve para generacion de texto. La libreria de referencia es mlx-lm en su version 0.32.2, y el autor proporciona metricas de divergencia KL y acuerdo top-1 frente a una referencia BF16 exacta en MLX para justificar la perdida de calidad.

La relevancia de esta ficha es doble: por un lado, documenta una opcion practica para inferencia local en hardware Apple modesto; por otro, advierte de que el salto de calidad respecto a 4 bits es muy grande (KL media de 0,1766 frente a 0,0272), por lo que su uso debe limitarse a escenarios donde la memoria sea el factor restrictivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de google/gemma-4-E2B); pesos solo de texto, sin torres de vision ni audio |
| Parametros totales | no disponible (el recuento del hub no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits afina MLX (escalas bfloat16, group size 64, embeddings/head/attention en bits superiores); OBS/GPTQ |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), libreria mlx-lm 0.32.2 |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del checkpoint google/gemma-4-E2B, no un entrenamiento nuevo. La arquitectura subyacente corresponde a la familia Gemma 4 en su variante E2B, de la que no se detallan en la informacion disponible el numero de parametros, la composicion del dataset ni si hubo fases de RLHF o DPO. El proceso de cuantizacion aplica 3 bits afinos con escalas en bfloat16 y group size 64, manteniendo embeddings, cabeza de salida y capas de atencion en precision superior para limitar la degradacion. El metodo de cuantizacion es OBS/GPTQ, que ajusta los pesos minimizando el error de reconstruccion sobre activaciones.

La innovacion tecnica destacable es la propia receta de cuantizacion y la publicacion de metricas de fidelidad frente a la referencia BF16 en MLX: divergencia KL y acuerdo top-1 sobre WikiText-2 (40 chunks de 512 tokens), un conjunto de chat (20 chunks) y un conjunto held-out (20 chunks), con bos=2. El autor indica que el formato de 3 bits queda por debajo de 4,5 bits por peso y esta pensado para uso con memoria limitada.

## Capacidades

- Generacion de texto autoregresiva en el ecosistema MLX (mlx-lm).
- Razonamiento y respuesta conversacional heredados del modelo base, con la degradacion propia de la cuantizacion a 3 bits.
- Generacion de codigo y matematicas: capacidad esperable del modelo base, aunque no se documentan evaluaciones especificas en esta variante.
- Tool calling / function calling: no documentado en la informacion disponible para esta variante.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no documentadas (idiomas no disponibles).
- Vision y audio: no soportadas, las torres correspondientes se han omitido en esta cuantizacion.

## Casos de uso

- Inferencia local en Mac con 8 GB de memoria unificada: es el escenario declarado por el autor; el peso de 2,542 GB deja margen para el runtime de MLX y el contexto en un MacBook Air o Mac mini.
- Prototipado rapido de aplicaciones de texto en Apple Silicon: permite validar prompts y flujos conversacionales sin depender de GPU dedicada ni de servicios en la nube.
- Generacion de texto offline en entornos con conectividad limitada: al ejecutarse integramente en local, sirve para borradores, resumenes y respuestas en dispositivos sin acceso a internet.
- Pruebas de regresion de pipelines MLX: util como referencia de la variante de menor memoria para comparar latencia y calidad frente a las versiones de 4, 6 y 8 bits del mismo autor.
- Educacion y experimentacion con cuantizacion: el repositorio incluye BENCHMARKS.md y accuracy-by-size.csv, lo que facilita estudiar el impacto de la precision en la fidelidad del modelo.
- Tareas de texto de baja exigencia en produccion interna: clasificacion, extraccion simple o generacion de plantillas donde un acuerdo top-1 en torno al 80-83 % sea aceptable.
- Banquito de pruebas para despliegues edge: permite medir el coste real de bajar a 3 bits antes de decidir si se necesita una variante de mayor precision.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (MLX, frente a referencia BF16 exacta, chunks de 512 tokens):

| Cuantizacion | Tamano | KL media | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 4,918 GB | 0,002538 | 0,002460 | 97,44 % | 0,002426 | 98,08 % | 0,002728 | 97,18 % | 6/7 |
| MLX 6-bit | 3,886 GB | 0,004587 | 0,004603 | 96,39 % | 0,004071 | 97,02 % | 0,005087 | 95,94 % | 7/7 |
| MLX 4-bit | 3,160 GB | 0,027182 | 0,026901 | 92,80 % | 0,026750 | 93,04 % | 0,027896 | 92,06 % | 6/7 |
| MLX 3-bit (esta variante) | 2,542 GB | 0,176556 | 0,189982 | 80,97 % | 0,166531 | 82,80 % | 0,173156 | 79,23 % | 7/7 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: unos 2,542 GB solo para pesos; con overhead de runtime MLX y contexto conviene reservar al menos 4-6 GB.
- Hardware objetivo declarado: MacBook Air o Mac mini con 8 GB de memoria unificada (escenario "tight memory").
- Para 16 GB o mas, el autor recomienda directamente la variante de 8 bits (4,918 GB).
- GPU dedicadas (A100, H100, RTX 4090): no aplicables, el formato es MLX y esta pensado para Apple Silicon.
- Despliegue: mlx-lm 0.32.2 mediante `mlx_lm.generate`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Precision | Tamano | KL media | top-1 | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Xylolabs/gemma-4-E2B-MLX-3bit | 3 bits | 2,542 GB | 0,176556 | 80,97 % | Apache 2.0 | Hugging Face |
| Xylolabs/gemma-4-E2B-MLX-4bit | 4 bits | 3,160 GB | 0,027182 | 92,80 % | Apache 2.0 | Hugging Face |
| Xylolabs/gemma-4-E2B-MLX-6bit | 6 bits | 3,886 GB | 0,004587 | 96,39 % | Apache 2.0 | Hugging Face |
| Xylolabs/gemma-4-E2B-MLX-8bit | 8 bits | 4,918 GB | 0,002538 | 97,44 % | Apache 2.0 | Hugging Face |

No se dispone de comparativas con cuantizaciones de otros autores ni con modelos de tamano equivalente en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de calidad significativa: la KL media (0,1766) es aproximadamente 6,5 veces la de 4 bits y el acuerdo top-1 cae al 80,97 %, frente al 92,80 % de 4 bits.
- Solo texto: las torres de vision y audio del modelo base se han omitido, por lo que no admite entradas multimodales.
- Sin datos de sesgos, alucinacion o idiomas: la model card no documenta evaluaciones de sesgo ni lista de idiomas soportados.
- Contexto no documentado: se desconoce la longitud de contexto efectiva tras la cuantizacion.
- Ecosistema restringido: depende de mlx-lm 0.32.2 y de hardware Apple Silicon; no hay soporte documentado para otros runtimes.
- Uso comercial: la licencia Apache 2.0 lo permite, pero conviene revisar el NOTICE y las condiciones del modelo base google/gemma-4-E2B.
- Recuento de parametros no verificado en el hub: no deben inferirse tamano real ni VRAM a partir de ese dato.
- Advertencia de produccion: el autor la presenta explicitamente como opcion para memoria limitada, no como sustituto de las variantes de mayor precision en cargas sensibles a la calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E2B-MLX-3bit
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- Variante 8 bits: https://huggingface.co/Xylolabs/gemma-4-E2B-MLX-8bit
- Variante 6 bits: https://huggingface.co/Xylolabs/gemma-4-E2B-MLX-6bit
- Variante 4 bits: https://huggingface.co/Xylolabs/gemma-4-E2B-MLX-4bit
- BENCHMARKS.md: https://huggingface.co/Xylolabs/gemma-4-E2B-MLX-3bit/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/gemma-4-E2B-MLX-3bit/blob/main/accuracy-by-size.csv
- Repositorio de la herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
