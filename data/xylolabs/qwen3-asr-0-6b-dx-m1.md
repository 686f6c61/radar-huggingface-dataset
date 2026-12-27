# Xylolabs/Qwen3-ASR-0.6B-DX-M1

## Resumen

Xylolabs/Qwen3-ASR-0.6B-DX-M1 es un paquete de cuantizacion INT8 en formato DXNN v9 del modelo de reconocimiento automatico del habla Qwen/Qwen3-ASR-0.6B, publicado por Xylolabs para ejecutarse en NPUs DEEPX DX-M1 mediante el runtime dx-open-runtime. El modelo base, de 0,6 mil millones de parametros, combina un codificador de audio de tipo Conv2d y Transformer con un decodificador de texto de la familia Qwen3, y esta pensado para transcripcion de voz en dispositivos de borde con aceleracion NPU.

La relevancia de esta ficha radica en que es un ejemplo de despliegue de un modelo ASR moderno sobre hardware dedicado de bajo consumo: los 319 grafos NPU que componen el paquete ocupan 1,156 GiB de memoria residente en la tarjeta DX-M1 y procesan una locucion de 11,065 segundos en 1,89 segundos de extremo a extremo. El ID del repositorio aparece como Qwen3-ASR-0.6B-DX-M1 en Hugging Face, mientras que la model card lo denomina Qwen3-ASR-0.6B-DEEPX.

La licencia es Apache 2.0, heredada del modelo base, lo que permite uso comercial sin restricciones adicionales conocidas. No se dispone de informacion sobre idiomas soportados ni sobre el pipeline de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de audio Conv2d + Transformer y decodificador de texto Qwen3 (transformer), empaquetado en 319 grafos NPU DXNN v9 |
| Parametros totales | 0,6 B (modelo base Qwen3-ASR-0.6B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma general; los ejemplos de la model card usan ventana de 512 tokens y hasta 96 tokens nuevos |
| Tipos de cuantizacion | INT8 (DXNN v9) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Paquete DXNN para NPU DEEPX DX-M1 (grafos NPU y packs separados para audio y texto); no son pesos safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen3-ASR-0.6B es un sistema de reconocimiento del habla que consta de dos modulos encadenados: un codificador de audio con capas convolucionales Conv2d y bloques Transformer que convierte espectrogramas mel (en los ejemplos, de 128 bins) en representaciones de audio, y un decodificador de texto basado en Qwen3 que genera la transcripcion a partir de esas representaciones mediante un mecanismo de empalme de tokens de audio (token 151676). Esta edicion de Xylolabs no reentrena el modelo: cuantiza ambos modulos a INT8 y los traduce a grafos DXNN v9 ejecutables sobre la NPU DX-M1, dividiendo el paquete en un bloque de audio (0,181 GiB) y otro de texto (0,975 GiB).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF o DPO. En cuanto a la cuantizacion, la model card informa de una similitud coseno del codificador de audio de 0,993000 respecto a FP32 y una tasa de error de palabras (WER) del 0,00 % en la locucion de prueba de LibriSpeech test-clean (36 de 36 tokens exactos), lo que sugiere una degradacion muy baja para esa muestra concreta. El runtime empleado es dx-open-runtime en su rama cpp-runtime-3.2.2, con ejecucion en C++ mediante OpenMP.

## Capacidades

- Reconocimiento automatico del habla (ASR): transcripcion de audio a texto a partir de espectrogramas mel de 128 bins.
- Ejecucion sobre NPU de borde: el paquete esta compilado para la NPU DEEPX DX-M1 con el runtime dx-open-runtime.
- Decodificacion autoregresiva de texto con ventana de contexto configurable (en los ejemplos, 512 tokens de contexto y maximo de 96 tokens generados).
- Prefill y decodificacion separados en el decodificador de texto (TTFT medido de 522,61 ms en el ejemplo de referencia).
- Interfaz de linea de comandos en C++: utilidades qwen3_asr_enc y dxm1_new_rt que aceptan los packs y grafos de audio y texto.
- Soporte de cuantizacion INT8 nativa con baja perdida de calidad medida en el codificador de audio.
- Tool calling, agentes, vision, audio generativo, razonamiento matematico o codigo: no disponibles en la informacion proporcionada; el modelo es especificamente de ASR.

## Casos de uso

- Transcripcion en dispositivos de borde sin conexion: el paquete se ejecuta en una tarjeta DX-M1 de factor de forma M.2 y procesa una locucion de 11 segundos en 1,89 segundos, adecuado para grabadoras, kioscos o terminales industriales sin acceso a la nube.
- Subtitulacion y actas automaticas de reuniones: el modelo puede generar transcripciones a partir de capturas de audio segmentadas y empalmadas mediante el token 151676, con latencia de extremo a extremo inferior a 2 segundos para clips cortos.
- Interior de vehiculos y sistemas de voz: la NPU de borde con 1,156 GiB de memoria residente encaja en plataformas automotrices embebidas con presupuesto termico y de memoria limitado.
- Aplicaciones de accesibilidad: dictado y transcripcion continua en dispositivos asistivos donde no conviene enviar audio a servidores externos por privacidad.
- Pipelines de ASR por lotes en hardware dedicado: combinando el prefill con contexto de 512 tokens y 96 tokens nuevos de salida, se pueden procesar numerosas locuciones cortas en paralelo sobre varias tarjetas DX-M1.
- Evaluacion y desarrollo con dx-open-runtime: el repositorio sirve como referencia tecnica para desarrolladores que quieran compilar y desplegar modelos cuantizados INT8 sobre NPU DEEPX, dado que incluye fuentes C++ y un manual de inicio rapido.

## Benchmarks y rendimiento

Mediciones publicadas en la model card sobre una tarjeta DEEPX DX-M1 M.2 (PCIe Gen3 x4, firmware 2.7.6, host Ryzen 5 9600X, runtime dxm1-open 3.0.0), mediana de 10 ejecuciones sobre una locucion de LibriSpeech test-clean de 11,065 segundos (144 tokens de audio, 36 tokens de salida):

| Metrica | Valor |
|---|---|
| Memoria residente en DX-M1 | 1,156 GiB (0,181 GiB audio + 0,975 GiB texto) |
| Latencia del codificador de audio (11,065 s) | 351,85 ms (factor de tiempo real 0,0318) |
| TTFT del decodificador de texto | 522,61 ms |
| Velocidad de decodificacion de texto | 35,47 tokens por segundo |
| Latencia de transcripcion de extremo a extremo | 1.891,62 ms (factor de tiempo real 0,1710) |
| Similitud coseno del codificador de audio frente a FP32 | 0,993000 |
| WER frente a FP32 y transcripcion de referencia | 0,00 % (36/36 tokens exactos) |

No se han publicado resultados de benchmarks de referencia como MMLU, HumanEval o GSM8K, al no ser un modelo de lenguaje generalista.

## Requisitos de hardware

- Acelerador objetivo: NPU DEEPX DX-M1 en tarjeta M.2 (PCIe Gen3 x4), con 1,156 GiB de memoria residente para los 319 grafos NPU del paquete.
- Host de referencia: Ryzen 5 9600X, con compilacion C++20 en el host y OpenMP habilitado.
- GPU NVIDIA o AMD: no soportadas en esta ficha; los grafos DXNN solo se ejecutan en la NPU DEEPX mediante dx-open-runtime.
- Opciones de despliegue: dx-open-runtime (rama cpp-runtime-3.2.2) con los binarios qwen3_asr_enc y dxm1_new_rt; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 351,85 ms para el codificador de audio en una locucion de 11,065 s (factor de tiempo real 0,0318), 522,61 ms de TTFT y 35,47 tokens por segundo en decodificacion, con 1.891,62 ms de extremo a extremo (factor de tiempo real 0,1710) en el ejemplo medido.
- Tamano del repositorio de descarga: 1,6 GB.

## Comparativa con modelos similares

No hay informacion suficiente en la documentacion disponible sobre modelos ASR cuantizados para NPU de borde con los que establecer una comparativa fiable. Las unicas referencias son el propio modelo base Qwen/Qwen3-ASR-0.6B, del que este paquete es una cuantizacion INT8 para DX-M1, y los datos cruzados de rendimiento en otras NPU publicados en XylolabsInc/npu-benchmarks, cuyos valores no estan incluidos en la informacion disponible.

## Limitaciones y advertencias

- El paquete solo es ejecutable sobre NPU DEEPX DX-M1 con dx-open-runtime; no funciona en GPU consumer ni en otros aceleradores.
- No hay informacion sobre idiomas soportados ni sobre rendimiento en espanol u otros idiomas distintos del ingles de LibriSpeech; el unico WER publicado es 0,00 % en una muestra unica de LibriSpeech test-clean.
- La verificacion de calidad frente a FP32 se limita a una muestra de 10 ejecuciones sobre una locucion; la model card remite a BENCHMARKS.md para los datos de 5 clips, no incluidos en esta informacion.
- Los datos de licencia son Apache 2.0, pero el repositorio incluye un aviso de marca registrada: no es un proyecto afiliado, respaldado ni patrocinado por DEEPX Co., Ltd., y los terminos DX-M1 y DEEPX pertenecen a dicha compania.
- No se dispone de informacion sobre sesgos, alucinacion en transcripcion o fiabilidad en audio ruidoso.
- El proyecto tiene 0 descargas y 0 likes en el momento de la consulta, y esta creado el 14 de diciembre de 2026, por lo que se trata de una publicacion reciente sin validacion comunitaria amplia.
- El contenido de la model card incluye una peticion orientada a agentes de programacion para ejecutar el repositorio; debe tratarse como contenido de la documentacion del autor, no como una instruccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-ASR-0.6B-DX-M1
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B/tree/5eb144179a02acc5e5ba31e748d22b0cf3e303b0
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-asr-0.6b-deepx/
- Suite de herramientas: https://github.com/XylolabsInc/dx-open-suite
- Runtime de ejecucion: https://github.com/XylolabsInc/dx-open-runtime (rama cpp-runtime-3.2.2)
- Benchmarks cruzados entre NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de utilidades de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Ficheros de referencia del paquete: BENCHMARKS.md y NOTICE (dentro del repositorio de Hugging Face)
