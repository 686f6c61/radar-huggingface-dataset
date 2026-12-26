# Xylolabs/Qwen3-VL-2B-Vision-DEEPX

## Resumen

Qwen3-VL-2B-Vision-DEEPX es un paquete de grafos DXNN en INT8 del tower de vision del modelo Qwen/Qwen3-VL-2B-Instruct, publicado por Xylolabs para su ejecucion sobre la NPU DEEPX DX-M1 mediante el runtime dx-open-runtime. No es un modelo completo: unicamente contiene el codificador de imagen (vision encoder) del VLM de 2.000 millones de parametros de Qwen, preparado para extraer caracteristicas de imagen en un acelerador de borde (edge NPU) en lugar de en una GPU.

El paquete resuelve un problema muy concreto de despliegue en el borde: ejecutar la parte visual de un VLM sobre hardware NPU de bajo consumo (DX-M1 M.2) con pesos cuantizados a INT8 y un reparto de operaciones donde la NPU ejecuta las capas lineales y el host ejecuta LayerNorm, RoPE, atencion y GELU. El decoder de texto se distribuye por separado en el repositorio Qwen3-VL-2B-DEEPX. El repositorio ocupa 1,2 GB y se publico en diciembre de 2026 bajo licencia Apache 2.0 heredada del modelo base.

Es relevante ahora porque demuestra una ruta viable de ejecucion de VLM en NPUs de borde con un encoder que solo admite imagenes de 448 x 448, con 105 grafos compilados que ocupan 408,5 MB de memoria de dispositivo y una fidelidad numerica alta frente a PyTorch en float64 (coseno medio de 0,9939 en los 196 tokens de imagen).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision transformer (tower de vision de Qwen3-VL), grafos DXNN cuantizados; la NPU ejecuta capas lineales y el host ejecuta LayerNorm, RoPE, atencion y GELU |
| Parametros totales | No disponible (el modelo base Qwen3-VL-2B-Instruct tiene 2.000 millones de parametros en su conjunto; el tower de vision no desglosa su cifra) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible (no aplica a un encoder de imagen; la entrada es de 448 x 448 pixeles y produce 196 tokens de imagen mas tres bloques de caracteristicas DeepStack) |
| Tipos de cuantizacion | INT8 (grafos DXNN para NPU DX-M1); salida en float32 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Grafos DXNN (105 grafos) mas un directorio `pack` consumido por dx-open-runtime; no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

Este repositorio no entrena ningun modelo: es una conversion y cuantizacion del tower de vision de Qwen/Qwen3-VL-2B-Instruct (commit `89644892e4d8`) a grafos DXNN en INT8 para la NPU DEEPX DX-M1. La particion de computo es explicita: la NPU ejecuta las capas lineales, mientras que el host se encarga de LayerNorm, RoPE, atencion y GELU. El pipeline procesa imagenes redimensionadas a 448 x 448 pixeles mediante el procesador de imagen de Qwen3-VL y devuelve cuatro bloques float32 de 196 x 2048: los tokens de imagen y las tres caracteristicas DeepStack.

Los datos de entrenamiento del modelo base no se detallan en la informacion disponible. En cuanto a la conversion, hay 105 grafos compilados que ocupan 408,5 MB de memoria de dispositivo y 808 MB de memoria de outliers en el host. La fidelidad respecto a PyTorch en float64 es alta: coseno medio de 0,9939 sobre los 196 tokens de imagen y cosenos de 0,9997, 0,9967 y 0,9958 para DeepStack 1, 2 y 3.

## Capacidades

- Extraccion de caracteristicas de imagen: genera tokens de imagen y caracteristicas DeepStack a partir de imagenes de 448 x 448 pixeles.
- Pipeline declarado: `image-feature-extraction`.
- Salida estructurada en float32 con cuatro bloques de 196 x 2048.
- Ejecucion en NPU DEEPX DX-M1 mediante dx-open-runtime y dxm1-open.
- No incluye decodificador de texto: el decoder esta en el repositorio Qwen3-VL-2B-DEEPX.
- No soporta tool calling, function calling, razonamiento multi-paso, generacion de texto, codigo, matematicas ni audio por si mismo.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Clasificacion y etiquetado de imagenes en dispositivos de borde: el tower extrae los tokens de imagen y estos se pasan a un clasificador ligero o al decoder de texto para tareas de reconocimiento; es adecuado por su ejecucion sobre NPU DX-M1 de bajo consumo.
- Busqueda visual y recuperacion por similitud: embedding de imagenes para indexado y busqueda aproximada en bases vectoriales en el propio dispositivo, aprovechando las caracteristicas de 196 x 2048 tokens.
- Inspeccion industrial en camara fija: analisis de imagenes de 448 x 448 en lineas de produccion con latencia de inferencia en NPU de 0,205 s de tiempo de firmware y 2,24 s de extremo a extremo por imagen.
- Vision en robots y vehiculos no tripulados: procesamiento de la percepcion visual en una NPU de bajo consumo, dejando el decodificador de texto para tareas generativas puntuales.
- Preprocesado de imagen para pipelines de VLM en servidor heterogeneo: offload del encoder a la NPU y conservacion de la GPU para el decoder de texto.
- Monitorizacion y analitica de video con muestreo: extraccion de caracteristicas por fotograma de 448 x 448 y deteccion de cambios mediante comparacion de embeddings.
- Agentes de codigo en entornos de desarrollo: el repositorio incluye un prompt listo para que un agente de codigo descargue el modelo y lo ejecute con dx-open-runtime siguiendo las instrucciones de inicio rapido.

## Benchmarks y rendimiento

Rendimiento del encoder en DX-M1 M.2 (PCIe 3.0 x4, firmware 2.7.6), Ryzen 5 9600X, `dxm1-open 3.1.0`, imagenes de 448 x 448, mediana de 80 codificaciones (8 imagenes de COCO val2017, 10 cada una), frente a PyTorch en float64:

| Metrica | Valor |
|---|---:|
| Tiempo de codificacion (1 imagen) | 2,24 s |
| Tiempo de firmware NPU | 0,205 s (1.336 llamadas) |
| Memoria de dispositivo | 408,5 MB (105 grafos) |
| Memoria de outliers en host | 808 MB |
| Coseno medio (196 tokens) | 0,9939 |
| DeepStack 1-3 (coseno) | 0,9997 / 0,9967 / 0,9958 |

No hay comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- NPU DEEPX DX-M1 (por ejemplo, modulo M.2 con PCIe 3.0 x4), firmware 2.7.6 y driver dxm1-open 3.1.0.
- Memoria de dispositivo: 408,5 MB para los 105 grafos.
- Memoria en host: 808 MB para outliers, mas el espacio de trabajo del runtime.
- No es ejecutable en GPU convencional: el runtime dx-open-runtime es especifico de DEEPX; no hay soporte de vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Requiere Linux, compilacion de `src/vit.cpp` con g++ (C++20, OpenMP) y OpenMP activado.
- Procesador de host recomendado: el benchmark emplea un Ryzen 5 9600X.
- Latencia observada: 2,24 s por imagen de extremo a extremo, de los cuales 0,205 s corresponden al firmware de la NPU.
- Throughput estimado: aproximadamente 0,45 imagenes por segundo por instancia en la configuracion medida.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-VL-2B-Vision-DEEPX | Encoder de vision INT8 para NPU DX-M1 | No disponible | 448 x 448, 196 tokens | Apache 2.0 | Hugging Face, dx-open-runtime |
| Qwen/Qwen3-VL-2B-Instruct | VLM completo en el framework original | 2.000 millones | Multimodal en el modelo base | Apache 2.0 | Hugging Face, transformers |
| Qwen3-VL-2B-DEEPX | Decoder de texto INT8 para NPU DX-M1 | No disponible | No disponible | Apache 2.0 | Hugging Face |
| Otros encoders de vision para NPU (p. ej. CLIP-ViT) | Alternativa generica | No disponible | No disponible en esta ficha | No disponible | No disponible |

## Limitaciones y advertencias

- No es un modelo autonomo: solo contiene el tower de vision. Sin el decoder de texto (Qwen3-VL-2B-DEEPX) no se pueden generar respuestas textuales.
- El runtime `dx_open_vlm` aun no acepta caracteristicas de imagen, por lo que el tower se ejecuta actualmente como encoder independiente.
- Solo admite entradas de 448 x 448 pixeles; no hay soporte de resoluciones dinamicas ni parches multiples.
- Requiere hardware DEEPX DX-M1 y Linux: no hay ruta de despliegue en GPU comercial ni en CPU estandar.
- La cuantizacion INT8 introduce una degradacion no nula frente a PyTorch en float64 (coseno medio de 0,9939 sobre los tokens de imagen).
- El repositorio se describe como proyecto comunitario independiente, no afiliado ni patrocinado por DEEPX Co., Ltd.; DEEPX y DX-M1 son marcas registradas de esa compania.
- La licencia Apache 2.0 se hereda del modelo base Qwen/Qwen3-VL-2B-Instruct; no se indican restricciones adicionales para uso comercial en la informacion disponible.
- Sesgos y riesgo de alucinacion del modelo base no se documentan en esta ficha; al ser un encoder, el riesgo de alucinacion textual recae sobre el decoder emparejado.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-2B-Vision-DEEPX
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct/tree/89644892e4d85e24eaac8bacfd4f463576704203
- Decoder de texto para DEEPX: https://huggingface.co/Xylolabs/Qwen3-VL-2B-DEEPX
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-vl-2b-vision-deepx/
- Repositorio dx-open-suite: https://github.com/XylolabsInc/dx-open-suite
- Repositorio dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Driver dxm1-open: https://github.com/XylolabsInc/dx-open-driver
