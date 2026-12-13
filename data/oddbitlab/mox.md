# OddBitLab/mox

## Resumen

Mox es un modelo de reconocimiento automatico del habla (ASR) bilingue ingles-frances desarrollado por OddBitLab, un laboratorio independiente. Se trata de un ajuste fino del modelo Cohere Transcribe 2.0 Nano de Cohere Labs, empaquetado en formato GGUF para su ejecucion en dispositivos moviles mediante el motor transcribe.cpp. Su proposito principal es ofrecer transcripcion de voz completamente offline en un telefono, sin necesidad de seleccionar idioma de antemano.

El modelo cuenta con 442.570.256 parametros (aproximadamente 443 millones) y se distribuye en una unica cuantizacion q4_0 de 253 MB, lo que lo hace adecuado para entornos con recursos muy limitados. La deteccion de idioma es automatica entre ingles y frances, lo que simplifica la integracion en aplicaciones de usuario final.

Su relevancia actual radica en la creciente demanda de procesamiento de voz en el propio dispositivo por motivos de privacidad, latencia y coste de infraestructura. Mox se posiciona como una alternativa ligera y de licencia permisiva (Apache 2.0) para aplicaciones moviles que necesitan transcripcion multilingue sin conexion. El modelo es el motor que utiliza la aplicacion Hox del mismo laboratorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cohere Transcribe (arquitectura ASR, detalles no disponibles) |
| Parametros totales | 442.570.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q4_0 (GGUF) |
| Idiomas soportados | ingles, frances |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (motor transcribe.cpp); safetensors en el modelo base |

## Arquitectura y entrenamiento

Mox hereda la arquitectura del modelo Cohere Transcribe 2.0 Nano de Cohere Labs, orientada especificamente a reconocimiento automatico del habla. No se dispone de detalles tecnicos publicos sobre la composicion interna de la arquitectura (tipo de encoder/decoder, mecanismos de atencion o estrategia de tokenizacion acustica) en la informacion proporcionada.

El ajuste fino realizado por OddBitLab utilizo un conjunto de datos compuesto por Common Voice, VoxPopuli, Granary, Multilingual LibriSpeech, YODAS y People's Speech. Estos corpus cubren una mezcla de habla leida, espontanea y de dominio publico en multiples acentos y condiciones acusticas, lo que contribuye a la robustez del modelo. No se especifica el numero de horas de audio ni el volumen total de tokens de entrenamiento, ni si se aplicaron tecnicas de RLHF o DPO. La innovacion principal del proyecto es el empaquetado en GGUF para el motor transcribe.cpp, que permite inferencia local en telefonos sin dependencia de frameworks de deep learning pesados.

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a texto) en ingles y frances.
- Deteccion automatica de idioma: no requiere que el usuario seleccione el idioma de entrada.
- Ejecucion completamente offline en dispositivos moviles, sin conexion a red.
- Optimizado para el motor transcribe.cpp con cuantizacion q4_0 de bajo peso (253 MB).
- No se ha documentado soporte de tool calling, function calling, agentes ni razonamiento multi-paso, al tratarse de un modelo ASR y no de un modelo de lenguaje generativo.
- Capacidades multilingues limitadas a los dos idiomas indicados (en, fr).
- No se han documentado capacidades de vision, audio generativo ni modo de razonamiento extendido.

## Casos de uso

- Transcripcion de notas de voz en aplicaciones moviles: el modelo puede convertir grabaciones de audio en texto directamente en el telefono, sin enviar datos a la nube, gracias a su tamano reducido (253 MB) y ejecucion offline.
- Subtitulado automatico de reuniones o entrevistas bilingues: la deteccion automatica de idioma permite transcribir conversaciones que alternan entre ingles y frances sin configuracion manual.
- Asistentes de voz para personas con discapacidad auditiva: la transcripcion en tiempo real en el dispositivo facilita la lectura de conversaciones presenciales sin depender de conectividad.
- Dictado por voz en entornos con conectividad limitada o nula: aplicaciones de campo, zonas rurales o vuelos donde la transcripcion en la nube no es viable.
- Procesamiento de audio con requisitos estrictos de privacidad: sectores como salud o legal pueden transcribir audio sensible sin que salga del dispositivo, cumpliendo con normativas de proteccion de datos.
- Indexacion y busqueda de archivos de audio personales: transcripcion local de bibliotecas de podcasts o grabaciones para habilitar busqueda por texto sin coste de API.
- Integracion en aplicaciones de terceros via transcribe.cpp: desarrolladores que necesiten un motor ASR ligero y de licencia Apache 2.0 pueden embeberlo en sus propias apps moviles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el archivo GGUF q4_0 ocupa 253 MB, por lo que la huella de memoria es muy reducida (del orden de cientos de MB incluyendo overhead del motor).
- GPU recomendadas: no aplica para el caso de uso principal (telefono). En escritorio, cualquier GPU consumer moderna puede ejecutarlo; no se especifican modelos concretos.
- Cabe en GPU consumer: si, practicamente cualquier GPU consumer puede alojar un modelo de este tamano; tambien esta disenado para CPU en moviles.
- Opciones de despliegue: motor transcribe.cpp (unico documentado). No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI, dado que es un modelo ASR y no un LLM.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| Mox (OddBitLab) | 442,6 M | en, fr | GGUF (transcribe.cpp) | Apache 2.0 | ASR on-device |
| Cohere Transcribe 2.0 Nano (modelo base) | 442,6 M | no disponible | safetensors | Apache 2.0 | ASR |
| Whisper small (OpenAI) | 244 M | multilingue (99 idiomas) | varios | MIT | ASR |
| Whisper base (OpenAI) | 74 M | multilingue (99 idiomas) | varios | MIT | ASR |

La comparacion con Whisper se ofrece como referencia de categoria (ASR de menos de 500 M de parametros), aunque no se dispone de datos de rendimiento comparativos para Mox. El modelo base Cohere Transcribe 2.0 Nano comparte arquitectura y parametros con Mox, pero Mox anade el ajuste fino y el empaquetado GGUF para movil.

## Limitaciones y advertencias

- Solo soporta dos idiomas (ingles y frances); no transcribe otros idiomas.
- No se han publicado metricas de precision (WER) ni evaluaciones independientes, por lo que el rendimiento real en produccion es desconocido.
- Al ser un ajuste fino de un modelo nano, es probable que tenga menor robustez ante ruido, acentos marcados o audio de baja calidad que modelos ASR de mayor tamano, aunque esto no se ha documentado.
- Riesgo de errores de transcripcion y alucinaciones de texto en segmentos de audio ambiguos o silenciosos (comportamiento comun en modelos ASR).
- Sesgos potenciales derivados de los corpus de entrenamiento (Common Voice, VoxPopuli, etc.), que pueden infrarrepresentar determinados acentos o variedades dialectales.
- La licencia Apache 2.0 permite uso comercial, pero el autor declara que Cohere no respalda el proyecto; conviene revisar los archivos LICENSE y NOTICE del repositorio.
- El modelo se distribuye "tal cual", sin garantia alguna.
- Solo se ofrece una cuantizacion (q4_0); no hay variantes de mayor precision para entornos con mas recursos.
- Depende del motor transcribe.cpp, lo que limita las opciones de despliegue frente a formatos mas estandarizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OddBitLab/mox
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Sitio del autor (Hox): https://oddbitlab.com
- Contacto: hello@oddbitlab.com
