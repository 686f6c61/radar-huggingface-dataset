# Xylolabs/Qwen3.5-9B-EXL3-3.0bpw

## Resumen

Qwen3.5-9B-EXL3-3.0bpw es una cuantizacion en EXL3 (ExLlamaV3) a 3,0 bits por peso del modelo Qwen3.5-9B de Alibaba Qwen, publicada por Xylolabs. Se distribuye como un unico archivo `model.safetensors` de 6,10 GB que debe cargarse con la libreria exllamav3 (TabbyAPI), y esta pensada para ejecutar el modelo base en GPUs con capacidad de memoria reducida manteniendo una divergencia KL media de 0,065 respecto al modelo en BF16.

Al tratarse de una cuantizacion y no de un modelo entrenado desde cero, hereda la arquitectura y las capacidades de Qwen3.5-9B: transformer de 9B parametros (3.048.918.400 parametros segun los metadatos del Hub), soporte de vision en las capas elegibles, que en esta version se mantienen a 6 bpw para preservar calidad. La ficha resulta relevante porque documenta un punto concreto del espacio de compromiso tamano/calidad: 3 bpw en las capas de lenguaje con 6 bpw en las de vision, con metricas de fidelidad frente a BF16 medidas en H200.

El modelo esta bajo licencia Apache-2.0 y su unico proposito practico es servir de checkpoint de inferencia para exllamav3 en despliegues locales o servidores propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer cuantizado en EXL3 (base Qwen3.5-9B, con capas de vision) |
| Parametros totales | 3.048.918.400 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 3,0 bpw en pesos generales; 6 bpw en capas de vision elegibles |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (ExLlamaV3, archivo unico de 6,098 GB) |

## Arquitectura y entrenamiento

La ficha describe pesos cuantizados derivados de `Qwen/Qwen3.5-9B` (revision `c202236235762e1c871ad0ccb60c8ee5ba337b9a`), por lo que la arquitectura subyacente es la del modelo base: un transformer denso de aproximadamente 9.000 millones de parametros con modulo de vision cuyas capas se cuantizan a 6 bpw, mientras que el resto de pesos se compresan a 3,0 bpw. El resultado es un unico archivo safetensors de 6,098 GB compatible con la libreria exllamav3.

No se documenta ni proceso de entrenamiento adicional ni datos de entrenamiento propios: es una conversion de pesos. La unica validacion publicada es la evaluacion de fidelidad frente a BF16, ejecutada con ExLlamaV3 1.7.5 sobre una NVIDIA H200 usando 80 ventanas de WikiText-2, 40 ventanas de chat y 40 ventanas held-out, midiendo divergencia KL y acuerdo top-1.

## Capacidades

- Generacion de texto conversacional en ingles y otros idiomas (los idiomas concretos no estan listados; dependen del modelo base Qwen3.5-9B).
- Capacidades heredadas del modelo base: razonamiento, generacion de codigo y matematicas (no se detallan en la model card).
- Procesamiento de vision en las capas cuantizadas a 6 bpw, segun la referencia del autor a "capas de vision elegibles".
- Pipeline declarado: `text-generation`.
- Soporte de tool calling, function calling, agentes o modo de razonamiento: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue local en GPU de consumo: con 6,10 GB de pesos, el modelo cabe en GPUs de 8 GB en escenarios sin cache de contexto extensa, lo que permite ejecutar un modelo de 9B en hardware domestico usando TabbyAPI.
- Servidor de inferencia self-hosted: carga directa en TabbyAPI mediante `hf download` y `./start.sh`, orientado a un unico usuario o a cargas de trabajo pequeñas con API compatible con OpenAI.
- Experimentacion con cuantizacion de bajo bit: sirve para evaluar en produccion interna el impacto de 3,0 bpw frente a BF16 usando las metricas KL y top-1 publicadas como referencia.
- Prototipos de aplicaciones conversacionales: el pipeline y los tags declaran uso conversacional, adecuado para pruebas de chat antes de escalar a un modelo mayor.
- Evaluacion de pipeline multimodal cuantizado: mantener las capas de vision a 6 bpw permite probar flujos con imagen y texto en una huella de memoria de 6,1 GB.
- Comparacion de backends: util como checkpoint de control al comparar exllamav3 frente a otros formatos de cuantizacion del mismo modelo base.

## Benchmarks y rendimiento

Metricas publicadas por el autor (fidelidad frente a BF16, ExLlamaV3 1.7.5, NVIDIA H200, 80 ventanas WikiText-2, 40 de chat y 40 held-out):

| Metrica | Valor |
|---|---:|
| Tamano del archivo | 6,098090 GB |
| WikiText-2 KL | 0,048963675 |
| Chat KL | 0,086354458 |
| Held-out KL | 0,061043095 |
| KL media | 0,065453743 |
| Acuerdo top-1 medio | 88,7565% |

No se han publicado resultados de benchmarks de tareas estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 6,10 GB solo para pesos; hay que anadir cache KV y overhead del runtime de exllamav3, por lo que en la practica se recomienda al menos 8 GB.
- GPU recomendadas: el autor valida en NVIDIA H200; al ser un checkpoint de 6,1 GB resulta tambien utilizable en GPUs de 8-16 GB como RTX 4060 Ti 16 GB, RTX 4070/4080 o RTX 4090.
- Cabe en GPU de consumo: si, en cualquier GPU con 8 GB o mas de VRAM libre, dependiendo de la longitud de contexto configurada.
- Opciones de despliegue: TabbyAPI con exllamav3 (unica ruta documentada). No hay GGUF ni conversiones a llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-9B-EXL3-3.0bpw | 3.048.918.400 (cuantizado, ~6,1 GB) | no disponible | EXL3 (exllamav3) | apache-2.0 | Hugging Face, 0 descargas, 0 likes |
| Qwen/Qwen3.5-9B (modelo base) | ~9B (BF16) | no disponible | safetensors | no disponible en esta ficha | Hugging Face (repositorio oficial) |

No se han identificado en la informacion proporcionada otras cuantizaciones comparables (GGUF, AWQ o GPTQ del mismo modelo base).

## Limitaciones y advertencias

- Al ser una cuantizacion a 3,0 bpw, existe perdida de calidad medible: KL media de 0,065 y un 88,76% de acuerdo top-1 con BF16, lo que implica aproximadamente un 11% de discrepancias en la prediccion del token mas probable.
- Toda afirmacion sobre capacidades (razonamiento, codigo, vision) se infiere del modelo base; la model card de esta cuantizacion no las verifica de nuevo.
- La longitud de contexto soportada no esta documentada en esta ficha y vendra determinada por Qwen3.5-9B y la configuracion del runtime.
- El checkpoint solo es usable con exllamav3; no hay pesos GGUF ni compatibilidad con runtimes como llama.cpp u Ollama.
- Riesgo de alucinacion inherente a los modelos de 9B, no cuantificado en la informacion disponible.
- Licencia Apache-2.0 permite uso comercial, pero deben consultarse los archivos LICENSE y NOTICE del repositorio para las condiciones de atribucion (Copyright 2026 Jiyong Youn (hletrd), Xylolabs Inc.).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin historial de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-EXL3-3.0bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B/tree/c202236235762e1c871ad0ccb60c8ee5ba337b9a
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- Repositorio Xylolabs (activos e imagenes): https://github.com/XylolabsInc/tensix-bfp-gptq
- Detalles de benchmark (relativo al repo): https://huggingface.co/Xylolabs/Qwen3.5-9B-EXL3-3.0bpw/blob/main/BENCHMARKS.md
- CSV de precision por tamano (relativo al repo): https://huggingface.co/Xylolabs/Qwen3.5-9B-EXL3-3.0bpw/blob/main/accuracy-by-size.csv
