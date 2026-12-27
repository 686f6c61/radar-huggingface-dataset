# Xylolabs/PaddleOCR-VL-1.8-DEEPX

## Resumen

PaddleOCR-VL-1.8-DEEPX es una conversión cuantizada a 8 bits del modelo de visión-lenguaje PaddleOCR-VL-1.8 de PaddlePaddle, preparada por Xylolabs para ejecutarse sobre la NPU de borde DEEPX DX-M1 mediante el runtime `dx-open-runtime` (librería `dxrt`). El modelo resuelve el problema de extracción de texto y análisis estructurado de documentos (OCR y *document parsing*) en entornos de borde con memoria muy limitada: el decodificador de texto (32 grafos DXNN) ocupa 0,34 GiB de DRAM en la NPU y el codificador de visión (110 grafos DXNN a 448x448) ocupa 0,41 GiB, lo que suma unos 0,75 GiB en total.

Se trata de un proyecto de la comunidad, no afiliado a DEEPX Co., Ltd., y hereda la licencia Apache 2.0 del modelo base. Su relevancia ahora radica en que permite ejecutar un modelo de OCR multimodal de calidad en formato de tarjeta M.2 (DX-M1) con un consumo mínimo de memoria, publicando además métricas de fidelidad de cuantización y de rendimiento medidas directamente sobre la tarjeta.

La arquitectura detallada del modelo base, su número exacto de parámetros y su ventana de contexto no están disponibles en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language (codificador de vision 448x448 + decodificador de texto), exportada a grafos DXNN para NPU DX-M1 |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (el ejemplo de uso emplea `--ctx 512`) |
| Tipos de cuantizacion | 8 bits (grafos DXNN de 8 bits para decodificador de texto y codificador de vision) |
| Idiomas soportados | Ingles, chino, multilingue |
| Licencia | Apache 2.0 (heredada de PaddlePaddle/PaddleOCR-VL-1.8) |
| Formato de pesos | Grafos DXNN empaquetados en `graphs/`, `vision/graphs/` y `pack/` (tokenizer incluido); no safetensors ni GGUF |

## Arquitectura y entrenamiento

El artefacto es un modelo vision-lenguaje del pipeline `image-text-to-text` en el que un codificador de visión de 448x448 procesa la imagen y alimenta a un decodificador de texto autorregresivo. Ambos componentes están exportados a grafos DXNN de 8 bits para la NPU DX-M1: 32 grafos para el decodificador y 110 grafos para el codificador de visión. El prompt emplea etiquetas especiales como `|begin_of_sentence|`, `|IMAGE_START|`, `|IMAGE_PLACEHOLDER|` y `|IMAGE_END|`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO ni sobre innovaciones de arquitectura del modelo base. La model card menciona que, según el paper asociado, el entrenamiento de la versión 1.8 parte de PaddleOCR-VL-1.6 (nota marcada como pendiente de confirmar por el autor). Sí se documentan métricas de cuantización: la fidelidad del decodificador frente a FP32 medida en WikiText-2 es de KL 0,0086 con top-1 del 96,1% sobre 128 filas en la tarjeta, y de KL 0,0116 con top-1 del 93,9% sobre 512 filas en el simulador `dxcc-sim`; el codificador de visión alcanza una similitud coseno de 0,99093 en `dxcc-sim`.

## Capacidades

- Reconocimiento óptico de caracteres (OCR) sobre imágenes de documentos.
- Análisis y parseo de documentos (*document-parse*) a partir de imagen y texto.
- Generación de texto condicionada por imagen (pipeline image-text-to-text).
- Procesamiento de imágenes de entrada a resolución 448x448.
- Capacidades multilingües; la model card declara inglés, chino y multilingüe.
- Ejecución en NPU de borde DX-M1 con runtime `dx-open-runtime`.
- No se documentan en la información disponible capacidades de tool calling, uso de agentes, razonamiento multi-paso, modo de razonamiento con etiquetas think ni otras modalidades (audio, vídeo).

## Casos de uso

- Digitalización de recibos y tickets en dispositivos de borde: el modelo lee `example/receipt.png` y produce texto con alta fidelidad (85/85 tokens exactos en modo greedy sobre la tarjeta), adecuado para terminales de punto de venta con NPU DX-M1.
- Extracción de texto de documentos escaneados en equipos con poca memoria: al ocupar 0,34 GiB el decodificador y 0,41 GiB el codificador de visión, cabe en placas embebidas con DRAM reducida.
- Procesamiento local de documentos confidenciales sin salida a la nube: la inferencia ocurre íntegramente en la NPU local con KL 0,0086 frente a FP32, lo que facilita flujos de trabajo con requisitos de privacidad.
- Clasificación y parseo de facturas, formularios y contratos: el modelo tolera entrada multilingüe (inglés, chino y otros idiomas) y genera texto estructurado.
- Automatización de archivo documental en entornos industriales: con 78,95 tokens/s de decodificación y TTFT de 1,17 s para 128 tokens de prompt, es viable para lotes de documentos en dispositivos de borde.
- Prototipado rápido de aplicaciones OCR: la instalación mediante `curl` del runtime precompilado y la descarga del repositorio de 1,1 GB permiten poner en marcha una demo sin GPU.

## Benchmarks y rendimiento

Mediciones publicadas en la model card sobre una tarjeta DX-M1 M.2 (PCIe 3.0 x4, firmware 2.7.6), host Ryzen 5 9600X con `dxm1-open 3.2.2`, runtime `dx_open_llm` (build de desarrollo de `dx-open-runtime` v0.1.2), KV en FP32, `--fast --spin-us 2000`, batch 1, prompt WikiText-2 de 128 tokens y 128 tokens greedy (mediana de 3 ejecuciones, <= 70 °C):

| Metrica | Valor |
|---|---:|
| Decodificacion de texto (KV FP32) | 78,95 tokens/s (12,67 ms/token) |
| Decodificacion de texto (`--async-reap`, bit-exact) | 78,97 tokens/s (12,66 ms/token) |
| TTFT de texto (128 tokens de prompt) | 1,17 s |
| DRAM residente en NPU | 0,34 GiB decodificador (32 grafos) + 0,41 GiB vision (110 grafos) |
| WikiText-2 KL / top-1 (128 filas, en tarjeta) | 0,0086 / 96,1% |
| WikiText-2 KL / top-1 (512 filas, simulador `dxcc-sim`) | 0,0116 / 93,9% |
| Codificador de vision (448x448, `vision/graphs/`) | 0,41 GiB, coseno 0,99093 en `dxcc-sim` |
| OCR de recibo (decodificador en DX-M1, grafos de vision en `dxcc-sim`) | 75,29 tokens/s, 85/85 tokens exactos en greedy |

No se han publicado en la información disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- NPU DEEPX DX-M1 (tarjeta M.2, PCIe 3.0 x4, firmware 2.7.6); DRAM residente total de 0,75 GiB (0,34 GiB decodificador + 0,41 GiB visión).
- Host de referencia: Ubuntu 26.04 x86-64 con AVX2/FMA, Ryzen 5 9600X en las mediciones publicadas.
- No está diseñado para GPU consumer: el artefacto son grafos DXNN para NPU, no pesos en safetensors o GGUF, por lo que no cabe en GPU NVIDIA/AMD en su formato actual.
- Despliegue mediante `dx-open-runtime` v0.7.2 (instalación con `install.sh --prebuilt`) y `dx_open_llm`; requiere `uv` y `huggingface-hub` para la descarga.
- Rendimiento observado: 78,95 tokens/s de decodificación, TTFT de 1,17 s para 128 tokens de prompt, 75,29 tokens/s en OCR de recibo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PaddleOCR-VL-1.8-DEEPX | No disponible | No disponible | 78,95 tok/s; KL 0,0086 en WikiText-2; 85/85 tokens en OCR de recibo | Apache 2.0 | Hugging Face, runtime `dxrt` |
| PaddlePaddle/PaddleOCR-VL-1.8 (base) | No disponible | No disponible | No disponible para comparar | Apache 2.0 | Hugging Face |
| PaddleOCR-VL-1.6 | No disponible | No disponible | No disponible | Apache 2.0 | Hugging Face |
| Otros modelos OCR de borde | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para comparar número de parámetros, contexto o rendimiento frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- Riesgo de alucinación: como modelo generativo de texto, puede producir caracteres o contenidos erróneos en OCR; las métricas publicadas se refieren a WikiText-2 y a un recibo concreto, no a un conjunto exhaustivo de documentos.
- La cuantización a 8 bits introduce degradación frente a FP32 medida en KL 0,0086-0,0116 y top-1 entre 93,9% y 96,1%, dependiendo del número de filas evaluado.
- Limitación práctica de entrada: el runtime, según la model card, todavía no puede preparar imágenes propias; el ejemplo lee los embeddings preparados de `example/receipt.png` mediante `--splice` con una ruta de embeddings precalculados. Es una limitación de producción importante.
- Idiomas: se declaran inglés, chino y multilingüe; no hay evidencia de evaluación específica en español ni de idiomas con escrituras no latinas fuera de las citadas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la model card contiene notas TODO del autor que cuestionan la cadena de licencia y el `base_model` real (el paper indica que 1.8 parte de 1.6); conviene verificar antes de un despliegue en producción.
- Dependencia de hardware propietario: requiere NPU DEEPX DX-M1 y firmware 2.7.6; no es portable a GPU sin reexportar el modelo.
- Las mediciones se han hecho con un build de desarrollo de `dx-open-runtime` v0.1.2 y `dxm1-open 3.2.2`; el rendimiento puede variar con otras versiones.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de adopción ni de soporte comunitario amplio.
- Proyecto comunitario no afiliado a DEEPX Co., Ltd.; las marcas DEEPX y DX-M1 pertenecen a dicha empresa.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/PaddleOCR-VL-1.8-DEEPX
- Modelo base: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8
- Revisión del modelo base citada en la card: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8/tree/7ce6ff8e4aac449e61f6086641912161b09216ae
- Repositorio PaddleOCR: https://github.com/PaddlePaddle/PaddleOCR
- Runtime dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Script de instalación del runtime: https://raw.githubusercontent.com/XylolabsInc/dx-open-runtime/v0.7.2/scripts/install.sh
- Repositorio de referencia de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Instalador de uv: https://astral.sh/uv/0.14.0/install.sh
- Paper: arXiv:2612.04209, https://arxiv.org/abs/2612.04209
- Ficheros del repositorio (BENCHMARKS.md, LICENSE, NOTICE): https://huggingface.co/Xylolabs/PaddleOCR-VL-1.8-DEEPX/tree/main
