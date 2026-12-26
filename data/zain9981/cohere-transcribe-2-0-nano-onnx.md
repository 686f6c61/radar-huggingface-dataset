# zain9981/cohere-transcribe-2.0-nano-onnx

## Resumen

`zain9981/cohere-transcribe-2.0-nano-onnx` es una conversion no oficial a ONNX de `CohereLabs/cohere-transcribe-2.0-nano`, un modelo de reconocimiento automatico del habla (ASR) de CohereLabs publicado bajo licencia Apache-2.0. El autor de la conversion, `zain9981`, no esta afiliado a Cohere y el repositorio no cuenta con respaldo de la compania original. Resuelve la necesidad de ejecutar el modelo de transcripcion en entornos de inferencia ligeros —CPU, dispositivos embebidos o runtimes ONNX Runtime— y no solo en los frameworks de Python del modelo base.

La conversion separa la arquitectura en un codificador y un decodificador con cache de clave/valor, y aplica cuantizacion weight-only: 8 bits en el codificador y 4 bits en el decodificador. El vocabulario y los filtros mel se exportan como ficheros planos, y la configuracion del prompt en `nano_config.json` esta preparada para arabe (`ar`), el unico idioma declarado en las etiquetas del repositorio. El tamano total del repo es de 0,5 GB, lo que sugiere que el modelo original es de escala pequena ("nano"), aunque sus parametros exactos no se detallan.

La ficha se redacta con los datos disponibles a fecha de 26 de diciembre de 2026. El repositorio registra 0 descargas y 0 likes, lo que indica que es un artefacto recien creado y sin validacion comunitaria; debe tratarse como experimental hasta que se verifique contra el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder para ASR (transformer con cache KV); exportada a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Weight-only: 8 bits en encoder, 4 bits en decoder |
| Idiomas soportados | Arabe (`ar`) segun etiquetas y prompt de `nano_config.json` |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (vocabulario y filtros mel como ficheros planos) |

## Arquitectura y entrenamiento

El modelo base, `CohereLabs/cohere-transcribe-2.0-nano`, es un sistema ASR de tipo encoder-decoder; la conversion a ONNX mantiene esa estructura en dos grafos: un codificador que procesa las caracteristicas acusticas (filtros mel exportados como fichero plano) y un decodificador autoregresivo con cache de clave/valor. La cuantizacion es exclusivamente de pesos (weight-only), no de activaciones: el codificador baja a 8 bits y el decodificador a 4 bits, lo que reduce el tamano de descarga y la memoria ocupada durante la inferencia a costa de una posible perdida de precision en la transcripcion.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo base empleo RLHF, DPO u otras tecnicas de ajuste. La model card de esta conversion no detalla innovaciones tecnicas adicionales mas alla del empaquetado ONNX, la cuantizacion y la exportacion de vocabulario y filtros mel como ficheros separados. El prompt por defecto apunta a transcripcion en arabe.

## Capacidades

- Reconocimiento automatico del habla (pipeline `automatic-speech-recognition`) orientado al idioma arabe.
- Transcodificacion a texto desde audio mediante un codificador acustico con filtros mel prerregistrados.
- Decodificacion autoregresiva con cache de clave/valor, adecuada para ejecucion secuencial en runtimes ONNX.
- Ejecucion portable via ONNX Runtime (CPU, GPU o aceleradores compatibles con ONNX) sin dependencias del stack original de entrenamiento.
- No se documentan capacidades de tool calling, function calling, razonamiento multietapa, agentes ni vision/audio adicional.
- No consta soporte multilingue mas alla del arabe en las etiquetas del repositorio.

## Casos de uso

- Transcripcion de audio en arabe en entornos sin GPU: el paquete ONNX de 0,5 GB se puede cargar con ONNX Runtime en CPU y procesar grabaciones cortas o medianas, util para aplicaciones de escritorio, kioscos o servidores de bajo coste.
- Servicio de subtitulado en pipelines locales: al estar exportado como encoder y decoder separados, cada uno puede residir en un proceso o sesion ONNX independiente, lo que facilita el ajuste de hilos y memoria.
- Prototipado en navegador o entornos multiplataforma: la salida ONNX permite integrar transcripcion mediante runtimes WASM o moviles compatibles, evitando conversiones adicionales sobre el modelo base.
- Evaluacion calidad/tamano: la cuantizacion 8/4 bits permite medir el impacto en WER del modelo "nano" respecto al original en flujos de benchmarking internos.
- Traduccion asistida a partir de transcripciones: si el proyecto trabaja con contenido arabe, el texto generado puede alimentar un modelo posterior de traduccion o resumen en un pipeline de procesamiento offline.
- Indexacion de archivos de audio en redes corporativas aisladas: el artefacto autosuficiente (0,5 GB, sin dependencias de Cohere) encaja en entornos air-gapped que requieren licencia Apache-2.0 permisiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con un repo de 0,5 GB en pesos ONNX cuantizados (encoder 8 bits, decoder 4 bits), la huella en memoria suele estar en el rango de centenas de MB a ~1 GB, segun overhead de ONNX Runtime y tamano del cache KV; dato exacto no disponible.
- GPU recomendadas: no disponible para GPU especificas; por su tamano cabe en cualquier GPU consumer (RTX 3060 o superiores) y tambien en CPU.
- Cabe en consumer GPU: si, previsiblemente, al ser un modelo de escala "nano" con cuantizacion intensiva.
- Opciones de despliegue: ONNX Runtime (CPU/GPU), ONNX Runtime Mobile, ONNX Runtime Web/WASM; otros entornos como vLLM, llama.cpp o Ollama no aplican a formato ONNX sin conversiones adicionales.
- Latencia y throughput: no disponible; deben medirse caso por caso con ONNX Runtime, ya que dependen del proveedor de ejecucion y de la longitud del audio.

## Comparativa con modelos similares

No se dispone de datos suficientes para comparar con modelos concretos: faltan parametros totales, contexto y benchmarks del modelo base y de esta conversion. Los datos de la alternative mas directa, `CohereLabs/cohere-transcribe-2.0-nano`, no se han incluido en la informacion proporcionada.

## Limitaciones y advertencias

- Conversion no oficial: el autor indica explicitamente que no esta hecha ni respaldada por Cohere; no hay garantia de fidelidad respecto al modelo original.
- Repositorio sin traccion: 0 descargas y 0 likes, creado el 26-12-2026, por lo que carece de validacion comunitaria.
- Cuantizacion agresiva: 4 bits en el decodificador puede degradar la precision de la transcripcion; no se aporta evaluacion de WER frente al modelo base.
- Cobertura linguistica limitada: solo se declara arabe (`ar`); transcripciones en otros idiomas o con mezcla de idiomas pueden ser incorrectas.
- No se detalla longitud maxima de audio ni estrategia de chunking, lo que limita el uso con audios largos sin preprocesado propio.
- Riesgo de alucinacion textual en ASR (inserciones o repeticiones en pasajes con ruido o silencio) no documentado para esta conversion.
- Licencia Apache-2.0 permisiva, incluido uso comercial; no obstante, el autor no ofrece garantia de aptitud para produccion.
- Dependencia de versiones especificas de ONNX Runtime y de los ficheros de vocabulario y filtros mel incluidos, que deben respetarse tal cual para no introducir discrepancias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zain9981/cohere-transcribe-2.0-nano-onnx
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
