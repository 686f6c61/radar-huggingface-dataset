# ronyfadel/voxlingua107-coreml

## Resumen

VoxLingua107-coreml es una conversión a Core ML del modelo SpeechBrain `lang-id-voxlingua107-ecapa`, un clasificador de idioma hablado basado en arquitectura ECAPA-TDNN con aproximadamente 21 millones de parámetros y capacidad para identificar 107 idiomas. Lo publica el usuario ronyfadel como un paquete listo para ejecución en dispositivo (on-device) en macOS e iOS, eliminando la necesidad de integrar SpeechBrain o extraer características acústicas en el código de la aplicación.

El modelo resuelve el problema de la identificación de idioma a partir de audio: recibe una ventana fija de 10 segundos de audio mono a 16 kHz y devuelve log-probabilidades sobre 107 etiquetas de idioma. La innovación práctica de esta conversión es que todo el pipeline de `classify_batch` de SpeechBrain está embebido en el modelo: la STFT se reconstruye como una convolución con paso (strided convolution) con la misma base DFT enventanada con Hamming, y la matriz del banco de filtros mel se importa directamente de SpeechBrain.

Es relevante para desarrolladores de aplicaciones Apple que necesitan clasificación de idioma local, con baja latencia (unos 15 ms por ventana en el Neural Engine de un M1 Pro) y sin dependencias de Python en tiempo de ejecución. El paquete pesa unos 41 MB descomprimido en Float16 y se distribuye bajo licencia Apache 2.0, la misma que el modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ECAPA-TDNN (conversión a Core ML) |
| Parametros totales | ~21 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventana fija de 10 s de audio (160 000 muestras a 16 kHz) |
| Tipos de cuantizacion | Float16 (pesos del paquete Core ML); el modelo base admite otras conversiones no documentadas aquí |
| Idiomas soportados | 107 idiomas (etiquetas en `VoxLingua107.labels.json`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML `.mlpackage` (comprimido en cinco partes `.zip.part-aa` a `.part-ae`, ~41 MB descomprimido) |

## Arquitectura y entrenamiento

La arquitectura subyacente es ECAPA-TDNN, una red neuronal convolucional con atención de canal y agregación estadística, empleada habitualmente en tareas de reconocimiento de hablante e identificación de idioma. El modelo original fue entrenado por SpeechBrain sobre el conjunto de datos VoxLingua107 (Valk y Alumäe, 2021), que contiene grabaciones de habla en 107 idiomas recopiladas de YouTube. No se dispone en la información proporcionada del número exacto de tokens o muestras de audio de entrenamiento, ni de detalles sobre el uso de RLHF o DPO (no aplicables típicamente a un clasificador).

La conversión a Core ML incorpora dos decisiones técnicas destacables: la STFT se reimplementa como una convolución con paso que reproduce la base DFT con ventana de Hamming, y el banco de filtros mel se lee directamente de SpeechBrain para garantizar equivalencia numérica. El resultado es un grafo Core ML que acepta audio crudo y produce log-probabilidades, con una discrepancia máxima declarada de 0,004 en probabilidad respecto al modelo original en las ventanas de prueba. La entrada tiene forma fija `[1, 160000]` porque una entrada de longitud flexible provocaba un fallo en Core ML.

## Capacidades

- Identificación de idioma hablado entre 107 clases, a partir de una ventana de 10 segundos de audio mono a 16 kHz.
- Salida de log-probabilidades (`logprobs`, forma `[1, 107]`) que, tras aplicar `exp`, suman 1.
- Ejecución on-device en macOS e iOS mediante Core ML, con soporte de CPU y Neural Engine (`MLComputeUnits.cpuAndNeuralEngine`).
- No requiere extracción de características en el código de la aplicación: el pipeline completo de SpeechBrain está embebido.
- Latencia muy baja: aproximadamente 15 ms por ventana en el Neural Engine de un M1 Pro.
- Etiquetas exportadas en orden de salida en `VoxLingua107.labels.json` (por ejemplo, `"en: English"`).
- No soporta tool calling, agentes, visión, audio generativo ni razonamiento multi-paso; es un clasificador de audio, no un modelo generativo.
- Capacidad multilingüe limitada a la clasificación: no genera texto ni traducciones.

## Casos de uso

- Enrutamiento de llamadas en centros de atención: la aplicación captura ventanas de 10 s del audio entrante, promedia las probabilidades de las ventanas con confianza superior al 50 % y deriva la llamada al agente del idioma detectado, sin enviar audio a servidores externos.
- Transcripción multilingüe en apps de notas de voz: antes de invocar un motor ASR específico por idioma, se ejecuta este clasificador localmente para seleccionar el modelo adecuado y evitar cargar varios motores a la vez.
- Subtitulado y doblaje en dispositivos Apple: la app detecta el idioma de origen del clip y configura el pipeline de traducción o doblaje en consecuencia, manteniendo el audio en el dispositivo por privacidad.
- Moderación y análisis de contenido de audio subido por usuarios: se clasifica el idioma de cada fragmento para aplicar políticas por región o para etiquetar automáticamente el contenido en un CMS.
- Investigación lingüística de campo: grabaciones recogidas en dispositivos iOS se etiquetan in situ por idioma, lo que permite filtrar y organizar el corpus antes de la transcripción manual.
- Asistentes de voz con detección de cambio de idioma: el modelo puede ejecutarse periódicamente sobre el buffer de micrófono para detectar cuándo el usuario cambia de lengua y ajustar el reconocedor activo; conviene descartar ventanas con confianza baja (por debajo del 40 %) según recomienda el autor.
- Preprocesado en pipelines de datos: para conjuntos de audio sin metadatos de idioma, se puede ejecutar el modelo por lotes en macOS y asignar una etiqueta por archivo antes de entrenar otros modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo declara una comprobación de equivalencia: el modelo coincide con el original de SpeechBrain dentro de 0,004 de probabilidad en ventanas de prueba, y 20 de 20 voces sintéticas en 20 idiomas se identificaron correctamente.

| Metrica | Resultado declarado |
|---|---|
| Diferencia máxima vs. SpeechBrain original | 0,004 en probabilidad |
| Voces sintéticas identificadas correctamente | 20 de 20 (20 idiomas) |
| Latencia por ventana (M1 Pro, Neural Engine) | ~15 ms |

## Requisitos de hardware

- Inferencia en dispositivo Apple: CPU y Neural Engine (`MLComputeUnits.cpuAndNeuralEngine`); el autor indica que la ruta GPU falló con una aserción en MPS en macOS 26.
- Tamaño del paquete: ~41 MB descomprimido en Float16, apto para apps iOS y macOS sin requisitos de memoria significativos.
- Latencia estimada: ~15 ms por ventana de 10 s en Neural Engine de M1 Pro; no se dispone de cifras para otros chips.
- Despliegue: Core ML en Xcode; no aplican vLLM, llama.cpp, Ollama ni TGI porque no es un modelo generativo de texto.
- No requiere GPU dedicada ni servidores; el objetivo es la ejecución local en iPhone, iPad y Mac.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| ronyfadel/voxlingua107-coreml | ~21 M | 107 | Core ML | Apache 2.0 | Conversión on-device para Apple |
| speechbrain/lang-id-voxlingua107-ecapa | ~21 M | 107 | PyTorch (SpeechBrain) | Apache 2.0 | Modelo original; requiere Python y extracción de features |
| Otros clasificadores de idioma (p. ej. fastText lid.176, Whisper language ID) | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

La comparación más directa es con el modelo original de SpeechBrain, del que esta conversión es funcionalmente equivalente salvo por el formato y la integración del pipeline. No se dispone de datos de benchmarks comparativos con otros clasificadores de idioma en la información proporcionada.

## Limitaciones y advertencias

- En ventanas sin habla clara (silencio, música, voz lejana) el modelo reparte la probabilidad entre idiomas no relacionados; la etiqueta principal puede quedar entre el 6 % y el 20 %.
- El autor recomienda promediar solo las ventanas cuya etiqueta principal supere el 50 % y tratar como incierto un resultado global por debajo del 40 %.
- Pares de idiomas cercanos salen casi empatados: español/gallego y noruego bokmål/nynorsk (`no`/`nn`).
- El hebreo aparece etiquetado como `iw`, lo que puede requerir mapeo en el código de la aplicación.
- La entrada tiene forma fija `[1, 160000]`; el audio más corto debe repetirse para rellenar la ventana y el más largo debe trocearse.
- La ruta GPU de Core ML falló en macOS 26 según el autor; conviene usar CPU y Neural Engine.
- No es un modelo generativo: no produce texto, traducciones ni respuestas; solo clasifica idioma.
- Licencia Apache 2.0 permite uso comercial, pero debe mantenerse la atribución a SpeechBrain y al conjunto VoxLingua107.
- No se dispone de información sobre sesgos por acento, género o calidad de grabación más allá de las advertencias del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ronyfadel/voxlingua107-coreml
- Modelo base: https://huggingface.co/speechbrain/lang-id-voxlingua107-ecapa
- Script de conversión incluido en el repo: `convert_voxlingua.py`
- Etiquetas: `VoxLingua107.labels.json` (en el repositorio)
- Paper del conjunto de datos VoxLingua107: Valk y Alumäe, 2021 (referenciado en la model card; no se proporciona URL directa)
- SpeechBrain (Ravanelli et al.): proyecto referenciado en la model card; no se proporciona URL directa
