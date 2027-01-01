# Xylolabs/Qwen3.5-9B-EXL3-4.0bpw

## Resumen

Qwen3.5-9B-EXL3-4.0bpw es una cuantizacion en formato EXL3 (ExLlamaV3) del modelo base Qwen/Qwen3.5-9B, publicada por Xylolabs. El modelo cuantizado reduce el checkpoint a un fichero de 6,96 GB con una precision media de 4,0 bits por peso (bpw), manteniendo las capas de vision aptas para cuantizacion a 6 bpw para preservar mejor su calidad.

El interés practico de esta ficha radica en que permite ejecutar un modelo de la familia Qwen 3.5 de 9B con un footprint de memoria muy contenido en GPUs de consumo, con un impacto medido en calidad frente al BF16 del modelo base: una divergencia KL media de 0,019 y un 93,99 % de acuerdo top-1 en la evaluacion realizada por el autor. La licencia Apache-2.0 del modelo base y del cuantizado facilita su uso tanto en investigacion como en despliegues comerciales.

Al tratarse de una cuantizacion, la arquitectura, el entrenamiento y las capacidades funcionales no se definen en esta ficha por separado, sino que heredan de Qwen/Qwen3.5-9B (revision `c202236235`). Los datos disponibles en la informacion proporcionada no incluyen detalles de arquitectura, contexto, idiomas ni benchmarks del modelo original, por lo que se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: Qwen3.5-9B; tag de arquitectura: qwen3_5) |
| Parametros totales | 3.480.931.712 (pesos publicados en el repo cuantizado, segun metadatos del Hub); el modelo base se denomina 9B |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 4,0 bpw (capas de vision a 6 bpw) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (EXL3, libreria exllamav3) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna ni sobre el proceso de entrenamiento del modelo base Qwen/Qwen3.5-9B en la informacion proporcionada. El unico dato estructural es el tag `qwen3_5` y la referencia al repositorio base en la revision `c202236235`.

El proceso de cuantizacion aplicado por Xylolabs produce pesos EXL3 de 4,0 bpw con excepcion de las capas de vision, que se cuantizan a 6 bpw. La evaluacion de precision publicada por el autor emplea ExLlamaV3 1.7.5 sobre una GPU NVIDIA H200, con 80 ventanas de WikiText-2, 40 de chat y 40 ventanas held-out, midiendo divergencia KL y acuerdo top-1 frente a BF16. No se indica el metodo concreto de calibracion ni si hubo optimizacion por capa o sensibilidad.

## Capacidades

- Generacion de texto y conversacion: el modelo declara los tags `text-generation` y `conversational`.
- Capacidades de vision: la model card menciona explicitamente capas de vision cuantizadas a 6 bpw, por lo que el modelo base contiene componentes visuales.
- Razonamiento, codigo, matematicas, tool calling, soporte de agentes y modo thinking: no disponibles en la informacion proporcionada.
- Idiomas: no disponible.
- Capacidades especiales (audio, vision multimodal detallada): solo se confirma la existencia de capas de vision; el resto no disponible.

## Casos de uso

- Ejecucion local en GPU de consumo: con un fichero de 6,96 GB en EXL3, el modelo puede cargarse en tarjetas de 8-12 GB de VRAM, lo que permite desplegar un 9B con requisitos de memoria reducidos.
- Servicio de texto en un solo nodo con TabbyAPI: el formato EXL3 esta pensado para ExLlamaV3 y TabbyAPI, de modo que se puede exponer una API compatible con OpenAI para aplicaciones de chat y generacion.
- Prototipado de aplicaciones conversacionales: el modelo conserva el 93,99 % de acuerdo top-1 con BF16 y un KL de chat de 0,0267, suficiente para pruebas de producto y evaluacion de prompts antes de pasar a BF16.
- Entornos con VRAM limitada compartida: al ahorrar memoria respecto a BF16, deja espacio libre para el contexto KV y para otros procesos en la misma GPU.
- Fine-tuning o investigacion sobre modelos cuantizados: sirve para estudiar el impacto de la cuantizacion de 4 bpw en tareas de chat o razonamiento frente al modelo base.
- Inferencia multimodal aproximada: al mantener las capas de vision a 6 bpw, es la variante indicada si se necesita el componente visual del modelo base con menor perdida de calidad en esa parte.
- Demos offline y entornos sin conectividad: el checkpoint unico descargable de 7 GB puede distribuirse internamente y ejecutarse sin servicios externos.

## Benchmarks y rendimiento

Los datos publicados en la model card son metricas de fidelidad frente a BF16 (ExLlamaV3 1.7.5, NVIDIA H200, 80 ventanas WikiText-2, 40 de chat y 40 held-out):

| Cuantizacion | Fichero | Tamano | WikiText-2 KL | Chat KL | Held-out KL | KL medio | Top-1 medio |
|---|---|---:|---:|---:|---:|---:|---:|
| Xylolabs EXL3 4,0 bpw | `model.safetensors` | 6,962117 GB | 0,014132049 | 0,026742979 | 0,016447453 | 0,019107493 | 93,9941 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el peso ocupa 6,96 GB; sumando overhead de ejecucion y cache KV, el total depende de la longitud de contexto (no disponible). Como referencia, el checkpoint cabe holgadamente en GPUs de 12 GB y de forma ajustada en GPUs de 8 GB con contextos cortos.
- GPU recomendadas: el autor reporta la evaluacion en NVIDIA H200; para produccion con throughput alto son adecuadas A100, H100 o H200. Para uso local, RTX 4090, RTX 4080 Super y tarjetas de 12-16 GB.
- Cabe en GPU de consumo: si, en GPUs de 12 GB o mas (RTX 3060 12 GB, RTX 4070, RTX 4090) sin overcommit y con contextos moderados; en 8 GB solo con contextos muy cortos.
- Opciones de despliegue: TabbyAPI con ExLlamaV3 es la ruta documentada; no se indica soporte de llama.cpp, Ollama, vLLM ni TGI para el formato EXL3.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-9B-EXL3-4.0bpw | 3.480.931.712 (pesos del cuantizado) | no disponible | KL medio 0,0191 y top-1 93,99 % frente a BF16 | apache-2.0 | Hugging Face (formato EXL3) |
| Qwen/Qwen3.5-9B (BF16 original) | 9B (denominacion) | no disponible | referencia BF16 | apache-2.0 | Hugging Face (revision `c202236235`) |
| Otras cuantizaciones del mismo modelo | no disponible | no disponible | no disponible | apache-2.0 | no disponible |
| Modelos comparables de 9B de terceros | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; en cualquier caso, el modelo heredaria los sesgos del modelo base Qwen/Qwen3.5-9B.
- Riesgo de alucinacion: no se han publicado evaluaciones de alucinacion; el recorte a 4,0 bpw anade una divergencia adicional frente a BF16 (KL medio 0,019).
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no constan en la informacion disponible, por lo que no es posible confirmar el comportamiento en contextos largos ni en idiomas distintos del ingles.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene revisar el fichero LICENSE y el NOTICE del repositorio, que incluyen atribucion a Jiyong Youn (hletrd) y Xylolabs Inc.
- Compatibilidad: el formato EXL3 requiere ExLlamaV3 o TabbyAPI; no es compatible directamente con llama.cpp, Ollama, vLLM ni TGI segun la informacion disponible.
- Precision asimetrica: las capas de vision se cuantizan a 6 bpw y el resto a 4,0 bpw, lo que introduce un perfil mixto que puede comportarse distinto en tareas multimodales.
- Estado del repositorio: sin descargas ni likes en el momento de la consulta, y creado y actualizado el mismo dia, por lo que el mantenimiento y las validaciones externas no son conocidos.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-EXL3-4.0bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B/tree/c202236235762e1c871ad0ccb60c8ee5ba337b9a
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- Detalles de benchmarks (referenciados en la model card): BENCHMARKS.md y accuracy-by-size.csv del repositorio
- Repositorio de recursos de marca Xylolabs: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/ (imagenes del encabezado)
