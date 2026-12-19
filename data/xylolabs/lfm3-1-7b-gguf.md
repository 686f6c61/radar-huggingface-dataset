# Xylolabs/LFM3-1.7B-GGUF

## Resumen

LFM3-1.7B-GGUF es la distribucion en formato GGUF del modelo LFM3-1.7B de Liquid AI, publicada por Xylolabs. El modelo base es un transformer de 1.728.801.600 parametros (aproximadamente 1,7 mil millones) disenado para generacion de texto conversacional. Xylolabs ha convertido el checkpoint original a GGUF y ha generado siete niveles de cuantizacion (desde Q8_0 hasta Q2_K) utilizando una matriz de importancia (importance matrix) para preservar la precision en los rangos mas bajos.

La relevancia de esta publicacion radica en que permite ejecutar el modelo en llama.cpp (build b12531 o superior) tanto en CPU como con offload a GPU, facilitando su despliegue en entornos con memoria limitada. El archivo mas pequeno (MIX-Q2_K) ocupa 651.256.800 bytes (aproximadamente 651 MB), lo que lo hace viable en hardware muy modesto. El modelo se distribuye bajo la licencia LFM Open License v1.0.

La ficha se centra en la version GGUF; los datos de arquitectura, entrenamiento y capacidades del modelo base son limitados en la informacion proporcionada y se indican como no disponibles cuando corresponde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base LFM3 de Liquid AI; probablemente transformer, sin confirmar) |
| Parametros totales | 1.728.801.600 (aproximadamente 1,7B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (el ejemplo de uso en llama.cpp emplea `-c 4096`, pero no se confirma el maximo del modelo) |
| Tipos de cuantizacion | Q8_0, MIX-Q6_K, MIX-Q5_K_M, MIX-Q4_K_M, MIX-IQ4_XS, MIX-Q3_K_M, MIX-Q2_K |
| Idiomas soportados | No disponibles |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | GGUF (safetensors en el modelo base original) |
| Tamano del repo | 16,2 GB |
| Libreria | gguf |
| Modelo base | LiquidAI/LFM3-1.7B |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base LFM3-1.7B ni sus datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO). El modelo base pertenece a la familia LFM3 de Liquid AI, y la model card enlaza al blog de Liquid AI sobre LFM3, pero los detalles tecnicos no se reproducen en la informacion proporcionada.

La innovacion tecnica destacable de esta publicacion es el proceso de cuantizacion: Xylolabs ha empleado una matriz de importancia (importance matrix) para generar los niveles GGUF, y proporciona metricas de divergencia KL (KL divergence) frente al modelo en BF16 para cada nivel. La evaluacion combina WikiText-2, conversacion y texto reservado (held-out) con pesos iguales, y las respuestas se califican por coincidencia de palabras clave (key-answer grading). Los resultados muestran un incremento controlado de la KL a medida que baja la precision: desde 0,003382 en Q8_0 hasta 0,491281 en Q2_K.

## Capacidades

- Generacion de texto conversacional (la model card incluye la etiqueta `conversational`).
- Compatible con llama.cpp (build b12531 o superior con soporte para LFM3).
- Inferencia en CPU y con offload a GPU.
- Capacidades de razonamiento, codigo, matematicas, vision o tool calling: no disponibles en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Modo de pensamiento (thinking), vision o audio: no disponibles.

## Casos de uso

- Asistente conversacional local: el modelo puede ejecutarse en llama.cpp con una ventana de contexto de 4096 tokens (segun el ejemplo de la model card) para mantener conversaciones multi-turno en equipos sin GPU dedicada, gracias a los archivos GGUF de menor tamano.
- Prototipado rapido en portatiles: con el archivo MIX-Q2_K (651 MB) o MIX-Q3_K_M (872 MB) se puede desplegar un modelo de 1,7B en maquinas con poca RAM, adecuado para pruebas de concepto y desarrollo de prompts.
- Generacion de texto en entornos embebidos o edge: los niveles de cuantizacion por debajo de 4,5 bits por peso estan pensados para uso con memoria limitada, lo que permite integraciones en dispositivos con recursos restringidos.
- Evaluacion comparativa de cuantizaciones: los datos de KL y de respuestas clave permiten a investigadores elegir el nivel de cuantizacion segun el compromiso entre tamano y fidelidad, por ejemplo MIX-Q5_K_M (1,258 GB, KL 0,024) frente a MIX-Q4_K_M (1,092 GB, KL 0,056).
- Integracion en pipelines de CI/CD para pruebas de regresion de modelos: al ser un GGUF ligero, se puede ejecutar en runners de integracion continua para validar cambios en prompts o en el codigo de inferencia sin requerir GPU.
- Base para ajuste fino o destilacion: al disponer del modelo base en safetensors (LiquidAI/LFM3-1.7B) y de la version GGUF, se puede usar el primero para entrenamiento y el segundo para despliegue en produccion ligera.

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad de cuantizacion (KL divergence media frente a BF16) y de respuestas clave (key answers) para cada archivo:

| Cuantizacion | Archivo | Bytes | Mean KL | Key answers |
|---|---|---|---|---|
| Xylolabs Q8_0 | LFM3-1.7B-Q8_0.gguf | 1.846.237.920 | 0,003382 | 4/6 |
| Xylolabs MIX-Q6_K | LFM3-1.7B-MIX-Q6_K.gguf | 1.427.495.648 | 0,011109 | 4/6 |
| Xylolabs MIX-Q5_K_M | LFM3-1.7B-MIX-Q5_K_M.gguf | 1.258.660.320 | 0,024086 | 5/6 |
| Xylolabs MIX-Q4_K_M | LFM3-1.7B-MIX-Q4_K_M.gguf | 1.092.391.392 | 0,055928 | 4/6 |
| Xylolabs MIX-IQ4_XS | LFM3-1.7B-MIX-IQ4_XS.gguf | 999.981.792 | 0,098494 | 4/6 |
| Xylolabs MIX-Q3_K_M | LFM3-1.7B-MIX-Q3_K_M.gguf | 872.110.816 | 0,204621 | 4/6 |
| Xylolabs MIX-Q2_K | LFM3-1.7B-MIX-Q2_K.gguf | 651.256.800 | 0,491281 | 4/6 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card enlaza a BENCHMARKS.md y accuracy-by-size.csv para datos adicionales de Top-1 y respuestas estrictas, pero esos contenidos no se incluyen en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del archivo. Los pesos van de 651 MB (Q2_K) a 1,85 GB (Q8_0); hay que anadir memoria para el runtime y la cache KV. Con contexto de 4096 tokens, el consumo total sera algo superior al tamano del archivo.
- GPU recomendadas: no se especifican modelos concretos en la informacion. Cualquier GPU con al menos 2-4 GB de VRAM libre puede alojar los cuantizados mas pequenos; para Q8_0 se recomienda al menos 3 GB de VRAM.
- Cabe en GPU de consumo: si, en tarjetas como GTX 1060 6GB, RTX 2060, RTX 3050 o superiores, y en cualquier GPU con 4 GB o mas para los niveles Q4/Q5.
- Opciones de despliegue: llama.cpp (build b12531 o superior con soporte LFM3), con inferencia en CPU y offload a GPU. No se mencionan vLLM, Ollama ni TGI en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada (ni parametros, ni contexto, ni rendimiento de alternativas de la misma categoria). La model card menciona "rivals" en el enlace a BENCHMARKS.md, pero su contenido no esta incluido.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LFM3-1.7B-GGUF (Xylolabs) | 1,73B | No disponible | LFM Open License v1.0 | GGUF en Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no se documenta; al ser un modelo de 1,7B, es esperable una capacidad limitada en tareas de razonamiento complejo, aunque no hay datos que lo confirmen.
- Limitaciones de contexto o idioma: no se especifica la longitud maxima de contexto ni los idiomas soportados. El ejemplo de uso emplea 4096 tokens, pero no se confirma que sea el limite.
- Restricciones de licencia: la LFM Open License v1.0 es una licencia "other" con nombre especifico; es necesario revisar el archivo LICENSE del repositorio para conocer las condiciones exactas de uso comercial.
- Caveats para produccion: los niveles por debajo de 4,5 bits por peso (Q3_K_M y Q2_K) estan marcados para uso con memoria limitada y presentan una KL notablemente mayor (0,20 y 0,49 respectivamente), lo que puede degradar la calidad de las respuestas. El archivo BF16 completo fue eliminado el 2026-12-17, por lo que no esta disponible para comparacion directa en el repositorio.
- Requiere llama.cpp b12531 o superior con soporte LFM3; versiones anteriores no podran cargar el modelo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/LFM3-1.7B-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Blog de Liquid AI sobre LFM3: https://www.liquid.ai/blog/lfm3
- Documentacion de Liquid AI: https://docs.liquid.ai/lfm/getting-started/welcome
- Playground de Liquid AI: https://playground.liquid.ai/
- Consola/API de Liquid AI: https://console.liquid.ai/dashboard
- Repositorio de Xylolabs (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Paper referenciado (arxiv:2612.00514): https://arxiv.org/abs/2612.00514
