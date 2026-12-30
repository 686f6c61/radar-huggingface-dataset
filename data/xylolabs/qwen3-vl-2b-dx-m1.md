# Xylolabs/Qwen3-VL-2B-DX-M1

## Resumen

Qwen3-VL-2B-DX-M1 es una compilación del decodificador de texto de Qwen/Qwen3-VL-2B-Instruct para la NPU DEEPX DX-M1, publicada por Xylolabs. No es un modelo entrenado desde cero, sino una cuantización y compilación de grafos (relación `quantized` respecto al modelo base) que traslada la mayor parte de la carga de inferencia del decodificador a la NPU, dejando en el host las operaciones no soportadas por el acelerador.

El paquete contiene grafos con pesos de 4, 6 y 8 bits (5,49 bits por peso de media) y grafos de prompt en INT8, ejecutados mediante la librería `dxrt` y el runtime `dx-open-runtime`. Según el autor, el host calcula los embeddings, las normas, la atención, las 8 mayores entradas `down` de la feed-forward por token en 13 capas y el muestreo; la torre de visión se distribuye por separado en el repositorio Qwen3-VL-2B-Vision-DEEPX.

El interés principal es la inferencia multimodal en hardware de borde con una NPU de bajo consumo: el autor reporta 22,6 tok/s de decodificación y 617 ms de TTFT sobre una DX-M1 M.2 conectada por PCIe 3.0 x4, con una fidelidad respecto al modelo BF16 de 90,2 % de top-1 en WikiText-2 y 30/33 en una prueba de respuesta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador transformer de Qwen3-VL-2B-Instruct compilado en grafos para NPU DEEPX DX-M1 (host: embeddings, normas, atención, outliers y muestreo) |
| Parametros totales | No disponible en la información proporcionada (el ID indica 2B para el modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como máximo del modelo; el ejemplo de quickstart usa `--ctx 1024` y el benchmark usa prompt de 128 tokens más 128 tokens de salida |
| Tipos de cuantizacion | Pesos de 4, 6 y 8 bits (5,49 bits por peso de media); grafos de prompt en INT8 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (heredada de Qwen/Qwen3-VL-2B-Instruct) |
| Formato de pesos | Paquete `dxrt` con directorios `pack` (tokenizer y artefactos) y `graphs` (grafos compilados de prompt y decodificación) |
| Biblioteca | dxrt |
| Tamano del repo | 3,9 GB |
| Huella de grafos en NPU | 2,43 GiB (116 grafos de decodificación, 112 de prompt) |
| Torre de vision | No incluida; en Qwen3-VL-2B-Vision-DEEPX |

## Arquitectura y entrenamiento

El modelo es una cuantización compilada, no un entrenamiento nuevo. El autor no documenta datos de entrenamiento, número de tokens, composición del dataset ni etapas de alineación (RLHF/DPO) propias: todo ello procede del modelo base Qwen/Qwen3-VL-2B-Instruct, que se enlaza en el commit `89644892e4d85e24eaac8bacfd4f463576704203`. La innovación técnica está en la partición de cómputo: los grafos del decodificador (incluidos los de prompt en INT8) se ejecutan en la NPU DX-M1, mientras que el host asume embeddings, normas, atención, el muestreo y las 8 mayores entradas `down` de la feed-forward en 13 capas seleccionadas por desviación (outliers), activables con la opción `--outliers`.

La compilación emplea grafos separados para pesos de 4, 6 y 8 bits, con una media de 5,49 bits por peso, lo que reduce la memoria frente a un INT8 uniforme y mantiene la quality respecto al BF16: el autor reporta 0 respuestas perdidas y 1 empate cercano en 33 preguntas frente al modelo sin cuantizar. El proyecto se identifica como comunitario e independiente, sin afiliación con DEEPX Co., Ltd.

## Capacidades

- Generación de texto y diálogo multimodal en formato chat con los tokens especiales de Qwen (`<|im_start|>`, `<|im_end|>`), siempre que se combine con la torre de visión del repositorio de visión.
- Capacidad heredada del modelo base Qwen3-VL-2B-Instruct para razonamiento, código y matemáticas, sujeta a la degradación de la cuantización de 5,49 bits por peso.
- Ejecución de decodificación en NPU con grafos de prompt y de decodificación separados, con opciones de prefill, muestreo y control de hilos en el runtime.
- Control de memoria y de latencia mediante `--ctx`, `--max-new`, `--threads`, `--fast` y `--spin-us`.
- No se documentan en la información disponible soporte de tool calling, agentes, modo de razonamiento con etiquetas think, audio ni visión directa dentro de este repositorio.

## Casos de uso

- Asistente de texto en dispositivo de borde: integrado en un equipo con una DX-M1 M.2, el modelo responde consultas conversacionales a 22,6 tok/s con TTFT de 617 ms, suficiente para interfaces de voz o chat local sin depender de la nube.
- Reconocimiento visual de documentos en caja de tienda o fábrica: combinado con Qwen3-VL-2B-Vision-DEEPX, permite leer etiquetas y formularios y generar resúmenes estructurados dentro del propio equipo, con la ventaja de que los datos no salen del sitio.
- Clasificación y resumen de tickets en tiempo real: con ventanas de contexto de 1024 tokens en el ejemplo de quickstart, sirve para categorizar y resumir solicitudes cortas en un pipeline de atención al cliente desplegado en una línea de producto con NPUs de bajo consumo.
- Automatización de ruteo en terminales industriales: el modelo actúa como capa de comprensión de comandos en lenguaje natural que luego ejecuta un motor determinista, reduciendo la latencia frente a soluciones en cloud y manteniendo la aceptación de los permisos de la licencia Apache 2.0.
- Evaluación de modelos en laboratorio de hardware: útil para comparar la fidelidad de una cuantización de 5,49 bits respecto al BF16, replicando la prueba de 33 preguntas y el KL de WikiText-2 que el autor documenta.
- Despliegue de demostraciones offline en portátil o mini-PC: con Ubuntu 26.04 x86-64, AVX2/FMA y el runtime precompilado v0.7.4, se monta una demo reproducible en poco más de 4 GB de descarga, sin depender de servicios externos.
- Integración en un agente de codificación: el prompt de quickstart permite que un agente automatice la instalación del runtime, la descarga del paquete y la ejecución del ejemplo, útil como prueba de humo de una infraestructura de NPUs.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí publica medidas de sistema y de fidelidad frente al modelo sin cuantizar.

| Metrica | Valor |
|---|---|
| Decode | 22,6 tok/s (44,18 ms/tok) |
| TTFT (`dx-open-runtime` v0.7.0, mediana de 4 ejecuciones) | 617 ms |
| Grafos en NPU | 2,43 GiB (116 de decodificación, 112 de prompt) |
| WikiText-2 KL / top-1 | 0,0332 / 90,2 % |
| Chat KL / top-1 | 0,0325 / 97,3 % |
| Answer check | 30/33 (BF16: 30/33; 0 perdidas, 1 empate cercano) |

Condiciones declaradas: DX-M1 M.2 a PCIe 3.0 x4, Ryzen 5 9600X, `dxm1-open 3.2.2`, prompt de 128 tokens en WikiText-2 más 128 tokens greedy, media de 6 ejecuciones iniciadas a 70 °C o menos (firmware 2.8.1, `dx-open-runtime` v0.5.0); las medidas de KL y la prueba de respuesta se tomaron con firmware 2.7.6 y una build de desarrollo v0.1.0. El autor remite a BENCHMARKS.md para la comparación con llama.cpp `Q4_K_M` y las cifras publicadas de DEEPX.

## Requisitos de hardware

- Acelerador obligatorio: NPU DEEPX DX-M1 (la configuración medida es un módulo M.2 por PCIe 3.0 x4); no se documenta ejecución en GPU.
- Huella en NPU: 2,43 GiB de grafos, con 228 grafos compilados (116 de decodificación y 112 de prompt).
- Host: Ubuntu 26.04 x86-64 con instrucciones AVX2/FMA, `dxm1-open` y conexión a internet solo para la instalación inicial; el ejemplo recomienda 6 hilos de CPU (`--threads 6`) y `--spin-us 2000`.
- Memoria del host: no disponible de forma explícita; el repositorio ocupa 3,9 GB y el paquete descargado se copia a un directorio local.
- No cabe en GPU de consumo: el modelo está compilado exclusivamente para la ruta `dxrt` sobre NPU DX-M1.
- Opciones de despliegue: runtime `dx-open-runtime` (instalación con `install.sh --prebuilt --version v0.7.4`) y utilidad `dx_open_vlm` con los parámetros `--pack`, `--graphs`, `--ctx`, `--max-new`, `--prefill`, `--outliers`, `--fast`.
- Throughput y latencia declarados: 22,6 tok/s de decodificación y 617 ms de TTFT en la configuración de referencia; el resto de configuraciones no está medido en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Xylolabs/Qwen3-VL-2B-DX-M1 | No disponible (base 2B) | No disponible (ejemplo con 1024) | NPU DEEPX DX-M1 | 22,6 tok/s, TTFT 617 ms, WikiText-2 top-1 90,2 % | Apache 2.0 | Repo publicado, 0 descargas y 0 likes |
| Qwen/Qwen3-VL-2B-Instruct (base) | 2B | No disponible en la información proporcionada | GPU o CPU | Referencia BF16: 30/33 en la prueba de respuesta del autor | Apache 2.0 | Público en Hugging Face |
| Qwen3-VL-2B cuantizado en llama.cpp `Q4_K_M` | No disponible | No disponible | CPU/GPU con llama.cpp | Cifras comparativas en BENCHMARKS.md del autor, no disponible aquí | Apache 2.0 | Público en Hugging Face |
| DEEPX, cifras publicadas | No disponible | No disponible | NPU DX-M1 | Reportadas en BENCHMARKS.md del autor, no disponibles aquí | No disponible | Repositorio del autor |

## Limitaciones y advertencias

- Solo ejecutable sobre NPU DEEPX DX-M1: requiere el controlador `dxm1-open` y el runtime `dx-open-runtime`; no sirve para despliegue en GPU, Apple Silicon ni CUDA.
- El repositorio no incluye la torre de visión; para tareas de imagen es necesario además Qwen3-VL-2B-Vision-DEEPX y un orquestador que combine ambos paquetes.
- La fidelidad depende de la cuantización de 5,49 bits por peso: el autor reporta 90,2 % de top-1 en WikiText-2 y 97,3 % en chat, es decir, una fracción no trivial de discrepancias frente al BF16.
- El host sigue realizando atención y los cálculos de outliers en 13 capas, por lo que el rendimiento depende de la CPU elegida y del número de hilos; las cifras de 22,6 tok/s corresponden a un Ryzen 5 9600X.
- El contexto máximo real no está documentado; el ejemplo usa 1024 tokens y no hay evidencia publicada de ventanas mayores en este paquete.
- Idiomas soportados no documentados; la calidad multilingüe heredada de Qwen3-VL-2B-Instruct no se ha validado en esta cuantización concreta.
- Riesgo de alucinación propio de un modelo de ~2B paramétros y de la cuantización; no se documentan mitigaciones específicas.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar NOTICE y los términos del modelo base antes de redistribuir.
- El repositorio tiene 0 descargas y 0 likes y las medidas de KL provienen de builds de desarrollo del runtime, por lo que conviene reproducir los benchmarks con la versión actual antes de usarlo en producción.
- Proyecto comunitario no afiliado ni respaldado por DEEPX Co., Ltd.; las marcas DEEPX y DX-M1 pertenecen a esa compañía.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-2B-DX-M1
- Modelo base Qwen3-VL-2B-Instruct: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct/tree/89644892e4d85e24eaac8bacfd4f463576704203
- Torre de visión: https://huggingface.co/Xylolabs/Qwen3-VL-2B-Vision-DEEPX
- Guía de ejecución en el Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-vl-2b-deepx/
- Runtime dx-open-runtime (script de instalación): https://raw.githubusercontent.com/XylolabsInc/dx-open-runtime/v0.7.4/scripts/install.sh
- Assets y proyecto tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Instalador de uv referenciado en la model card: https://astral.sh/uv/0.14.0/install.sh
- Fichero BENCHMARKS.md y LICENSE/NOTICE: citados en la model card, no se proporciona URL directa en la información disponible.
