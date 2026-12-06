# XformAI-india/IndicConformer-xrt

## Resumen

IndicConformer-xrt es una coleccion de paquetes de reconocimiento automatico del habla (ASR) derivados de los modelos IndicConformer de AI4Bharat, uno por idioma, convertidos al formato propietario `.xrt` que consume el runtime de XformAI. Cada paquete contiene el encoder y la salida CTC del modelo original, cuantizados a 8 bits por peso, lo que reduce cada fichero a 118 MB. El repositorio agrupa 22 variantes linguisticas (asames, bengali, braj, dogri, gujarati, hindi, kannada, konkani, cachemir, maithili, malayalam, manipuri, marathi, nepali, oriya, punyabi, sanscrito, santali, sindhi, tamil, telugu y urdu).

La relevancia de esta publicacion es practica: facilita el despliegue de ASR para lenguas indias en entornos con recursos limitados, ya que el formato cuantizado a 8 bits y el empaquetado por idioma permiten cargar solo el reconocedor necesario en lugar de un modelo multilingue completo. El autor declara haber validado los paquetes en escritorio comparandolos con una implementacion de referencia, pero no se han publicado mediciones en dispositivos moviles ni resultados de benchmarks formales.

Se trata de una redistribucion de pesos ajenos, no de un modelo entrenado por XformAI. La model card indica explicitamente que los pesos son de los autores originales y que debe acreditarseles, y la licencia declarada en el repositorio es MIT. No se especifican parametros totales, longitud de contexto ni composicion del dataset en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (encoder) con cabecera CTC, derivado de IndicConformer de AI4Bharat |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits por peso (q8) |
| Idiomas soportados | 22 lenguas indias: asames, bengali, braj, dogri, gujarati, hindi, kannada, konkani, cachemir, maithili, malayalam, manipuri, marathi, nepali, oriya, punyabi, sanscrito, santali, sindhi, tamil, telugu y urdu |
| Licencia | MIT (repositorio); pesos originales bajo la licencia de AI4Bharat |
| Formato de pesos | `.xrt` (formato propietario del runtime XformAI), 118 MB por fichero |

## Arquitectura y entrenamiento

Los paquetes derivan de los modelos `ai4bharat/indicconformer_stt_<lang>_hybrid_ctc_rnnt_large`, que combinan un encoder Conformer con decodificacion hibrida CTC y RNN-T. Esta redistribucion conserva unicamente el encoder y la salida CTC de cada modelo original, descartando la rama RNN-T, y cuantiza los pesos a 8 bits. El resultado es un reconocedor mas ligero y de menor complejidad de decodificacion, adecuado para inferencia en el runtime XformAI.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si los modelos originales emplearon tecnicas de aumento de datos o ajuste fino especifico. Toda la innovacion tecnica de esta publicacion se limita al proceso de conversion y cuantizacion, no al entrenamiento. El autor no documenta el procedimiento de calibracion de la cuantizacion ni las perdidas de precision asociadas.

## Capacidades

- Reconocimiento automatico del habla (voz a texto) para 22 lenguas indias, con un paquete independiente por idioma.
- Decodificacion CTC, que permite alineamientos temporales y salidas por fotograma.
- Ejecucion en el runtime XformAI mediante ficheros `.xrt` de 118 MB por idioma.
- No incluye la rama RNN-T de los modelos originales, por lo que no ofrece decodificacion conjunta CTC/RNN-T.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision ni audio mas alla del ASR.
- No se especifica soporte de puntuacion, normalizacion de texto ni deteccion de idioma automatica.

## Casos de uso

- Transcripcion de audio en hindi para servicios de subtitulado: se carga `indicconformer-hi-q8.xrt` y se procesa el audio con el runtime XformAI, aprovechando el tamano reducido del paquete para servidores modestos.
- Dictado por voz en tamil en aplicaciones de escritorio: el paquete de 118 MB cabe en memoria sin desplazar otros procesos y permite transcripcion local sin conexion.
- Procesamiento de llamadas de atencion al cliente en bengali: el reconocedor CTC puede alimentar un pipeline posterior de analisis de texto, al ser un componente ligero y especializado.
- Archivado y busqueda de grabaciones en telugu: la transcripcion por lotes con el paquete especifico de idioma permite indexar audio historico sin depender de un modelo multilingue pesado.
- Investigacion linguistica en lenguas de bajos recursos como santali o manipuri: los paquetes permiten obtener transcripciones de referencia con un coste computacional bajo.
- Prototipado de asistentes de voz en marathi o gujarati: el formato `.xrt` simplifica la integracion en el runtime XformAI y reduce el tiempo de puesta en marcha.
- Evaluacion comparativa de ASR para lenguas indias: al conservar solo la rama CTC, sirve para medir el rendimiento de la decodificacion CTC frente a la hibrida de los modelos originales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente menciona una comprobacion en escritorio comparando con una implementacion de referencia y una prueba manual de habla y transcripcion, sin cifras de WER, latencia ni throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; cada paquete ocupa 118 MB en disco y, al estar cuantizado a 8 bits, su huella en memoria es del orden de centenares de MB, aunque no se documenta la memoria de activaciones.
- GPU recomendadas: no disponibles; el autor no especifica requisitos de GPU ni de CPU.
- Compatibilidad con GPU de consumo: probable por el tamano reducido de los pesos, pero no confirmada en la informacion disponible.
- Opciones de despliegue: exclusivamente el runtime XformAI (formato `.xrt`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que ademas no aplican a este tipo de modelo ASR.
- Latencia y throughput: no disponibles. La model card indica que no se ha medido en telefono.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| IndicConformer-xrt (esta publicacion) | no disponible | no disponible | 22 lenguas indias | MIT (repositorio) | `.xrt` q8 |
| AI4Bharat IndicConformer (original) | no disponible | no disponible | lenguas indias | licencia de AI4Bharat | pesos originales (encoder + CTC + RNN-T) |
| Whisper (OpenAI) | variable por variante | 30 s de audio | multilingue amplio | MIT | safetensors, GGUF, etc. |

La comparacion con Whisper es orientativa: este ultimo cubre un conjunto de idiomas mucho mayor y dispone de ecosistema de despliegue amplio, mientras que IndicConformer-xrt esta especializado en lenguas indias y limitado al runtime XformAI. No se dispone de datos de rendimiento comparables entre ambos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo se distribuyen encoder y salida CTC; se pierde la rama RNN-T de los modelos originales, lo que puede degradar la calidad frente a la decodificacion hibrida.
- La cuantizacion a 8 bits puede introducir perdidas de precision no cuantificadas en la model card.
- El formato `.xrt` es propietario del runtime XformAI; no es portable a otros motores de inferencia sin conversion.
- No se han publicado mediciones en movil ni benchmarks de WER, latencia o throughput.
- No se documentan sesgos, riesgo de alucinacion ni comportamiento en audio ruidoso o con acentos no representados.
- Los pesos son de AI4Bharat; debe verificarse la licencia original de cada modelo `indicconformer_stt_<lang>_hybrid_ctc_rnnt_large` antes de uso comercial, ya que la licencia MIT declarada en el repositorio puede no cubrir los pesos subyacentes.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; no hay evidencia de uso en produccion.
- No se especifica el soporte de puntuacion, mayusculas ni normalizacion, lo que puede requerir postprocesado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/XformAI-india/IndicConformer-xrt
- Modelos originales de AI4Bharat: https://huggingface.co/ai4bharat/indicconformer_stt_hi_hybrid_ctc_rnnt_large (patron `ai4bharat/indicconformer_stt_<lang>_hybrid_ctc_rnnt_large`)
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales asociados a esta publicacion.
