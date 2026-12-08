# open-edge-platform/qwen3-vl-4B-instruct-int4-ov-dls-sample

## Resumen

Qwen3-VL-4B-Instruct INT4 (OpenVINO) es un artefacto de inferencia publicado por open-edge-platform (Intel) que empaqueta el modelo vision-language Qwen3-VL-4B-Instruct de Alibaba en formato OpenVINO IR con cuantizacion INT4 de pesos. No se trata de un modelo entrenado desde cero, sino de una exportacion optimizada del modelo base para ejecutarse en CPU, GPU y NPU de Intel mediante OpenVINO GenAI y DLStreamer, sin necesidad de exportar ni cuantizar localmente.

El caso de uso que motiva la publicacion es la descripcion automatica de video en entornos de ciudad inteligente: dada una secuencia de video de una camara de trafico y un prompt en lenguaje natural, el modelo genera subtitulos continuos describiendo vehiculos, peatones y flujo de trafico. La model card incluye dos muestras ejecutables, una con OpenVINO GenAI y otra con Intel DLStreamer, que procesan el mismo clip de video y superponen los subtitulos generados sobre los fotogramas.

El modelo base es un transformer vision-language de 4B parametros con arquitectura "vision-first", ajustado para grounding visual denso, seguimiento de instrucciones y chat conversacional. La relevancia actual del artefacto radica en que permite desplegar un VLM de estas caracteristicas en hardware de borde Intel sin GPU dedicada de gran formato, con una licencia MIT permisiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-language (modelo base Qwen3-VL-4B-Instruct) |
| Parametros totales | 4B (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 (compresion de pesos); variante NPU con cuantizacion gq |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | OpenVINO IR (pre-exportado, sin necesidad de exportacion local) |

## Arquitectura y entrenamiento

El artefacto es una exportacion a OpenVINO IR del modelo Qwen3-VL-4B-Instruct de Alibaba, con pesos comprimidos a INT4. La model card describe el modelo base como un transformer vision-language con arquitectura "vision-first", ajustado especificamente para grounding visual denso, seguimiento de instrucciones y chat conversacional. No se proporcionan en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica del artefacto no reside en el entrenamiento sino en el pipeline de despliegue: se ofrecen dos builds pre-exportados, uno para CPU/GPU (`OpenVINO/Qwen3-VL-4B-Instruct-int4-ov`) y otro optimizado para NPU (`OpenVINO/Qwen3-VL-4B-Instruct-int4-gq-ov`), de modo que el usuario no tiene que ejecutar exportacion ni cuantizacion. El soporte de ejecucion se distribuye del siguiente modo: OpenVINO GenAI cubre GPU, CPU y NPU; DLStreamer cubre GPU y CPU. La build NPU paso un smoke test de DLStreamer con OpenVINO 2026.4.1, pero no con la imagen oficial de DLStreamer 2026.2.0.

## Capacidades

- Generacion de descripciones de video en texto libre a partir de un prompt en lenguaje natural.
- Comprension de imagen y texto (pipeline image-text-to-text).
- Grounding visual denso sobre escenas urbanas: vehiculos, peatones, flujo de trafico y actividad en cruces.
- Seguimiento de instrucciones conversacionales sobre contenido visual.
- Procesamiento de secuencias de video con muestreo por stride de fotogramas.
- Capacidades multilingues: limitadas al ingles segun los metadatos de idioma.
- No se documenta en la informacion disponible soporte de tool calling, function calling, modo thinking ni audio.

## Casos de uso

- Videovigilancia de ciudad inteligente: el modelo procesa el stream de una camara de trafico y genera subtitulos en lenguaje natural sobre vehiculos, peatones y flujo, adecuado por su naturaleza vision-first y su ejecucion en CPU/GPU de borde.
- Triaje y monitorizacion de incidentes: descripcion automatica de eventos anormales en escenas de calle, integrable en pipelines de alerta mediante DLStreamer.
- Analisis de trafico: registro multimodal de densidad de vehiculos, flujo de peatones y actividad en pasos de cebra a partir de video continuo.
- Asistencia a operadores: preguntas y respuestas visuales conversacionales sobre feeds de camara en directo, gracias al ajuste para chat del modelo base.
- Despliegue en hardware de borde Intel: ejecucion en NPU o iGPU sin GPU dedicada, usando la build INT4 pre-exportada y evitando pasos de cuantizacion.
- Prototipado rapido de pipelines VLM: las dos muestras incluidas (OpenVINO GenAI y DLStreamer) permiten validar un caso de descripcion de video con un clip de 10 segundos antes de escalar.
- Integracion en aplicaciones de analitica de video: el artefacto se carga directamente con `openvino_genai.VLMPipeline` indicando el directorio del modelo y el dispositivo (CPU, GPU o NPU).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de pesos INT4 de un modelo de 4B, el peso del modelo ronda los 2 GB, aunque el consumo real depende de la resolucion de video y del numero de fotogramas procesados.
- Hardware soportado: OpenVINO GenAI sobre GPU, CPU y NPU Intel; DLStreamer sobre GPU y CPU.
- GPU recomendadas: no se especifican modelos concretos; el artefacto esta pensado para GPU y CPU Intel y para NPU integrada.
- Cabe en hardware consumer: si, al estar disenado para CPU, iGPU y NPU de Intel sin requerir GPU dedicada de gran formato.
- Opciones de despliegue: OpenVINO GenAI (`openvino_genai.VLMPipeline`) e Intel DLStreamer.
- Requisitos de software: Python 3.11+, FFmpeg para transcodificar el video de muestra; la validacion previa uso el stack de desarrollo RC1 y OpenVINO 2026.4.1 para el smoke test de NPU con DLStreamer.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-VL-4B-Instruct INT4 (OpenVINO, este artefacto) | 4B | no disponible | OpenVINO IR INT4 | MIT | Hugging Face (open-edge-platform) |
| Qwen3-VL-4B-Instruct (original) | 4B | no disponible | PyTorch / Transformers | no disponible en la informacion | Hugging Face (Qwen) |
| OpenVINO/Qwen3-VL-4B-Instruct-int4-ov | 4B | no disponible | OpenVINO IR INT4 | no disponible en la informacion | Hugging Face (OpenVINO) |
| OpenVINO/Qwen3-VL-4B-Instruct-int4-gq-ov | 4B | no disponible | OpenVINO IR INT4 (gq, optimizado NPU) | no disponible en la informacion | Hugging Face (OpenVINO) |

Las tres alternativas son variantes del mismo modelo base; la diferencia principal es el formato de exportacion y el hardware objetivo. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- El artefacto solo declara soporte de ingles; el rendimiento en otros idiomas no esta documentado.
- Es una exportacion INT4: la cuantizacion de pesos puede degradar la calidad de las descripciones frente al modelo en precision completa, aunque no se cuantifica esa perdida en la informacion disponible.
- El modelo base es un VLM generativo y puede producir descripciones inexactas o alucinaciones sobre el contenido del video, especialmente en escenas complejas o con poca visibilidad.
- La build NPU de DLStreamer no paso el smoke test con la imagen oficial DLStreamer 2026.2.0; solo funciono con OpenVINO 2026.4.1. No debe asumirse soporte NPU estable en DLStreamer.
- El artefacto por defecto cubre CPU y GPU; el soporte NPU requiere descargar una build separada y usar OpenVINO GenAI, no DLStreamer.
- La validacion previa se realizo con el stack de desarrollo RC1, no con una version estable; conviene verificar la matriz de soporte de dispositivos antes de desplegar.
- Licencia MIT: permisiva para uso comercial, pero debe conservarse el aviso de copyright y la licencia.
- El repositorio tiene un tamano declarado de 0.0 GB, lo que sugiere que los pesos no estan alojados directamente en el, sino que se descargan desde los repositorios OpenVINO referenciados mediante el script `export_and_quantize.sh`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/open-edge-platform/qwen3-vl-4B-instruct-int4-ov-dls-sample
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Build INT4 para CPU/GPU: https://huggingface.co/OpenVINO/Qwen3-VL-4B-Instruct-int4-ov
- Build INT4 optimizada para NPU: https://huggingface.co/OpenVINO/Qwen3-VL-4B-Instruct-int4-gq-ov
- Documentacion de OpenVINO GenAI: https://docs.openvino.ai/2026/openvino-workflow-generative/inference-with-genai.html
- FFmpeg: https://ffmpeg.org/
