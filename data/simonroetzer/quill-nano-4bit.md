# simonroetzer/quill-nano-4bit

## Resumen

Quill Nano 4-bit es una conversión cuantizada a 4 bits de Cohere Transcribe 2 Nano, el modelo de reconocimiento automático del habla desarrollado por Cohere y Cohere Labs. La publica el usuario simonroetzer como un paquete portable de 229 MB que incluye pesos, vocabulario y configuración en el formato propietario `.quill`, pensado para ejecutarse en CPU mediante Quill, un motor de transcripción escrito en Rust.

El objetivo de la conversión es reducir la huella del modelo base hasta hacerlo viable en equipos sin GPU, manteniendo la transcripción en 14 idiomas (árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino). El repositorio ocupa 0,2 GB y almacena 224 matrices de pesos en 4 bits con escalas en coma flotante.

Su relevancia actual es práctica: demuestra un flujo de cuantización extremo (4 bits) para un modelo de audio y lo empaqueta con un runtime nativo que no necesita Python ni GPU. El autor advierte de que la transcripción puede omitir palabras o repetir frases, por lo que recomienda revisar las transcripciones importantes contra el audio original. Es una conversión independiente distribuida bajo Apache 2.0 y no está patrocinada por Cohere.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base de transcripción de Cohere Transcribe 2 Nano; arquitectura interna no detallada en la información disponible |
| Parametros totales | No disponible (la conversión describe 224 matrices de pesos en 4 bits con escalas en coma flotante) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits con escalas en coma flotante (224 matrices de pesos) |
| Idiomas soportados | 14: ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | `.quill` (formato propio del runtime Quill; requiere empaquetado local con `--pack`) |

Datos adicionales del repositorio:

| Dato | Valor |
|---|---|
| Tamaño del repo | 0,2 GB (archivo portable `nano-q4.quill` de 229 MB) |
| Pipeline | automatic-speech-recognition |
| Modelo base | CohereLabs/cohere-transcribe-2.0-nano |
| Relación con el base | quantized |
| Runtime | Quill (Rust 1.98+, Git, curl, FFmpeg) |
| Descargas / likes | 0 / 0 |
| Fecha de creación | 2026-12-30 |
| SHA-256 de `nano-q4.quill` | `a7f938e9d5f0454aacedc0ba7dddcee000acff3098abec1248ffc251c5277568` |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base (número de capas, atención, tipo de encoder/decoder). Lo que sí consta es el proceso de cuantización: la conversión almacena 224 matrices de pesos en 4 bits con escalas en coma flotante, según la herramienta de cuantización del proyecto Quill. El paquete incluye además vocabulario y configuración, de modo que el archivo `.quill` es autocontenido una vez empaquetado para la máquina destino.

No se recoge en la información proporcionada el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. Tampoco se describe ninguna innovación técnica del modelo base más allá del proceso de cuantización 4-bit y el empaquetado para inferencia en CPU con el motor Quill. El flujo de uso exige compilar Quill con `cargo build --release`, descargar `nano-q4.quill` y ejecutar un empaquetado único por máquina (`--pack nano-local.quill`) antes de transcribir.

## Capacidades

- Reconocimiento automático del habla (ASR) en 14 idiomas: árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino.
- Selección explícita del idioma mediante `--language` (por ejemplo, `en`) o detección automática con `auto`.
- Inferencia en CPU sin GPU mediante el runtime Rust Quill.
- Modelo cuantizado a 4 bits con un archivo portable de 229 MB.
- Entrada de audio estéreo o mono a 16 kHz y 1 canal, previa conversión con FFmpeg.
- Empaquetado local del modelo una sola vez por máquina para reutilizarlo en transcripciones posteriores.
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni modo de razonamiento.

## Casos de uso

- Transcripción de reuniones y notas de voz en equipos sin GPU: con un archivo de 229 MB y el runtime Rust, se puede ejecutar en portátiles o servidores de CPU para pasar grabaciones a texto en cualquiera de los 14 idiomas, eligiendo el idioma con `--language`.
- Subtitulado de contenido audiovisual multilingüe: el soporte de 14 idiomas y la detección `auto` permiten generar transcripciones preliminares de vídeos o pódcasts antes de su revisión humana.
- Digitalización de archivos de audio históricos o de campo: el bajo requisito de hardware facilita desplegar la transcripción en entornos aislados o de recursos limitados, convirtiendo el audio con FFmpeg a 16 kHz mono.
- Preprocesado para pipelines de NLP: transcribir llamadas, entrevistas o dictados para alimentar sistemas de búsqueda, resumen o análisis, revisando los tramos críticos debido al riesgo de omisión o repetición de frases.
- Herramientas de escritorio o CLI integradas: el runtime Quill es un binario compilado con cargo, lo que permite incrustar la transcripción en aplicaciones locales sin dependencias de Python ni servicios en la nube.
- Prototipado e investigación en ASR de bajo consumo: sirve como referencia para evaluar el impacto de la cuantización 4-bit en calidad de transcripción frente al modelo base Cohere Transcribe 2 Nano.
- Cumplimiento y privacidad: al ejecutarse localmente sobre CPU, el audio no sale de la máquina, lo que encaja en escenarios con restricciones de confidencialidad (por ejemplo, transcripción de entrevistas o documentos internos).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor remite a los benchmarks del proyecto Quill (`https://github.com/MrFruitDude/quill-asr#where-it-stands`), pero no se incluyen cifras concretas en la información proporcionada, por lo que no se reproducen valores numéricos.

## Requisitos de hardware

- El modelo está diseñado para inferencia en CPU; no se proporcionan requisitos de VRAM porque no requiere GPU.
- Tamaño en disco del archivo portable: 229 MB (repo total 0,2 GB).
- Requisitos de software: Rust 1.98 o superior, Git, curl y FFmpeg.
- GPU recomendadas: no aplica; el runtime Quill descrito es de CPU.
- Opciones de despliegue: runtime Quill (compilado con `cargo build --release`) y empaquetado local con `--pack`. No se documentan vLLM, llama.cpp, Ollama ni TGI para este formato `.quill`.
- Latencia y throughput: no disponibles en la información proporcionada.
- Uso en GPU de consumo: no documentado; el caso de uso declarado es CPU.

## Comparativa con modelos similares

| Modelo | Relación con este | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| CohereLabs/cohere-transcribe-2.0-nano | Modelo base del que deriva esta conversión | No disponible | No disponible | No disponible en la información | No disponible | Referencia de calidad frente a la versión 4-bit |
| Quill Nano 4-bit (este modelo) | Conversión cuantizada | No disponible (224 matrices a 4 bits) | No disponible | Apache 2.0 | `.quill` | 229 MB, inferencia en CPU con Rust |
| Otras alternativas ASR | No disponibles en la información proporcionada | — | — | — | — | — |

No se dispone de datos de rendimiento del modelo base ni de alternativas comparables en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa fiable.

## Limitaciones y advertencias

- El autor advierte explícitamente de que el reconocimiento puede omitir palabras o repetir frases; recomienda revisar las transcripciones importantes contra la grabación.
- Al tratarse de una cuantización a 4 bits, es esperable (aunque no se cuantifica en la información disponible) una degradación de calidad respecto al modelo base; no hay cifras publicadas que lo confirmen.
- El modelo requiere un empaquetado local por máquina (`--pack`) antes de su uso y depende del runtime Quill en formato propietario `.quill`, lo que limita su portabilidad a otras herramientas (no es compatible con safetensors, GGUF ni con servidores estándar).
- Requiere Rust 1.98 o superior y FFmpeg para preparar el audio a 16 kHz mono.
- Licencia Apache 2.0: permite uso comercial con atribución y sin patrocinio implícito; Cohere no avala esta conversión.
- No se documentan sesgos conocidos ni limitaciones específicas de idioma más allá de los 14 soportados; el griego, vietnamita o polaco pueden tener menos datos de entrenamiento que inglés o español, pero esto no está confirmado en la información.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha, lo que indica escasa validación comunitaria.
- No hay resultados de benchmarks publicados que respalden el rendimiento de la versión 4-bit.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/simonroetzer/quill-nano-4bit
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Repositorio Quill ASR: https://github.com/MrFruitDude/quill-asr
- Formato Quill: https://github.com/MrFruitDude/quill-asr/blob/main/FORMAT.md
- Herramienta de cuantización: https://github.com/MrFruitDude/quill-asr/tree/main/tools/quantize
- Benchmarks del proyecto Quill: https://github.com/MrFruitDude/quill-asr#where-it-stands
