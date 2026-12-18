# Xylolabs/Hy-MT3-1.8B-MLX-4bit

## Resumen

Hy-MT3-1.8B-MLX-4bit es una cuantizacion en 4 bits del modelo de traduccion automatica tencent/Hy-MT3-1.8B, publicada por Xylolabs en formato MLX para su uso con la libreria `mlx-lm` en hardware Apple Silicon. El modelo base es un transformer denso de 1.8B parametros especializado en traduccion entre 102 idiomas, y esta variante reduce el peso del repositorio a aproximadamente 1,04 GB en cuantizacion de 4 bits.

La relevancia de esta publicacion radica en que permite ejecutar un sistema de traduccion multilingue de calidad cercana a BF16 en portatiles y equipos de sobremesa con chip Apple (M1/M2/M3/M4), sin necesidad de GPU dedicada. El autor proporciona metricas de degradacion por cuantizacion (KL frente a BF16 en WikiText-2, chat y texto reservado) y una evaluacion de traduccion con chrF++ sobre 1.200 segmentos de WMT24++ en seis direcciones.

La ficha se centra en la variante cuantizada MLX; los datos del modelo base (arquitectura interna, datos de entrenamiento, contexto) no estan detallados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | hunyuan_v1_dense (transformer denso, segun tag de Hugging Face) |
| Parametros totales | 1.8B (segun model card) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (MLX); existe variante 8 bits del mismo autor |
| Idiomas soportados | 102 idiomas, incluidos es, en, zh, ja, ko, fr, de, pt, it, ru, ar, hi, entre otros |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), repositorio de 1,0 GB |

## Arquitectura y entrenamiento

El modelo base tencent/Hy-MT3-1.8B emplea una arquitectura densa identificada en los tags como `hunyuan_v1_dense`, con 1.8B parametros y soporte para 102 idiomas. Esta variante ha sido convertida a MLX y cuantizada a 4 bits por Xylolabs. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas especificas del modelo base en la informacion proporcionada.

La cuantizacion se evalua mediante divergencia KL frente al modelo BF16 en tres conjuntos (WikiText-2, chat y texto reservado) y mediante chrF++ en seis direcciones de WMT24++ (en-zh, zh-en, en-ko, ko-en, en-ja, ja-en). El resultado de la cuantizacion 4 bits es una perdida medible de precision (KL de 0,0706 en WikiText-2, top-1 de 85,3%) frente a la variante 8 bits (KL de 0,00086, top-1 de 98,2%), con un chrF++ medio de 40,91 frente a 41,64 en 8 bits.

## Capacidades

- Traduccion automatica multilingue entre 102 idiomas, con instrucciones en prompt del tipo "Translate the following text into English...".
- Soporte de direcciones evaluadas en WMT24++: en-zh, zh-en, en-ko, ko-en, en-ja, ja-en.
- Ejecucion local en Apple Silicon mediante `mlx-lm` (version 0.32.2 en el ejemplo de la model card).
- Generacion de texto condicionada por prompt de traduccion; el modelo esta orientado a traduccion, no a tareas generales de razonamiento o codigo.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento con etiquetas think.

## Casos de uso

- Traduccion local en portatiles Apple Silicon: el modelo cabe en ~1 GB en 4 bits y se ejecuta con `mlx-lm` sin GPU dedicada, adecuado para traducir documentos o correos en equipos M1/M2/M3/M4.
- Traduccion por lotes en pipelines de contenido: integrable en scripts que invocan `mlx_lm.generate` para traducir articulos, fichas de producto o documentacion entre los 102 idiomas soportados.
- Traduccion en el borde (edge) para aplicaciones de escritorio macOS: al no requerir red ni servidor, permite ofrecer traduccion offline en apps nativas.
- Traduccion de soporte al cliente en varios idiomas: util para preprocesar tickets o mensajes en idiomas como es, en, zh, ja, ko, fr, de, antes de pasarlos a un sistema de gestion.
- Traduccion de subtitulos o transcripciones: el modelo traduce segmentos cortos con instrucciones de salida limpia ("only output the translated result"), lo que simplifica el postprocesado.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye BENCHMARKS.md con KL y chrF++, util para decidir entre 4 bits (1,04 GB) y 8 bits (1,90 GB) segun el equilibrio calidad/memoria.
- Traduccion de contenido multilingue de bajo volumen en investigacion: permite reproducir evaluaciones WMT24++ en local sin infraestructura GPU.

## Benchmarks y rendimiento

Metricas publicadas por el autor para la variante 4 bits frente a la 8 bits del mismo modelo base:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | chrF++ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 1,04 GB | 0,070610 | 85,275% | 0,070797 | 87,020% | 0,080821 | 85,294% | 40,91 |
| Xylolabs MLX 8-bit | 1,90 GB | 0,000859 | 98,225% | 0,000559 | 98,961% | 0,000940 | 98,529% | 41,64 |

chrF++ por direccion (media de 1.200 segmentos WMT24++):

| Cuantizacion | en-zh | zh-en | en-ko | ko-en | en-ja | ja-en |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 33,54 | 50,47 | 33,09 | 51,20 | 30,36 | 46,83 |
| Xylolabs MLX 8-bit | 34,25 | 50,27 | 34,14 | 51,73 | 31,86 | 47,58 |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para este modelo.

## Requisitos de hardware

- VRAM/unified memory estimada: ~1,04 GB de pesos en 4 bits; con overhead de ejecucion, se recomienda al menos 2-3 GB de memoria unificada disponible.
- Hardware objetivo: Apple Silicon (M1/M2/M3/M4) mediante MLX; no es un formato para GPU NVIDIA/AMD.
- Cabe en cualquier Mac con chip Apple Silicon, incluidos modelos base con 8 GB de RAM unificada.
- Despliegue: `mlx-lm` (version 0.32.2 segun la model card) con `mlx_lm.generate`; no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI para este formato MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Hy-MT3-1.8B-MLX-4bit | 1.8B | no disponible | MLX safetensors 4-bit | Apache 2.0 | chrF++ medio 40,91 en 6 direcciones WMT24++ |
| Xylolabs/Hy-MT3-1.8B-MLX-8bit | 1.8B | no disponible | MLX safetensors 8-bit | Apache 2.0 | chrF++ medio 41,64; 1,90 GB |
| tencent/Hy-MT3-1.8B | 1.8B | no disponible | safetensors (BF16) | Apache 2.0 | Modelo base sin cuantizar |

No se dispone de datos comparativos con otros modelos de traduccion de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion 4 bits introduce una degradacion medible frente a BF16 y frente a la variante 8 bits (KL de 0,0706 frente a 0,00086 en WikiText-2; top-1 de 85,3% frente a 98,2%). Para produccion con requisitos altos de fidelidad, valorar la variante 8 bits.
- El modelo esta especializado en traduccion; no debe esperarse buen rendimiento en razonamiento general, codigo o matematicas.
- No se documenta la longitud de contexto maxima; textos largos pueden requerir segmentacion previa.
- Riesgo de alucinacion y de traducciones inexactas en idiomas de bajos recursos dentro de los 102 soportados; no hay evaluacion publicada por idioma mas alla de las seis direcciones WMT24++.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es directamente portable a GPU NVIDIA sin reconversion.
- Licencia Apache 2.0 permite uso comercial, pero deben respetarse `LICENSE.txt` y `NOTICE` del repositorio.
- El recuento de parametros de Hugging Face figura como no verificado; el tamano de 1.8B procede de la model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Hy-MT3-1.8B-MLX-4bit
- Modelo base: https://huggingface.co/tencent/Hy-MT3-1.8B
- Variante 8 bits: https://huggingface.co/Xylolabs/Hy-MT3-1.8B-MLX-8bit
- Benchmarks del autor: https://huggingface.co/Xylolabs/Hy-MT3-1.8B-MLX-4bit/blob/main/BENCHMARKS.md
- MLX: https://github.com/ml-explore/mlx
- Repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
