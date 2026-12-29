# wOvANAI/GigaEdge-Enhance-GGUF

## Resumen

GigaEdge-Enhance-GGUF es un repositorio de conversiones a formato GGUF de la familia de modelos GigaEdge-Enhance, desarrollada originalmente por ai-sage para mejora de voz y supresion de ruido en audio. El autor de este repositorio, wOvANAI, publica tres variantes convertidas para su uso con la familia nativa `gigaedge_enhance` de audio.cpp, permitiendo inferencia con ggml sin depender de ONNX Runtime ni TFLite en tiempo de ejecucion.

El modelo resuelve el problema de mejora de audio en escenarios de streaming y procesamiento por lotes: elimina ruido de fondo y reconstruye voz a partir de audio degradado. Se publica en tres checkpoints diferenciados por tasa de muestreo y estrategia: `quality48` y `hybrid48` operan a 48 kHz (el primero con mascara cIRM compleja comprimida, el segundo anadiendo un generador residual), y `fast8` opera a 8 kHz con pesos descomprimidos y cuantizacion dinamica uint8 en la LSTM.

Es relevante porque el pipeline `audio-to-audio` con formato GGUF y soporte de streaming en audio.cpp facilita el despliegue en CPU, CUDA y HIP sin pila de runtime propietaria. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta (creado el 29 de diciembre de 2026), con un total de parametros de pesos de 345.730 segun los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo discriminativo de mejora de voz con mascara cIRM compleja comprimida (`quality48`); discriminativo con generador residual (`hybrid48`); con LSTM dinamica cuantizada en uint8 (`fast8`) |
| Parametros totales | 345.730 (metadatos de pesos completos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Los ficheros distribuidos son F32; `fast8` usa cuantizacion/descuantizacion Q/DQ y activaciones LSTM dinamicas uint8 |
| Idiomas soportados | No disponible (tarea de audio, independiente del idioma) |
| Licencia | MIT |
| Formato de pesos | GGUF (con `config.json` y spec de modelo schema-v1 embebidos) |

## Arquitectura y entrenamiento

La familia GigaEdge-Enhance es una arquitectura de mejora de voz de tipo discriminativo. El checkpoint `quality48` produce una mascara cIRM compleja comprimida sobre la senal a 48 kHz; `hybrid48` combina dicha mascara discriminativa con un generador residual para reconstruir la senal; `fast8` incorpora una LSTM con cuantizacion dinamica de activaciones en uint8 y metadatos Q/DQ, aplicando la mascara descomprimida como magnitud limitada a uno y manteniendo `skip_zeroed_chunks=true`.

No se dispone de informacion sobre el numero de tokens de audio de entrenamiento, la composicion del dataset, el uso de RLHF/DPO (no aplica habitualmente a tareas de mejora de audio) ni innovaciones de entrenamiento en la documentacion proporcionada. Las conversiones GGUF se generaron con `tools/gguf/gigaedge_enhance_convert.py` a partir de los grafos ONNX exportados correspondientes.

## Capacidades

- Mejora de voz y supresion de ruido en audio mono o multicanal (audio.cpp promedia canales y re-muestrea a la tasa del modelo).
- Procesamiento a 48 kHz (`quality48`, `hybrid48`) y a 8 kHz (`fast8`).
- Procesamiento en streaming mediante el modo `--mode streaming` de audio.cpp, con procesamiento incremental.
- Salida mono a la tasa del modelo, recortada a la duracion de la entrada.
- Inferencia nativa con ggml (backend CPU, CUDA y HIP para `quality48`/`hybrid48`; `fast8` solo CPU).
- Sin dependencia de ONNX Runtime ni TFLite en tiempo de ejecucion.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, vision ni tool calling, al ser un modelo de audio-a-audio.

## Casos de uso

- Limpieza de grabaciones de voz para podcasts o reuniones: `quality48` opera a 48 kHz y puede procesar ficheros WAV completos desde la CLI de audio.cpp para eliminar ruido de fondo manteniendo la tasa de muestreo original.
- Telefonia y VoIP en tiempo real: `fast8` a 8 kHz y su bajo coste computacional permiten despliegue en CPU con procesamiento en streaming para canales de voz de banda estrecha.
- Preprocesado para pipelines de ASR: se puede aplicar `hybrid48` antes de un sistema de reconocimiento de voz para mejorar la relacion senal-ruido y reducir errores de transcripcion en entornos ruidosos.
- Grabacion de campo y dispositivos edge: el formato GGUF y la inferencia con ggml sin runtime externo permiten integrar el modelo en dispositivos con CPU modestas mediante la CLI o bindings de audio.cpp.
- Limpieza de audio para contenido audiovisual: usar `hybrid48` con generador residual para reconstruir voz en material con ruido severo antes de montaje o doblaje.
- Evaluacion y benchmarking de supresion de ruido: comparar los tres checkpoints (48 kHz y 8 kHz, discriminativo vs. hibrido) sobre el mismo material ruidoso para seleccionar el compromiso calidad/latencia adecuado.
- Procesamiento por lotes en servidores GPU: `quality48` y `hybrid48` estan validados en CUDA y HIP, lo que permite procesar colecciones grandes de audio en paralelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica referencia cuantitativa documentada es que `fast8` coincide con la referencia ONNX Runtime AVX2 en x86 dentro de una tolerancia documentada (max |delta| aproximadamente 0,01 sobre un fichero sintetico), debido a diferencias en la cuantizacion de activaciones entre el grafo nativo y el QGEMM U8xS8 legado de ONNX Runtime.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 345.730 parametros, el modelo es muy pequeno y los pesos F32 ocupan del orden de megabytes. La memoria necesaria vendra dominada por los buffers de audio y el estado de la LSTM en `fast8`.
- GPU recomendadas: no se especifican modelos concretos; la model card indica validacion en CPU, CUDA y HIP para `quality48`/`hybrid48`. Cualquier GPU compatible con CUDA o HIP deberia ser suficiente dado el tamano del modelo.
- Cabe en GPU consumer: si, previsiblemente cualquier GPU consumer moderna, aunque no se documentan requisitos minimos exactos.
- `fast8` es solo CPU porque su Q/DQ round-half-even y la cuantizacion dinamica de activaciones LSTM usan operadores personalizados nativos de CPU.
- Opciones de despliegue: audio.cpp (`audiocpp_cli --task s2s --family gigaedge_enhance`), con backend CPU, CUDA o HIP; no se mencionan vLLM, llama.cpp, Ollama ni TGI para esta tarea de audio.
- Latencia y throughput: no disponibles; la CLI permite fijar `--threads` (ejemplo con 4 hilos) y el modo streaming para procesamiento incremental.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- `fast8` solo funciona en CPU; no es compatible con los backends CUDA o HIP debido a sus operadores personalizados.
- La salida es siempre mono a la tasa del modelo; las entradas multicanal se promedian y se re-muestrean, lo que puede degradar audio estereo con informacion espacial.
- La salida se recorta a la duracion de la entrada, por lo que no hay extension de audio.
- `fast8` limita la mascara descomprimida como magnitud a uno y omite chunks puestos a cero (`skip_zeroed_chunks=true`), lo que puede afectar a segmentos silenciosos.
- Existe una diferencia documentada de hasta aproximadamente 0,01 en valor absoluto frente a la referencia ONNX Runtime en `fast8`.
- El repositorio tiene 0 descargas y 0 likes y fue creado el 29 de diciembre de 2026; es un artefacto reciente sin validacion comunitaria publica.
- Licencia MIT permite uso comercial, pero se recomienda revisar los terminos del repositorio original ai-sage/GigaEdge-Enhance y su LICENSE.txt.
- No hay informacion sobre sesgos, comportamiento en idiomas concretos ni riesgos de alucinacion; al ser un modelo de mejora de audio, el riesgo principal es la distorsion o artefactos en la senal reconstruida, no la generacion de contenido falso.

## Enlaces

- Hugging Face: https://huggingface.co/wOvANAI/GigaEdge-Enhance-GGUF
- Repositorio original: https://huggingface.co/ai-sage/GigaEdge-Enhance
- Licencia en el repo: ./LICENSE.txt
- Documentacion de audio.cpp para GigaEdge Enhance: no disponible como URL en la informacion proporcionada.
