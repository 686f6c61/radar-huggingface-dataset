# Xylolabs/Qwen3-VL-2B-Vision-DEEPX

## Resumen

Qwen3-VL-2B-Vision-DEEPX es una compilación en grafos DXNN (INT8) del vision tower de Qwen/Qwen3-VL-2B-Instruct, publicada por Xylolabs para aceleradores NPU DEEPX DX-M1. No es un modelo de lenguaje completo: es únicamente el codificador visual, empaquetado para ejecutarse sobre la NPU mediante el runtime dx-open-runtime, mientras que las capas no lineales (LayerNorm, RoPE, atención y GELU) se ejecutan en el host.

El paquete ocupa 1,2 GB en el repositorio y contiene 105 grafos que consumen 408,5 MB de memoria de dispositivo. La tarea declarada en el pipeline es image-feature-extraction: dado un parcheo de imagen de 448 x 448, devuelve los tokens de imagen (196 x 2048 en float32) junto con tres bloques de características DeepStack. El decodificador de texto se distribuye por separado en Xylolabs/Qwen3-VL-2B-DEEPX.

Su relevancia es de nicho: permite llevar el codificador visual de un VLM de 2B parámetros a hardware edge con NPU, con una fidelidad numérica alta frente a PyTorch en float64 (coseno medio de 0,9939 en los 196 tokens) y una latencia de 2,24 s por imagen en un DX-M1 M.2 sobre PCIe 3.0 x4.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision tower de Qwen3-VL-2B (transformer visual con DeepStack), compilado a grafos DXNN |
| Parámetros totales | No disponible (corresponde al vision tower de Qwen3-VL-2B-Instruct; el dato exacto no se indica) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica como contexto de texto; entrada de imagen fija de 448 x 448, salida de 196 tokens |
| Tipos de cuantización | INT8 (grafos DXNN) |
| Idiomas soportados | No disponible (el componente es un codificador visual, sin salida de texto) |
| Licencia | Apache 2.0 (heredada de Qwen/Qwen3-VL-2B-Instruct) |
| Formato de pesos | Grafos DXNN (carpetas `pack` y `graphs`), más código C++ `src/vit.cpp`; no usa safetensors ni GGUF |
| Librería | dxrt |
| Tamaño del repositorio | 1,2 GB |
| Memoria de dispositivo | 408,5 MB (105 grafos) |
| Memoria host (outliers) | 808 MB |
| Modelo base | Qwen/Qwen3-VL-2B-Instruct (revisión 89644892e4d8) |
| Hardware objetivo | DEEPX DX-M1 (M.2, PCIe 3.0 x4, firmware 2.7.6) |

## Arquitectura y entrenamiento

El modelo no ha sido entrenado por Xylolabs: es una conversión del vision tower de Qwen3-VL-2B-Instruct a grafos DXNN en INT8 para la NPU DX-M1. La partición de cómputo es explícita: la NPU ejecuta las capas lineales y el host se encarga de LayerNorm, RoPE, atención y GELU. La salida conserva la estructura del modelo original, incluyendo las tres características DeepStack (bloques 1, 2 y 3), lo que permite reconstruir la representación multimodal que espera el decodificador de Qwen3-VL.

La entrada está restringida a imágenes de 448 x 448, procesadas con el image processor original de Qwen/Qwen3-VL-2B-Instruct para generar los parches. La salida `out/image.out.f32` contiene cuatro bloques float32 de 196 x 2048: los tokens de imagen y las tres características DeepStack. No se documenta en la información disponible el proceso de calibración de la cuantización INT8 ni el conjunto de datos empleado para ella.

## Capacidades

- Extracción de características visuales: genera 196 tokens de 2048 dimensiones a partir de una imagen de 448 x 448.
- Salida DeepStack: devuelve tres bloques adicionales de características multinivel (bloques 1, 2 y 3), con cosenos de 0,9997, 0,9967 y 0,9958 frente a PyTorch en float64.
- Ejecución en NPU edge: las capas lineales se descargan al DX-M1; el resto se ejecuta en CPU con OpenMP.
- Integración como encoder independiente: el runtime `dx_open_vlm` todavía no acepta características de imagen, por lo que el tower funciona de forma aislada.
- No incluye generación de texto, razonamiento, tool calling, agentes ni capacidades multilingües: esas funciones residen en el decodificador Qwen3-VL-2B-DEEPX, distribuido aparte.
- No soporta resolución distinta de 448 x 448.

## Casos de uso

- Despliegue de VLM en hardware edge con NPU: el encoder se ejecuta en un DX-M1 mientras el decodificador (Qwen3-VL-2B-DEEPX) corre en el mismo SoC o en host, permitiendo inferencia multimodal local en dispositivos con presupuesto térmico y energético reducido.
- Indexado y búsqueda de imágenes: los tokens de 196 x 2048 y las características DeepStack sirven como embeddings para recuperación visual, con 2,24 s por imagen en el DX-M1 M.2 de referencia.
- Preprocesado visual en pipelines de inspección: en entornos industriales o de videovigilancia donde la imagen se captura en el borde, el encoder extrae características localmente y solo se envían los embeddings a un servidor central.
- Prototipado de sistemas VLM en Linux: el repositorio incluye `src/vit.cpp` compilable con g++ y OpenMP contra dx-open-runtime, lo que permite integrar el encoder en aplicaciones C++ sin depender de PyTorch en producción.
- Evaluación de fidelidad de cuantización: los benchmarks publicados (coseno medio de 0,9939 y DeepStack 0,9997/0,9967/0,9958) permiten usar el paquete como referencia para validar conversiones INT8 de encoders visuales.
- Investigación en arquitecturas multimodales con DeepStack: al exponer las tres capas de características por separado, facilita experimentos sobre fusión visual multinivel sin ejecutar el modelo completo.
- Automatización de documentación con imágenes en entornos sin GPU: combinado con el decodificador DEEPX, permite flujos de extracción de información de capturas o escaneos en equipos de bajo consumo.

## Benchmarks y rendimiento

Datos publicados por el autor: DX-M1 M.2 (PCIe 3.0 x4, firmware 2.7.6), Ryzen 5 9600X, `dxm1-open 3.1.0`, imágenes de 448 x 448, mediana de 80 codificaciones (8 imágenes de COCO val2017, 10 cada una), comparado con PyTorch en float64.

| Métrica | Valor |
|---|---|
| Tiempo de codificación (1 imagen) | 2,24 s |
| Tiempo de firmware en NPU | 0,205 s (1.336 llamadas) |
| Memoria de dispositivo | 408,5 MB (105 grafos) |
| Memoria host para outliers | 808 MB |
| Coseno medio (196 tokens) | 0,9939 |
| DeepStack 1-3 (coseno) | 0,9997 / 0,9967 / 0,9958 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que el paquete no incluye el decodificador de texto.

## Requisitos de hardware

- NPU obligatoria: DEEPX DX-M1 (probado en formato M.2 con PCIe 3.0 x4 y firmware 2.7.6). Sin NPU DX-M1 no hay ejecución, ya que los grafos DXNN son específicos de esa arquitectura.
- Memoria de dispositivo: 408,5 MB para los 105 grafos.
- Memoria host: 808 MB para los outliers, más el espacio de trabajo de atención, LayerNorm, RoPE y GELU en CPU.
- CPU: se ha probado con Ryzen 5 9600X; el código C++ usa OpenMP y `-march=native`, por lo que se recomienda una CPU x86-64 moderna con varios núcleos.
- No cabe en GPU consumer (RTX 4090, etc.) ni en CUDA: el formato DXNN no es compatible con PyTorch/CUDA.
- Opciones de despliegue: dx-open-runtime (rama `cpp-runtime-3.2.2`) con el driver dxm1-open; no hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 2,24 s por imagen de 448 x 448 de extremo a extremo; 0,205 s de tiempo de firmware en NPU. No se publica throughput para lotes.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Xylolabs/Qwen3-VL-2B-Vision-DEEPX | Vision tower cuantizado INT8 para NPU DX-M1 | No disponible (vision tower de Qwen3-VL-2B) | Imagen fija 448 x 448, 196 tokens de salida | 2,24 s/imagen en DX-M1; coseno 0,9939 vs float64 | Apache 2.0 | Hugging Face, 30 descargas |
| Qwen/Qwen3-VL-2B-Instruct | VLM completo (vision tower + decodificador) | 2B (aproximado, según denominación) | Multimodal, contexto de texto no disponible en la información | No disponible en esta ficha | Apache 2.0 | Hugging Face |
| Xylolabs/Qwen3-VL-2B-DEEPX | Decodificador de texto cuantizado para DX-M1 | No disponible | No disponible | No disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros encoders visuales (SigLIP, CLIP, etc.) en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: solo produce características visuales; cualquier tarea generativa requiere el decodificador Qwen3-VL-2B-DEEPX.
- Resolución fija: solo se admiten entradas de 448 x 448; no hay soporte para otras resoluciones ni para imágenes de alta resolución con parcheo dinámico.
- Integración incompleta: `dx_open_vlm` no acepta todavía características de imagen, por lo que el tower funciona como encoder independiente y no como parte de un pipeline VLM de extremo a extremo.
- Dependencia de hardware propietario: requiere NPU DEEPX DX-M1, driver dxm1-open y firmware 2.7.6; no hay camino de ejecución en GPU ni CPU.
- Cuantización INT8: aunque la fidelidad es alta (coseno 0,9939), existe una pérdida medible frente a float64 que puede afectar a tareas sensibles a detalles finos.
- Consumo de memoria host elevado (808 MB para outliers) en relación con el tamaño del encoder.
- Licencia Apache 2.0 heredada del modelo base; se debe consultar NOTICE para atribuciones. Proyecto comunitario no afiliado a DEEPX Co., Ltd.
- Sesgos y alucinaciones: no aplican directamente al encoder, pero las características heredan los sesgos del dataset de entrenamiento de Qwen3-VL-2B-Instruct, no documentado en esta ficha.
- Idiomas: no disponible; el componente no genera texto.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-2B-Vision-DEEPX
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Decodificador DEEPX: https://huggingface.co/Xylolabs/Qwen3-VL-2B-DEEPX
- Guía del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-vl-2b-vision-deepx/
- Repositorio dx-open-suite: https://github.com/XylolabsInc/dx-open-suite
- Runtime dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Driver dxm1-open: https://github.com/XylolabsInc/dx-open-driver
- Repositorio tensix-bfp-gptq (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md dentro del repositorio de Hugging Face
- Licencia: LICENSE y NOTICE dentro del repositorio de Hugging Face
