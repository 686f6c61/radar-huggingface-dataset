# YTan2000/Qwen3.8-Flash-Next-tqLLM

## Resumen

Qwen3.8-Flash-Next-tqLLM es un paquete de ficheros de cuantización y manifiestos preparado por YTan2000 para ejecutar el modelo Qwen3.8-Flash-Next (una mezcla de expertos de 125.000 millones de parámetros desarrollada por el equipo Qwen) sobre el motor de inferencia tqLLM. No se trata de un modelo nuevo entrenado desde cero, sino de una distribución optimizada que permite servir un MoE de 125B en una única GPU de 24 GB o en un dispositivo DGX Spark / GB10, manteniendo los expertos en memoria del sistema.

El problema que resuelve es de despliegue: un MoE de ese tamaño no cabe en VRAM de consumo con cuantizaciones convencionales. tqLLM reorganiza los expertos en memoria al arrancar y combina expertos en IQ3_S (procedentes del GGUF GSQ-RCO de ISTA-DASLab) con capas densas en IQ4_XS y mezcladores de hiperconexión en 8 bits. El repositorio incluye además una capa de predicción multi-token (MTP) en IQ4 para decodificación especulativa exacta.

La relevancia actual es doble: por un lado, demuestra que es viable ejecutar modelos de la clase 125B MoE con latencias interactivas en hardware de gama alta de consumo (RTX 3090) o en estaciones compactas (DGX Spark); por otro, publica cifras de rendimiento medibles (procesamiento de prompt, decodificación, GSM8K) que permiten comparar motores de inferencia alternativos como TensorFold.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer, con capas de hiperconexión y capa MTP para decodificación especulativa |
| Parámetros totales | 125 000 millones (125B) |
| Parámetros activos | no disponible |
| Longitud de contexto | 32 768 tokens en la configuración de ejemplo; se han medido prompts de hasta 145K tokens en RTX 3090 |
| Tipos de cuantización | Expertos enrutados IQ3_S; capas densas IQ4_XS; mezcladores de hiperconexión en 8 bits; capa MTP en IQ4 |
| Idiomas soportados | no disponible |
| Licencia | Qwen Community License 1.0 (ficheros derivados); expertos enrutados Apache-2.0 |
| Formato de pesos | GGUF (incluye manifiestos `.tqfn` propietarios de tqLLM) |

## Arquitectura y entrenamiento

El modelo subyacente, Qwen3.8-Flash-Next, es un transformer de mezcla de expertos con 125B parámetros totales. La distribución de este repositorio no reentrena el modelo: parte del GGUF GSQ-RCO publicado por ISTA-DASLab (cuantización con GSQ y RCO, Apache-2.0) y reorganiza los expertos enrutados en IQ3_S, mientras que las capas densas se cuantizan a IQ4_XS usando una importance matrix de unsloth. Los mezcladores de hiperconexión se mantienen en 8 bits.

La innovación técnica principal es el motor tqLLM, que reordena los expertos en memoria del sistema al arrancar y los intercambia dinámicamente hacia la GPU, permitiendo servir un MoE de 125B con solo 24 GB de VRAM. Además, el paquete incluye `mtp-blk48-iq4.gguf` (1,46 GB), la capa de predicción multi-token propia del modelo en IQ4, que habilita decodificación especulativa exacta, y `atx_65536.txt` (0,4 MB), el vocabulario borrador para el drafter MTP. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Generación de texto conversacional multi-turno, con plantilla de chat incluida en `flashnext-tokenizer.gguf`.
- Razonamiento y resolución de problemas matemáticos: se reporta un 96,0 % en GSM8K-200 con el fichero propio de tqLLM.
- Decodificación especulativa exacta mediante la capa MTP incluida, que acelera la generación sin degradar la distribución de salida.
- Servicio compatible con la API de OpenAI (`/v1`) a través de `tqserve`, lo que facilita la integración con clientes existentes.
- Procesamiento de prompts largos: se han medido prompts de 145K tokens en RTX 3090 y de hasta 64K en DGX Spark.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional autoalojado: el modelo puede gestionar diálogos multi-turno con una ventana de 32K tokens configurable, servido localmente mediante `tqserve` y consumido por cualquier cliente compatible con OpenAI, lo que evita depender de APIs externas.
- Análisis de documentos largos en estación de trabajo: con prompts medidos de hasta 145K tokens en una RTX 3090, es adecuado para resumir contratos, informes técnicos o expedientes que superan la ventana estándar de modelos más pequeños.
- Razonamiento matemático y resolución de problemas: el 96,0 % en GSM8K-200 lo hace útil para asistentes de tutoría, verificación de cálculos y generación de explicaciones paso a paso en entornos educativos.
- Despliegue en hardware compacto: en un DGX Spark / GB10 con 128 GB de memoria del sistema, el modelo decodifica a 122 tok/s, lo que permite montar un servicio de inferencia en una estación de trabajo de bajo consumo sin GPU de datacenter.
- Investigación en motores de inferencia: el repositorio publica comparativas reproducibles frente a TensorFold 1.2.2, por lo que sirve como banco de pruebas para evaluar técnicas de gestión de expertos, cuantización mixta y decodificación especulativa.
- Prototipado de pipelines con API compatible: al exponer un endpoint `/v1`, se puede integrar en herramientas de automatización, generación de informes o asistentes de código que ya hablan el protocolo de OpenAI, sustituyendo el backend por este servidor local.
- Evaluación de modelos de gran tamaño en laboratorio: investigadores que necesitan estudiar el comportamiento de un MoE de 125B sin acceso a clústeres multigpu pueden reproducir las mediciones con un solo equipo y comparar configuraciones de cuantización.

## Benchmarks y rendimiento

| Medición | tqLLM (fichero propio) | Comparación |
|---|---|---|
| DGX Spark, procesamiento de prompt 8K | 4,32 s | TensorFold 1.2.2: 4,90 s |
| DGX Spark, procesamiento de prompt 16K | 8,14 s | TensorFold 1.2.2: 9,21 s |
| DGX Spark, procesamiento de prompt 32K | 16,83 s | TensorFold 1.2.2: 18,58 s |
| DGX Spark, procesamiento de prompt 64K | 35,64 s | TensorFold 1.2.2: 38,11 s |
| DGX Spark, decodificación (una petición) | 122 tok/s | TensorFold 1.2.2: 73 tok/s |
| RTX 3090, prompt de 145K: primer token | 58,6 s | Fichero IQ3_S: 61,7 s |
| RTX 3090, prompt de 145K: decodificación | 76,1 tok/s | Fichero IQ3_S: 71,6 tok/s |
| GSM8K-200 (fichero propio) | 96,0 % | no disponible |

No se han publicado resultados de MMLU, HumanEval ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM: 24 GB en GPU NVIDIA (RTX 30 o superior) o GB10 / DGX Spark; los expertos residen en memoria del sistema.
- Memoria del sistema: 64 GB mínimo; las mediciones publicadas se realizaron con 128 GB.
- GPU recomendadas: RTX 3090 (medido), RTX 30 o superior en general, y DGX Spark / GB10 (medido).
- Cabe en GPU de consumo: sí, en RTX 3090 y modelos posteriores con 24 GB de VRAM, siempre que se cumpla el requisito de memoria del sistema.
- Opciones de despliegue: tqLLM 1.4.2 o superior mediante la imagen Docker `ytan2000/tqllm:1.9.2` y el binario `tqserve`; el servidor expone la API de OpenAI en el puerto 8086 y tarda unos dos minutos en estar listo.
- Latencia y throughput: en DGX Spark, 122 tok/s de decodificación y 4,32 s para un prompt de 8K; en RTX 3090 con prompt de 145K, 58,6 s hasta el primer token y 76,1 tok/s de decodificación.
- Almacenamiento: el fichero propio de tqLLM ocupa 82,4 GB en dos partes (44,7 + 37,8 GB); el repositorio completo ocupa 134,8 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-tqLLM (este) | 125B MoE | 32K configurable; prompts medidos de hasta 145K | 122 tok/s en DGX Spark; 96,0 % GSM8K-200 | Qwen Community 1.0 | Hugging Face, 6187 descargas |
| Qwen3.8-Flash-Next-GSQ-RCO-GGUF (ISTA-DASLab) | 125B MoE | no disponible | 71,6 tok/s en RTX 3090 con prompt de 145K | Apache-2.0 (expertos) | Hugging Face |
| TensorFold 1.2.2 (motor alternativo sobre el mismo modelo) | 125B MoE | no disponible | 73 tok/s en DGX Spark; 38,11 s para prompt de 64K | no disponible | no disponible |

No se dispone de datos sobre otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La licencia Qwen Community License 1.0 impone condiciones específicas para uso comercial; es necesario revisar `LICENSE-Qwen` antes de desplegar en producción y conservarla junto con cualquier copia de los ficheros.
- El modelo base puede alucinar, especialmente en tareas factuales o con prompts muy largos; no se han publicado evaluaciones de fiabilidad en la información disponible.
- No hay información sobre sesgos conocidos, cobertura idiomática ni calidad en idiomas distintos del inglés.
- El despliegue exige tqLLM 1.4.2 o superior y una imagen Docker concreta; no es compatible con llama.cpp, vLLM, Ollama ni TGI, lo que limita la portabilidad.
- El requisito de 64 GB de memoria del sistema (128 GB en las mediciones) puede ser un cuello de botella en equipos de consumo.
- El tiempo hasta el primer token con prompts muy largos es alto (58,6 s para 145K tokens en RTX 3090), poco adecuado para aplicaciones interactivas con contextos extensos.
- La capa MTP y los manifiestos `.tqfn` son específicos de tqLLM; su uso fuera de este motor no está soportado.
- No se han publicado resultados de benchmarks estándar (MMLU, HumanEval) que permitan una evaluación independiente de la calidad del modelo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/YTan2000/Qwen3.8-Flash-Next-tqLLM
- Modelo base original: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- GGUF GSQ-RCO de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF
- Repositorio de tqLLM: https://github.com/turbo-tan/tqllm
- Página de rendimiento de tqLLM: https://tqllm.com/performance
- Notas de la versión v1.4.4: https://github.com/turbo-tan/tqllm/releases/tag/v1.4.4
- Licencia Qwen Community 1.0: https://huggingface.co/YTan2000/Qwen3.8-Flash-Next-tqLLM/blob/main/LICENSE-Qwen
