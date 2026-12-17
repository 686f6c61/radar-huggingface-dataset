# Xylolabs/Unlimited-SVG-GGUF

## Resumen

Unlimited-SVG GGUF es una coleccion de cuantizaciones en formato GGUF del modelo Baidu/Unlimited-SVG, un modelo multimodal de tipo image-text-to-text especializado en generar codigo SVG a partir de imagenes. Lo publica Xylolabs, que ha convertido los pesos originales de Baidu a GGUF y los ha cuantizado con una matriz de importancia (imatrix) derivada de texto SVG, con el objetivo de ejecutarlo en llama.cpp.

El modelo base es un Mixture of Experts (MoE) con 2.934.734.080 parametros totales segun los metadatos del Hub. El repositorio ocupa 12,9 GB e incluye el proyector de vision en BF16 o Q8_0, la imatrix y un parche para llama.cpp que anade soporte al tipo de proyector `unlimitedsvg`. El proyector procesa una vista unica de 2048 × 2048 sin tiles, tal como hace el codigo de inferencia de Baidu.

Su relevancia radica en que permite ejecutar localmente un modelo de generacion de SVG desde imagen con cuantizaciones de entre 1,64 GB y 3,13 GB, con perdida de calidad medida frente a BF16 (KL de 0,0025 en Q8_0 a 0,0751 en IQ4_XS). La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), multimodal image-text-to-text con proyector de vision |
| Parametros totales | 2.934.734.080 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de ejecucion usa `-c 32768`) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS (texto); proyector en BF16 o Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp), mas proyector mmproj en GGUF |

## Arquitectura y entrenamiento

El modelo base es Baidu/Unlimited-SVG, descrito en los tags como MoE y con pipeline image-text-to-text. La model card de esta cuantizacion no detalla la arquitectura interna ni el proceso de entrenamiento del modelo original: no se indica numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO. Lo unico documentado es que el proyector de vision procesa una unica vista de 2048 × 2048 sin tiles, replicando el comportamiento del codigo de inferencia de Baidu.

La innovacion practica de esta publicacion es la integracion con llama.cpp: requiere el commit `ce94c09` y el parche `llama.cpp-unlimited-svg.patch`, ya que llama.cpp sin parchear rechaza el proyector con el error `unknown projector type: unlimitedsvg`. Las cuantizaciones de texto se han generado con una matriz de importancia construida a partir de texto SVG, lo que explica que la perdida de calidad sea baja en tareas de generacion de SVG.

## Capacidades

- Generacion de codigo SVG a partir de una imagen de entrada (image-text-to-text).
- Generacion de texto conversacional (tag `conversational`).
- Razonamiento multimodal limitado a la tarea de conversion imagen a SVG.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Ejecucion local mediante llama.cpp con `llama-mtmd-cli` y `llama-server`.
- Plantilla de chat `deepseek-ocr` en el ejemplo de ejecucion.
- No se documentan capacidades de tool calling, agentes, audio ni otros idiomas.

## Casos de uso

- Vectorizacion automatica de imagenes a SVG: el modelo recibe una imagen redimensionada a 2048 × 2048 y genera el codigo SVG correspondiente, util para convertir logotipos o ilustraciones en vectores editables.
- Generacion de iconos y assets vectoriales en pipelines de diseno: integrable en un flujo que prepare la imagen (fondo blanco, padding a 2048 × 2048) y ejecute `llama-mtmd-cli` para producir el SVG.
- Conversion de bocetos o capturas a graficos escalables: adecuado porque el modelo trabaja con una vista unica sin tiles, simplificando el preprocesado.
- Prototipado local en equipos sin GPU de gran memoria: las cuantizaciones Q4_K_M (1,95 GB) e IQ4_XS (1,64 GB) permiten ejecucion en hardware modesto.
- Automatizacion de documentacion tecnica: generar diagramas SVG a partir de imagenes de referencia en repositorios o wikis.
- Servicio de conversion bajo demanda con `llama-server`: el tag `endpoints_compatible` y las notas de `llama-server` en BENCHMARKS.md indican que puede exponerse como API.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de las cuantizaciones frente a BF16 (divergencia KL media y acuerdo top-1 sobre texto SVG reservado, en fragmentos de 512 tokens con llama.cpp) y el numero de SVG validos generados en modo greedy sobre ocho imagenes reservadas:

| Cuantizacion | Tamano | KL | top-1 | SVG validos |
|---|---:|---:|---:|---:|
| Xylolabs Q8_0 | 3,13 GB | 0,0025 | 96,9% | 8/8 |
| Xylolabs Q6_K | 2,61 GB | 0,0079 | 93,7% | 8/8 |
| Xylolabs Q5_K_M | 2,22 GB | 0,0194 | 92,3% | 8/8 |
| Xylolabs Q4_K_M | 1,95 GB | 0,0565 | 88,0% | 7/8 |
| Xylolabs IQ4_XS | 1,64 GB | 0,0751 | 86,0% | 8/8 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 1,64 GB (IQ4_XS) y 3,13 GB (Q8_0) para el modelo de texto, mas el proyector de vision (BF16 o Q8_0) y la cache KV para el contexto configurado (el ejemplo usa 32768 tokens).
- GPU recomendadas: no disponible en la informacion proporcionada; el ejemplo usa `-ngl 99` para descargar todas las capas en GPU.
- Cabe en GPU de consumo: si, dado el tamano de las cuantizaciones (1,64-3,13 GB); no se especifican modelos concretos.
- Opciones de despliegue: llama.cpp (commit `ce94c09` con `llama.cpp-unlimited-svg.patch`), `llama-mtmd-cli` y `llama-server`.
- Latencia y throughput: no disponibles.
- Nota de ejecucion: el ejemplo usa `--flash-attn off`, `--temp 0`, `-n 30000` y plantilla `deepseek-ocr`.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia interna, las propias cuantizaciones de este repositorio se comparan entre si en la tabla de benchmarks anterior (KL y SVG validos frente a BF16).

## Limitaciones y advertencias

- Requiere un parche especifico de llama.cpp (commit `ce94c09`); versiones sin parchear rechazan el proyector.
- El preprocesado de imagen es obligatorio: padding a 2048 × 2048 sobre gris y transparencia aplanada sobre blanco.
- La cuantizacion Q4_K_M produce 7/8 SVG validos frente a 8/8 en el resto; IQ4_XS tiene mayor KL (0,0751) aunque mantiene 8/8.
- No se documentan sesgos conocidos, idiomas soportados ni comportamiento fuera de la tarea SVG.
- Riesgo de alucinacion en la generacion de SVG no cuantificado mas alla de las metricas de validez XML y parseo.
- Licencia MIT, sin restricciones documentadas para uso comercial; el modelo original es de Baidu.
- El archivo BF16 completo fue eliminado el 2026-12-17; solo quedan las cuantizaciones.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Unlimited-SVG-GGUF
- Modelo base: https://huggingface.co/baidu/Unlimited-SVG
- Repositorio de assets/parche: https://github.com/XylolabsInc/tensix-bfp-gptq
- llama.cpp: https://github.com/ggml-org/llama.cpp
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Unlimited-SVG-GGUF/blob/main/BENCHMARKS.md
