# Xylolabs/MiniCPM5-1B-DX-M1

## Resumen

MiniCPM5-1B-DX-M1 (publicado en el repositorio como MiniCPM5-1B-DEEPX) es una exportación cuantizada de openbmb/MiniCPM5-1B en forma de grafos DXNN para la NPU DEEPX DX-M1. La desarrolla Xylolabs, un proyecto comunitario independiente no afiliado a DEEPX Co., Ltd., y se distribuye con licencia Apache 2.0 heredada del modelo base.

El problema que resuelve es la ejecución de un modelo de lenguaje de 1.000 millones de parámetros sobre aceleradores de borde DEEPX DX-M1 (formato M.2) mediante el runtime `dx-open-runtime`, en lugar de GPUs de escritorio o servidor. El paquete incluye grafos de prompt de 64 filas junto a los grafos de decodificación, pesos en cuantización W6/W8 (etiquetas `w6`, `w8`) y un tokenizador empaquetado, con un tamaño de repositorio de 2,1 GB (0,8 GB de ellos ficheros de host).

Es relevante ahora porque permite desplegar un LLM de 1B en una NPU de bajo consumo con un flujo de instalación reproducible por script (Ubuntu 26.04 x86-64 con AVX2/FMA) y métricas publicadas de latencia y memoria (1,12 GiB de memoria de NPU, 220,5 ms hasta el primer token y 41,41 tok/s en decodificación). El contexto declarado por RoPE es de 8.192 posiciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en detalle; grafos DXNN (dxrt/dxnn) derivados del transformer MiniCPM5-1B |
| Parametros totales | 1B (según el nombre del modelo y el modelo base openbmb/MiniCPM5-1B) |
| Parametros activos | no aplica (no es un modelo MoE según la información disponible) |
| Longitud de contexto | 8.192 posiciones (cobertura declarada de RoPE); en el ejemplo se ejecuta con `--ctx 1024` |
| Tipos de cuantizacion | W6 y W8 (etiquetas `w6`, `w8`); no se detalla la asignación por capa |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | grafos DXNN para NPU DEEPX DX-M1, paquete `pack/` con `tokenizer.json`, más grafos en `graphs/`; no se distribuyen safetensors ni GGUF en este repositorio |
| Libreria / runtime | dxrt (`dx-open-runtime` v0.7.4, `dxm1-open` 3.2.3, firmware 2.8.1) |
| Hardware objetivo | NPU DEEPX DX-M1 (M.2 sobre PCIe Gen3 x4) |
| Region | us |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura interna del modelo ni su proceso de entrenamiento: es una conversión de un modelo ya entrenado por OpenBMB. Lo que sí se describe es la forma de la exportación: grafos DXNN compilados para la NPU DX-M1, con un paquete principal que coloca grafos de prompt de 64 filas junto a los grafos de decodificación en el directorio `graphs/`. El artefacto se acompaña de un `tokenizer.json` y de ficheros de host (0,8 GB del total de 2,1 GB).

La cuantización aplicada se identifica mediante las etiquetas `w6` y `w8`, lo que indica pesos de 6 y 8 bits en el grafo DXNN, aunque no se especifica qué tensores usan cada precisión. No hay información sobre número de tokens de entrenamiento, composición del dataset, RLHF/DPO ni innovaciones técnicas del modelo base en la documentación proporcionada. El etiquetado `base_model_relation: quantized` confirma que el repositorio es una cuantización del checkpoint openbmb/MiniCPM5-1B (revisión `ac83f813ba7da263c51a9f3ec37c2072597e54af`).

## Capacidades

- Generación de texto autoregresiva en inglés, con prompt con formato de chat (`<|im_start|>user ... <|im_end|>`, `<|im_start|>assistant`); el ejemplo de la model card produce la respuesta correcta a "What is the capital of France?".
- Plantilla de chat con etiquetas think: el prompt de ejemplo incluye un bloque de razonamiento vacío entre etiquetas think antes de la respuesta.
- Inferencia en dos fases separadas: prefill (`--prefill` con fichero de IDs) y decodificación incremental con límite de tokens nuevos (`--max-new`).
- Ejecución con opciones de ajuste de rendimiento: `--fast`, `--fast-math`, `--threads`, `--spin-us`.
- Longitud de contexto configurable en tiempo de ejecución (ejemplo con 1.024 tokens; RoPE cubre hasta 8.192 posiciones).
- No se documentan en la información disponible: tool calling, function calling, soporte de agentes, capacidades multimodales (visión/audio), matemáticas o generación de código específicas.

## Casos de uso

- Asistente conversacional en dispositivos de borde: el modelo se ejecuta íntegramente en una NPU DX-M1 con 1,12 GiB de memoria de NPU, lo que permite integrar un chatbot de chat multi-turno en equipos industriales o embebidos sin GPU dedicada.
- Preguntas y respuestas sobre documentación local: con 8.192 posiciones de contexto RoPE se pueden incluir manuales o fichas técnicas extensas en el prompt y generar respuestas sobre ellos en local.
- Clasificación y resumen de texto en línea de producción: el throughput de 41,41 tok/s en decodificación y 220,5 ms hasta el primer token permiten procesar lotes de textos cortos en un nodo de borde con latencia predecible.
- Enrutado y normalización de entradas en pipelines de datos: usar el modelo como primer eslabón para reformatear, etiquetar o limpiar registros antes de enviarlos a un modelo mayor en la nube.
- Prototipado de asistentes con modo de razonamiento: la plantilla de chat con etiquetas think permite activar cadenas de razonamiento explícitas en el prompt para tareas de análisis sencillas.
- Validación de despliegues en NPU DEEPX: el flujo de instalación por script y el paquete de grafos sirven como referencia para medir latencia y memoria de un LLM de 1B en DX-M1 antes de portar modelos propios.
- Inferencia offline en entornos sin conectividad: al no requerir servicios externos, es adecuado para instalaciones aisladas donde no se puede enviar texto a APIs de terceros.

## Benchmarks y rendimiento

Mediciones publicadas por el autor: DX-M1 M.2 sobre PCIe Gen3 x4 (firmware 2.8.1, 1.000 MHz) en un host Ryzen 5 9600X, con `dxm1-open` 3.2.3, 128 tokens de prompt y 128 tokens de salida, `dx-open-runtime` v0.7.4, 28 de diciembre de 2026.

| Filas de prompt | Primer token (ms) | Decodificación (tok/s) | Decodificación (ms/token) | Memoria de NPU |
|---|---:|---:|---:|---:|
| 64 | 220,5 | 41,41 | 24,15 | 1,12 GiB |

Registro de cambios: el 2026-12-28 el primer token pasó de 250,0 a 220,5 ms con el runtime v0.7.4. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Acelerador: NPU DEEPX DX-M1 en formato M.2 sobre PCIe Gen3 x4; memoria de NPU ocupada: 1,12 GiB en la configuración medida.
- Host: Ubuntu 26.04 x86-64 con AVX2/FMA y `curl`; el benchmark se realizó en un Ryzen 5 9600X con 6 hilos (`--threads 6`).
- Almacenamiento: descarga de 2,1 GB, de los cuales 0,8 GB son ficheros de host.
- GPU: no aplica; este paquete está compilado para la NPU DX-M1 y no se distribuyen pesos en safetensors ni GGUF para ejecución en GPU o CPU con llama.cpp, vLLM u Ollama.
- Software: `dx-open-runtime` v0.7.4, `dxm1-open` 3.2.3, firmware 2.8.1, `uv` 0.14.0 y `tokenizers<1` para el tokenizador.
- Latencia y throughput medidos: 220,5 ms hasta el primer token y 41,41 tok/s (24,15 ms/token) con 64 filas de prompt y 128 tokens de salida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Rendimiento | Licencia |
|---|---|---|---|---|---|
| MiniCPM5-1B-DX-M1 (este) | 1B | 8.192 posiciones (RoPE) | Grafos DXNN para NPU DEEPX DX-M1 | 220,5 ms al primer token; 41,41 tok/s en DX-M1 | Apache 2.0 |
| openbmb/MiniCPM5-1B (modelo base) | 1B | no disponible | Pesos originales del modelo base | no disponible | Apache 2.0 |
| Alternativas de 1B en formato GGUF para CPU/GPU | no disponible | no disponible | GGUF (llama.cpp, Ollama) | no disponible | no disponible |

No se dispone de datos de rendimiento de calidad del modelo base ni de alternativas comparables en la información proporcionada, por lo que la comparación se limita al formato de despliegue, el hardware objetivo y la licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el repositorio no documenta evaluaciones de sesgo ni de seguridad.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad; se trata de un modelo de 1B parámetros, por lo que la verificación de salidas en producción es responsabilidad del integrador.
- Idiomas: no se declaran idiomas soportados; el ejemplo de la model card está en inglés y no hay evidencia de calidad en castellano.
- Licencia: Apache 2.0, que permite uso comercial; debe conservarse el fichero `NOTICE` y las atribuciones del modelo base openbmb/MiniCPM5-1B.
- Dependencia de hardware propietario: los grafos DXNN solo se ejecutan en NPU DEEPX DX-M1 con `dx-open-runtime`; no hay ruta de ejecución en GPU, CPU o Apple Silicon con este repositorio.
- Requisitos de entorno estrictos: Ubuntu 26.04 x86-64 con AVX2/FMA, versiones concretas del runtime (v0.7.4), `dxm1-open` 3.2.3 y firmware 2.8.1; otras versiones pueden invalidar los grafos o las métricas publicadas.
- Contexto efectivo: aunque RoPE cubre 8.192 posiciones, el ejemplo de ejecución usa `--ctx 1024`; no se han publicado métricas de memoria o latencia para contextos mayores.
- Adopción: el repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin pipeline declarado.
- Marcas: proyecto comunitario independiente, no afiliado ni respaldado por DEEPX Co., Ltd.; DEEPX y DX-M1 son marcas de DEEPX Co., Ltd.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/MiniCPM5-1B-DX-M1
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-1B (revisión https://huggingface.co/openbmb/MiniCPM5-1B/tree/ac83f813ba7da263c51a9f3ec37c2072597e54af)
- Guía de ejecución en el Model Zoo: https://modelzoo.xylolabs.com/m/minicpm5-1b-deepx/
- Repositorio del runtime: https://github.com/XylolabsInc/dx-open-runtime (script de instalación v0.7.4)
- Repositorio de assets y utilidades: https://github.com/XylolabsInc/tensix-bfp-gptq
- Ficheros citados en el repositorio: `BENCHMARKS.md`, `LICENSE`, `NOTICE`
