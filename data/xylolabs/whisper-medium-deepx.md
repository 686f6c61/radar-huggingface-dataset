# Xylolabs/whisper-medium-DEEPX

## Resumen
whisper-medium-DEEPX es una cuantizacion en INT8 del modelo openai/whisper-medium, empaquetada como grafos DXNN para la NPU DEEPX DX-M1 y ejecutable mediante el runtime dx-open-runtime. Lo desarrolla Xylolabs como proyecto comunitario independiente, no afiliado a DEEPX Co., Ltd.

El modelo resuelve el reconocimiento automatico de voz (ASR) en entornos de borde (edge) con aceleracion NPU: el encoder, las proyecciones del decoder y la cabeza de vocabulario se ejecutan en la NPU, mientras que el host se encarga del log-mel, LayerNorm, la atencion del decoder y la decodificacion greedy. Es relevante porque demuestra una degradacion minima de precision (WER del 3,56 % frente al 3,53 % del original en FP32) a cambio de ejecutar un modelo de 769 millones de parametros en hardware de bajo consumo.

El paquete ocupa 1,2 GB e incluye 226 grafos con un consumo de memoria de dispositivo de 1155,1 MB. La inferencia se realiza sobre audio mono a 16 kHz de hasta 30 segundos, en ingles y sin marcas de tiempo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) cuantizado a INT8 en grafos DXNN |
| Parametros totales | 769 M (correspondiente a whisper-medium; no indicado explicitamente en la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Audio mono de hasta 30 s a 16 kHz (entrada); ventana de texto del decoder de 448 tokens (propia de Whisper medium, no detallada en la model card) |
| Tipos de cuantizacion | INT8 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Grafos DXNN (dxrt / dx-open-runtime), 226 grafos |

## Arquitectura y entrenamiento
El modelo es una cuantizacion del checkpoint openai/whisper-medium (revision abdf7c39ab9d), no un reentrenamiento. La arquitectura subyacente es el encoder-decoder transformer de Whisper: el encoder procesa espectrogramas log-mel y el decoder genera tokens autorregresivamente.

La especializacion de este paquete consiste en el particionado del grafo de computo: la NPU DX-M1 ejecuta el encoder, las proyecciones del decoder y la head de vocabulario en INT8; el host ejecuta el preprocesado log-mel, las LayerNorm, la atencion del decoder y la decodificacion greedy. No se indica en la model card informacion sobre los datos de entrenamiento, composicion del dataset ni tecnicas de ajuste (RLHF/DPO), ya que proviene integramente del modelo original de OpenAI.

## Capacidades
- Reconocimiento automatico de voz en ingles sobre audio mono a 16 kHz de hasta 30 segundos.
- Transcribe sin marcas de tiempo (salida exhaustiva en modo texto) y sin deteccion de idioma.
- Ejecucion en NPU de borde con DX-M1 via dx-open-runtime, reduciendo el trabajo del host a preprocesado, atencion del decoder y decodificacion greedy.
- Consistencia con el modelo original: en el clip de referencia produce los mismos tokens que PyTorch FP32 y un WER de 3,56 % frente al 3,53 % del FP32 en 500 clips de test-clean.
- No soporta traduccion, marcas de tiempo ni idiomas distintos del ingles segun la informacion disponible.

## Casos de uso
- Transcripcion local en dispositivos de borde: ejecutar ASR en un mini-PC con NPU DX-M1 sin enviar audio a la nube, adecuado para privacidad y entornos sin conectividad.
- Grabadoras de voz y dispositivos IoT: transcripcion incremental de audio de hasta 30 segundos con bajo consumo al delegar el encoder en la NPU.
- Subtitulado o notas en aplicaciones de escritorio en ingles: procesamiento local de dictado o reuniones mediante el binario C++ de ejemplo y la exportacion de `ids.txt`.
- Sistemas de accionamiento por voz (voice commands) en casa conectada: transcripcion rapida de comandos cortos en ingles con un WER bajo (~3,6 %) y RTF de 0,2428.
- Pipelines de evaluacion de ASR en hardware embebido: integrar el runtime en pruebas comparativas contra PyTorch FP32 usando los benchmarks suministrados.
- Atencion telefónica o call centers con deteccion de ingresos en una sola vuelta: transcripcion de mensajes cortos en ingles con baja latencia (2,687 s para un clip de 11,065 s).
- Prototipado de hardware edge con DX-M1: validar el rendimiento de la NPU en tareas de reconocimiento de voz y analizar el particionado NPU/host como referencia.

## Benchmarks y rendimiento
Datos publicados en la model card (DX-M1 M.2, PCIe 3.0 x4, firmware 2.7.6, Ryzen 5 9600X, dxm1-open 3.2.2; media de 2 medianas de 10 ejecuciones a <= 70 °C; clip LibriSpeech test-clean 6930-75918-0004 de 11,065 s; WER con 500 clips, 10 027 palabras):

| Metrica | Valor |
|---|---:|
| Tiempo del clip de 11,065 s | 2,687 s (RTF 0,2428) |
| Tiempo del encoder | 1,502 s |
| Memoria de dispositivo | 1155,1 MB (226 grafos) |
| Tokens del clip de benchmark | iguales al FP32 de PyTorch |
| WER (500 clips) | 3,56 % (PyTorch FP32: 3,53 %) |

No se publican comparativas con otros modelos en la informacion disponible.

## Requisitos de hardware
- Memoria de dispositivo: 1155,1 MB en la NPU DX-M1 (226 grafos) para el paquete de 1,2 GB.
- Acelerador requerido: DEEPX DX-M1 (configuracion M.2, PCIe 3.0 x4 probada), con driver dxm1-open y firmware 2.7.6.
- CPU host: Ryzen 5 9600X en el benchmark; compilacion con C++20, `-O3 -march=native -fopenmp` y entorno Linux.
- DMA: `WHISPER_MODE=fast` reserva aproximadamente 24 MiB de memoria DMA bloqueada (ajustar `ulimit -l`).
- Despliegue: runtime dx-open-runtime (dxrt / dxm1-open 3.2.2); no se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Consumo y latencias adicionales (GPU consumer, memoria del host, rendimiento con mayor concurrencia) no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/whisper-medium-DEEPX | 769 M (INT8) | Audio 30 s | WER 3,56 % (LibriSpeech test-clean, 500 clips) | Apache 2.0 | Hugging Face, requiere NPU DX-M1 |
| openai/whisper-medium | 769 M (FP32/FP16) | Audio 30 s | WER 3,53 % (FP32 en el mismo benchmark) | Apache 2.0 | Hugging Face, transformers |
| Otros Whisper medium cuantizados | No disponible | Audio 30 s | No disponible | No disponible | No disponible |

## Limitaciones y advertencias
- Solo ingles: la model card etiqueta el modelo como `language: en`; no hay soporte multiidioma ni deteccion de idioma.
- Sin marcas de tiempo: la salida es texto plano sin timestamps.
- Longitud maxima de audio de 30 s por inferencia; audio mas largo requiere segmentacion externa.
- Dependencia de hardware: requiere una NPU DEEPX DX-M1 y el driver dxm1-open; no es ejecutable en GPU/CPU genericas.
- Dependencia de software: compilacion manual del binario C++20 y entorno Linux; el paquete no funciona directamente con transformers o vLLM.
- Riesgo de alucinacion propio de Whisper en audio ruidoso, silencioso o fuera de dominio; ademas el WER ligeramente superior al FP32 (3,56 % frente a 3,53 %).
- Cuantizacion INT8: pueden existir diferencias en audios dificiles respecto al FP32, aunque el benchmark indicado muestra degradacion minima.
- Marcas y afiliacion: proyecto comunitario no afiliado ni respaldado por DEEPX Co., Ltd.; usuarios que desplieguen en productos comerciales deben revisar la licencia Apache 2.0 y el archivo NOTICE.
- Sin garantias de produccion: el modelo se ha evaluado con 500 clips y una sola configuracion; la latencia y el consumo en otras placas o con otros firmwares no se han publicado.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/whisper-medium-DEEPX
- Modelo base: https://huggingface.co/openai/whisper-medium/tree/abdf7c39ab9d0397620ccaea8974cc764cd0953e
- Runtime: https://github.com/XylolabsInc/dx-open-runtime
- Driver: https://github.com/XylolabsInc/dx-open-driver
- Repositorio de referencia: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks: BENCHMARKS.md (dentro del repositorio de Hugging Face)
- Licencia y avisos: LICENSE y NOTICE (dentro del repositorio de Hugging Face)
