# Xylolabs/Qwen3.8-27B-Mobilint-ARIES

## Resumen

Qwen3.8-27B-Mobilint-ARIES es una cuantizacion en formato `.mxqpack` del modelo Qwen/Qwen3.8-27B, empaquetada por Xylolabs Inc. (Jiyong Youn, hletrd) para aceleradores NPU Mobilint ARIES (MLA100). El paquete contiene unicamente la parte de texto del modelo base, con pesos en 4 y 6 bits y activaciones en 16 bits, y se ejecuta mediante el stack de runtime y driver abiertos de Xylolabs (`aries-rt`, `aries-open-driver`).

El modelo base pertenece a la familia Qwen3.8, con 27.000 millones de parametros y un componente GDN (Gated Delta Network) segun las etiquetas de la model card. La relevancia de este paquete reside en que ofrece una via de despliegue en hardware NPU de bajo consumo (24,8 W en decodificacion, 3,60 tok/s) en lugar de GPU, lo que permite ejecutar un modelo de 27.000 millones de parametros en un entorno eficiente energeticamente.

El repositorio ocupa 18,6 GB y se distribuye bajo licencia Apache 2.0. Es un proyecto comunitario independiente, no afiliado ni respaldado por Mobilint, Inc. La model card no documenta idiomas soportados ni resultados de benchmarks estandar, solo metricas de fidelidad (KL frente al FP32) y de velocidad del paquete cuantizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen3.8, con componente GDN (Gated Delta Network) segun etiquetas del repositorio |
| Parametros totales | 27.000 millones (modelo base Qwen3.8-27B; parametros activos no disponibles, se desconoce si es MoE) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos en 4 y 6 bits, activaciones en 16 bits (`w4w6a16o16`), empaquetado en `.mxqpack` |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.mxqpack` (formato propietario de Xylolabs para NPU Mobilint ARIES); no incluye safetensors ni GGUF |

Datos adicionales del paquete: tamano del repo 18,6 GB; fichero principal `qwen38_27b_w4w6a16o16_global8.mxqpack` de 18,61 GB; memoria DRAM de la NPU requerida 14,81 GiB.

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen3.8-27B, una variante de la serie Qwen3.8 con 27.000 millones de parametros. Las etiquetas del repositorio indican la presencia de un componente GDN (Gated Delta Network), una arquitectura de atencion lineal o recurrent coincide con las tendencias hibrindas recientes de la familia Qwen. No se proporciona informacion sobre el numero de capas, dimensiones de atencion, numero de cabezas ni detalles del bloque recurrentes. La model card no detalla el procedimiento de entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO, fases de preentrenamiento o postentrenamiento).

La aportacion de esta ficha es la cuantizacion realizada por Xylolabs: un empaquetado en `.mxqpack` con precision mixta de pesos (4 y 6 bits segun el grupo) y activaciones en 16 bits, orientado a la NPU MLA100. La model card reporta fidelidad frente al original en FP32 mediante KL-divergence en 256 tokens sobre WikiText-2 y un split de chat. No se documenta tecnica de entrenamiento posterior a la cuantizacion ni decodificacion especulativa.

## Capacidades

- Generacion de texto: el paquete solo contiene la parte de texto del modelo base; no incluye vision ni procesamiento de imagen ("takes no pictures").
- Razonamiento: la plantilla de chat de la model card incluye etiquetas think para modo de razonamiento explicito, con bloque vacio en el ejemplo de uso.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Agentes y razonamiento multi-paso: no disponible en la informacion proporcionada; el ejemplo de quickstart muestra un flujo de agente que interpreta instrucciones sobre el repositorio, pero no documenta capacidad agentica del modelo en si.
- Capacidades multilingues: no disponible; el repo no lista idiomas.
- Capacidades especiales: no disponibles; no se menciona vision, audio ni otras modalidades.

## Casos de uso

- Inferencia en NPU de bajo consumo: despliegue en el acelerador Mobilint ARIES (MLA100) con 14,81 GiB de DRAM y 24,8 W en decodificacion, adecuado para entornos donde el consumo energetico es una restriccion (edge, servidores con presupuesto termico limitado).
- Prototipado y evaluacion de modelos cuantizados: el paquete permite medir fidelidad (KL 0,0209 en WikiText-2 y 0,0385 en chat) frente al FP32 original y comparar con otras precisiones de cuantizacion publicadas por el autor (`accuracy-by-size.csv`).
- Documentacion y generacion de texto en local: con una ventana de 128 tokens de prompt y 128 tokens generados en los benchmarks, resulta apto para tareas de respuesta corta o generacion acotada; el throughput de 3,60 tok/s limita aplicaciones interactivas en tiempo real.
- Flujos automatizados por lotes: la latencia de primer token de 3120 ms y el throughput de 3,60 tok/s lo hacen adecuado para tareas por lotes sin requisitos de baja latencia, como clasificacion, resumen o extraccion de informacion.
- Integracion en pipelines de agentes que gestionen el runtime: la model card ofrece un prompt de quickstart para agentes de codigo que ejecutan el modelo con `aries-open-runtime` y el driver `aries-open-driver`, lo que permite automatizar el despliegue en entornos de desarrollo.
- Evaluacion y benchmarking de hardware NPU: el repositorio incluye metricas de velocidad, potencia y fidelidad, y ficheros `BENCHMARKS.md`, `accuracy-by-size.csv` y `MANIFEST`, utiles para comparar la NPU MLA100 con GPU en tareas de generacion de texto.
- Maquetas de investigacion sobre arquitecturas hibrindas: al ser un paquete de Qwen3.8-27B con componente GDN segun las etiquetas, puede servir como punto de partida para experimentos con arquitecturas de atencion lineal, siempre que se disponga del hardware y las herramientas citadas.

## Benchmarks y rendimiento

Datos publicados en la model card para el fichero `qwen38_27b_w4w6a16o16_global8.mxqpack` (128 tokens generados tras prompt de 128 tokens; potencia solo en decodificacion):

| Metric | Value |
|---|---|
| Tamano del fichero | 18,61 GB |
| DRAM de la NPU | 14,81 GiB |
| KL vs FP32 (WikiText-2) | 0,0209 |
| KL vs FP32 (chat) | 0,0385 |
| Top-1 (WikiText-2 / chat) | 93,0% / 91,0% |
| Velocidad de decodificacion | 3,60 tok/s |
| Primer token | 3120 ms |
| Potencia (decodificacion) | 24,8 W |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las metricas KL y Top-1 se calculan frente al original FP32 en 256 tokens.

## Requisitos de hardware

- NPU requerida: Mobilint ARIES (MLA100), con 14,81 GiB de DRAM para este paquete.
- GPU recomendadas: no disponible; el paquete esta pensado para NPU, no para GPU.
- Cabe en consumer GPU: no disponible; el formato `.mxqpack` y el runtime `aries-rt` no estan documentados para GPU de consumo.
- Opciones de despliegue: `aries-open-runtime` (`aries-rt` v0.4.1 o posterior) y `aries-open-driver`, ambos repositorios de XylolabsInc. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: primer token 3120 ms, decodificacion 3,60 tok/s, potencia 24,8 W en decodificacion (128 tokens de prompt y 128 generados).

## Comparativa con modelos similares

No se han proporcionado datos de otros modelos en la informacion disponible que permitan una comparativa numerica de rendimiento. Se puede comparar a nivel de formato y destino:

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Qwen3.8-27B-Mobilint-ARIES | 27.000 M (base) | No disponible | `.mxqpack` (w4w6a16) | Apache 2.0 | NPU Mobilint ARIES (MLA100) |
| Qwen/Qwen3.8-27B (base) | 27.000 M | No disponible | No disponible (repo original) | No disponible en esta ficha | GPU o CPU convencionales |
| Otros paquetes cuantizados de Qwen3.8-27B | 27.000 M | No disponible | No disponible | Apache 2.0 en este repo | No disponible |

La model card referencia un fichero `accuracy-by-size.csv` con comparativas por tamano de cuantizacion, pero su contenido no se incluye en la informacion disponible.

## Limitaciones y advertencias

- Paquete solo de texto: no procesa imagenes; el modelo base podria tener componente multimodal, pero este empaquetado excluye cualquier capacidad de vision.
- Fidelidad no exacta: KL de 0,0209 (WikiText-2) y 0,0385 (chat), con Top-1 de 93,0% y 91,0%; la cuantizacion w4w6 introduce divergencia frente al FP32 original.
- Rendimiento limitado: 3,60 tok/s y 3120 ms de primer token; no es apto para aplicaciones interactivas en tiempo real sin tunelado o caching agresivo.
- Hardware especifico: requiere NPU Mobilint ARIES (MLA100), driver `aries-open-driver` y `aries-rt` v0.4.1+; sin ese hardware el paquete no es utilizable.
- Falta de informacion: no se documentan contexto maximo, idiomas, parametros activos (MoE o denso), detalles de entrenamiento ni sesgos conocidos.
- Licencia: Apache 2.0 con fichero NOTICE; el empaquetado es de Xylolabs, pero las restricciones aplicables al modelo base Qwen3.8-27B deben verificarse en su repositorio original.
- Marcas: Mobilint y ARIES son marcas registradas de Mobilint, Inc.; el proyecto es comunitario y no afiliado ni respaldado por Mobilint.
- Advertencia general: la model card no reporta evaluaciones de sesgo, toxicidad ni riesgo de alucinacion para este paquete.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.8-27B-Mobilint-ARIES
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Run guide (Model Zoo): https://modelzoo.xylolabs.com/m/qwen3.8-27b-mobilint-aries/
- Repositorio de runtime y suite abierta: https://github.com/XylolabsInc/aries-open-suite
- Runtime `aries-open-runtime`: https://github.com/XylolabsInc/aries-open-runtime
- Driver `aries-open-driver`: https://github.com/XylolabsInc/aries-open-driver
- Repositorio de cuantizacion tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Ficheros de benchmark referenciados en la model card: `BENCHMARKS.md`, `accuracy-by-size.csv`, `MANIFEST`, `NOTICE`, `LICENSE` (dentro del repositorio de Hugging Face)
- Resultado de busqueda no relacionado con el modelo: https://github.com/0xOsiris/Mev_Book
