# Xylolabs/Qwen3-1.7B-Mobilint-ARIES

## Resumen

Qwen3-1.7B-Mobilint-ARIES es una compilacion cuantizada del modelo Qwen3-1.7B de Qwen, empaquetada en formato `.mxqpack` por Xylolabs para ejecutarse sobre la NPU Mobilint ARIES (MLA100) mediante el compilador `mblt-open-compiler` y el runtime `mblt-open-runtime`. El problema que resuelve es la inferencia local de un LLM de 1.700 millones de parametros en hardware de bajo consumo: los paquetes ocupan entre 1,63 GB y 2,38 GB y el consumo medido ronda los 23 W.

El repositorio ofrece siete variantes de cuantizacion (desde 8 bits hasta mezclas de 4, 6 y 8 bits, con activaciones a 16 bits o a 8 bits) y documenta, para cada una, la divergencia KL frente al modelo original en FP32 (que alcanza el 56,1 % en MMLU), el MMLU del paquete, la velocidad de decodificacion y la latencia hasta el primer token.

Es relevante ahora porque permite desplegar Qwen3-1.7B en dispositivos perifericos o embebidos con una NPU dedicada, sin GPU, a unos 25-46 tokens por segundo y con una degradacion de calidad acotada y medida, aunque la licencia de los ficheros compilados es propietaria de Xylolabs y no la Apache 2.0 del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3-1.7B, compilado para NPU Mobilint ARIES (MLA100) en formato `.mxqpack`; la arquitectura interna del modelo base no se detalla en la informacion disponible |
| Parametros totales | 1.700 millones (heredados de Qwen/Qwen3-1.7B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (los benchmarks miden KL a 256 y 2.048 tokens, pero no se declara la ventana maxima) |
| Tipos de cuantizacion | Pesos de 8 bits; mezclas 8/6 bits; mezclas 6/4 bits; 4/8 bits mixtos; activaciones de 16 bits (a16o16) o de 8 bits (w8a8) |
| Idiomas soportados | en, ko y multilingue |
| Licencia | xylolabs-proprietary-1.0 para ficheros compilados y textos; Apache 2.0 para el modelo original Qwen3-1.7B |
| Formato de pesos | `.mxqpack` (siete variantes en el repositorio; tamano total del repo 14,9 GB) |

Detalle de las variantes publicadas:

| Fichero | Pesos | Tamano | KL 256 tk (wiki / chat) | KL 2.048 tk | MMLU | Decodificacion | Primer token | Consumo |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| `qwen3_1p7b_w6a16o16_global8.mxqpack` | mayoritariamente 6 bits | 1,96 GB | 0,0140 / 0,0138 | 0,0110 | 53,3 % | 36,0 tok/s | 0,28 s | 23,5 W |
| `qwen3_1p7b_w8w6a16o16_global8.mxqpack` | 8 y 6 bits | 2,17 GB | 0,0047 / 0,0041 | 0,0040 | 55,3 % | 33,3 tok/s | 0,19 s | 23,9 W |
| `qwen3_1p7b_w6w4a16o16_global8.mxqpack` | 6 y 4 bits | 1,63 GB | 0,0785 / 0,0664 | 0,0649 | 54,5 % | 45,7 tok/s | 0,16 s | 23,2 W |
| `qwen3_1p7b_w8a16o16_global8.mxqpack` | 8 bits | 2,38 GB | 0,0146 / 0,0088 | - | - | 29,7 tok/s | 0,07 s | 23,9 W |
| `qwen3_1p7b_w8a16o16_s8.mxqpack` | 8 bits | 2,38 GB | 0,0134 / 0,0185 | 0,0086 | 54,8 % | 24,7 tok/s | 1,71 s | - |
| `w8a8/qwen3_1p7b_w8a8_4core.mxqpack` | 8 bits, activaciones 8 bits | 2,37 GB | 0,0199 / 0,0303 | 0,0208 | 54,6 % | 25,4 tok/s | 1,64 s | - |
| `w4a16/qwen3_1p7b_w4a16o16_mixedw8_s8.mxqpack` | 4 y 8 bits | 1,98 GB | 0,0548 / 0,0593 | 0,0512 | 55,6 % | 36,3 tok/s | 2,83 s | 23,7 W |

Las cifras de velocidad corresponden a 128 tokens generados tras un prompt de 128 tokens; el primer token con asterisco se midio con prompts de 12 tokens (Global8) o 51 tokens. La referencia FP32 obtiene 56,1 % en las mismas 1.000 preguntas de MMLU.

## Arquitectura y entrenamiento

La ficha no documenta el entrenamiento del modelo: los paquetes son cuantizaciones post-entrenamiento del checkpoint Qwen/Qwen3-1.7B identificado por el commit `70d244cc86ccca08cf5af4e1e306ecf908b1ad5e`. Tampoco se describen la composicion del dataset, el numero de tokens, ni si hubo RLHF, DPO o fases de razonamiento en el modelo base.

Lo especifico de este repositorio es la ruta de compilacion: los pesos se convierten con `mblt-open-compiler` a bundles `.mxqpack`, que el runtime `mblt-open-runtime` (`aries-rt`) carga sobre el driver `aries-open-driver` expuesto en `/dev/aries0`. Los ficheros Global8 combinan precision mixta por capa o por grupo con activaciones de 16 bits y un ajuste global de 8; existe tambien una variante de cuatro nucleos con activaciones de 8 bits (`w8a8`) y variantes `s8`. La cuantizacion se evalua publicamente mediante divergencia KL frente al original en FP32, tanto con prompts cortos (256 tokens) como con 2.048 tokens, lo que permite cuantificar la perdida de fidelidad de la distribucion de probabilidades, no solo la exactitud final.

## Capacidades

- Generacion de texto en ingles y coreano, con soporte multilingue adicional heredado de Qwen3-1.7B.
- Conversacion en modo chat: la CLI `aries-rt pack-llm` acepta el flag `--chat` y parametros de muestreo como `--max-tokens`.
- Muestreo autoregresivo con decodificacion a 25-46 tokens por segundo segun variante.
- Razonamiento y matematicas basicas del modelo base Qwen3-1.7B; no hay evaluaciones especificas publicadas para estas capacidades en la informacion disponible.
- Generacion de codigo mediante el checkpoint base; no se documenta soporte verificado de tool calling ni function calling en el paquete compilado.
- No se documenta modo de razonamiento explicito (etiquetas think) ni capacidades multimodales, de vision o de audio.
- Ejecucion en NPU dedicada con un presupuesto de potencia de aproximadamente 23 W, sin necesidad de GPU.

## Casos de uso

- Asistentes conversacionales locales en dispositivos con NPU ARIES: el paquete Global8 de 1,96 GB permite mantener una sesion de chat en el propio dispositivo con 36 tok/s y 23,5 W, adecuado para electrodomesticos, terminales de punto de venta o kioscos donde no hay GPU.
- Clasificacion y extraccion de informacion en el borde: con 55,3 % de MMLU y 33,3 tok/s, la variante `w8w6a16o16` sirve para resumir tickets, etiquetar incidencias o extraer campos de correos en un flujo de trabajo interno sin enviar datos a la nube.
- Traduccion y atencion al cliente en ingles y coreano: el soporte declarado de `en` y `ko` cubre mercados concretos con un modelo de 1.700 millones de parametros y latencia de primer token de 0,19 s.
- Prototipado de pipelines de agentes en hardware empotrado: el modelo se invoca en proceso mediante `aries-rt`, lo que permite encadenar llamadas desde un demonio local con presupuesto termico limitado a ~24 W.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse en una NPU local, los prompts y las respuestas no salen del dispositivo, lo que resulta util en sanidad, industria o administracion publica con datos sensibles.
- Evaluacion comparativa de cuantizacion: las siete variantes publicadas con KL, MMLU y consumo permiten estudiar en produccion el compromiso entre tamano, velocidad y fidelidad al modelo FP32 para un mismo modelo base.
- Fine-tuning y destilacion de destilaciones: el modelo puede actuar como generador de datos sinteticos o como profesor pequeno en un nodo con NPU para tareas acotadas en ingles y coreano.

## Benchmarks y rendimiento

Los datos publicados por el autor son los siguientes; el MMLU de referencia del original en FP32 es 56,1 %.

| Variante | MMLU | KL 256 tk (wiki / chat) | KL 2.048 tk | Decodificacion | Primer token | Consumo |
|---|---:|---:|---:|---:|---:|---:|
| `w6a16o16_global8` | 53,3 % | 0,0140 / 0,0138 | 0,0110 | 36,0 tok/s | 0,28 s | 23,5 W |
| `w8w6a16o16_global8` | 55,3 % | 0,0047 / 0,0041 | 0,0040 | 33,3 tok/s | 0,19 s | 23,9 W |
| `w6w4a16o16_global8` | 54,5 % | 0,0785 / 0,0664 | 0,0649 | 45,7 tok/s | 0,16 s | 23,2 W |
| `w8a16o16_global8` | no disponible | 0,0146 / 0,0088 | no disponible | 29,7 tok/s | 0,07 s | 23,9 W |
| `w8a16o16_s8` | 54,8 % | 0,0134 / 0,0185 | 0,0086 | 24,7 tok/s | 1,71 s | no disponible |
| `w8a8_4core` | 54,6 % | 0,0199 / 0,0303 | 0,0208 | 25,4 tok/s | 1,64 s | no disponible |
| `w4a16o16_mixedw8_s8` | 55,6 % | 0,0548 / 0,0593 | 0,0512 | 36,3 tok/s | 2,83 s | 23,7 W |

No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, MMLU-Pro u otros) en la informacion disponible. Las mediciones de velocidad se realizan sobre 128 tokens de generacion tras un prompt de 128 tokens.

## Requisitos de hardware

- Hardware objetivo: NPU Mobilint ARIES, modelo MLA100, accesible como `/dev/aries0`.
- Memoria requerida para los pesos: entre 1,63 GB y 2,38 GB por variante, mas el espacio de trabajo del runtime y la KV cache, cuyo tamano no se publica.
- Consumo medido: 23,2-23,9 W en las variantes Global8 evaluadas con potencia.
- Software obligatorio: `aries-open-driver`, `aries-rt` version 0.1.5 o superior (la variante de cuatro nucleos exige 0.5.0 o xyloNPU 0.2.3), `mblt-open-runtime` y `mblt-open-compiler` para el empaquetado.
- Despliegue: la via documentada es la CLI `aries-rt pack-llm` con `--chat`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, ya que el formato `.mxqpack` es especifico de la NPU.
- Rendimiento: 24,7-45,7 tokens por segundo en decodificacion y 0,07-2,83 s hasta el primer token segun fichero.
- No es compatible con GPU de consumo (RTX 4090 u otras) en el formato distribuido: los pesos no estan en safetensors ni en GGUF.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Rendimiento publicado | Licencia |
|---|---|---|---|---|---|
| Qwen3-1.7B-Mobilint-ARIES | 1.700 M | no disponible | `.mxqpack` sobre NPU MLA100 | MMLU 53,3-55,6 %, 24,7-45,7 tok/s, 23 W | Propietaria (Xylolabs) para compilados; Apache 2.0 el base |
| Qwen/Qwen3-1.7B (original) | 1.700 M | no disponible en la informacion | safetensors, GPU/CPU | MMLU 56,1 % en FP32 | Apache 2.0 |
| Mobilint ARIES `.mxqpack` de otros modelos | no disponible | no disponible | `.mxqpack` sobre NPU MLA100 | no disponible | no disponible |
| Cuantizaciones GGUF de Qwen3-1.7B (4-8 bits) | 1.700 M | no disponible | GGUF, llama.cpp en CPU/GPU | no disponible | Apache 2.0 |

Comparado con el original en FP32, la mejor variante cuantizada (`w8w6a16o16_global8`) pierde 0,8 puntos de MMLU y reduce el peso a 2,17 GB; la variante de 1,63 GB pierde 1,6 puntos pero multiplica la divergencia KL por mas de cinco respecto a la de 8/6 bits. No hay datos publicados para comparar directamente contra cuantizaciones GGUF equivalentes, por lo que esa comparacion queda como no disponible.

## Limitaciones y advertencias

- Los ficheros distribuidos son compilados y se amparan en la licencia propietaria Xylolabs Proprietary License 1.0; el uso comercial esta sujeto a los terminos de esa licencia, no a la Apache 2.0 del modelo base.
- El proyecto es una iniciativa comunitaria independiente, no afiliada ni patrocinada por Mobilint, Inc.; Mobilint y ARIES son marcas de Mobilint.
- El modelo solo se ejecuta en hardware Mobilint ARIES (MLA100); no hay version para GPU, CPU ni otros aceleradores NPU.
- Las versiones de `aries-rt` anteriores a la 0.1.5 tokenizan de forma incorrecta tailandes, hindi y otros alfabetos; conviene fijar la version en produccion.
- La variante de cuatro nucleos requiere `aries-rt` 0.5.0 o xyloNPU 0.2.3; el repositorio se reconstruyo el 28 de diciembre de 2026 sin cambios en pesos ni resultados, pero conviene redescargar si se usa esa variante.
- La fidelidad al modelo FP32 varia de forma notable segun la variante: `w6w4` y `w4a16` alcanzan KL superiores a 0,05 frente a 0,004 de `w8w6`, lo que indica mayor deriva distribucional y riesgo de respuestas menos fieles pese a mantener un MMLU similar.
- La longitud de contexto efectiva no se documenta; los resultados de KL a 2.048 tokens sugieren que funciona mas alla de 256 tokens, pero no la ventana maxima.
- La cobertura linguistica verificada se limita a ingles y coreano; el resto de idiomas anunciados como multilingues no tiene evaluacion publicada.
- Riesgo de alucinacion propio de un modelo de 1.700 millones de parametros; no hay benchmarks de verdacidad ni de seguimiento de instrucciones en los datos disponibles.
- El paquete `w8a16o16_global8` no publica MMLU ni KL a 2.048 tokens, y las mediciones de primer token marcadas con asterisco se tomaron con prompts muy cortos (12 o 51 tokens), por lo que no son comparables con el resto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-1.7B-Mobilint-ARIES
- Repositorio del modelo base: https://huggingface.co/Qwen/Qwen3-1.7B/tree/70d244cc86ccca08cf5af4e1e306ecf908b1ad5e
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-1.7b-mobilint-aries/
- Runtime mblt-open-runtime: https://github.com/XylolabsInc/mblt-open-runtime
- Driver aries-open-driver: https://github.com/XylolabsInc/aries-open-driver
- Benchmarks: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio tensix-bfp-gptq (material grafico y utilidades): https://github.com/XylolabsInc/tensix-bfp-gptq
- Grafica de KL frente a tamano: https://huggingface.co/Xylolabs/Qwen3-1.7B-Mobilint-ARIES/resolve/main/accuracy-mean-kl-dark.png
- Documento de benchmarks: https://huggingface.co/Xylolabs/Qwen3-1.7B-Mobilint-ARIES/blob/main/BENCHMARKS.md
- Licencia de los compilados: https://huggingface.co/Xylolabs/Qwen3-1.7B-Mobilint-ARIES/blob/main/LICENSE
- Licencia original del modelo base: https://huggingface.co/Xylolabs/Qwen3-1.7B-Mobilint-ARIES/blob/main/LICENSE-ORIGINAL
- Aviso legal: https://huggingface.co/Xylolabs/Qwen3-1.7B-Mobilint-ARIES/blob/main/NOTICE
