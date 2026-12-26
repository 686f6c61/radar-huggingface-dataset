# Xylolabs/Qwen3-VL-2B-Vision-DX-M1

## Resumen

Qwen3-VL-2B-Vision-DX-M1 es una exportación del vision tower de Qwen/Qwen3-VL-2B-Instruct a grafos DXNN en INT8 para la NPU DEEPX DX-M1, publicada por Xylolabs. No es un modelo de lenguaje completo: es un encoder de imagen que produce tokens visuales y tres bloques de características DeepStack a partir de imágenes de 448 x 448 píxeles. El decodificador de texto asociado se distribuye por separado en Xylolabs/Qwen3-VL-2B-DEEPX.

El paquete resuelve la falta de soporte nativo de Qwen3-VL en hardware NPU de borde: la NPU ejecuta solo las capas lineales del bloque transformer del vision tower, mientras que el host (CPU) ejecuta LayerNorm, RoPE, atención y GELU. El runtime es dx-open-runtime (C++20, librería dxrt), y el flujo de trabajo requiere compilar `vit.cpp` contra el runtime y ejecutar la NPU mediante el driver dxm1-open.

Es relevante ahora porque demuestra un patología habitual en el despliegue de modelos multimodales en silicio especializado: la cuantización a INT8 es solo parcial (solo capas lineales) y el cuello de botella real es la orquestación host/NPU (2,24 s por imagen, de los cuales solo 0,205 s corresponden a firmware en NPU). El uso comercial está permitido por licencia Apache 2.0 heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision encoder ViT (transformer) del modelo base Qwen3-VL-2B-Instruct, exportado como grafos DXNN para NPU DEEPX DX-M1; cuantización parcial solo en capas lineales |
| Parametros totales | No disponible (es un subconjunto: vision tower del modelo base de 2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (encoder de imagen; la ventana de contexto corresponde al decodificador de texto, alojado en otro repo) |
| Tipos de cuantizacion | INT8 (grafos DXNN); entradas y salidas en float32 |
| Idiomas soportados | No disponible (encoder visual, independiente del idioma) |
| Licencia | Apache 2.0 (heredada de Qwen/Qwen3-VL-2B-Instruct) |
| Formato de pesos | Grafos DXNN con empaquetado `pack/` y `graphs/` (runtime dxrt); no es safetensors ni GGUF |
| Entrada de imagen | 448 x 448 px (única resolución soportada) |
| Salida | 4 bloques float32 de 196 x 2048 (tokens de imagen + 3 características DeepStack) |

## Arquitectura y entrenamiento

El modelo es una exportación del vision tower de Qwen/Qwen3-VL-2B-Instruct (commit `89644892e4d8`) hacia el formato DXNN de DEEPX. La NPU DX-M1 ejecuta únicamente las capas lineales del transformer visual; el host ejecuta LayerNorm, RoPE, atención y GELU. El paquete contiene 105 grafos que suman 408,5 MB en memoria de dispositivo, más 808 MB en el host para el manejo de valores atípicos fuera de la NPU. La cuantización es INT8 en las capas lineales y float32 en las entradas y salidas del grafos.

No se publica información sobre tokens de entrenamiento, composición del dataset ni procedimientos de RLHF/DPO; el modelo hereda íntegramente el entrenamiento del base Qwen3-VL-2B-Instruct y solo aplica una transformación de exportación y cuantización. La innovación técnica destacable es la división host/NPU del grafo y la generación de las características DeepStack (tres niveles intermedios) que el decodificador multimodal de Qwen3-VL consume para fusión de imagen y texto.

## Capacidades

- Extracción de características de imagen: genera 196 tokens visuales de dimensión 2048 a partir de una imagen de 448 x 448.
- Producción de características DeepStack (3 bloques adicionales) para fusión multimodal en Qwen3-VL.
- Ejecución en NPU de borde DEEPX DX-M1 con interfaz C++20 (dx-open-runtime) y driver dxm1-open.
- Inferencia standalone: el encoder se ejecuta de forma aislada; no hay pipeline de visión-lenguaje dentro de este paquete.
- La decodificación de texto, el razonamiento, el tool calling y las capacidades de agente dependen del modelo de texto Qwen3-VL-2B-DEEPX, no de este repositorio.
- Compatibilidad con el procesador de imagen upstream de Qwen/Qwen3-VL-2B-Instruct (redimensionado BICUBIC a 448 x 448 y generación de patches).
- No se documentan capacidades de visión de vídeo, audio, OCR ni razonamiento multi-paso dentro de este paquete.

## Casos de uso

- Clasificación y análisis de imágenes en dispositivos de borde: el encoder se ejecuta sobre la NPU DX-M1 y las características resultantes se envían a un clasificador o a un decodificador de texto en el host, lo que permite inferencia local sin GPU.
- Sistemas de inspección visual industrial: 196 tokens de imagen a 2,24 s por fotografía en una NPU de bajo consumo, adecuado para líneas de producción donde la latencia de segundos es aceptable y no hay GPU disponible.
- Emparejamiento imagen-texto y búsqueda semántica multimodal: los embeddings de imagen generados por el encoder se indexan y se comparan contra embeddings de texto producidos por el decodificador Qwen3-VL-2B-DEEPX.
- Extracción de características para prototipado de modelos de visión: el bloque DeepStack (coseno 0,9997, 0,9967 y 0,9958 frente a PyTorch float64) permite usar las características intermedias para ajustar cabezales de detección o segmentación sobre el host.
- Validación de pipelines de cuantización INT8: el repo sirve como referencia para medir la degradación de un vision tower cuantizado parcialmente (coseno medio de 0,9939 en los 196 tokens) frente a la implementación float64 de referencia.
- Demos de VLM en hardware NPU para entornos con restricciones energéticas: combinando este encoder con Qwen3-VL-2B-DEEPX en el host se obtiene un VLM funcional sin GPU, útil para quioscos, robots de bajo consumo o dispositivos embebidos.

## Benchmarks y rendimiento

Las métricas publicadas por el autor son de rendimiento y fidelidad numérica del encoder en DX-M1 M.2 (PCIe 3.0 x4, firmware 2.7.6), Ryzen 5 9600X, dxm1-open 3.1.0, imágenes 448 x 448, mediana de 80 codificaciones (8 imágenes de COCO val2017, 10 pasadas cada una), comparadas frente a PyTorch float64:

| Métrica | Valor |
|---|---:|
| Tiempo de codificación (1 imagen) | 2,24 s |
| Tiempo de firmware en NPU | 0,205 s (1.336 llamadas) |
| Memoria de dispositivo | 408,5 MB (105 grafos) |
| Memoria del host (outliers) | 808 MB |
| Coseno medio (196 tokens) | 0,9939 |
| Coseno DeepStack 1-3 | 0,9997 / 0,9967 / 0,9958 |

No se han publicado resultados de benchmarks de calidad tipo MMLU, HumanEval o GSM8K en la información disponible (este repositorio no contiene el decodificador de texto).

## Requisitos de hardware

- NPU DEEPX DX-M1 (formato M.2, PCIe 3.0 x4, firmware 2.7.6) con driver dxm1-open 3.1.0; es el único acelerador soportado por los grafos DXNN.
- Memoria de dispositivo: 408,5 MB para los 105 grafos; el host necesita aproximadamente 808 MB adicionales para valores atípicos.
- CPU host: se ha validado con Ryzen 5 9600X; el host ejecuta LayerNorm, RoPE, atención y GELU, por lo que la latencia depende del CPU (2,24 s totales frente a 0,205 s en NPU).
- No cabe en GPU de consumo: no usa CUDA ni ROCm, solo dx-open-runtime sobre NPU DEEPX.
- Opciones de despliegue: dx-open-runtime (C++20, librería dxrt), compilación de `src/vit.cpp` con g++ -O3 -std=c++20 -march=native -fopenmp; no soporta vLLM, llama.cpp, Ollama ni TGI.
- Latencia y rendimiento: 2,24 s por imagen de 448 x 448 (mediana de 80 pasadas); 0,205 s en firmware NPU (1.336 llamadas).

## Comparativa con modelos similares

| Modelo | Tipo | Resolución entrada | Cuantización | Runtime/hardware | Licencia |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-VL-2B-Vision-DX-M1 (este) | Vision encoder Qwen3-VL-2B exportado a DXNN | 448 x 448 | INT8 en capas lineales | dx-open-runtime sobre NPU DX-M1 | Apache 2.0 |
| Xylolabs/Qwen3-VL-2B-DEEPX | Decodificador de texto Qwen3-VL-2B para DX-M1 | No aplica (texto) | No disponible | dx-open-runtime sobre NPU DX-M1 | Apache 2.0 |
| Qwen/Qwen3-VL-2B-Instruct | VLM completo (vision tower + decodificador) | No especificada en la información disponible | No aplica (pesos originales) | PyTorch / transformers | Apache 2.0 |

No se dispone de datos de otros exportadores de Qwen3-VL-2B para NPUs competidoras en la información proporcionada, por lo que la comparación de rendimiento numérico se limita a la tabla de benchmarks del propio repositorio.

## Limitaciones y advertencias

- Solo admite imágenes de 448 x 448: no hay soporte para otras resoluciones ni para procesamiento adaptativo de patches.
- Es un encoder aislado: `dx_open_vlm` no acepta todavía características de imagen, por lo que no existe un pipeline VLM extremo a extremo con este paquete solo.
- Cuantización parcial: solo las capas lineales corren en INT8 en la NPU; la atención, LayerNorm, RoPE y GELU se ejecutan en el host en float32, lo que limita la ganancia real de rendimiento (solo 0,205 s de 2,24 s en NPU).
- Riesgo de deriva numérica: coseno medio de 0,9939 en tokens de imagen; aunque es alto, puede afectar a tareas de precisión fina (OCR fino, detección de objetos pequeños).
- Dependencia de versiones concretas: firmware 2.7.6, dxm1-open 3.1.0 y dx-open-runtime tag cpp-runtime-3.2.2; la compatibilidad con otras versiones no está documentada.
- Licencia Apache 2.0: permite uso comercial y modificación, con las obligaciones habituales de aviso y NOTICE.
- Marcas registradas: el proyecto es comunitario y no está afiliado ni patrocinado por DEEPX Co., Ltd.; DEEPX y DX-M1 son marcas de DEEPX.
- Sesgos: no se documentan sesgos específicos del encoder; al heredar el vision tower de Qwen3-VL-2B-Instruct, sobresalen los sesgos del dataset original de Qwen, no analizados en este repositorio.
- Idiomas: no aplica directamente al encoder, pero la calidad multilingüe del sistema final depende del decodificador asociado, cuyo soporte idiomático no está documentado aquí.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-2B-Vision-DX-M1
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Decodificador de texto asociado: https://huggingface.co/Xylolabs/Qwen3-VL-2B-DEEPX
- Guía del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-vl-2b-vision-deepx/
- Repositorio dx-open-suite: https://github.com/XylolabsInc/dx-open-suite
- Runtime dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Driver dxm1-open: https://github.com/XylolabsInc/dx-open-driver
- Repositorio de assets de Xylolabs: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
- Notas de benchmarks (BENCHMARKS.md, referenciado en la model card): no disponible como URL directa en la información proporcionada
- Licencia (LICENSE) y NOTICE: referenciados en el repositorio de Hugging Face
