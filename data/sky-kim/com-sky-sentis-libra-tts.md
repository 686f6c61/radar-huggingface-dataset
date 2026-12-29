# Sky-Kim/com.sky.sentis.libra-tts

## Resumen
Libra TTS for Unity Sentis es un paquete de Unity Package Manager que empaqueta el modelo Ekam/Libra-TTS convertido al motor de inferencia Unity Sentis, orientado a síntesis de voz en coreano ejecutada en el dispositivo. Lo publica Sky-Kim y cubre la cadena completa de conversión: tokenizador, bucle de muestreo y decodificación de audio, sin necesidad de ONNX Runtime, proceso Python ni servicio de red.

El modelo deriva de Ekam/Libra-TTS (etiquetado con Qwen3-TTS en las etiquetas del repositorio) y devuelve PCM mono a 24 kHz. Incluye ocho voces integradas y trece presets de estilo (doce de actuación más el neutro). El repositorio ocupa 0,9 GB, con 884,3 MB de datos de modelo en disco.

Su relevancia radica en la distribución: permite integrar TTS neuronal en videojuegos y aplicaciones Unity 6 sin conexión, sin claves de API y sin dependencias nativas adicionales. La ventana de entrada está limitada a 120 unidades de código UTF-16 por llamada, por lo que es una solución apta para frases cortas y diálogos, no para pasajes largos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline TTS con tres componentes: talker, predictor residual de códigos y decodificador de audio (etiquetas del repo: libra-tts, qwen3-tts) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica arquitectura MoE) |
| Longitud de contexto | no disponible; límite de entrada de 120 unidades de código UTF-16 por llamada |
| Tipos de cuantizacion | no disponible (pesos en formato propietario `.sentis.b16`) |
| Idiomas soportados | coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.sentis.b16` (Unity Sentis); modelos de ejemplo en WAV para audición |

## Arquitectura y entrenamiento
El pipeline se divide en tres módulos ejecutados por Unity Sentis: un talker, un predictor residual de códigos y un decodificador de audio que produce muestras float mono a 24.000 Hz. El talker se almacena en `Models~/libra_talker.sentis.b16`; el resto de ficheros del directorio `Models~` no se detallan en la información disponible. El modelo base es Ekam/Libra-TTS y las etiquetas del repositorio lo asocian a Qwen3-TTS, pero no se documentan la arquitectura interna del talker, el número de parámetros ni los datos de entrenamiento.

Tampoco se publica información sobre tokens de entrenamiento, composición del dataset, técnicas de alineamiento (RLHF/DPO) ni innovaciones de decodificación. Lo único verificable a nivel de inferencia es que el wrapper soporta dos backends (CPU y GPUCompute), expone un parámetro `seed` entero no negativo con valor por defecto 7, e informa del progreso en número de tramas de códec generadas mediante `onProgress`.

## Capacidades
- Síntesis de voz en coreano a partir de texto plano ordinario, con salida PCM mono de 24 kHz en float.
- Ocho voces integradas: `sofia`, `nina`, `aliya`, `maya`, `sam`, `jon`, `omar` y `bob`.
- Trece estilos de entrega: `neutral`, `excited`, `sad`, `frightened`, `serious`, `whispering`, `calm`, `cheerful`, `tender`, `warm`, `wry`, `dramatic` y `documentary`.
- Ejecución 100 % en el dispositivo sin proceso Python, sin plug-in ONNX Runtime, sin servicio de red y sin clave de API.
- Selección de backend en tiempo de ejecución: CPU por defecto (`BackendType.CPU`) y GPUCompute como opción explícita.
- Control de reproducibilidad mediante semilla (`seed`), con variación en la prosodia y en algunos fonemas según la semilla.
- API asíncrona (`Synthesize`) que cede el control entre lotes de pasos del modelo, con callback de progreso y cancelación mediante `CancellationToken`; también `SynthesizeBlocking`.
- Gestión de empaquetado: procesador de build que copia los pesos a `StreamingAssets/com.sky.sentis.libra-tts/` y verificación de ficheros con **Tools → Sentis → Libra TTS → Verify package files**.
- No soporta streaming de audio ni devuelve marcas temporales por palabra.

## Casos de uso
- Diálogo de personajes en videojuegos Unity: integrar `LibraTts` en un `MonoBehaviour` con `AudioSource` y reproducir frases cortas de guion con voz y estilo por personaje; el límite de 120 unidades de código UTF-16 obliga a partir el guion por frases, algo natural en sistemas de diálogo.
- Localización al coreano sin infraestructura de servidor: la síntesis ocurre en el cliente, por lo que la versión coreana del juego puede incluir voces sin añadir llamadas a API ni coste por petición.
- Aplicaciones educativas de idiomas: practicar comprensión auditiva con ocho timbres y trece estilos (por ejemplo `whispering` o `serious`) sin conexión, útil en entornos con conectividad intermitente.
- Prototipado con paquetes personalizados de Unity: instalación por git URL (`https://huggingface.co/Sky-Kim/com.sky.sentis.libra-tts.git#v0.1.0`) y dependencias declaradas (`com.unity.ai.inference` 2.6.1, `com.unity.nuget.newtonsoft-json` 3.2.2), lo que permite fijar versión en `Packages/manifest.json`.
- Asistentes en dispositivos de escritorio con Unity 6: control de cancelación por `destroyCancellationToken` para cortar la síntesis al cerrar la escena o cambiar de estado.
- Investigación en TTS en el borde: comparar CPU y GPUCompute con el mismo texto, voz y semilla para medir divergencia entre backends, dado que la model card advierte de que el muestreo puede divergir entre dispositivos y backends.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card incluye únicamente ficheros WAV de muestra (`neutral`, `excited`, `sad`, `frightened`) generados con la voz `sofia` y semilla 7, sin métricas objetivas como MOS, WER ni mediciones de latencia.

## Requisitos de hardware
- Tamaño en disco: 884,3 MB de datos de modelo; se recomienda reservar espacio adicional para Git LFS y la caché de paquetes de Unity.
- VRAM: no disponible. El consumo de memoria durante la síntesis es superior al tamaño de los ficheros.
- Backends: CPU por defecto; GPUCompute disponible de forma explícita. Si los compute shaders no están disponibles o Unity arranca con un dispositivo gráfico nulo, el wrapper recurre a CPU y la propiedad `Backend` informa del backend activo.
- En el Mac probado por el autor, las operaciones pequeñas y secuenciales del predictor rindieron mejor en CPU, por lo que GPUCompute no necesariamente es más rápido en todos los casos.
- Plataformas verificadas: Unity 6 con Git LFS. Android, iOS, WebGL y headsets no han sido verificados.
- Despliegue: instalación como paquete UPM por git URL o entrada en `dependencies`; no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un formato GGUF ni safetensors de servidor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto / entrada | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Sky-Kim/com.sky.sentis.libra-tts | TTS para Unity Sentis (derivado de Ekam/Libra-TTS) | no disponible | 120 unidades UTF-16 por llamada | ko | Apache 2.0 | Hugging Face, instalación como paquete UPM v0.1.0 |
| Ekam/Libra-TTS | TTS base | no disponible | no disponible | ko | no disponible | Hugging Face |
| Otros motores TTS en el borde | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La única alternativa identificable en la información proporcionada es el modelo base Ekam/Libra-TTS, del que este repositorio es una conversión y empaquetado. No se dispone de datos suficientes para comparar con otros sistemas TTS.

## Limitaciones y advertencias
- Idioma único: solo coreano. Cualquier texto en otro idioma no está cubierto.
- Límite estricto de entrada: 120 unidades de código UTF-16 por llamada. Los pasajes largos deben dividirse en fronteras de frase, y los números, fechas y abreviaturas deben escribirse tal como se pronuncian.
- El muestreo puede divergir entre dispositivos y backends; la misma semilla no garantiza la misma onda en CPU y GPUCompute.
- Los estilos `excited` y `cheerful` dependen de la frase y de la puntuación: una frase corta y neutra puede sonar solo algo más brillante. `serious` es una entrega grave, no un control de enfado.
- Se ha observado variación con la semilla en la primera vocal de «네가»; conviene revisar nombres y exclamaciones cortas antes de fijar una toma.
- La API devuelve la onda completa: no hay streaming ni marcas temporales por palabra. Una segunda petición sobre una instancia ocupada lanza una excepción.
- `Synthesize` debe invocarse en el hilo principal de Unity; los proyectos con assembly definitions deben referenciar `Sky.Sentis.Libra` y `Unity.InferenceEngine`.
- Los ficheros deben haberse descargado íntegros con Git LFS: los punteros LFS sin resolver provocan errores de carga, detectables con la herramienta de verificación del paquete.
- El procesador de build copia los pesos a `StreamingAssets/com.sky.sentis.libra-tts/`; puede desactivarse con la definición `SKY_LIBRA_TTS_NO_AUTO_COPY`. En plataformas que expongan StreamingAssets por URL hay que copiar los ficheros a un directorio local legible.
- Plataformas sin verificar: Android, iOS, WebGL y headsets.
- Licencia Apache 2.0 en el repositorio, pero la licencia del modelo base Ekam/Libra-TTS no se detalla en la información disponible; conviene confirmar los términos del upstream antes de uso comercial en producción.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/Sky-Kim/com.sky.sentis.libra-tts
- Modelo base: https://huggingface.co/Ekam/Libra-TTS
- Muestras de audio: https://huggingface.co/Sky-Kim/com.sky.sentis.libra-tts/resolve/main/Audio~/neutral.wav (y equivalentes en `excited.wav`, `sad.wav`, `frightened.wav`)
- Instalación por git URL: https://huggingface.co/Sky-Kim/com.sky.sentis.libra-tts.git#v0.1.0
- Git LFS: https://git-lfs.com/
