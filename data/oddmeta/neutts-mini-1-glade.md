# oddmeta/neutts-mini-1-glade

## Resumen

NeuTTS Mini 1 for Glade es una conversion cuantizada y optimizada para Apple Silicon del modelo de sintesis de voz NeuTTS Mini 1 de Neuphonic. Se distribuye como un paquete listo para usar dentro de Glade, una herramienta de inferencia local que aprovecha Metal y las nuevas APIs Core AI en macOS. El modelo genera audio mono a 24 kHz a partir de texto plano y anade clonacion de voz mediante audio de referencia con su transcripcion correspondiente.

La relevancia de esta ficha radica en que no se trata de un modelo nuevo entrenado desde cero, sino de un artefacto de despliegue: los pesos originales en Q8_0 se han reorganizado en grafos Core AI en FP16 junto con tablas auxiliares en FP32, sin entrenamiento adicional. El paquete completo ocupa 318,9 MB (209,6 MB para el modelo compartido y las voces en ingles) e incluye 22 voces predefinidas en nueve idiomas, ademas de un diccionario japones opcional.

El modelo esta pensado para sintesis de voz en local sobre hardware Apple, con soporte de sintesis completa y en streaming, eventos de temporizacion por palabra a resolucion de 20 ms y reutilizacion de prompts codificados para clonacion de voz. Su licencia, NeuTTS Open License v1.1, impone restricciones especificas de uso comercial detalladas en la seccion 5 del texto de licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el paquete describe grafos Core AI: procesamiento de prompt, decodificador CPU, flow matching, sintesis de onda y codificacion de referencia; no se detalla la arquitectura subyacente del modelo base) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la entrada es texto para sintetizar; no se especifica limite de caracteres o tokens) |
| Tipos de cuantizacion | Q8_0 en el checkpoint fuente; el decodificador Metal conserva codigos y escalas cuantizados; los grafos Core AI usan FP16; tablas auxiliares y voces en FP32 |
| Idiomas soportados | en, fr, de, es, pt, it, zh, ja, ko |
| Licencia | neutts-open-license-1.1 (restricciones de uso comercial en la seccion 5) |
| Formato de pesos | Grafos Core AI (FP16), decodificador Metal con proyecciones Q8_0, tablas en FP32; tamano de repo 0,3 GB |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base NeuTTS Mini 1 (tipo de red, numero de capas, dimensiones o mecanismo de atencion). Lo que si se detalla es la organizacion del artefacto convertido para Glade: cinco grafos Core AI en FP16 que cubren el procesamiento del prompt, el decodificador en CPU, el flow matching, la sintesis de waveform y la codificacion de referencia; un decodificador Metal que mantiene los codigos y escalas de proyeccion cuantizados en Q8_0; y tablas auxiliares junto con las voces predefinidas en FP32.

La conversion parte del checkpoint fuente de Neuphonic (commit 0d00c58515ae2063ef41a9781a64005a0bab6ed0), que proporciona los tres ficheros de pesos Q8_0, y no implica entrenamiento adicional. Glade implementa en Swift la normalizacion de texto, la tokenizacion y el muestreo; el autor advierte de que las pronunciaciones, la expansion de numeros y la division de texto pueden diferir del frontend original. Los ajustes de muestreo del checkpoint y los hashes de los ficheros fuente se documentan en metadata.json, y languages.json describe las descargas compartidas y opcionales.

## Capacidades

- Sintesis de voz a partir de texto con salida de audio mono a 24 kHz.
- Sintesis completa y sintesis en streaming, con entrega incremental de muestras PCM.
- 22 voces predefinidas repartidas en nueve idiomas: ingles (amelia, oscar), frances (camille, chloe, louis), aleman (jonas, lena, felix), espanol (lucia, carmen, diego), portugues (rafael, beatriz), italiano (giulia, marco), chino mandarin (wei, mei, hao), japones (haruka, kenji) y coreano (minji, junho).
- Clonacion de voz mediante condicionamiento por referencia: se aportan entre uno y ocho segundos de voz clara junto con su transcripcion.
- Reutilizacion del prompt codificado entre peticiones para evitar recodificar la referencia en cada llamada.
- Eventos de temporizacion por palabra con resolucion de 20 ms; estos eventos se refieren a unidades habladas normalizadas, que pueden no coincidir con la ortografia ni con el recuento de palabras del texto fuente.
- Soporte multilingue en nueve idiomas; solo el japones requiere un diccionario adicional.
- Procesamiento por lotes offline con seleccion automatica del tamano de lote.

## Casos de uso

- Lectura de articulos y documentos en local: el modelo convierte texto plano en audio a 24 kHz con una velocidad de 9.792 palabras por minuto en modo completo sobre un M5 Max, lo que permite narrar documentos largos en segundos sin enviar contenido a servicios en la nube.
- Asistentes de voz integrados en aplicaciones macOS: el streaming entrega las primeras muestras PCM con una mediana de 19,65 ms, adecuado para interfaces conversacionales donde la latencia percibida es critica.
- Clonacion de voz para accesibilidad: con una muestra de uno a ocho segundos de voz autorizada y su transcripcion, se puede generar una voz personalizada para leer contenido a usuarios con dificultades visuales o del habla.
- Generacion de audiolibros y contenido editorial multilingue: las 22 voces cubren nueve idiomas, lo que permite producir versiones en espanol (lucia, carmen, diego), frances, aleman, italiano, portugues, chino, japones y coreano desde un mismo pipeline.
- Sincronizacion de subtitulos y doblaje: los eventos de temporizacion por palabra a 20 ms permiten alinear subtitulos o animaciones con el audio generado, aunque hay que tener en cuenta que las unidades habladas normalizadas pueden diferir del texto escrito.
- Procesamiento por lotes de notificaciones o avisos: con lotes de cuatro peticiones identicas se alcanza un RTFx de 107,61 (17.673 palabras por minuto), util para generar avisos de voz en masa o pre-renderizar mensajes recurrentes.
- Prototipado de agentes de voz sin conexion: al ejecutarse integramente en Apple Silicon con Metal, sirve para desarrollar y probar flujos de voz en entornos sin acceso a red o con requisitos de privacidad estrictos.

## Benchmarks y rendimiento

El autor publica mediciones de rendimiento de GladeCLI en un MacBook Pro con M5 Max, 64 GB de memoria y macOS 27.3, usando el texto de ejemplo en ingles con la voz Amelia y semilla 42, que genero 5,48 segundos de audio. Las cifras son medianas de cinco ejecuciones de una peticion o tres de cuatro peticiones, tras un calentamiento, y excluyen la preparacion del modelo, la escritura en disco y las esperas de reproduccion.

| Carga de trabajo | Modo | Tamano de lote | RTFx | WPM |
|---|---|---:|---:|---:|
| Una peticion | Completo | 1 | 59,62 | 9.792 |
| Una peticion | Streaming | 1 | 57,55 | 9.451 |
| Cuatro copias de la misma peticion | Completo | 1 | 59,69 | 9.804 |
| Cuatro copias de la misma peticion | Completo | 2 | 86,74 | 14.246 |
| Cuatro copias de la misma peticion | Completo | 4 | 107,61 | 17.673 |

La latencia hasta la primera muestra PCM en streaming fue de 19,65 ms de mediana. No se han publicado resultados de benchmarks de calidad de sintesis (MOS, WER, similitud de voz) en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: el paquete completo ocupa 318,9 MB en disco (209,6 MB para el modelo compartido y las voces en ingles); el consumo en memoria durante la inferencia no se detalla, pero al tratarse de un modelo de este tamano cabe holgadamente en cualquier Mac con Apple Silicon.
- GPU recomendadas: el rendimiento publicado corresponde a un M5 Max con 64 GB de memoria; el modelo usa Metal y grafos Core AI, por lo que requiere Apple Silicon y macOS con soporte de Core AI (la medicion se hizo en macOS 27.3).
- Compatibilidad con GPU de consumo: si, en equipos Apple Silicon; no se menciona soporte para GPU NVIDIA, AMD o CPU x86.
- Opciones de despliegue: GladeCLI (comandos `glade models download` y `glade tts`), con sintesis completa o streaming; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: primera muestra PCM en 19,65 ms de mediana en streaming; RTFx de 59,62 en una peticion completa y hasta 107,61 con lote de cuatro, segun la tabla anterior.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| oddmeta/neutts-mini-1-glade (esta ficha) | no disponible | no disponible | RTFx 59,62 (lote 1) a 107,61 (lote 4) en M5 Max | neutts-open-license-1.1 | Hugging Face, uso via Glade en Apple Silicon |
| neuphonic/neutts-mini-1 (modelo base) | no disponible | no disponible | no disponible | neutts-open-license-1.1 | Hugging Face, checkpoint Q8_0 |
| Otras alternativas TTS open source | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion disponible solo permite comparar el artefacto convertido con su modelo base Neuphonic; no se aportan datos de otros sistemas TTS para una comparativa cuantitativa.

## Limitaciones y advertencias

- La licencia NeuTTS Open License v1.1 restringe el uso comercial; es obligatorio revisar la seccion 5 antes de desplegar en produccion.
- El artefacto esta ligado a Apple Silicon, Metal y Core AI; no hay soporte documentado para otras plataformas de hardware.
- Las pronunciaciones, la expansion de numeros y la division de texto pueden diferir del frontend original de Neuphonic, lo que puede afectar a la fidelidad de la sintesis respecto al modelo base.
- Los eventos de temporizacion se refieren a unidades habladas normalizadas y pueden no coincidir con la ortografia ni el recuento de palabras del texto fuente; no son adecuados para alineacion exacta a nivel de caracter.
- La clonacion de voz exige grabaciones de las que se tenga permiso de uso; el autor lo advierte explicitamente y no se incluye verificacion tecnica de consentimiento.
- No se han publicado metricas de calidad de sintesis (naturalidad, inteligibilidad, similitud de voz) ni evaluaciones de sesgo por idioma o acento.
- El modelo tiene 0 descargas y 1 like en el momento de la consulta y fue creado el 25 de diciembre de 2026; es un artefacto reciente con validacion comunitaria practicamente nula.
- El japones requiere descargar un diccionario adicional con su propia licencia (japanese/COPYING), lo que anade una dependencia legal y de tamano.
- No se dispone de informacion sobre el comportamiento en textos muy largos ni sobre limites de entrada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oddmeta/neutts-mini-1-glade
- Modelo base: https://huggingface.co/neuphonic/neutts-mini-1
- Checkpoint fuente (commit): https://huggingface.co/neuphonic/neutts-mini-1/tree/0d00c58515ae2063ef41a9781a64005a0bab6ed0
- Voces originales de Neuphonic (repositorio): https://github.com/neuphonic/neutts/tree/4041ce56190932e061ba9103e3175ddc9f29e868/neutts/voices
- Ficheros del repositorio Glade: LICENSE, NOTICE, THIRD_PARTY_NOTICES.md, VOICES.md, metadata.json, languages.json, japanese/COPYING (referenciados en la model card; no se proporcionan URL directas)
