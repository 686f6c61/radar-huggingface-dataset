# Xylolabs/Qwen3-VL-2B-Vision-DX-M1

## Resumen

Qwen3-VL-2B-Vision-DX-M1 es una exportación en formato DXNN del torre de visión (vision encoder) del modelo Qwen/Qwen3-VL-2B-Instruct, publicada por Xylolabs. No se trata de un modelo completo, sino únicamente del codificador visual cuantizado a INT8 y compilado para la NPU DEEPX DX-M1, con el objetivo de ejecutar la extracción de características de imagen en hardware de borde. El decodificador de texto se distribuye por separado en el repositorio Qwen3-VL-2B-DX-M1.

La relevancia de esta ficha radica en que demuestra un flujo de despliegue de un modelo multimodal de 2B parámetros sobre una NPU de bajo consumo (DX-M1 en formato M.2) mediante el runtime dx-open-runtime. El paquete ocupa 1,2 GB e incluye 105 grafos DXNN que cubren las capas lineales del torre de visión; las operaciones no lineales (LayerNorm, RoPE, atención y GELU) se ejecutan en el host. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (torre de visión del modelo Qwen3-VL-2B-Instruct), exportada a grafos DXNN |
| Parametros totales | No disponible de forma explícita; el modelo base Qwen3-VL-2B-Instruct tiene 2B parámetros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el componente es un codificador de imagen; no gestiona contexto de texto) |
| Tipos de cuantizacion | INT8 (capas lineales en la NPU) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Grafos DXNN (formato propietario de DEEPX) empaquetados en `pack` y `graphs`; no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

El componente es la torre de visión del modelo Qwen3-VL-2B-Instruct, es decir, un vision transformer que convierte una imagen en tokens visuales y características DeepStack. En esta exportación, todas las capas lineales se ejecutan como grafos DXNN en la NPU DX-M1, mientras que el host ejecuta LayerNorm, RoPE, atención y GELU. El resultado son cuatro bloques float32 de 196 x 2048: los tokens de imagen y tres características DeepStack.

No se dispone de información sobre el entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) en la documentación proporcionada. La exportación incluye 105 grafos DXNN que ocupan 408,5 MB en el dispositivo y requieren 808 MB de memoria del host para las columnas de valores atípicos (outlier columns).

## Capacidades

- Extracción de características de imagen: genera tokens visuales y características DeepStack a partir de imágenes de 448 x 448 píxeles.
- Codificación visual para modelos multimodales: pensada para alimentar el decodificador de texto Qwen3-VL-2B-DX-M1.
- Ejecución en NPU de borde: las capas lineales se ejecutan en la DX-M1; el host gestiona las operaciones no lineales.
- Soporte de cuantización INT8 con precisión cercana a FP64 (coseno medio de 0,9939 en tokens de imagen; 0,9997, 0,9967 y 0,9958 en las características DeepStack 1 a 3).
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso por sí mismo: esas capacidades corresponden al decodificador de texto, que se distribuye aparte.
- Solo admite entradas de 448 x 448 píxeles; no hay soporte para otras resoluciones.
- El runtime dx_open_vlm no acepta todavía características de imagen, por lo que la torre funciona como codificador independiente.

## Casos de uso

- Inspección visual en dispositivos de borde: usar la torre de visión en una NPU DX-M1 para extraer características de imágenes en entornos con restricciones de consumo, como cámaras industriales o sistemas embebidos, aprovechando la ejecución INT8 en la NPU.
- Preprocesado para pipelines multimodales: generar tokens visuales y características DeepStack que luego se pasan a un decodificador de texto (por ejemplo, Qwen3-VL-2B-DX-M1) para tareas de descripción de imágenes o respuesta a preguntas visuales.
- Clasificación y recuperación de imágenes: extraer embeddings de 196 x 2048 por imagen para indexar o comparar imágenes en un sistema de búsqueda visual.
- Control de calidad en fabricación: codificar imágenes de 448 x 448 de piezas o productos en la NPU para detectar anomalías mediante un clasificador posterior entrenado sobre las características.
- Análisis de documentos escaneados: procesar recortes de 448 x 448 de páginas o formularios para alimentar un modelo de extracción de información.
- Prototipado de modelos multimodales en hardware DEEPX: validar el rendimiento de la torre de visión en la DX-M1 antes de integrarla en un producto final con el decodificador de texto.

## Benchmarks y rendimiento

Medidos en una tarjeta DX-M1 M.2 (PCIe Gen3 x4, firmware 2.7.6) con un host Ryzen 5 9600X y el driver dxm1-open 3.1.0, sobre imágenes de 448 x 448 (mediana de 80 codificaciones, 8 imágenes de COCO val2017, 10 cada una), frente a PyTorch en float64:

| Metrica | Valor |
|---|---|
| Tiempo de codificacion, una imagen | 2,24 s |
| Tiempo de firmware de la NPU | 0,205 s (1.336 llamadas) |
| Memoria de dispositivo | 408,5 MB (105 grafos) |
| Memoria de host para columnas de valores atipicos | 808 MB |
| Coseno medio de tokens, 196 tokens de imagen | 0,9939 |
| Coseno medio de tokens, caracteristicas DeepStack 1 a 3 | 0,9997, 0,9967, 0,9958 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- NPU DEEPX DX-M1 (tarjeta M.2, PCIe Gen3 x4, firmware 2.7.6) con el driver dxm1-open 3.1.0.
- Memoria de dispositivo: 408,5 MB para los 105 grafos DXNN.
- Memoria de host: 808 MB para las columnas de valores atípicos, más el espacio para el runtime y las operaciones no lineales.
- Host Linux con compilador g++ (C++20) para compilar `src/vit.cpp` contra dx-open-runtime.
- No cabe en GPU de consumo: el formato DXNN es específico de la NPU DEEPX DX-M1.
- Despliegue mediante dx-open-runtime (repositorio GitHub de Xylolabs); no hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 2,24 s por imagen de 448 x 448 de extremo a extremo; 0,205 s de tiempo de firmware en la NPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-VL-2B-Vision-DX-M1 | Torre de visión de un modelo de 2B | No disponible | DXNN (INT8) | Apache 2.0 | Hugging Face (Xylolabs) |
| Qwen/Qwen3-VL-2B-Instruct | 2B | No disponible | Safetensors (FP) | Apache 2.0 | Hugging Face (Qwen) |
| Qwen3-VL-2B-DX-M1 | Decodificador de texto de 2B | No disponible | DXNN | Apache 2.0 | Hugging Face (Xylolabs) |

No se dispone de datos de rendimiento de modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo procesa imágenes de 448 x 448 píxeles; no hay soporte para otras resoluciones.
- No es un modelo completo: no genera texto ni realiza razonamiento; requiere el decodificador Qwen3-VL-2B-DX-M1 para tareas multimodales.
- El runtime dx_open_vlm no acepta todavía características de imagen, por lo que la torre funciona como codificador independiente.
- Depende de hardware específico (NPU DEEPX DX-M1) y del driver dxm1-open; no es portable a GPU o CPU convencionales.
- Requiere compilación manual de `src/vit.cpp` contra dx-open-runtime en un host Linux.
- La cuantización INT8 introduce una pequeña pérdida de precisión (coseno medio de 0,9939 en tokens de imagen).
- No se dispone de información sobre sesgos, idiomas soportados ni riesgos de alucinación del modelo base en la documentación proporcionada.
- Licencia Apache 2.0: uso comercial permitido, sujeto a los términos de la licencia y al NOTICE del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-2B-Vision-DX-M1
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Decodificador de texto: https://huggingface.co/Xylolabs/Qwen3-VL-2B-DX-M1
- Runtime dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Driver dxm1-open: https://github.com/XylolabsInc/dx-open-runtime/blob/main/driver/README.md
- Repositorio tensix-bfp-gptq (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md (referenciado en la model card del repositorio)
