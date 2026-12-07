# wozymandias/vidim-voice-sr-dragana

## Resumen

VIdim Serbian voice "Dragana" es un modelo de síntesis de voz (text-to-speech) en serbio, desarrollado por el proyecto VIdim / ВИдим, una aplicación Android offline que describe el mundo por voz para personas ciegas y con baja visión. El modelo convierte texto en serbio latino (en minúsculas y Unicode NFD) en audio hablado, y forma parte del motor de lectura de la aplicación, que descarga los pesos en el propio teléfono y sintetiza sin conexión a internet.

Técnicamente se trata de una voz Piper basada en la arquitectura VITS en variante "medium", exportada a ONNX y ejecutada mediante sherpa-onnx con el frontend de caracteres. El modelo parte del checkpoint `en_US/ljspeech/medium` de rhasspy/piper-checkpoints (licencia MIT) y se ha reentrenado desde cero sobre el hablante "Dragana" del dataset `daremc86/serbian_common_voice` (CC BY 4.0), con 3.532 clips y 6,55 horas de audio tras el recorte.

Su relevancia radica en su carácter especializado y ligero: un único fichero `model.onnx` de unos 63,5 MB que cabe en un dispositivo móvil y permite TTS neuronal totalmente offline en serbio, un idioma con poca cobertura en los sistemas TTS comerciales. No es un modelo de propósito general ni un LLM, sino un componente de accesibilidad centrado en una lengua y un caso de uso concretos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (Piper, variante "medium"), exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (TTS por frase; el normalizador procesa una frase por llamada) |
| Tipos de cuantizacion | no disponible (se distribuye un `model.onnx` de 63.516.291 bytes; no se documentan variantes cuantizadas) |
| Idiomas soportados | serbio (sr) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (`model.onnx`), con `tokens.txt` y `voice.json` |

## Arquitectura y entrenamiento

El modelo es una voz Piper VITS de tamano "medium". VITS es una arquitectura de sintesis de voz neuronal de extremo a extremo que combina un codificador de texto, un prior variacional, un decodificador y un discriminador adversarial en un unico entrenamiento, lo que permite generar audio de forma directa a partir de texto sin un pipeline separado de alineamiento y vocoder. En este caso se usa el frontend de caracteres de sherpa-onnx, con los metadatos del modelo embebidos en `model.onnx`, y `tokens.txt` define el vocabulario de entrada.

El entrenamiento parte del checkpoint `en_US/ljspeech/medium` de rhasspy/piper-checkpoints (MIT, entrenado desde cero sobre LJ Speech, de dominio publico) y se reentrena sobre el hablante "Dragana" del dataset `daremc86/serbian_common_voice` (CC BY 4.0): 3.532 clips, 6,55 horas tras el recorte, con duraciones de 2 a 15 segundos y sin digitos, reservando 48 clips para pruebas. Se realizaron 309 epocas en una unica GPU en la nube (H100) con las herramientas de entrenamiento de VIdim. El modelo lee directamente las letras serbias (sin espeak), ya que la ortografia serbia es fonemica, y aprende el acento y la melodia de las grabaciones; la entrada debe ser serbio latino en minusculas y Unicode NFD, y el cirilico se translitera previamente. El normalizador de texto de VIdim (conversion de numeros a palabras, una frase por llamada) se ejecuta antes de la sintesis.

## Capacidades

- Sintesis de voz en serbio a partir de texto en serbio latino (minusculas, Unicode NFD); el cirilico se translitera antes de la sintesis.
- Lectura directa de letras serbias con acento y melodia aprendidos de las grabaciones, sin depender de espeak.
- Ejecucion totalmente offline en el dispositivo mediante sherpa-onnx, sin necesidad de conexion a internet.
- Integracion con el normalizador de texto de VIdim para convertir numeros a palabras y procesar una frase por llamada.
- Orientado a accesibilidad: lectura en voz alta de contenido para personas ciegas y con baja vision.
- No soporta tool calling, agentes, vision, audio de entrada ni razonamiento multi-paso; es exclusivamente un modelo TTS.

## Casos de uso

- Accesibilidad para personas ciegas y con baja vision: es el caso de uso principal, ya que VIdim usa esta voz para describir el mundo por voz en un telefono Android, descargando los pesos y sintetizando sin conexion.
- Lectura de pantalla offline en Android: integrado en la app mediante sherpa-onnx, permite leer en voz alta notificaciones, textos o descripciones sin depender de servicios en la nube.
- Aplicaciones de lectura en serbio sin conectividad: cualquier app que necesite narrar texto en serbio en entornos sin red (zonas rurales, transporte, modo avion) puede embeber el `model.onnx` de 63,5 MB.
- Sistemas de asistencia por voz de bajo consumo: al ser un modelo ligero de una sola frase por llamada, encaja en dispositivos con recursos limitados donde no es viable un TTS neuronal grande.
- Prototipado de interfaces de voz en serbio: util para desarrolladores que necesiten un TTS funcional y con licencia CC BY 4.0 para demos o productos internos en ese idioma.
- Audiolibros o narracion de contenido en serbio a pequena escala: la voz "Dragana" puede narrar textos normalizados frase a frase, siempre que se respete la atribucion de la licencia CC BY 4.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el fichero `model.onnx` ocupa 63.516.291 bytes (unos 63,5 MB), por lo que el modelo cabe holgadamente en memoria de cualquier dispositivo moderno.
- GPU recomendadas: no requiere GPU; esta pensado para ejecucion en CPU de telefonos Android mediante sherpa-onnx. En servidor puede ejecutarse en CPU sin problema.
- Cabe en consumer GPU y en moviles: si, es su entorno objetivo (Android). No se documentan requisitos minimos de GPU.
- Opciones de despliegue: sherpa-onnx (runtime documentado por el autor), con el frontend de caracteres. No se documentan otras opciones como vLLM, llama.cpp u Ollama, que no aplican a un modelo TTS.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| wozymandias/vidim-voice-sr-dragana | VITS (Piper medium) | Serbio | CC BY 4.0 | ONNX | Hugging Face |
| rhasspy/piper-checkpoints `en_US/ljspeech/medium` | VITS (Piper medium) | Ingles | MIT | Checkpoint Piper | Hugging Face |
| Otras voces Piper para idiomas eslavos | VITS (Piper) | Varios | Segun voz | ONNX | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada; la comparativa se limita a parametros estructurales y de licencia.

## Limitaciones y advertencias

- Modelo monoidioma: solo sintetiza serbio; no soporta otros idiomas.
- Entrada restringida: requiere serbio latino en minusculas y Unicode NFD; el cirilico debe transliterarse antes y el texto debe pasar por el normalizador de VIdim (numeros a palabras, una frase por llamada).
- Dataset limitado: 6,55 horas de audio de un unico hablante ("Dragana"), lo que restringe la variedad de voces y puede reducir la robustez ante dominios o estilos alejados de las grabaciones.
- Riesgo de pronunciacion incorrecta en palabras fuera del vocabulario o en textos no normalizados, al no usar espeak y depender de la fonetica aprendida.
- Sin datos publicados de benchmarks ni de latencia/throughput, lo que dificulta evaluar su calidad objetiva frente a alternativas.
- Licencia CC BY 4.0: permite uso comercial, pero exige atribucion al autor y a las fuentes (hablante "Dragana" de daremc86/serbian_common_voice y checkpoint Piper en_US ljspeech medium).
- No apto para tareas de generacion de texto, razonamiento, codigo, vision ni agentes; es exclusivamente un modelo de sintesis de voz.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wozymandias/vidim-voice-sr-dragana
- Dataset de origen: https://huggingface.co/datasets/daremc86/serbian_common_voice
- Checkpoint de partida: https://huggingface.co/datasets/rhasspy/piper-checkpoints
- Runtime sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
