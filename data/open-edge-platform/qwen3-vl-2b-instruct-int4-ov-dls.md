# open-edge-platform/qwen3-vl-2B-instruct-int4-ov-dls

## Resumen

Qwen3-VL-2B-Instruct INT4 (OpenVINO) es una version cuantizada a INT4 del modelo vision-lenguaje Qwen3-VL-2B-Instruct de Alibaba Qwen, exportada y optimizada por open-edge-platform (Intel) para ejecucion en hardware Intel Core Ultra (CPU e iGPU integrada) mediante OpenVINO GenAI y DLStreamer. El modelo resuelve la inferencia multimodal de bajo coste en el borde: recibe imagenes o fotogramas de video junto a una instruccion de texto y genera descripciones en lenguaje natural.

La relevancia de esta variante reside en su empaquetado para despliegue en produccion sobre PC de consumo y dispositivos de borde: el IR exportado ocupa aproximadamente 1,7 GiB en disco con compresion de pesos INT4, y se acompana de ejemplos funcionales para dos rutas de ejecucion (OpenVINO Runtime y DLStreamer/GStreamer) orientadas a comprension de video en tiempo real. El modelo base cuenta con 2.000 millones de parametros y arquitectura transformer multimodal de la familia Qwen3-VL.

El repositorio incluye scripts de exportacion y cuantizacion (Optimum Intel 2.2.0, Transformers 5.0.0, NNCF 3.4.0) y dos muestras de codigo que superponen leyendas generadas sobre el video de salida, con procesamiento cada N fotogramas (FRAME_STRIDE=15 en la muestra).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal vision-lenguaje (familia Qwen3-VL), exportado a IR de OpenVINO |
| Parametros totales | 2B (segun el modelo base Qwen3-VL-2B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Compresion de pesos INT4 (NNCF); el script de exportacion admite el argumento INT4 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | IR de OpenVINO (modelo exportado); repo de 1,8 GB, IR de ~1,7 GiB en disco |
| Motor de inferencia | OpenVINO GenAI (probado con OpenVINO 2026.4.1, GenAI y Tokenizers 2026.4.1.0) |
| Hardware objetivo | Intel Core Ultra CPU y GPU integrada |
| Pipeline | image-text-to-text |
| Libreria | openvino |

## Arquitectura y entrenamiento

El modelo es una exportacion del checkpoint Qwen/Qwen3-VL-2B-Instruct, un transformer multimodal que combina un codificador visual con un modelo de lenguaje de 2B parametros para tareas de image-text-to-text. La variante publicada por open-edge-platform no reentrena el modelo: aplica compresion de pesos INT4 con NNCF 3.4.0 y exporta a formato IR mediante Optimum Intel 2.2.0 y Transformers 5.0.0, con el objetivo de reducir huella de memoria y habilitar inferencia en CPU e iGPU de Intel Core Ultra.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF o DPO. La innovacion tecnica destacable de esta ficha es el empaquetado para el borde: integracion con DLStreamer (plugin gvagenai de GStreamer) para procesar flujos de video, caching de compilacion en GPU (CACHE_DIR) y ejemplos de superposicion de leyendas generadas sobre el video de salida. La muestra de OpenVINO procesa un fotograma cada 15 (FRAME_STRIDE=15) con max_new_tokens=40, lo que indica un diseno orientado a captions cortos y baja latencia.

## Capacidades

- Generacion de texto condicionada a imagen (image-text-to-text) y comprension de escenas.
- Comprension de video mediante muestreo de fotogramas y generacion de leyendas libres sobre escenas callejeras (peatones, vehiculos, actividad).
- Descripcion de escenas en lenguaje natural con superposicion sobre video en tiempo real.
- Ejecucion en CPU e iGPU integrada de Intel Core Ultra mediante OpenVINO GenAI.
- Integracion en pipelines de video con DLStreamer/GStreamer (plugin gvagenai).
- Soporte de prompts de texto libre junto a la imagen (la muestra usa una instruccion descriptiva en ingles).
- No se documenta en la informacion disponible soporte de tool calling, function calling, modo agente, modo thinking, audio ni otros idiomas distintos del usado en los ejemplos.

## Casos de uso

- Analisis de trafico urbano en el borde: el modelo genera descripciones de peatones, vehiculos y actividad a partir de fotogramas muestreados de una camara IP, ejecutandose en la iGPU de un Intel Core Ultra sin necesidad de GPU dedicada ni conexion a la nube.
- Videovigilancia con leyendas automaticas: la muestra de DLStreamer superpone los captions generados sobre el video de salida, util para revision rapida de grabaciones o generacion de metadatos indexables.
- Accesibilidad y transcripcion visual: generacion de descripciones de escenas para personas con discapacidad visual, procesando video en tiempo real con latencia baja gracias a la cuantizacion INT4.
- Monitorizacion industrial en planta: inspeccion visual de lineas de produccion con descripciones textuales de eventos, aprovechando la ejecucion local en CPU/iGPU para evitar enviar video a la nube.
- Prototipado de asistentes multimodales en PC: integracion del VLMPipeline de OpenVINO GenAI en aplicaciones de escritorio que responden preguntas sobre imagenes o fotogramas.
- Pipelines de analitica de video con GStreamer: insercion del plugin gvagenai en cadenas existentes de DLStreamer para anadir comprension semantica a flujos ya desplegados.
- Generacion de metadatos para archivos de video: etiquetado automatico de clips con descripciones en lenguaje natural para busqueda y catalogacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni evaluaciones multimodales; unicamente documenta el tamano del IR (~1,7 GiB en disco) y la configuracion de la muestra (FRAME_STRIDE=15, max_new_tokens=40).

## Requisitos de hardware

- VRAM/RAM estimada: el IR ocupa ~1,7 GiB en disco; la memoria en ejecucion no se detalla en la informacion disponible, pero el objetivo declarado es CPU e iGPU integrada de Intel Core Ultra.
- GPU recomendadas: GPU integrada de Intel Core Ultra (ruta GPU por defecto en las muestras); CPU de Intel Core Ultra como alternativa (DEVICE="CPU").
- Cabe en hardware de consumo: si, en equipos con Intel Core Ultra; no se documenta compatibilidad con GPU NVIDIA ni AMD.
- Opciones de despliegue: OpenVINO GenAI (VLMPipeline), DLStreamer 2026.2.0 con plugin gvagenai sobre GStreamer, y exportacion desde PyTorch con Optimum Intel 2.2.0 + NNCF 3.4.0.
- Requisitos de software: Python 3.11 o superior, FFmpeg, curl y driver OpenCL de Intel para inferencia en GPU; OpenVINO 2026.4.1, GenAI y Tokenizers 2026.4.1.0.
- Latencia y throughput: no disponibles. La muestra procesa un fotograma cada 15 y limita la generacion a 40 tokens nuevos, lo que sugiere un diseno para captions cortos, pero no se publican cifras de latencia.
- Advertencia de compatibilidad: la imagen oficial de DLStreamer 2026.2.0 y la NPU no fueron probadas segun la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Qwen3-VL-2B-Instruct INT4 (OpenVINO) | 2B | no disponible | IR OpenVINO (INT4) | MIT | Intel Core Ultra CPU/iGPU |
| Qwen/Qwen3-VL-2B-Instruct | 2B | no disponible | PyTorch/safetensors | no disponible | GPU generica |
| Qwen2.5-VL-3B-Instruct | 3B | no disponible | PyTorch/safetensors | no disponible | GPU generica |
| LLaVA-1.5-7B | 7B | no disponible | PyTorch/safetensors | no disponible | GPU generica |

La ventaja diferencial de esta variante frente al checkpoint original es el formato IR INT4 y las muestras de DLStreamer para video en el borde; el modelo base ofrece mayor portabilidad de hardware pero sin la optimizacion especifica para Intel. Los datos de contexto y benchmarks de los modelos comparables no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de 2B parametros: capacidad de razonamiento y conocimiento limitada frente a modelos de mayor tamano; adecuado para descripcion de escenas, no para tareas complejas de razonamiento.
- La cuantizacion INT4 puede degradar la calidad de las descripciones respecto al modelo en precision completa; no se publican evaluaciones comparativas.
- Riesgo de alucinacion en descripciones de escenas: el modelo puede mencionar objetos o actividades no presentes en el fotograma.
- En la muestra de DLStreamer se advierte de que los metadatos de caption pueden no llegar de inmediato en clips cortos.
- Compatibilidad de software estricta: el exportador verificado usa Optimum Intel 2.2.0, Transformers 5.0.0 y NNCF 3.4.0; versiones mas nuevas de Transformers pueden ser rechazadas.
- La imagen oficial de DLStreamer 2026.2.0 y la NPU no fueron probadas.
- Licencia MIT: permite uso comercial, pero el modelo base Qwen3-VL-2B-Instruct tiene su propia licencia que conviene verificar antes de redistribuir.
- Idiomas soportados no documentados; los ejemplos usan prompts en ingles.
- Longitud de contexto no documentada; el diseno de la muestra (un fotograma cada 15, 40 tokens de salida) apunta a usos de caption corto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/open-edge-platform/qwen3-vl-2B-instruct-int4-ov-dls
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Repositorio de muestra: https://huggingface.co/open-edge-platform/qwen3-vl-2B-instruct-int4-ov-dls-sample
- Guia de instalacion de DLStreamer en Ubuntu: https://docs.openedgeplatform.intel.com/dev/edge-ai-libraries/dlstreamer/install/install_guide_ubuntu.html
