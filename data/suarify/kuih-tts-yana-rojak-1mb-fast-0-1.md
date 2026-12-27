# Suarify/kuih-tts-yana-rojak-1mb-fast-0.1

## Resumen

Yana · Rojak · Kuih TTS 1MB Fast 0.1 es un modelo de sintesis de voz (text-to-speech) publicado por Suarify, pensado para generar audio a partir de texto en singlish, manglish, malayo, mandarin y texto mezclado. Se distribuye como un unico grafo ONNX de 987.449 bytes a 24 kHz en mono, con voz femenina ("Yana") y énfasis en un tamaño extremadamente reducido para despliegue en dispositivos con recursos limitados.

El modelo deriva de la version previa `Suarify/kuih-tts-yana-rojak-1mb-v0.1` y la version "Fast 0.1" no cambia el entrenamiento, sino la construccion del grafo: conserva los pesos del hablante, sustituye el banco armonico explicito por una suma en forma cerrada, precalcula la normalizacion de solapamiento y simplifica la interpolacion del limitador, con el objetivo de reducir coste de computo en inferencia.

Es relevante porque demuestra que es viable un TTS multilingue con codigo y pesos bajo Apache-2.0 (con excepciones marcadas por licencias de fuentes lexicas ascendentes) en menos de 1 MB de grafo, lo que abre la puerta a sintesis local en navegador, movil o microcontroladores, a cambio de aceptar controles de prosodia muy basicos (pitch, range, speed) y sin datos publicados de calidad perceptual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Grafo ONNX de sintesis de voz basado en banco armonico sustituido por suma en forma cerrada (arquitectura neuronal subyacente no detallada) |
| Parametros totales | no disponible (el grafo ocupa 987.449 bytes) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (es TTS, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (el grafo ONNX se distribuye en un unico formato "Fast") |
| Idiomas soportados | ingles (singlish y manglish), malayo, mandarin y texto mezclado |
| Licencia | Apache-2.0 (salvo licencias ascendentes indicadas: CC BY-SA 4.0 Wiktionary y lexicos hokkien, CC BY 4.0 fuentes cantonés) |
| Formato de pesos | ONNX (`kuih-tts-yana-rojak-1mb-fast-0.1.onnx`), salida WAV a 24 kHz mono |

## Arquitectura y entrenamiento

El modelo es una version optimizada en inferencia del grafo `kuih-tts-yana-rojak-1mb-v0.1`. Los cambios documentados son a nivel de estructura del grafo: los pesos del hablante se mantienen, el banco armonico explicito pasa a evaluarse como una suma en forma cerrada, se precalcula la normalizacion de solapamiento y se simplifica la interpolacion del limitador. El numero de version "Fast" es independiente de la version de entrenamiento, por lo que estos cambios no implican reentrenamiento.

La model card no reporta detalles sobre el numero de tokens, composicion del dataset, uso de RLHF/DPO ni innovaciones de atencion. Si se menciona que requiere assets adicionales de runtime y pronunciacion ("Runtime and pronunciation assets require additional storage") que no estan incluidos en el peso del grafo de ~1 MB, y que el parametro de habla incluye pitch en semitonos, range escalando el movimiento de pitch y speed acortando la lectura. El runtime Python declarado usa `requirements.txt` y el modelo de spaCy `en_core_web_sm` para el procesamiento de texto.

## Capacidades

- Sintesis de voz a partir de texto en singlish, manglish, malayo, mandarin y texto mezclado.
- Voz unica identificada como "Yana" (femenina), con control de pitch en semitonos, range y speed.
- Salida audio WAV a 24 kHz mono; el grafo es un unico archivo ONNX de 987.449 bytes.
- Ejecucion local sin token ni login; el repositorio incluye un script `synth.py` con interfaz CLI.
- Demo en navegador con streaming gestionado de forma separada por el autor (no detallado en la model card).
- Soporte de tool calling: no disponible (es un modelo TTS, no de lenguaje).
- Capacidades de agentes, multi-step reasoning, vision o audio input: no disponibles.
- Capacidad de "thinking mode" o etiquetas think: no disponible.

## Casos de uso

- Sintesis de voz en el navegador: al tratarse de un grafo ONNX de 987.449 bytes, se puede cargar y ejecutar del lado cliente con runtime JS/WASM, generando voz local sin enviar texto a un servidor.
- Aplicaciones moviles o embebidas con presupuesto de almacenamiento minimo: el peso ~1 MB permite incluirlo como asset en apps o firmware con espacio reducido, usando el control de speed y pitch para dar feedback hablado.
- Asistentes y notificaciones multilingues en el sudeste asiático: el modelo cubre malayo, mandarin y texto mezclado con singlish/manglish, util para mensajes de voz en apps de logística, transporte o banca local.
- Prototipos de demo TTS para evaluacion linguistica: el repositorio incluye `samples/preview.wav` y `samples/comparison.wav` junto a `validation.json` con transcripciones y hashes, util para pruebas reproducibles antes de adoptar un TTS de mayor calidad.
- Generacion de clones de prueba de audio para conjuntos de datos sinteticos: produce WAV 24 kHz mono con control de pitch y speed, util para aumentar datasets de audio en idiomas afectados por escasez de locutores (malayo, hokkien/cantonés via fuentes lexicas).
- Integracion en pipelines CI/CD de audio: al ser determinista y de ejecucion local, permite tests de regresion sobre la sintesis (longitud, nivel, silencios) en cada build sin dependencias en la nube.
- Accesibilidad en interfaces web: lectura de mensajes cortos con speed ajustable para usuarios con discapacidad visual, desplegando el ONNX en el cliente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor unicamente reporta una validacion tecnica de 60 sintesis comprobadas que producen salida finita, no silenciosa y por debajo de full scale, con longitudes coincidentes con la version compacta de origen. La propia model card aclara que estas comprobaciones no establecen precision de pronunciacion, equivalencia perceptual ni velocidad especifica por dispositivo.

## Requisitos de hardware

- El grafo ONNX ocupa 987.449 bytes; el modelo puede ejecutarse en CPU sin GPU dedicada en la mayoria de entornos de escritorio y moviles.
- VRAM estimada: no disponible de forma explicita; por el tamano del grafo (~1 MB) mas los estados de runtime, el consumo de memoria es muy reducido y cabe en CPU, GPU integrada y GPUs consumer (RTX 3060, RTX 4060, RTX 4090) sin cuantizacion adicional.
- GPU recomendadas: no disponible; no se requiere GPU para inferencia basica.
- Despliegue: ONNX Runtime (Python y, presumiblemente, navegador via ONNX Runtime Web, aunque no se documenta explicitamente). No se mencionan vLLM, llama.cpp, Ollama, TGI ni transformadores clasicos, ya que es un grafo ONNX de TTS y no un modelo de lenguaje.
- Latencia y throughput: no disponibles; el autor advierte que la velocidad depende del dispositivo y no la mide. El streamining solo se documenta en la demo de navegador.
- Requisitos adicionales: `requirements.txt` y `en_core_web_sm` de spaCy para el script Python; los assets de runtime y pronunciacion no estan incluidos en el .onnx.

## Comparativa con modelos similares

| Modelo | Tamaño | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|
| Yana · Rojak · Kuih TTS 1MB Fast 0.1 (Suarify) | Grafo ONNX 987.449 bytes | en (singlish, manglish), ms, zh y mezclas | Apache-2.0 (con excepciones ascendentes) | Hugging Face, ONNX |
| Suarify/kuih-tts-yana-rojak-1mb-v0.1 | Version previa "compact source" | mismos | Apache-2.0 | Hugging Face |
| Otros TTS ligeros del ecosistema ONNX | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de otros modelos comparables en la informacion proporcionada mas alla de la version previa del mismo autor, que se usa como referencia base en las validaciones. No se deben interpretar cifras de terceros; el unico dato objetivo es que la version Fast conserva los pesos del hablante y reemplaza componentes del grafo sin reentrenar.

## Limitaciones y advertencias

- La validacion reportada (60 comprobaciones) no garantiza precision de pronunciacion ni equivalencia perceptual con la version compacta de origen.
- No hay mediciones de latencia, throughput ni calidad MOS/MUSHRA en la informacion disponible.
- Un unico hablante (Yana), por lo que no soporta control de voz ni cambios de locutor; prosodia limitada a pitch, range y speed.
- El grafo de ~1 MB no incluye los assets de runtime y pronunciacion, que deben descargarse aparte; sin ellos el script `synth.py` no funciona.
- Licencia Apache-2.0 en los pesos y el runtime, pero con excepciones por licencias ascendentes: CC BY-SA 4.0 para Wiktionary y lexicos hokkien, y CC BY 4.0 para fuentes cantonés. Es obligatorio revisar `LICENSE` y `NOTICE` del repositorio GitHub antes de uso comercial.
- El modelo esta disenado para texto mezclado (singlish, manglish, malayo, mandarin); no hay evidencia de rendimiento en otros idiomas ni en texto puramente estandar en castellano.
- Repositorio reciente (creado el 24 de diciembre de 2026) con 0 descargas y 0 likes; no hay aun evaluacion independiente de la comunidad.
- Potenciales sesgos derivados de las fuentes lexicas ascendentes y del hablante unico, no cuantificados por el autor.
- La demo de navegador gestiona el streaming de forma separada y no se documenta en la model card; no debe asumirse streaming en el grafo ONNX por si solo.

## Enlaces

- Hugging Face: https://huggingface.co/Suarify/kuih-tts-yana-rojak-1mb-fast-0.1
- Version base: https://huggingface.co/Suarify/kuih-tts-yana-rojak-1mb-v0.1/tree/da7dee69b554ce8c8ce858bb26c1da5d50dcf7d4
- Repositorio GitHub del autor: https://github.com/suarify/kuih-tts
- Grafo ONNX del repositorio: `kuih-tts-yana-rojak-1mb-fast-0.1.onnx`
- Muestras de audio: `samples/preview.wav` y `samples/comparison.wav`
- Validacion: `validation.json`
