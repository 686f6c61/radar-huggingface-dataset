# PageEcho/MOSS-TTS-Nano-100M-ONNX

## Resumen

MOSS-TTS-Nano-100M-ONNX es la version en formato ONNX de MOSS-TTS-Nano, un modelo de sintesis de voz (text-to-speech) de aproximadamente 0,1 mil millones de parametros desarrollado por MOSI.AI y el equipo OpenMOSS. El repositorio aqui descrito es un espejo (mirror) publicado por PageEcho, desarrollador de una aplicacion de lectura offline para iOS e iPadOS, que utiliza el modelo para leer libros en voz alta directamente en el dispositivo. El espejo existe para garantizar que los archivos exactos con los que se verifico la aplicacion permanezcan disponibles.

El modelo combina un tokenizador de audio autoregresivo con un modelo de lenguaje y genera audio a 48 kHz y 2 canales tras el decodificado con el codec de audio correspondiente (MOSS-Audio-Tokenizer-Nano-ONNX). Funciona sobre ONNX Runtime en CPU, lo que lo hace apto para inferencia en dispositivos sin GPU dedicada, como telefonos moviles. Incluye diez voces integradas en chino e ingles y permite clonacion de voz a partir de audio de referencia.

La relevancia de esta ficha radica en que documenta una opcion de TTS de muy bajo peso (672,1 MB en total, 0,1B parametros) pensada para ejecucion local en el borde, con mediciones reales de memoria y latencia en iPhone 15 Pro y Mac aportadas por el integrador, asi como advertencias concretas sobre inputs cortos y clonacion entre idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador de audio autoregresivo + modelo de lenguaje, ~0,1B parametros |
| Parametros totales | ~0,1 mil millones (100M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos ONNX; el repo no detalla cuantizacion) |
| Idiomas soportados | Chino e ingles (voces integradas); clonacion multilingue no fiable segun el integrador |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (grafos `.onnx` + ficheros `.data`), tokenizer `.model` |

## Arquitectura y entrenamiento

La arquitectura es un tokenizador de audio autoregresivo acoplado a un modelo de lenguaje de unos 0,1B parametros. El modelo genera codigos de audio a una tasa de 12,5 frames por segundo, con 3.840 muestras por frame, que tras el decodificado con el codec de audio producen salida a 48 kHz y 2 canales. Los grafos ONNX se dividen en fases de prefill, paso de decodificacion y paso local con muestreo de frame, con pesos compartidos en ficheros `.data` separados (global y local). El runtime es ONNX Runtime sobre CPU.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La model card del espejo no detalla el proceso de entrenamiento; unicamente referencia los papers listados en la tarjeta original de OpenMOSS para citacion en investigacion.

## Capacidades

- Sintesis de voz (text-to-speech) a partir de texto, con salida a 48 kHz y 2 canales tras el codec.
- Diez voces integradas: Junhao, Zhiming, Weiguo, Xiaoyu, Yuewen, Lingyu, Ava, Bella, Adam y Nathan (chino e ingles).
- Clonacion de voz a partir de audio de referencia, con similitud de hablante medida de 0,84 a 0,93 (Resemblyzer) frente a 0,54-0,57 entre dos hablantes reales distintos.
- Ejecucion en dispositivo (on-device) sobre ONNX Runtime en CPU.
- Generacion de audio por streaming mediante decodificador de codec por pasos (`decode_step`), que evita el limite de memoria por proceso.
- No se documentan capacidades de tool calling, agentes, vision ni audio de entrada mas alla del prompt de voz para clonacion.

## Casos de uso

- Lectura de libros en voz alta en aplicaciones moviles: PageEcho integra el modelo en su app de iOS/iPadOS para leer libros offline en el dispositivo, usando el decodificador de codec por streaming (`decode_step`) para evitar el limite de memoria por proceso de 3,45 GB que provoca el decodificador de una sola pasada (`decode_full`).
- Audiolibros y contenido largo en el borde: con el decodificador por streaming, la lectura de un libro completo tardo 150 s con voz integrada y 120 s con voz clonada en iPhone 15 Pro, sin avisos de memoria, lo que lo hace adecuado para narracion de textos extensos sin conexion.
- Asistentes de voz embebidos en apps: el modelo ocupa unos 0,8 GB de memoria plana durante la generacion de frames, lo que permite integrarlo en apps moviles que necesitan respuestas habladas sin depender de la nube.
- Clonacion de voz para accesibilidad o personalizacion: con un factor de tiempo real de aproximadamente 0,3 en Mac y similitud de hablante de 0,84-0,93, es viable generar locuciones con la voz del usuario para lecciones, avisos o contenido personalizado.
- Prototipado de TTS en pipelines ONNX: al distribuirse como grafos ONNX con runtime de CPU, se puede integrar en servicios backend ligeros o en herramientas de escritorio que ya usan ONNX Runtime, sin necesidad de GPU.
- Generacion de locuciones cortas en ingles y chino: frases y oraciones ordinarias consumieron entre el 22 % y el 84 % del limite de frames escalado al texto, con un tiempo de render medio de 2,0 s y maximo de 5,9 s en Mac, adecuado para avisos, notificaciones y microcontenido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ya que se trata de un modelo TTS y no de un modelo de lenguaje evaluado con esas metricas. Las mediciones aportadas por el integrador son las siguientes:

| Medicion | Entorno | Resultado |
|---|---|---|
| Memoria durante generacion de frames | iPhone 15 Pro | ~0,8 GB, estable |
| Lectura de libro con decodificador `decode_full` | iPhone 15 Pro | Proceso terminado por limite de memoria (3,45 GB) tras 30-85 s |
| Lectura de libro con decodificador `decode_step` | iPhone 15 Pro | 150 s (voz integrada) y 120 s (voz clonada), sin aviso de memoria |
| 90 renders de una palabra, tope de 30 s | Mac | 35 superaron 4,8 s de audio; el mas largo, 27,8 s |
| 90 renders con tope escalado al texto y reintento | Mac | Audio mas largo 4,9 s; 37 requirieron reintento; 15 cortados en el tope (~3 s); render medio 2,0 s, maximo 5,9 s |
| Oraciones ordinarias | Mac | Consumo del 22-84 % del tope de frames escalado al texto |
| Similitud de hablante (Resemblyzer) en clonacion | Mac | 0,84-0,93 (referencia entre hablantes distintos: 0,54-0,57) |
| Factor de tiempo real con voz clonada | Mac | ~0,3 |

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el caso medido (ejecucion en CPU); memoria de proceso de ~0,8 GB durante la generacion de frames en iPhone 15 Pro.
- GPU recomendadas: no disponible; el modelo esta disenado para ONNX Runtime en CPU y no se documentan requisitos de GPU.
- Cabe en dispositivos de consumo: si, segun las mediciones en iPhone 15 Pro; el decodificador de codec debe ser el de streaming para no superar el limite de memoria por proceso.
- Opciones de despliegue: ONNX Runtime (CPU); no se documentan vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput estimados: factor de tiempo real de ~0,3 con voz clonada en Mac; render medio de 2,0 s por locucion en Mac; lectura de libro de 120-150 s en iPhone 15 Pro con decodificador por streaming.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| MOSS-TTS-Nano-100M-ONNX (este) | ~0,1B | no disponible | Chino e ingles | Apache 2.0 | ONNX | TTS on-device, 10 voces, clonacion |
| MOSS-TTS-Nano (original) | ~0,1B | no disponible | Chino e ingles | Apache 2.0 | no disponible | Version upstream sin modificar; 18 voces |
| Alternativas de TTS on-device | no disponible | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de modelos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- Inputs cortos pueden descontrolarse: con una sola palabra el modelo a veces sigue generando en lugar de emitir la senal de fin. Se recomienda escalar el limite de frames con la longitud del texto y reintentar cuando se alcance el tope.
- El decodificador de codec de una sola pasada (`decode_full`) puede provocar el cierre del proceso por limite de memoria en iOS; debe usarse el decodificador por streaming (`decode_step`).
- La clonacion entre idiomas no es fiable: un texto en coreano leido con una voz clonada de referencia en ingles o frances produjo pronunciacion defectuosa.
- El espejo elimina ocho voces de las 18 originales (una de una figura publica real y siete de personajes de animacion), por lo que no reproduce exactamente el catalogo de voces upstream.
- El fichero `browser_poc_manifest.json` difiere del original (reescrito como JSON compacto), por lo que su hash no coincide con el de OpenMOSS.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion (en el sentido de fidelidad del texto leido) ni limitaciones de contexto o idioma mas alla de las indicadas.
- Licencia Apache 2.0 permite uso comercial, pero el espejo no esta afiliado ni respaldado por OpenMOSS; para el proyecto completo y versiones mas recientes debe acudirse al repositorio original.
- Las mediciones son ejecuciones unicas, no un benchmark sistematico, y pueden no ser representativas de otros dispositivos.

## Enlaces

- Repositorio del espejo: https://huggingface.co/PageEcho/MOSS-TTS-Nano-100M-ONNX
- Modelo original ONNX: https://huggingface.co/OpenMOSS-Team/MOSS-TTS-Nano-100M-ONNX
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-TTS-Nano
- Codec de audio: https://huggingface.co/PageEcho/MOSS-Audio-Tokenizer-Nano-ONNX
- GitHub del proyecto: https://github.com/OpenMOSS/MOSS-TTS-Nano
- Aplicacion PageEcho en App Store: https://apps.apple.com/app/id6755965837
- Web de PageEcho: https://page-echo.com
