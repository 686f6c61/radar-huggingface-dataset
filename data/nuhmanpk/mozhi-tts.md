# nuhmanpk/mozhi-tts

## Resumen
Mozhi-TTS es un paquete de Python y linea de comandos para sintesis de voz (text-to-speech) en malabar, desarrollado por el usuario nuhmanpk. El repositorio `nuhmanpk/mozhi-tts` actua como punto de entrada de la version v4 del modelo Mozhi-TTS (cuyos pesos base residen en `nuhmanpk/mozhi-tts-v1`), ofreciendo nueve voces, sintesis desde texto en escritura malabar o desde *Manglish* (malabar escrito con letras latinas), lectura de numeros, fechas e importes en palabras y etiquetas en linea de estilo emotivo y pausas.

El punto diferencial es que funciona en CPU: segun la model card, alcanza 7.2x tiempo real en un portatil con Apple M3 usando 4 hilos y genera el primer audio a los 0.57 s, sin necesidad de GPU ni clave de API. El paquete pesa entre 196 y 365 MB segun el backend y opera offline tras la descarga. Los resultados publicados en la model card reportan un 2.22 % de errores de caracter en el banco de 100 frases del proyecto (grabaciones humanas: 2.89 %).

Su relevancia radica en que cubre una lengua con poca cobertura comercial (malabar) con un modelo pequeno, licencia permisiva y despliegue trivial en entornos sin acelerador, lo que lo hace util para integraciones locales y prototipos rapidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (si es red neuronal de sintesis de voz, la model card no detalla el tipo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | malabar (codigo `ml`); acepta entrada en escritura malabar y en Manglish (malabar transliterado a alfabeto latino) |
| Licencia | MIT segun los metadatos del repo; la model card cita CC BY-SA 4.0 para el modelo (v1) y MIT para el paquete |
| Formato de pesos | no disponible (el repo ocupa 0.3 GB; la carga se realiza mediante la libreria `mozhi-tts`) |

## Arquitectura y entrenamiento
La informacion proporcionada no describe la arquitectura interna del sintetizador ni el procedimiento de entrenamiento (numero de horas de audio, composicion del dataset, orador o speakers, uso de RLHF/DPO o tecnicas de difusion). La model card unicamente indica que el modelo deriva por *fine-tuning* de `nuhmanpk/mozhi-tts-v1` y que la version v4 mejora a la v3.5 en trabalenguas, palabras largas y frases cortas, manteniendose a la par en frases no vistas (2.32 % frente a 2.30 % de errores de caracter).

Entre las innovaciones descritas a nivel de interfaz destacan: transliteracion automatica de Manglish a escritura malabar (`tts.transliterate`), expansion de numeros, moneda (₹), fechas y horas a palabras en malabar, control de estilo (`narration`, `news`, `conversational`) y etiquetas en linea como `[happy]`, `[sad]`, `[long pause]` o `[narration]`. Tambien se documenta la division automatica de parrafos largos en frase.

## Capacidades
- Sintesis de voz en malabar con nueve voces distintas (por ejemplo Thara, Nila, Arjun, Kannan, Sooraj).
- Entrada en escritura malabar o en Manglish; el paquete expone una funcion de transliteracion para inspeccionar el texto que se pronuncia.
- Lectura automatica de numeros, importes monetarios, fechas y horas como palabras en malabar.
- Control prosodico mediante etiquetas en linea: emociones (`[happy]`, `[very happy]`, `[sad]`, `[angry]`, `[fearful]`, `[surprised]`), estilos (`[narration]`, `[news]`, `[conversational]`) y pausas (`[pause]`, `[long pause]`).
- Control de velocidad mediante parametros (`speed=0.9`, `pace="fast"`).
- Procesado automatico de parrafos largos, dividiendolos en frases y respetando saltos de linea y lineas en blanco como pausas.
- Ejecucion en CPU sin GPU, con funcionamiento offline tras la descarga inicial.
- Interfaz dual: API de Python (`mozhi_tts.load()`, `tts(...)`, `mozhi_tts.save(...)`) y CLI (`mozhi-tts`).
- No se documentan capacidades de vision, audio de entrada, tool calling ni razonamiento multietapa.

## Casos de uso
- Narracion de contenidos editoriales y audiocuentos: el modelo admite estilos y etiquetas emocionales (`[narration]`, `[happy]`, `[fearful]`) por lo que permite generar audio de relatos de forma local sin coste por caracter.
- Locucion de noticias y boletines: la combinacion de dos voces alternas (Thara y Arjun en los ejemplos) con el estilo `[news]` permite producir boletines breves con varios locutores.
- Anuncios de transporte y megafonia: la lectura fiable de horas, importes y numeros en malabar (`₹2,450`, `9:30`) encaja con mensajes de estaciones, aeropuertos y plataformas.
- Integracion en asistentes conversacionales en malabar: la ventada de 0.57 s hasta el primer audio y la velocidad de 7.2x tiempo real en CPU facilitan respuestas habladas en tiempo casi interactivo en dispositivos sin GPU.
- Accesibilidad y lectura de texto en pantalla: el soporte de parrafos largos con division automatica de frases permite convertir documentos extensos en audio sin preprocesado manual.
- Automatizacion de guiones y voces en off para produccion audiovisual: la CLI y la API permiten generar lotes de clips WAV desde ficheros de texto (`mozhi-tts "$(cat story.txt)"`).
- Prototipado de productos en malabar con Manglish: un desarrollador puede introducir texto en alfabeto latino y delegar la transliteracion al paquete, util para aplicaciones rapidas en entornos sin equipos de linguistica.

## Benchmarks y rendimiento
La model card reporta los siguientes datos de la evaluacion del modelo, aunque no se detalla el protocolo de medida:

| Metrica | Mozhi-TTS v4 | Referencia |
|---|---|---|
| Error de caracter en frases ordinarias no vistas | 2.32 % | v3.5: 2.30 % |
| Error de caracter en banco de 100 frases de Mozhi | 2.22 % | Grabaciones humanas: 2.89 % |
| Velocidad en CPU (Apple M3, 4 hilos) | 7.2x tiempo real | - |
| Tiempo hasta el primer audio | 0.57 s | - |
| Tamano de descarga | 196-365 MB segun backend | - |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware
- VRAM: no aplica para el modo CPU documentado; la model card no menciona requisitos de GPU ni VRAM.
- GPU: el modelo esta orientado a CPU; no se especifican GPU recomendadas.
- Compatibilidad con GPU de consumo: el fabricante afirma que no es necesaria GPU; ejecuta en un portatil Apple M3 con 4 hilos.
- Tamanio en disco: entre 196 y 365 MB de descarga segun backend; el repositorio ocupa 0.3 GB.
- Opciones de despliegue: paquete `mozhi-tts` (instalable via script `install.sh`), API de Python y CLI; existe una demo en Hugging Face Spaces (`nuhmanpk/mozhi-tts-web`) que ejecuta el modelo en el dispositivo del usuario.
- Latencia y throughput: primer audio a los 0.57 s y velocidad de 7.2x tiempo real en CPU Apple M3 con 4 hilos; no se han publicado cifras para otras plataformas.

## Comparativa con modelos similares
No se dispone de datos de modelos comparables en la informacion proporcionada. La model card unicamente contrasta con versiones anteriores del propio modelo (Mozhi-TTS v3.5 y v1), sin ofrecer comparativas frente a otros sistemas de sintesis de voz en malabar, comerciales o abiertos.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mozhi-TTS v4 (`nuhmanpk/mozhi-tts`) | no disponible | no disponible | 2.22 % CER en banco de 100 frases; 7.2x tiempo real en CPU | MIT (paquete) / CC BY-SA 4.0 (modelo v1 segun model card) | Hugging Face |
| Alternativas de TTS en malabar | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Cobertura linguistica limitada al malabar: la model card declara unicamente el codigo `ml`. No se garantiza un rendimiento adecuado en otras lenguas indias ni en ingles.
- Riesgo de pronuciacion incorrecta en textos no vistos; el propio fabricante reporta entre el 2.22 % y el 2.32 % de error de caracter en bancos de prueba, lo que puede degradar audiblemente nombres propios, siglas o terminologia tecnica.
- El formato de entrada condiciona la calidad: la guia recomienda una idea por frase con puntuacion final, lineas en blanco para pausas de parrafo y evitar puntuacion decorativa; el incumplimiento puede producir prosodia imprecisa.
- Las etiquetas emocionales y de estilo estan documentadas como experimentales (`[happy]`, `[narration]`), sin validacion objetiva por etiqueta.
- Transparencia de licencia: los metadatos del repositorio indican MIT, mientras que la model card del modelo base (v1) declara CC BY-SA 4.0. Conviene verificar cual se aplica a los pesos y que obligaciones conlleva antes de usarlo en produccion comercial.
- Poca validacion por parte de la comunidad: el repositorio registra 3 *likes* y 0 descargas en el momento de redactar esta ficha, lo que indica una adopcion aun escasa y pocos datos independientes de calidad.
- No se han publicado detalles sobre sesgos (de genero, dialecto o acento), ni sobre el origen de las grabaciones usadas para la evaluacion.

## Enlaces
- Repositorio del paquete: https://huggingface.co/nuhmanpk/mozhi-tts
- Modelo base (v1): https://huggingface.co/nuhmanpk/mozhi-tts-v1
- Demo en el navegador (Hugging Face Space): https://huggingface.co/spaces/nuhmanpk/mozhi-tts-web
- Script de instalacion: https://huggingface.co/nuhmanpk/mozhi-tts/resolve/main/install.sh
- Guia de redaccion de texto (AGENTS.md): https://huggingface.co/nuhmanpk/mozhi-tts/blob/main/AGENTS.md#writing-the-text-best-results
- Muestras de audio: https://huggingface.co/nuhmanpk/mozhi-tts/resolve/main/samples/
