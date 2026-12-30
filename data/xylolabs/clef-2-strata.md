# Xylolabs/clef-2-Strata

## Resumen

clef-2-Strata es una version cuantizada del modelo Cloudflare/clef-2 publicada por Xylolabs. Se distribuye en el formato propietario `.strata` v1.2, acompanado de tablas PLE (probablemente parameter-level embeddings) en cuantizacion Q4 y del archivo `joint_head.safetensors`, que corresponde a la cabeza de decision del modelo y se mantiene en BF16. El modelo base es multimodal (pipeline `image-text-to-text`), con arquitectura de tipo MoE de la familia Qwen 4 segun las etiquetas del repositorio, y 20.480.395.008 parametros totales segun los metadatos del Hub.

La relevancia de esta publicacion es fundamentalmente de eficiencia: ofrece tres niveles de cuantizacion (Compact, Balanced y Ultra) con metricas explicitas de fidelidad frente al modelo original en BF16, medidas como divergencia KL media y acuerdo top-1. Balanced (34,15 GB) y Ultra (39,60 GB) se comparan favorablemente con los GGUF Q4_K_M y Q5_K_M del propio autor, y con la cabeza de decision en BF16 eligen la misma respuesta que el original en 49 de 49 preguntas.

El repo ocupa 97,0 GB e incluye pesos, tokenizador, configuracion y archivos auxiliares para decodificacion especulativa mediante `clef-2-MTP.strata`, un drafter que propone un token por delante. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (etiqueta `qwen4_moe`), multimodal image-text-to-text |
| Parametros totales | 20.480.395.008 |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens en el ejemplo de despliegue con llama-server (`-c 32768`) |
| Tipos de cuantizacion | Strata v1.2 en tres niveles: Compact (23,01 GB), Balanced (34,15 GB) y Ultra (39,60 GB); tablas PLE en Q4 (`clef-2-PLE-Q4.gguf`); cabeza de decision y sidecar de vision en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.strata` v1.2 (formato propietario de Xylolabs), GGUF para PLE y variantes GGUF alternativas, `safetensors` para `joint_head.safetensors` |

## Arquitectura y entrenamiento

El modelo base es Cloudflare/clef-2 (revision `0fe0dd34811c`), un modelo multimodal de tipo MoE etiquetado como `qwen4_moe`, con 20.480 millones de parametros totales. La distribucion de Xylolabs no reentrena el modelo: cuantiza los pesos del backbone en formato `.strata` v1.2 y conserva en BF16 la cabeza de decision (`joint_head.safetensors`) y el sidecar de vision (`clef-2-Vision.strata`), lo que sugiere que el modelo original incorpora un mecanismo explicito de decision sobre la salida, no solo una cabeza de lenguaje estandar.

La innovacion tecnica destacable de esta publicacion es la cuantizacion por niveles con control de fidelidad medido frente al BF16 original. Se incluye tambien decodificacion especulativa opcional mediante un drafter MTP (`clef-2-MTP.strata`) que propone un token por delante, con un rendimiento de aproximadamente 1,7 tokens por ronda y respuestas identicas en 16 prompts comparados con decodificacion plana. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento sobre entradas que combinan imagen y texto (pipeline `image-text-to-text`).
- Comprension de imagenes mediante el sidecar de vision incluido en la distribucion.
- Cabeza de decision entrenada que selecciona respuestas, evaluada explicitamente por el autor sobre 49 preguntas.
- Decodificacion especulativa habilitable con `--mtp clef-2-MTP.strata --mtp-vocab 0 --spec 1` en `strata-q4-lite`.
- Ejecucion en llama.cpp (version b13681 o superior) y en el runtime de Xylolabs (Model Zoo, `strata-q4-lite`).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Despliegue multimodal en memoria limitada: usar la variante Balanced (34,15 GB) permite ejecutar un modelo de 20,5 mil millones de parametros con vision en una sola GPU de 48 GB, manteniendo un acuerdo top-1 del 90,0% con el BF16.
- Seleccion de respuestas y enrutado con la cabeza de decision: la cabeza `joint_head` en BF16 reproduce la respuesta del original en 49 de 49 preguntas en Balanced y Ultra, por lo que puede emplearse en un pipeline que puntue o elija entre candidatos generados.
- Servicio de chat multimodal en producción: `llama-server` dota al modelo de una API compatible con OpenAI y una ventana de 32.768 tokens, suficiente para conversaciones multi-turno con contexto extenso.
- Reduccion de coste en lotes offline: la variante Compact (23,01 GB) sacrifica fidelidad (acuerdo top-1 del 75,4%) pero cabe en GPU de 24-32 GB, lo que resulta adecuado para tareas de etiquetado o generacion no supervisada donde se tolera ruido.
- Aceleracion de inferencia interactiva: activando el drafter MTP se obtienen unos 1,7 tokens por ronda sin cambios observados en las respuestas de la muestra de 16 prompts, lo que reduce la latencia en interfaces conversacionales.
- Integracion en pipelines de agentes: el autor documenta un flujo de arranque con agentes de codigo, de modo que el modelo puede incorporarse a herramientas automatizadas de desarrollo; no se confirman capacidades de tool calling en la informacion disponible.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de la cuantizacion frente al modelo original en BF16 (menor KL es mejor; tamano incluyendo las tablas PLE):

| Variante | Tamano | KL media | Rango 95% | Acuerdo top-1 |
|---|---:|---:|---|---:|
| Compact | 23,01 GB | 0,562 | 0,530 a 0,595 | 75,4% |
| GGUF Q4_K_M (Xylolabs) | 32,90 GB | 0,0885 | no disponible | 90,0% |
| Balanced | 34,15 GB | 0,0844 | 0,0777 a 0,0911 | 90,0% |
| Ultra | 39,60 GB | 0,0607 | 0,0546 a 0,0672 | 91,7% |
| GGUF Q5_K_M (Xylolabs) | 40,15 GB | 0,0737 | no disponible | 90,9% |

Con la cabeza de decision en BF16: Ultra y Balanced eligieron la respuesta del original en 49 de 49 preguntas; Compact, en 48 de 49.

No se han publicado resultados de benchmarks de calidad de tarea (MMLU, HumanEval, GSM8K y similares) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en inferencia: las variantes ocupan entre 23,01 GB (Compact) y 39,60 GB (Ultra) de pesos; con contexto de 32.768 tokens y cache KV el consumo real sera superior al tamano del archivo.
- GPU recomendadas: una GPU de 48 GB (A6000, L40S, A40) resulta adecuada para Balanced y Ultra; una de 24 GB no cubre ninguno de los tres niveles de Strata, siendo el IQ4_XS GGUF de 31,5 GB (KL 0,1025) la opcion mas proxima.
- Cabe en GPU de consumo: no, con las variantes publicadas; el autor recomienda pasar a un GGUF mayor si el archivo no entra, lo que implica al menos 32 GB de VRAM.
- Opciones de despliegue: `llama-server` con la version b13681 o superior de llama.cpp (los GGUF de Xylolabs `clef-2-GGUF` son la via recomendada), el runtime `strata-q4-lite` para los archivos `.strata`, y el Model Zoo de Xylolabs.
- Latencia y throughput: con decodificacion especulativa MTP se alcanzan aproximadamente 1,7 tokens por ronda; no se publican cifras de latencia absoluta ni de tokens por segundo por GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fidelidad frente a BF16 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| clef-2-Strata Compact | 20,48 B totales | 32.768 | KL 0,562 / top-1 75,4% | Apache 2.0 | Hugging Face (`.strata`) |
| clef-2-Strata Balanced | 20,48 B totales | 32.768 | KL 0,0844 / top-1 90,0% | Apache 2.0 | Hugging Face (`.strata`) |
| clef-2-Strata Ultra | 20,48 B totales | 32.768 | KL 0,0607 / top-1 91,7% | Apache 2.0 | Hugging Face (`.strata`) |
| clef-2 GGUF Q4_K_M | 20,48 B totales | 32.768 | KL 0,0885 / top-1 90,0% | Apache 2.0 | Hugging Face (GGUF) |
| clef-2 GGUF Q5_K_M | 20,48 B totales | 32.768 | KL 0,0737 / top-1 90,9% | Apache 2.0 | Hugging Face (GGUF) |
| Cloudflare/clef-2 | 20,48 B totales | no disponible | referencia BF16 | Apache 2.0 | Hugging Face |

No se dispone de datos de otras familias comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La variante Compact pierde fidelidad de forma significativa: solo un 75,4% de acuerdo en el token top-1 y una KL de 0,562; el autor desaconseja usarla salvo que no quepa otro archivo.
- El formato `.strata` no es un estandar abierto: su uso depende del runtime de Xylolabs (`strata-q4-lite`, Model Zoo) y no existe garantia de portabilidad a vLLM, TGI ni Ollama, que no aparecen citados.
- Requiere llama.cpp b13681 o superior para los GGUF; versiones anteriores no son compatibles con el arranque documentado.
- La cabeza de decision se mantiene en BF16: si se cuantifica o se omite `joint_head.safetensors`, la metrica de decision de 49 de 49 preguntas deja de ser aplicable.
- La decodificacion especulativa esta desactivada por defecto y debe habilitarse explicitamente; las ganancias medidas provienen de una evaluacion sobre 16 prompts, muestra pequena.
- No consta informacion sobre sesgos, riesgo de alucinacion o idiomas soportados para el modelo base en la informacion disponible.
- Los 49 casos de evaluacion de la cabeza de decision configuran un conjunto reducido y no sustituye una validacion de tarea en dominio propio.
- Licencia Apache 2.0: permite uso comercial, pero deben consultarse `LICENSE` y `NOTICE` del repositorio por si existen atribuciones adicionales exigidas.

## Enlaces

- Repositorio principal: https://huggingface.co/Xylolabs/clef-2-Strata
- Modelo base: https://huggingface.co/Cloudflare/clef-2
- GGUF de Xylolabs: https://huggingface.co/Xylolabs/clef-2-GGUF
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/clef-2-strata/
- Repositorio de runtime Strata: https://github.com/Niko1221/Strata
- Repositorio del proyecto de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: https://huggingface.co/Xylolabs/clef-2-Strata/blob/main/BENCHMARKS.md
