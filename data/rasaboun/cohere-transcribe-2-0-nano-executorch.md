# rasaboun/cohere-transcribe-2.0-nano-ExecuTorch

## Resumen

Cohere Transcribe 2.0 nano para ExecuTorch es una versión empaquetada y cuantizada del reconocedor de voz automático CohereLabs/cohere-transcribe-2.0-nano, preparada por el usuario rasaboun para ejecutarse en la CPU de un teléfono móvil mediante el runtime ExecuTorch de PyTorch. El artefacto principal es un único fichero `.pte` de 321,8 MB que sustituye al export completo de 1,84 GB, manteniendo una precisión prácticamente idéntica según las mediciones del autor. Está pensado para integrarse en la librería react-native-executorch a través de la tarea `createCohereTranscribeSpeechToText`, todavía no fusionada en el repositorio upstream.

El modelo resuelve el problema del reconocimiento de voz multilingüe en dispositivos sin conexión, con 14 idiomas soportados (árabe, chino, neerlandés, inglés, francés, alemán, griego, italiano, japonés, coreano, polaco, portugués, español y vietnamita). Además de la transcripción, incluye marcas de tiempo a nivel de palabra mediante un método de alineación forzada por etapas que reproduce paso a paso el procedimiento original de Cohere.

La relevancia actual radica en su tamaño reducido, su licencia Apache 2.0 y su ejecución en CPU móvil con un rendimiento declarado de unos 0,2 segundos para transcribir un comando de voz de 5 segundos en el simulador de iOS. No se dispone de información sobre la arquitectura interna del modelo base, el número de parámetros ni la longitud de contexto, por lo que esos datos se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de reconocimiento de voz; empaquetado con XNNPACK para ExecuTorch) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8da4w mixta (activaciones de 8 bits, pesos de 4 bits) con XNNPACK |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pte` (ExecuTorch), tokenizer.json, alignment_tokenizer.json |
| Tamano del artefacto | 321,8 MB (frente a 1,84 GB del export completo) |
| Runtime | ExecuTorch con backend XNNPACK |
| Entrada de audio | Float32Array, 16 kHz mono |
| Pipeline | automatic-speech-recognition |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base CohereLabs/cohere-transcribe-2.0-nano ni sobre los datos de entrenamiento, el número de tokens, la composición del corpus o si se aplicaron técnicas de RLHF o DPO. La model card del artefacto se centra en el proceso de exportación y empaquetado, no en el diseño del modelo original.

La innovación técnica destacable de esta versión es el pipeline de exportación a ExecuTorch con cuantización mixta 8da4w y backend XNNPACK, que reduce el tamaño a menos de una quinta parte del export completo. El autor incluye el script `export_cohere.py` que genera el fichero `.pte` y verifica su corrección. Para las marcas de tiempo, se implementa un procedimiento de alineación en tres etapas: primero se transcribe el audio, después una parte pequeña del modelo puntúa cada 80 ms de audio por grupo de letras para colocar aproximadamente cada palabra, y finalmente una tercera parte puntúa cada 10 ms los eventos de inicio y fin de palabra para ajustar cada marca al mejor punto cercano. Este método es un port paso a paso del procedimiento original de Cohere y, según el autor, produce los mismos tiempos que el código Python de Cohere dado el mismo output del modelo.

## Capacidades

- Transcripción de voz a texto en 14 idiomas con detección automática de idioma cuando no se especifica.
- Modo de transcripción `clean` que elimina muletillas y repeticiones, y modo `verbatim` (por defecto) que las conserva.
- Marcas de tiempo a nivel de palabra (inicio y fin en segundos) mediante `transcribeWithTimestamps`.
- Ejecución en CPU de dispositivos móviles sin conexión a red.
- Integración con detección de actividad de voz (VAD) FSMN para el reintento ante transcripciones vacías.
- Mecanismo de reintento "no speech": si el VAD detecta habla y la transcripción sale vacía, se vuelve a transcribir prohibiendo la respuesta vacía.
- Soporte en react-native-executorch mediante la tarea `createCohereTranscribeSpeechToText` (propuesta upstream, no fusionada).
- No se indica soporte de tool calling, agentes, visión ni audio más allá del reconocimiento de voz.

## Casos de uso

- Dictado por voz en aplicaciones móviles: el modelo transcribe audio de 16 kHz mono en la CPU del teléfono con un fichero de 322 MB, adecuado para apps de notas que necesitan funcionar sin conexión y sin enviar audio a servidores externos.
- Comandos de voz en asistentes integrados: con un tiempo declarado de unos 0,2 s para un comando de 5 segundos en el simulador de iOS, encaja en interfaces de manos libres donde la latencia percibida debe ser baja.
- Subtitulado con marcas de tiempo: la función `transcribeWithTimestamps` proporciona inicio y fin de cada palabra, útil para generar subtítulos sincronizados en vídeos cortos o transcripciones navegables.
- Aplicaciones multilingües de transcripción: los 14 idiomas cubiertos permiten desplegar una sola app para usuarios de árabe, chino, neerlandés, inglés, francés, alemán, griego, italiano, japonés, coreano, polaco, portugués, español y vietnamita sin cambiar de modelo.
- Procesamiento de audio con ruido o silencios: el pipeline VAD más reintento evita que el modelo invente texto en grabaciones silenciosas y recupera comandos cortos y silenciosos que de otro modo devolverían transcripción vacía.
- Investigación en reconocimiento de voz en el borde: el artefacto y el script de exportación permiten reproducir el empaquetado y evaluar el comportamiento de modelos ASR cuantizados en hardware móvil.
- Integración en apps React Native: la API de react-native-executorch permite descargar el modelo desde Hugging Face y crear la tarea de transcripción con pocas líneas de TypeScript.

## Benchmarks y rendimiento

Datos publicados por el autor sobre 2.321 grabaciones de comandos cortos y frases leídas, con el idioma indicado. Inglés, francés y alemán son tasas de error de palabra; coreano y japonés son tasas de error de carácter. Texto en minúsculas, sin puntuación y números escritos con letras antes de comparar.

| Tasa de error, menor es mejor | Ingles | Frances | Aleman | Coreano | Japones |
|---|---:|---:|---:|---:|---:|
| Este fichero (322 MB) | 11,1 | 6,3 | 8,4 | 5,6 | 4,2 |
| Export completo (1,84 GB) | 11,3 | 6,6 | 8,4 | 5,1 | 4,2 |

Sin el reintento "no speech", este fichero obtiene 11,1 / 7,8 / 9,8 / 10,8 / 4,2 en la misma tabla. Los otros nueve idiomas se comprobaron sobre los dos clips de test por idioma que Cohere incluye con el modelo: el export completo reproduce exactamente las transcripciones de Cohere en 13 de 14 idiomas (el francés difiere en un carácter), y este fichero difiere en un 0,4 % de caracteres en total, principalmente en chino (4,8 %, un nombre propio escrito de forma distinta) y japonés (1,6 %). Las marcas de tiempo no alteraron ninguna transcripción: en los 28 clips de test de Cohere, este fichero escribe exactamente el mismo texto que la versión anterior de 302 MB.

## Requisitos de hardware

- VRAM: no aplica; el modelo está diseñado para ejecutarse en CPU móvil con ExecuTorch y XNNPACK.
- Almacenamiento: 321,8 MB para el fichero `.pte`, más 1,8 MB del tokenizer y 1,6 MB del tokenizer de alineación.
- GPU recomendadas: no aplica; no se indica soporte de GPU. El backend es XNNPACK sobre CPU.
- Cabe en dispositivos móviles de gama media: el objetivo declarado es la CPU de un teléfono.
- Opciones de despliegue: ExecuTorch con la librería react-native-executorch (tarea `createCohereTranscribeSpeechToText`); no se indican opciones como vLLM, llama.cpp, Ollama o TGI porque el artefacto es específico de ExecuTorch.
- Latencia: aproximadamente 0,2 s para transcribir un comando de voz de 5 segundos en el simulador de iOS, según el autor.
- Throughput: no disponible.
- Detección de actividad de voz: se usa FSMN_VAD de react-native-executorch como componente auxiliar.

## Comparativa con modelos similares

| Modelo | Tamano | Idiomas | Licencia | Formato | Disponibilidad |
|---|---:|---|---|---|---|
| Este artefacto (Cohere Transcribe 2.0 nano ExecuTorch) | 321,8 MB | 14 | Apache 2.0 | `.pte` (ExecuTorch) | Hugging Face, 120 descargas |
| CohereLabs/cohere-transcribe-2.0-nano (export completo) | 1,84 GB | 14 | no disponible en la informacion | no disponible | Hugging Face (modelo base) |
| Version anterior de 302 MB (sin marcas de tiempo) | 302 MB | 14 | Apache 2.0 | `.pte` | Referenciada en la model card |

No se dispone de datos de benchmarks de otros modelos ASR comparables en la información proporcionada, por lo que no se puede establecer una comparación de rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- No se dispone de información sobre sesgos del modelo base ni sobre su comportamiento diferencial por acento, dialecto o género.
- Riesgo de alucinación ante silencio: si se prohíbe la respuesta vacía sin un detector de voz previo, el modelo inventa una frase en grabaciones silenciosas. El reintento solo debe aplicarse cuando el VAD ha detectado habla.
- Transcripciones vacías en comandos cortos y silenciosos: 53 de las 2.321 grabaciones de test devolvieron transcripción vacía con este fichero (42 con el export completo); Cohere advierte que en clips de menos de unos 4 segundos conviene pasar el idioma explícitamente.
- Precisión variable por idioma: el chino muestra la mayor divergencia respecto al export completo (4,8 % de caracteres), y el coreano empeora en tasa de error de carácter (5,6 frente a 5,1) por la cuantización.
- Cobertura de evaluación limitada: nueve de los catorce idiomas solo se comprobaron sobre dos clips de test por idioma, lo que no permite extraer conclusiones robustas de calidad.
- Dependencia de la librería: la tarea `createCohereTranscribeSpeechToText` está propuesta upstream pero no fusionada, por lo que la integración puede requerir una versión específica de react-native-executorch.
- Formato específico: el artefacto `.pte` no es reutilizable fuera de ExecuTorch; para otros runtimes hay que partir del modelo base.
- No se dispone de información sobre la licencia del modelo base más allá de la del artefacto (Apache 2.0), ni sobre posibles restricciones adicionales para uso comercial del modelo original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rasaboun/cohere-transcribe-2.0-nano-ExecuTorch
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- ExecuTorch (PyTorch): https://pytorch.org/executorch
- react-native-executorch: https://github.com/software-mansion/react-native-executorch
