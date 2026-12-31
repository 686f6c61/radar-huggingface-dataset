# simulacra-inc/chibi-asr-v2-GGUF

## Resumen

chibi-asr-v2-GGUF es la distribucion cuantizada en formato GGUF del modelo de reconocimiento automatico del habla chibi-asr-v2, desarrollado por simulacra-inc. Se trata de un sistema ASR especializado exclusivamente en japones, con 25.015.514 parametros, pensado para transcripcion de voz en local con un consumo de recursos minimo.

El modelo combina un codificador Zipformer con un decodificador de tipo transducer que puede funcionar por busqueda en haz (beam search) o de forma voraz (greedy). Es capaz de reconocer una locucion completa de una sola pasada o de emitir texto en streaming con ventanas de 320 ms. Su interes principal es que consigue un modelo de reconocimiento de voz en japones de tamano reducido (entre 20,2 y 51,4 MB segun cuantizacion) ejecutable en CPU o GPU de consumo.

Una advertencia critica: estos ficheros usan el formato propio de speech.cpp 0.21.0 o superior y no son compatibles con llama.cpp, LM Studio, Ollama ni otros programas que leen GGUF. La ejecucion requiere speech.cpp, que soporta macOS con Metal, Windows y Linux con Vulkan y CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer encoder + transducer (predictor + joiner), con filtros log-mel en el propio fichero |
| Parametros totales | 25.015.514 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (reconoce locuciones de 1 a 44 s en los tests; streaming en ventanas de 320 ms) |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K, Q4_K |
| Idiomas soportados | japones (ja) unicamente |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (formato propio de speech.cpp, no estandar de llama.cpp) |

Detalle de ficheros:

| Fichero | Cuantizacion | Tamano |
|---|---|---|
| `chibi-asr-25M-v2-F16.gguf` | F16 | 51,4 MB (51.408.960 bytes) |
| `chibi-asr-25M-v2-Q8_0.gguf` (por defecto) | Q8_0 | 28,8 MB (28.837.984 bytes) |
| `chibi-asr-25M-v2-Q6_K.gguf` | Q6_K / Q8_0 parcial | 25,3 MB (25.286.624 bytes) |
| `chibi-asr-25M-v2-Q5_K.gguf` | Q5_K / Q8_0 parcial | 23,3 MB (23.339.104 bytes) |
| `chibi-asr-25M-v2-Q4_K.gguf` | Q4_K / Q8_0 parcial | 20,2 MB (20.210.016 bytes) |

Cada fichero GGUF contiene los filtros log-mel, el encoder, el predictor, el joiner y el vocabulario. Se acompana de un fichero `.json` con la salida de `speech info --json` (1336 bytes aproximadamente) que permite consultar metadatos sin descargar el modelo.

## Arquitectura y entrenamiento

La arquitectura es un encoder de tipo Zipformer acoplado a un transducer (componentes predictor y joiner) que genera transcripciones mediante busqueda en haz o decodificacion voraz. En la cuantizacion Q6_K, Q5_K y Q4_K, las matrices del predictor y del joiner se mantienen en Q8_0, y las matrices del encoder que no caben en el tipo objetivo se almacenan tambien en Q8_0, lo que preserva parcialmente la precision en las capas mas sensibles.

No se han declarado en la informacion disponible datos sobre volumen de entrenamiento, composicion del dataset, tecnicas de ajuste (RLHF, DPO) ni innovaciones adicionales del modelo base mas alla de la decodificacion transducer y del procesamiento por streaming en ventanas de 320 ms. La model card menciona modos de transcripcion (`--transcript-mode clean` para eliminar muletillas como えー、, あの、, えっと、), palabras preferentes (`--keywords`) y deteccion de actividad de voz externa mediante silero-vad.

## Capacidades

- Reconocimiento de voz en japones sobre locuciones completas o en modo streaming con ventanas de 320 ms.
- Decodificacion configurable: busqueda en haz (por defecto, con latencias de varios segundos hasta que todas las hipotesis coinciden) o voraz (`--decoding greedy`, con unos 0,3 s de latencia).
- Eliminacion de muletillas en japones mediante `--transcript-mode clean`.
- Sesgo lexico hacia palabras concretas (nombres propios, por ejemplo) con `--keywords`.
- Integracion con deteccion de actividad de voz (silero-vad) para segmentar audio con habla y evitar transcripciones espurias en silencio o ruido bajo.
- Servidor HTTP mediante `speech serve` con API documentada.
- No soporta otros idiomas distintos del japones: el campo `language` de la peticion solo se valida contra `ja`.
- No es un modelo de texto generativo: no hay tool calling, razonamiento multi-paso ni capacidades multimodales mas alla del audio de entrada.

## Casos de uso

- Transcripcion por lotes de reuniones y entrevistas en japones: con `speech asr chibi-asr-v2 utterance.wav` o el modo servidor, se procesa audio de forma local sin depender de servicios en la nube, con ficheros de 20-29 MB y bajo consumo.
- Subtitulado y transcripcion en vivo: con `--live --chunk-size-ms 320` y decodificacion voraz se obtiene texto con unos 0,3 s de retraso, adecuado para conferencias o atencion en ventanilla.
- Asistentes de voz embebidos en dispositivo: el tamano de 20-29 MB permite desplegar ASR japones en Raspberry Pi, mini-PC o movil mediante CPU, sin GPU dedicada.
- Analisis de llamadas de atencion al cliente en japones: el modo servidor (`speech serve`) expone un HTTP API que se integra en pipelines de postprocesado, con `--transcript-mode clean` para eliminar muletillas antes de indexar.
- Busqueda y archivado de contenido audiovisual japones: transcripcion de grabaciones de hasta 44 s en los tests publicados, combinable con silero-vad para trocear audio largo en segmentos con habla.
- Aplicaciones accesibles de dictado en japones: `--keywords` permite sesgar el reconocimiento hacia terminologia tecnica, nombres propios o vocabulario de dominio.
- Integracion en aplicaciones de escritorio en macOS con Metal, Windows y Linux con Vulkan, usando el mismo fichero GGUF y la CLI o el servidor de speech.cpp.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de este repositorio GGUF ejecutado sobre asr-ja-bench; únicamente cita las cifras del modelo base, que si fueron evaluadas: 6,95 % de tasa de error de caracteres (CER) sobre locuciones completas y 8,60 % en streaming en asr-ja-bench v2.0. Los ficheros GGUF de este repositorio no se han ejecutado sobre ese benchmark.

Ademas, la model card documenta una validacion de fidelidad frente al paquete oficial: ocho clips de voz sintetizada de 1 a 44 s, cada uno completo y en streaming, con haces de 1, 4 y 8 y con y sin palabras preferentes, lo que suma 96 reconocimientos. En Apple M5, con pesos F32 en CPU y F16 en CPU y Metal, los tokens y el texto coinciden con el paquete oficial en los 96 casos. Con pesos F32 en Metal y en RTX 2080 con Vulkan coinciden en 94 de 96; los 2 restantes omiten una coma ideografica 、, que el paquete oficial puntua 0,00001 por caracter menos que su propio texto.

| Metrica del modelo base (chibi-asr-v2) | Resultado |
|---|---|
| CER en asr-ja-bench v2.0 (locucion completa) | 6,95 % |
| CER en asr-ja-bench v2.0 (streaming) | 8,60 % |
| Coincidencia con el paquete oficial (M5, F32 CPU / F16 CPU+Metal) | 96/96 |
| Coincidencia con el paquete oficial (F32 en Metal y RTX 2080 Vulkan) | 94/96 |

No hay comparativas con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 20,2 a 51,4 MB de pesos segun cuantizacion; al ser 25M parametros el margen de memoria es minimo y cabe en cualquier GPU integrada o dedicada actual.
- GPU recomendadas: no requiere GPU; funciona en CPU. Opciones verificadas en la model card: Apple M5 con Metal, RTX 2080 con Vulkan. Cualquier GPU con soporte Metal o Vulkan es suficiente.
- GPU de consumo: si, en cualquier tarjeta, incluso iGPU; el modelo es apto para dispositivos con pocos cientos de megabytes libres.
- Opciones de despliegue: exclusivamente speech.cpp 0.21.0 o superior. No es compatible con llama.cpp, LM Studio, Ollama ni otros runtimes GGUF.
- Latencia y throughput: con decodificacion voraz en streaming (`--chunk-size-ms 320`), el texto sale unos 0,3 s despues del habla; con busqueda en haz por defecto, varios segundos hasta que todas las hipotesis coinciden. No se publican cifras de throughput.

## Comparativa con modelos similares

No se han publicado comparativas con modelos de la misma categoria en la informacion disponible.

## Limitaciones y advertencias

- Compatibilidad restringida: los ficheros solo funcionan en speech.cpp 0.21.0 o superior; cualquier herramienta que lea GGUF de llama.cpp, LM Studio u Ollama fallara.
- Unilinguismo estricto: solo reconoce japones; el parametro `language` solo se valida contra `ja`.
- Alucinacion en silencio: en silencio o ruido tenue, la busqueda en haz tiende a escribir palabras cortas como あっ。. Se recomienda alimentar el modelo solo con segmentos de habla detectada (por ejemplo, con silero-vad).
- Latencia elevada con busqueda en haz: el texto puede tardar varios segundos en aparecer en streaming hasta que todas las hipotesis coinciden. Para baja latencia debe usarse `--decoding greedy`.
- Ligera divergencia en cuantizacion: con pesos F32 en Metal y RTX 2080 Vulkan se produjeron 2 omisiones de una coma ideografica 、 frente al paquete oficial en 96 pruebas; el texto no es binariamente identico en todas las plataformas.
- Riesgo de errores de transcripcion inherente a un modelo de 25M parametros: las cifras del modelo base son 6,95 % CER en completa y 8,60 % en streaming, por lo que no es comparable en precision a modelos ASR grandes.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse el aviso de licencia y la atribucion correspondiente.
- Los ficheros GGUF de este repositorio no se han evaluado sobre asr-ja-bench; las cifras de precision son las del modelo base, no del paquete cuantizado.

## Enlaces

- Repositorio Hugging Face GGUF: https://huggingface.co/simulacra-inc/chibi-asr-v2-GGUF
- Modelo base: https://huggingface.co/simulacra-inc/chibi-asr-v2
- Documentacion de chibi-asr-v2 en speech.cpp: https://github.com/nyosegawa/speech.cpp/blob/main/docs/models/chibi-asr-v2.md
- CLI de speech.cpp: https://github.com/nyosegawa/speech.cpp/blob/main/docs/cli.md
- Servidor de speech.cpp: https://github.com/nyosegawa/speech.cpp/blob/main/docs/server.md
- Repositorio speech.cpp: https://github.com/nyosegawa/speech.cpp
- Instrucciones de instalacion de speech.cpp: https://github.com/nyosegawa/speech.cpp#install
- Dataset asr-ja-bench v2.0: https://huggingface.co/datasets/third-intelligence/asr-ja-bench
