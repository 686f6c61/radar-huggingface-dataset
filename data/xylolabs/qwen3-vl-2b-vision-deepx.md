# Xylolabs/Qwen3-VL-2B-Vision-DEEPX

## Resumen

Qwen3-VL-2B-Vision-DEEPX es una implementación cuantizada a INT8 del torre de visión (vision tower) del modelo Qwen/Qwen3-VL-2B-Instruct, publicada por Xylolabs para ejecutarse sobre la NPU DEEPX DX-M1. No es un modelo generativo completo: es un codificador de características de imagen (pipeline `image-feature-extraction`) empaquetado como grafos DXNN que se ejecutan mediante el runtime `dx-open-runtime` en un host Linux con el driver `dxm1-open` cargado.

El paquete contiene únicamente las capas lineales del torre de visión en INT8 ejecutadas en la NPU; el host se encarga de LayerNorm, RoPE, atención y GELU. El decodificador de texto correspondiente se distribuye por separado en el repositorio Qwen3-VL-2B-DEEPX. La propuesta es relevante para despliegues de visión en el borde (edge) sobre hardware NPU de bajo consumo, donde interesa ejecutar la extracción de características de imagen sin GPU y con un consumo de memoria de dispositivo de unos 408,5 MB.

El modelo base Qwen3-VL-2B-Instruct pertenece a la familia Qwen3-VL de Alibaba, con licencia Apache 2.0. El repositorio ocupa 1,2 GB y, en el momento de la consulta, no registra descargas ni likes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Torre de visión de Qwen3-VL-2B-Instruct cuantizada a INT8 (grafos DXNN); solo capas lineales en NPU, resto en host |
| Parámetros totales | No disponible (el modelo base es Qwen3-VL-2B-Instruct; el paquete cubre solo el vision encoder) |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (no aplica a un codificador de imagen; entrada fija de 448 x 448 píxeles) |
| Tipos de cuantización | INT8 (DXNN) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Grafos DXNN (formato propietario de DEEPX); runtime `dx-open-runtime` |

## Arquitectura y entrenamiento

El paquete reproduce el torre de visión del modelo Qwen/Qwen3-VL-2B-Instruct (revisión `89644892e4d8`) como un conjunto de 105 grafos DXNN en INT8. Todas las capas lineales se ejecutan en la NPU DX-M1; el host calcula LayerNorm, RoPE, atención y GELU. La entrada debe ser una imagen redimensionada a 448 x 448 píxeles, convertida en parches con el procesador de imagen original de Qwen3-VL-2B-Instruct.

La salida son cuatro bloques float32 de 196 x 2048: los tokens de imagen (196 tokens) y tres características DeepStack (DeepStack features 1 a 3). El paquete no incluye el decodificador de texto; este se encuentra en el repositorio Qwen3-VL-2B-DEEPX. No se dispone de información sobre el proceso de entrenamiento o destilación del modelo base en la documentación proporcionada, más allá de que deriva de Qwen3-VL-2B-Instruct.

## Capacidades

- Extracción de características de imagen: genera 196 tokens de imagen de dimensión 2048 a partir de entradas de 448 x 448 píxeles.
- Salida de características DeepStack: tres bloques adicionales (niveles 1 a 3) compatibles con el pipeline de Qwen3-VL.
- Ejecución en NPU de borde: las capas lineales corren en la NPU DX-M1 con cuantización INT8.
- No incluye generación de texto, razonamiento, tool calling ni capacidades de agente: esas funciones corresponden al decodificador Qwen3-VL-2B-DEEPX.
- No soporta tool calling ni function calling de forma nativa en este paquete.
- No soporta capacidades multilingües propias (es un codificador visual).
- Restricción de entrada: solo se admiten imágenes de 448 x 448 píxeles.

## Casos de uso

- Extracción de características visuales en dispositivos de borde: el paquete permite ejecutar el vision encoder de Qwen3-VL-2B sobre una NPU DX-M1 en tarjetas M.2 de bajo consumo, sin necesidad de GPU, para sistemas embebidos o cámaras inteligentes.
- Preprocesado para pipelines VLM en producción: combinado con el decodificador Qwen3-VL-2B-DEEPX, se puede construir un pipeline completo de visión-lenguaje en hardware NPU, separando la fase de codificación visual de la generación de texto.
- Clasificación y recuperación de imágenes: los tokens de imagen de 196 x 2048 pueden alimentar índices de búsqueda visual o clasificadores ligeros en aplicaciones de inspección industrial o vigilancia.
- Análisis de imágenes en tiempo casi real en el borde: con un tiempo de codificación de 2,24 s por imagen (medido en DX-M1 M.2 con host Ryzen 5 9600X), es adecuado para aplicaciones de baja cadencia como inspección por lotes o monitorización periódica.
- Integración en sistemas de control industrial: al ejecutarse en NPU dedicada con 408,5 MB de memoria de dispositivo, encaja en equipos con restricciones de espacio y consumo.
- Prototipado de modelos multimodales en hardware DEEPX: sirve como referencia para validar la fidelidad de la cuantización INT8 frente a PyTorch (coseno medio de 0,9939 en tokens de imagen) antes de desplegar variantes propias.

## Benchmarks y rendimiento

Datos medidos en una tarjeta DX-M1 M.2 (PCIe Gen3 x4, firmware 2.7.6) con host Ryzen 5 9600X y driver `dxm1-open 3.1.0`, sobre imágenes de 448 x 448, mediana de 80 codificaciones (8 imágenes de COCO val2017, 10 cada una), comparados con PyTorch en float64:

| Métrica | Valor |
|---|---:|
| Tiempo de codificación, una imagen | 2,24 s |
| Tiempo de firmware NPU | 0,205 s (1.336 llamadas) |
| Memoria de dispositivo | 408,5 MB (105 grafos) |
| Memoria de host para columnas outlier | 808 MB |
| Coseno medio por token, 196 tokens de imagen | 0,9939 |
| Coseno medio, DeepStack features 1 a 3 | 0,9997 / 0,9967 / 0,9958 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que el paquete no es un modelo generativo.

## Requisitos de hardware

- NPU requerida: DEEPX DX-M1 (tarjeta M.2, PCIe Gen3 x4, firmware 2.7.6 o compatible), con el driver `dxm1-open` cargado en un host Linux.
- Memoria de dispositivo: 408,5 MB para los 105 grafos DXNN.
- Memoria de host: 808 MB adicionales para las columnas outlier.
- GPU: no aplica; el paquete está diseñado para ejecutarse en NPU, no en GPU consumer ni de datacenter.
- Host de referencia: Ryzen 5 9600X (los cálculos de LayerNorm, RoPE, atención y GELU se ejecutan en CPU).
- Despliegue: compilación de `src/vit.cpp` contra `dx-open-runtime` (commit `47ddb0f`) con `g++ -O3 -std=c++20 -march=native -fopenmp`. No se mencionan soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 2,24 s por imagen de 448 x 448 (mediana de 80 codificaciones); 0,205 s de tiempo de firmware NPU.
- Throughput: no disponible explícitamente; derivado de la latencia, aproximadamente 0,45 imágenes por segundo en la configuración medida.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-VL-2B-Vision-DEEPX | No disponible (solo vision tower) | No aplica (entrada 448 x 448) | Coseno 0,9939 vs float64; 2,24 s/imagen en DX-M1 | Apache 2.0 | Hugging Face (Xylolabs) |
| Qwen/Qwen3-VL-2B-Instruct (original) | ~2B (familia Qwen3-VL-2B) | No disponible en la información | Referencia float; ejecutable en GPU | Apache 2.0 | Hugging Face (Qwen) |
| Qwen3-VL-2B-DEEPX (decodificador) | No disponible | No disponible | No disponible | Apache 2.0 | Hugging Face (Xylolabs) |

No se dispone de datos de benchmarks comparativos con otros vision encoders cuantizados en la información proporcionada.

## Limitaciones y advertencias

- Solo se admiten entradas de 448 x 448 píxeles; no hay soporte para resoluciones variables.
- El paquete es únicamente el vision encoder; no genera texto ni realiza razonamiento. Requiere el decodificador Qwen3-VL-2B-DEEPX para un pipeline VLM completo.
- `dx_open_vlm` no acepta todavía características de imagen, por lo que el torre funciona como codificador independiente.
- Dependencia fuerte de hardware DEEPX DX-M1 y del driver `dxm1-open`; no es portable a GPU ni a CPU sin reimplementación.
- Requiere compilación manual de C++ contra `dx-open-runtime` en un commit concreto (`47ddb0f`).
- La cuantización INT8 introduce una pérdida de fidelidad medida (coseno medio de 0,9939 en tokens de imagen frente a float64); puede ser relevante en tareas sensibles a detalles finos.
- No se han publicado datos sobre sesgos, alucinación o comportamiento multilingüe del paquete (al ser un codificador visual, estos riesgos recaen en el decodificador).
- Licencia Apache 2.0 heredada de Qwen3-VL-2B-Instruct; se debe consultar el archivo NOTICE para atribuciones.
- Proyecto comunitario independiente, no afiliado ni patrocinado por DEEPX Co., Ltd.; DEEPX y DX-M1 son marcas registradas de DEEPX.
- El repositorio no registra descargas ni likes en el momento de la consulta, lo que puede indicar un proyecto reciente o poco validado por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-2B-Vision-DEEPX
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Decodificador de texto: https://huggingface.co/Xylolabs/Qwen3-VL-2B-DEEPX
- Runtime: https://github.com/XylolabsInc/dx-open-runtime
- Driver: https://github.com/XylolabsInc/dx-open-driver
- Repositorio de assets y herramientas: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md (referenciado en el repositorio del modelo)
- Licencia: LICENSE y NOTICE en el repositorio del modelo
