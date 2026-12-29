# YTan2000/Qwen3.8-Flash-Next-tqLLM

## Resumen

Qwen3.8 Flash-Next-tqLLM es un paquete de cuantización en formato GGUF y tqLLM del modelo Qwen3.8 Flash-Next, un modelo de mezcla de expertos (MoE) de 125.000 millones de parámetros desarrollado por el equipo Qwen. La publicación la firma el usuario YTan2000 (David Y. Tan) y su objetivo es permitir la ejecución del modelo completo en una única GPU NVIDIA de 24 GB (RTX 30 o superior) o en una DGX Spark / GB10, siempre que el sistema disponga de al menos 64 GB de memoria RAM para alojar los expertos.

El repositorio no contiene únicamente pesos: incluye manifiestos de 1 KB (`flashnext.tqfn` y `flashnext-tqllm.tqfn`) que permiten a tqLLM reordenar los expertos en memoria al arrancar, una capa de predicción multi-token (MTP) cuantizada a IQ4 para decodificación especulativa exacta, el tokenizador con plantilla de chat y un vocabulario de borrador para el MTP. Existen dos rutas de despliegue: usar el fichero público IQ3_S de ISTA-DASLab junto con los ficheros pequeños de este repo, o descargar el fichero propio de tqLLM (82,4 GB en dos partes) con expertos IQ3_S, capas densas IQ4_XS y mezcladores de hiperconexión de 8 bits.

Su relevancia actual radica en que reduce el requisito de hardware de un MoE de 125B a una GPU de consumo, con cifras medidas de 122 tok/s en decodificación sobre DGX Spark y 76,1 tok/s en una RTX 3090 con un prompt de 145.000 tokens, y un resultado del 96,0 % en GSM8K-200 con el fichero propio de tqLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) con capas densas e hiperconexión (hyper-connections); arquitectura base no detallada en la información disponible |
| Parametros totales | 125.000 millones (125B) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens en el ejemplo de despliegue (el contexto máximo del modelo base no está indicado); se reporta una prueba con prompt de 145K tokens en RTX 3090 |
| Tipos de cuantizacion | IQ3_S (expertos), IQ4_XS (capas densas), IQ4 (capa MTP), mezcladores de hiperconexión de 8 bits |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (Qwen Community License 1.0); los expertos enrutados de ISTA-DASLab (GSQ + RCO) son Apache-2.0 |
| Formato de pesos | GGUF (ficheros de 44,7 GB + 37,8 GB en `mixed/`), manifiestos `.tqfn`, tokenizador GGUF de 11 MB, tokenizer y chat template incluidos |

## Arquitectura y entrenamiento

El modelo base es Qwen3.8 Flash-Next, una mezcla de expertos de 125B parámetros del equipo Qwen. En esta publicación los expertos enrutados provienen del trabajo de IST Austria DAS Lab (GSQ + RCO, licencia Apache-2.0) y las capas densas se cuantizan a IQ4_XS con una matriz de importancia de unsloth. tqLLM añade un fichero propio en el que los expertos están en IQ3_S, las capas densas en IQ4_XS y los mezcladores de hiperconexión en 8 bits.

La innovación destacable del paquete es el uso de la capa MTP (multi-token prediction) propia del modelo, cuantizada a IQ4 (`mtp-blk48-iq4.gguf`, 1,46 GB) junto con un vocabulario de borrador (`atx_65536.txt`), para realizar decodificación especulativa exacta. No se proporcionan en la información disponible datos sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional: el repo está etiquetado como `conversational` e incluye plantilla de chat en el tokenizador.
- Razonamiento matemático: se reporta un 96,0 % en GSM8K-200 con el fichero propio de tqLLM.
- Decodificación especulativa exacta mediante la capa MTP incluida.
- Servidor compatible con la API de OpenAI (`/v1`) a través de `tqserve`, con endpoint `/health`.
- Contexto de trabajo de 32.768 tokens en la configuración de ejemplo; hay evidencia de funcionamiento con prompts de 145.000 tokens en una RTX 3090.
- Soporte de tool calling, agentes, visión, audio o multilingüismo: no disponible en la información proporcionada.

## Casos de uso

- Inferencia de un MoE de 125B en estación de trabajo: desplegar Qwen3.8 Flash-Next en una RTX 3090 o RTX 4090 de 24 GB con 64–128 GB de RAM, usando el fichero IQ3_S o el fichero propio de tqLLM, para tareas de generación y razonamiento sin acceso a un clúster.
- Servidor local compatible con OpenAI: `tqserve` expone `http://localhost:8086/v1`, de modo que cualquier cliente que hable el protocolo de OpenAI puede apuntar al modelo sin cambios de código.
- Procesamiento de documentos largos: con prompts verificados de 145.000 tokens y un tiempo hasta el primer token de 58,6 s en RTX 3090, es adecuado para resúmenes o análisis de documentos extensos en local.
- Evaluación de cuantizaciones: el repo permite comparar dos configuraciones (IQ3_S público frente al fichero propio con capas densas IQ4_XS) con las mismas peticiones, útil para estudios de calidad frente a tamaño.
- Despliegue en DGX Spark / GB10: con 122 tok/s en decodificación de una sola petición y 4,32 s de procesamiento de prompt de 8K, encaja en entornos de desarrollo con acelerador ARM y memoria unificada.
- Generación de código y matemáticas en pipelines internos: el 96,0 % en GSM8K-200 sugiere solidez en aritmética; puede integrarse detrás de una API interna para asistentes de cálculo o scripting.
- Decodificación especulativa: usar la capa MTP incluida para acelerar la generación cuando la latencia por token es crítica, sin necesidad de un modelo borrador externo.

## Benchmarks y rendimiento

| Metrica | tqLLM propio | Comparacion |
|---|---|---|
| DGX Spark, prompt 8K | 4,32 s | TensorFold 1.2.2: 4,90 s |
| DGX Spark, prompt 16K | 8,14 s | TensorFold 1.2.2: 9,21 s |
| DGX Spark, prompt 32K | 16,83 s | TensorFold 1.2.2: 18,58 s |
| DGX Spark, prompt 64K | 35,64 s | TensorFold 1.2.2: 38,11 s |
| DGX Spark, decode (1 peticion) | 122 tok/s | TensorFold 1.2.2: 73 tok/s |
| RTX 3090, prompt 145K: primer token | 58,6 s | IQ3_S: 61,7 s |
| RTX 3090, prompt 145K: decode | 76,1 tok/s | IQ3_S: 71,6 tok/s |
| GSM8K-200 | 96,0 % | no disponible |

No se han publicado resultados de MMLU, HumanEval u otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- GPU: NVIDIA de 24 GB, RTX 30 o superior, o GB10 / DGX Spark.
- Memoria del sistema: 64 GB o más (los expertos residen en RAM); las mediciones reportadas se hicieron con 128 GB.
- Los expertos se reordenan en memoria al arranque; el servidor tarda unos dos minutos en estar listo.
- Tamaño de los ficheros: `mixed/` ocupa 44,7 + 37,8 GB; la ruta IQ3_S pública requiere descargar el GGUF IQ3_S de ISTA-DASLab más los ficheros pequeños de este repo.
- Opciones de despliegue: `tqserve` en la imagen Docker `ytan2000/tqllm:latest` (tqLLM 1.4.2 o superior), con API compatible con OpenAI en el puerto 8086. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento medido: ver la tabla de benchmarks.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8 Flash-Next (base) | 125B | no disponible | referencia sin cuantizar | Qwen Community License 1.0 | Hugging Face (Qwen/Qwen3.8-Flash-Next) |
| ISTA-DASLab Qwen3.8-Flash-Next-GSQ-RCO-GGUF | 125B | no disponible | RTX 3090 145K: 61,7 s / 71,6 tok/s | Apache-2.0 (expertos GSQ+RCO) | Hugging Face |
| Qwen3.8 Flash-Next-tqLLM (este) | 125B | 32.768 en la configuracion de ejemplo | RTX 3090 145K: 58,6 s / 76,1 tok/s; GSM8K-200 96,0 % | qwen-community-1.0 | Hugging Face |

No se conocen en la información disponible otros modelos comparables de la misma categoría.

## Limitaciones y advertencias

- La licencia Qwen Community License 1.0 no equivale a una licencia permisiva; hay que conservar `LICENSE-Qwen` con cualquier copia y revisar sus condiciones antes de uso comercial.
- La cuantización IQ3_S en expertos e IQ4_XS en capas densas implica pérdida de precisión frente al modelo base; no se publican comparativas métricas exhaustivas frente al modelo sin cuantizar.
- El modelo depende de la librería tqLLM y de la imagen Docker `ytan2000/tqllm:latest`; no se documenta soporte en vLLM, llama.cpp, Ollama u otros motores.
- Requiere 64 GB de RAM como mínimo; el arranque consume unos dos minutos por la reordenación de expertos en memoria.
- Riesgo de alucinación: no se han publicado tasas de error en la información disponible.
- No se especifican idiomas soportados ni sesgos conocidos.
- El contexto máximo real del modelo no se indica; 32.768 tokens es solo el valor usado en el ejemplo de arranque.
- La capa MTP y el vocabulario de borrador son específicos de este paquete y deben usarse con la versión compatible de tqLLM (1.4.2 o superior).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/YTan2000/Qwen3.8-Flash-Next-tqLLM
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- GGUF cuantizado IQ3_S: https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF
- Licencia: https://huggingface.co/YTan2000/Qwen3.8-Flash-Next-tqLLM/blob/main/LICENSE-Qwen
- Repositorio de tqLLM: https://github.com/turbo-tan/tqllm
- Notas de la versión 1.4.4: https://github.com/turbo-tan/tqllm/releases/tag/v1.4.4
- Página de rendimiento: https://tqllm.com/performance
