# veripazari/caramel-2-tr

## Resumen

Caramel-2 TR es un modelo de síntesis de voz (text-to-speech) en turco, obtenido mediante fine-tuning de naklecha/caramel-2, un modelo TTS en streaming de 1.100 millones de parámetros y 48 kHz desarrollado por Cloudy y destilado de openbmb/VoxCPM2. La versión turca fue desarrollada originalmente por ekremcet y archivada por VeriPazarı con la documentación original, con el objetivo de poner a disposición de la comunidad un sistema TTS de calidad para el turco que funcione sin conexión en Apple Silicon mediante MLX.

El modelo incorpora cuatro voces en turco (una femenina y tres masculinas), seis tonos de entrega, etiquetas de pausa (`<p:200>`, `<p:500>`, `<p:900>`), hesitaciones naturales y un normalizador de texto turco activado por defecto que expande dígitos, fechas, horas, porcentajes y moneda antes de la síntesis. Su relevancia actual radica en que ofrece una alternativa local y de código abierto (licencia Apache 2.0) para TTS en turco, un idioma con menos recursos que el inglés en el ecosistema de voz sintética.

La ficha describe la release v4.1 de los pesos alojados en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS en streaming; destilado de openbmb/VoxCPM2) |
| Parametros totales | 1.100.845.632 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | turco (tr) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería MLX) |

## Arquitectura y entrenamiento

La información disponible indica que Caramel-2 TR es un fine-tune de naklecha/caramel-2, un modelo TTS en streaming de 1.1B parámetros y 48 kHz desarrollado por Cloudy y destilado de openbmb/VoxCPM2. No se detalla en la model card la arquitectura interna concreta (tipo de transformer, mecanismo de atención, códec de audio o diseño del decodificador), ni el número de tokens de entrenamiento, la composición del dataset turco utilizado para el fine-tuning, ni si se aplicaron técnicas de RLHF o DPO.

Los elementos técnicos destacables que sí se documentan son: la salida a 48 kHz en WAV, la capacidad de streaming de baja latencia en fragmentos de 320 ms de muestras mono a 48 kHz, la generación con selección best-of-N (por defecto best-of 4, eligiendo el mejor candidato por precisión de Whisper y tono en el benchmark), un normalizador turco integrado que expande dígitos, fechas, horas, porcentajes y moneda, y etiquetas de pausa explícitas en el texto de entrada.

## Capacidades

- Síntesis de voz en turco a 48 kHz con salida en WAV.
- Cuatro voces predefinidas: `caramel-2-tr-female-2` (femenina, F0 mediana 216 Hz), `caramel-2-tr-male` (barítono, 93 Hz), `caramel-2-tr-narrator` (narrador grave, 136 Hz) y `caramel-2-tr-assistant-m` (masculina estilo asistente, 122 Hz).
- Seis tonos de entrega (`style`/`--tone`), entre ellos `normal`, `happy` y `serious`.
- Control de pausas mediante etiquetas `<p:200>`, `<p:500>` y `<p:900>`.
- Hesitaciones naturales en el habla.
- Normalizador de texto turco activado por defecto (dígitos, fechas, horas, porcentajes, moneda).
- Streaming de baja latencia en fragmentos de 320 ms a 48 kHz mono.
- Generación best-of-N para seleccionar la mejor toma.
- Ejecución offline en Apple Silicon mediante MLX.
- No se documentan capacidades de clonación de voz, visión, audio de entrada ni tool calling.

## Casos de uso

- Audiolibros y narración en turco: con la voz `caramel-2-tr-narrator` y el tono `normal`, el modelo puede narrar textos largos a 48 kHz, usando las etiquetas de pausa para marcar respiraciones y cambios de párrafo.
- Asistentes de voz locales en macOS: al ejecutarse offline con MLX en Apple Silicon y ofrecer streaming en fragmentos de 320 ms, es adecuado para integrarse en asistentes de escritorio que requieran baja latencia y privacidad sin depender de la nube.
- Atención al cliente automatizada en turco: la voz `caramel-2-tr-assistant-m` y el normalizador integrado (que expande importes como "1.850,50 TL" o fechas como "14 Mayıs 2026") permiten generar respuestas habladas correctas en lecturas de datos numéricos y temporales.
- Sistemas de megafonía y avisos públicos: la salida a 48 kHz y los tonos `serious`/`normal` permiten generar anuncios de estaciones, aeropuertos o comercios con dicción controlada y pausas explícitas.
- Generación de diálogos multi-turno para doblaje o demos: el modelo admite alternar entre las cuatro voces para producir conversaciones (la model card incluye una demo de 21 turnos entre dos voces), útil en prototipos de audio y videojuegos.
- Accesibilidad y lectura de pantalla: integrado en aplicaciones macOS mediante la API de Python (`CaramelEngine`), puede leer en voz alta notificaciones, correos o documentos en turco con normalización automática de cifras y fechas.
- Contenido para redes y podcasts: la selección best-of-N y los tonos `happy`/`serious` permiten generar tomas con la entonación deseada sin regrabar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona un "sealed benchmark" de clips para medir la consistencia de género de las voces (porcentaje de tomas cuya F0 mediana permanece en el registro del hablante): 100% (50/50) para `caramel-2-tr-female-2`, 98% (49/50) para `caramel-2-tr-male`, 88% (44/50) para `caramel-2-tr-narrator` y 94% (47/50) para `caramel-2-tr-assistant-m`. No se proporcionan métricas como MOS, WER ni comparativas numéricas con otros sistemas.

## Requisitos de hardware

- Ejecución prevista en Apple Silicon mediante MLX; no se documenta soporte para GPU NVIDIA ni para CPU genérica.
- Tamaño del repositorio: 2,4 GB, lo que da una idea del espacio en disco necesario para los pesos en safetensors.
- VRAM/unified memory estimada: no disponible de forma explícita; con 1.1B parámetros en safetensors, la inferencia requiere varios GB de memoria unificada, pero la model card no indica cifras concretas.
- No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI; el despliegue documentado es el script `caramel.py` y la API de Python `CaramelEngine` sobre MLX.
- Requisitos de entorno: Mac con Apple Silicon, `uv` y `ffmpeg` (usado en el paso de masterización de la salida).
- Latencia y throughput: se documenta streaming en fragmentos de 320 ms a 48 kHz; no se publican cifras de throughput ni tiempos de generación por segundo de audio.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Caramel-2 TR (este) | 1.100.845.632 | no disponible | turco | apache-2.0 | Hugging Face, MLX |
| naklecha/caramel-2 (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| openbmb/VoxCPM2 (origen de la destilación) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| ekremcet/caramel-2-tr (fuente original) | no disponible | no disponible | turco | no disponible | Hugging Face |

No se dispone de datos suficientes en la información proporcionada para comparar rendimiento (MOS, WER, latencia) con alternativas de la misma categoría.

## Limitaciones y advertencias

- Solo soporta turco; no se documenta multilingüismo.
- Ejecución limitada a Apple Silicon con MLX; no hay soporte documentado para CUDA, ROCm ni CPU.
- Riesgo de alucinación y errores de pronunciación no cuantificado: no se publican métricas de inteligibilidad ni de fidelidad al texto.
- La consistencia de género de la voz `caramel-2-tr-narrator` es del 88%, inferior a las demás (98-100%), por lo que puede producir tomas fuera de registro.
- El normalizador turco está activado por defecto y expande cifras, fechas y moneda; conviene revisar su comportamiento en casos límite antes de usarlo en producción.
- La model card no detalla sesgos demográficos, acentos regionales ni calidad en texto fuera de dominio.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda conservar los avisos de atribución del autor original (ekremcet) y del modelo base (naklecha/caramel-2).
- El repositorio es un archivo de terceros (VeriPazarı) de un modelo original de ekremcet; conviene verificar la versión y la procedencia de los pesos antes de desplegarlo.
- No se documentan mecanismos de seguridad, filtrado de contenido ni marcas de agua en el audio generado.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/veripazari/caramel-2-tr
- Fuente original: https://huggingface.co/ekremcet/caramel-2-tr
- Modelo base: https://huggingface.co/naklecha/caramel-2
- Modelo del que se destila: https://huggingface.co/openbmb/VoxCPM2
- Desarrollador original de Caramel-2: https://cloudy.so
- Plataforma que archiva: https://veripazari.com.tr
- Documentación de `uv`: https://docs.astral.sh/uv/
