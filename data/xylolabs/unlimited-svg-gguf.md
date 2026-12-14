# Xylolabs/Unlimited-SVG-GGUF

## Resumen

Unlimited-SVG GGUF es una conversión al formato GGUF del modelo multimodal Unlimited-SVG desarrollado por Baidu, publicada por Xylolabs. El modelo original es un sistema image-text-to-text especializado en la generación automática de gráficos vectoriales SVG a partir de una imagen de entrada, una tarea relevante para flujos de trabajo de diseño, vectorización de diagramas, CAD y documentación técnica. Esta versión GGUF permite ejecutar el modelo en llama.cpp, incluyendo hardware de consumo, algo que el formato original no facilita.

La arquitectura es de tipo mezcla de expertos (MoE), según los metadatos del repositorio, con aproximadamente 2.930 millones de parámetros totales según los metadatos del Hub. El repositorio incluye el proyector de visión (mmproj) en BF16 y Q8_0, y los pesos de texto en varias cuantizaciones (BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M e IQ4_XS). El proyector procesa una única vista de 2048 × 2048 sin teselado, replicando el código de inferencia de Baidu.

La relevancia de esta ficha está en que ofrece una ruta práctica para desplegar un modelo de vectorización SVG en local, con métricas de degradación por cuantización publicadas por el autor (divergencia KL y acuerdo top-1 frente a BF16), lo que permite elegir el equilibrio adecuado entre tamaño y fidelidad. La licencia es MIT, lo que facilita el uso comercial, aunque el modelo base es de Baidu y conviene revisar sus condiciones originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) segun tags del repositorio; transformer multimodal con proyector de vision |
| Parametros totales | 2.934.734.080 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (valor usado en el ejemplo de ejecucion con `-c 32768`) |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS (texto); BF16 y Q8_0 (proyector de vision) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano del repo | 18,8 GB |
| Entrada multimodal | Imagen unica de 2048 × 2048 (sin teselado) |
| Plantilla de chat | `deepseek-ocr` (en CLI) o `--jinja` (en servidor) |

## Arquitectura y entrenamiento

El modelo base es Unlimited-SVG de Baidu, un sistema image-text-to-text orientado a la generacion de SVG. Los tags del repositorio lo etiquetan como MoE, y los metadatos del Hub indican 2.934.734.080 parametros en los pesos completos. La componente de vision es un proyector que toma una unica vista de 2048 × 2048 sin dividir en teselas, con tablas de posicion almacenadas a ese tamano, siguiendo el codigo de inferencia de Baidu.

La conversion a GGUF realizada por Xylolabs cuantiza los archivos de texto con una matriz de importancia (imatrix) derivada de texto SVG, lo que preserva mejor la fidelidad en la tarea objetivo. El repositorio incluye un parche (`llama.cpp-unlimited-svg.patch`) necesario para que llama.cpp reconozca el tipo de proyector `unlimitedsvg`; sin el, el binario rechaza el mmproj. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Generacion de codigo SVG a partir de una imagen de entrada (image-text-to-text).
- Vectorizacion de diagramas, graficos, esquemas y dibujos tecnicos.
- Soporte de imagenes de alta resolucion mediante una unica vista de 2048 × 2048.
- Salida de SVG que cierra y parsea como XML en la mayoria de cuantizaciones (8/8 en BF16, Q8_0, Q6_K, Q5_K_M e IQ4_XS; 7/8 en Q4_K_M).
- Ejecucion local via llama.cpp (CLI `llama-mtmd-cli` y `llama-server`).
- Ajuste de temperatura segun el tipo de imagen: 0 a 0,3 para diagramas, graficos y CAD; 0,5 a 0,8 para fotos.
- Generacion de secuencias largas (ejemplo con `-n 30000` tokens de salida).
- Soporte de tool calling, agentes o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Vectorizacion de diagramas tecnicos: introducir una captura de un esquema de red o de flujo y obtener un SVG editable para documentacion, aprovechando la vista unica de 2048 × 2048 y la temperatura baja recomendada para diagramas.
- Conversion de graficos y charts a SVG: a partir de una imagen de un grafico de barras o lineas, generar el SVG correspondiente para insertarlo en informes o dashboards con escalado sin perdida.
- Digitalizacion de planos CAD: usar temperatura entre 0 y 0,3 para reconstruir geometrias vectoriales de bocetos o planos escaneados, integrándolos en pipelines de diseno.
- Vectorizacion de logotipos e iconos: procesar imagenes con transparencia aplanada sobre blanco (segun el script `prep.py`) y generar SVG limpios para sistemas de diseno.
- Automatizacion de documentacion tecnica: integrar el modelo en un pipeline que convierta capturas de pantalla en SVG embebibles en manuales, con `llama-server` y `--jinja` para servir peticiones.
- Reproduccion de ilustraciones en formato vectorial: para fotos o ilustraciones, usar temperatura 0,5 a 0,8 y generar SVG aproximados que sirvan como base para retoque manual.
- Procesamiento por lotes en local: desplegar la cuantizacion Q5_K_M (2,22 GB) en una estacion de trabajo con llama.cpp para vectorizar lotes de imagenes sin depender de servicios en la nube.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de cuantizacion (divergencia KL media frente a BF16 y acuerdo top-1 en texto SVG retenido, en fragmentos de 512 tokens con llama.cpp) y recuento de SVG validos en ocho imagenes retenidas.

| Cuantizacion | Tamano | KL | Top-1 | SVG validos |
|---|---:|---:|---:|---:|
| BF16 | 5,88 GB | — | — | 8/8 |
| Q8_0 | 3,13 GB | 0,0025 | 96,9% | 8/8 |
| Q6_K | 2,61 GB | 0,0079 | 93,7% | 8/8 |
| Q5_K_M | 2,22 GB | 0,0194 | 92,3% | 8/8 |
| Q4_K_M | 1,95 GB | 0,0565 | 88,0% | 7/8 |
| IQ4_XS | 1,64 GB | 0,0751 | 86,0% | 8/8 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamano del archivo de texto mas el proyector (1,37 GB). Con Q5_K_M (2,22 GB) mas mmproj BF16 (1,37 GB) se ronda los 3,6 GB de pesos, mas overhead de contexto y cache KV.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para cuantizaciones Q4/Q5; A100 o H100 para BF16 y maximizar throughput.
- Cabe en GPU de consumo: si, por ejemplo RTX 3060, RTX 4060, RTX 4070 o superiores con Q4_K_M o Q5_K_M.
- Opciones de despliegue: llama.cpp con el parche incluido (`llama-mtmd-cli` o `llama-server`), commit `ce94c09`. No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Unlimited-SVG GGUF (Xylolabs) | ~2,93 B | 32.768 tokens (uso) | GGUF | MIT | Hugging Face |
| baidu/Unlimited-SVG (original) | ~2,93 B | no disponible | pesos originales | MIT (segun este repo) | Hugging Face |
| Alternativas especializadas en vectorizacion SVG | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- Requiere aplicar el parche `llama.cpp-unlimited-svg.patch` sobre el commit `ce94c09`; versiones sin parche rechazan el proyector con el error `unknown projector type: unlimitedsvg`.
- El preprocesado de imagen es estricto: hay que aplanar transparencia sobre blanco y rellenar a 2048 × 2048 en gris con `ImageOps.pad`; no seguir este flujo degrada la salida.
- La cuantizacion Q4_K_M produjo 7/8 SVG validos frente a 8/8 del resto, por lo que conviene validar la salida XML en produccion.
- El modelo esta especializado en generacion de SVG; no se documentan capacidades generales de texto, razonamiento o codigo fuera de esa tarea.
- Idiomas soportados no disponibles; la model card no detalla cobertura multilingue.
- Riesgo de alucinacion en geometrias complejas o imagenes ambiguas: la salida SVG puede no corresponder fielmente a la imagen de entrada.
- La licencia del repositorio es MIT, pero el modelo base es de Baidu; conviene verificar las condiciones originales de `baidu/Unlimited-SVG` antes de uso comercial.
- No se publican benchmarks estandar de calidad; solo metricas de fidelidad de cuantizacion y validacion XML.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Unlimited-SVG-GGUF
- Modelo base: https://huggingface.co/baidu/Unlimited-SVG
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio de Xylolabs (referenciado en la cabecera): https://github.com/XylolabsInc/tensix-bfp-gptq
- Grafico KL por tamano: https://huggingface.co/Xylolabs/Unlimited-SVG-GGUF/resolve/main/mean-kl-by-size-dark.png
- Grafico top-1 por tamano: https://huggingface.co/Xylolabs/Unlimited-SVG-GGUF/resolve/main/top1-by-size-dark.png
