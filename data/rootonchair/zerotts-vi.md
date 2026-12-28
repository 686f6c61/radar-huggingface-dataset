# rootonchair/zerotts-vi

## Resumen
ZeroTTS (Vietnamese) es un modelo de síntesis de voz (*text-to-speech*) zero-shot para vietnamita, con capacidad de manejar incrustaciones de inglés (*code-switching*), entrenado por ZeroWeight AI y distribuido en formato GGUF por el usuario rootonchair. Emplea el códec de audio MOSS-Audio-Tokenizer-Nano del equipo OpenMOSS y produce audio a 48 kHz en estéreo, con una frecuencia de 12,5 fotogramas por segundo.

La arquitectura consta de un codificador de texto y un decodificador global de 9 capas cada uno con anchura 768, más un decodificador de profundidad de 4 capas y el decodificador del códec. El total asciende a aproximadamente 202,3 millones de parámetros en el *backbone* y 11,0 millones en el decodificador del códec (213,4 millones en total según los metadatos del Hub). Admite clonación de voz a partir de 10 vectores latentes e incluye ocho voces predefinidas.

Su relevancia radica en ser una implementación compacta y con licencia permisiva (MIT para el modelo y Apache-2.0 para el códec) de TTS zero-shot para vietnamita, un idioma con menos recursos en el ecosistema de voz abierto. Incluye soporte de transmisión (*streaming*) a través del servidor vwedjat, lo que permite emitir PCM de 16 bits a 48 kHz mientras el audio se genera.

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | Codificador de texto y decodificador global (9 capas, 768 de anchura), decodificador de profundidad (4 capas) y decodificador del códec MOSS-Audio-Tokenizer-Nano |
| Parámetros totales | 213,4 millones (202,3 M en el *backbone* + 11,0 M en el decodificador del códec) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (el archivo publicado es f32) |
| Idiomas soportados | Vietnamita, con incrustaciones de inglés |
| Licencia | MIT (modelo) y Apache-2.0 (códec) |
| Formato de pesos | GGUF (`zerotts.f32.gguf`, 377 tensores del *backbone* y 178 del decodificador del códec, en float32) |

## Arquitectura y entrenamiento
El modelo sigue un diseño de TTS neural de tipo autorregresivo basado en códigos discretos: el texto se tokeniza con un vocabulario BPE de 8192 tokens y se codifica junto con una voz representada como 10 vectores latentes. La salida se genera como 16 códigos de 1024 valores por fotograma a 12,5 fotogramas por segundo, y el decodificador del códec MOSS-Audio-Tokenizer-Nano reconstruye la señal a 48 kHz estéreo. El *backbone* está formado por un codificador de texto y un decodificador global de 9 capas con anchura 768, más un decodificador de profundidad de 4 capas.

En la distribución publicada, los tensores del *backbone* conservan los nombres originales del GGUF de ZeroWeight AI, mientras que del códec solo se incluye el decodificador, con la normalización de pesos de las proyecciones del cuantizador plegada en los pesos. El archivo GGUF registra las sumas SHA-256 de los ficheros originales del *backbone*, del códec y de los latentes de las voces bajo la clave `zerotts.source.*`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del conjunto de datos ni sobre el uso de RLHF o DPO.

## Capacidades
- Síntesis de voz zero-shot para vietnamita, con capacidad de manejar incrustaciones en inglés.
- Generación de audio a 48 kHz en estéreo.
- *Streaming* de audio: emisión de PCM de 16 bits mono a 48 kHz mientras se genera.
- Clonación de voz mediante 10 vectores latentes.
- Ocho voces predefinidas: `maichi`, `baotrang`, `kimoanh`, `giahuy`, `huuduc`, `quangminh`, `tiendat` y `hamy`.
- Servidor HTTP con una ruta compatible con `/v1/audio/speech`.
- No dispone de soporte de *tool calling*, capacidades de agente, razonamiento multi-paso, visión ni audio de entrada.

## Casos de uso
- Audiolibros y narración en vietnamita: el modelo genera audio a 48 kHz de calidad suficiente para narración de libros y artículos, con las voces predefinidas o latentes personalizados para mantener una identidad de voz consistente.
- Sistemas de atención al cliente con respuestas de voz en vietnamita: puede integrarse detrás de un servidor local para convertir respuestas de texto en voz, aprovechando el *streaming* para reducir la latencia percibida en conversaciones.
- Accesibilidad para aplicaciones dirigidas al mercado vietnamita: lectura en voz alta de noticias, correos u otra información en aplicaciones móviles o de escritorio.
- Locución con incrustaciones de inglés: al soportar *code-switching*, puede sintetizar frases habituales en productos tecnológicos que mezclan inglés y vietnamita sin cambiar de modelo.
- Generación de anuncios o avisos automatizados: producción de mensajes de voz para servicios públicos, transporte o comercio electrónico con voces consistentes y sin necesidad de locutor.
- Prototipado de interfaces de voz: el despliegue local mediante vwedjat permite pruebas rápidas sin depende de servicios en la nube, con una API similar a las de proveedores de TTS comerciales.
- Investigación en TTS zero-shot: la licencia MIT y el formato GGUF facilitan la inspección y la experimentación con decodificadores de profundidad y latentes de voz.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: los pesos en f32 suman aproximadamente 213,4 millones de parámetros, lo que equivale a unos 0,85 GB de pesos en float32, más el estado del servidor y los buffers de audio; no se ha publicado una cifra exacta de VRAM.
- GPU recomendadas: no se especifican modelos concretos; el repositorio vwedjat tiene presets para CUDA, Metal y CPU.
- Compatibilidad con GPU de consumo: dado el tamaño del modelo, es razonable esperar que quepa en GPU de consumo, aunque no se proporcionan datos específicos.
- Opciones de despliegue: vwedjat (rama `zerotts-tts-streaming`, con soporte en el PR #34 y no en una versión publicada), con presets `cuda-release`, `metal-release` y `cpu-release`; requiere CMake 3.24, compilador C++17 y OpenSSL 3 con cabeceras (`libssl-dev` en Ubuntu) para la descarga remota de modelos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No se proporcionan modelos comparables en la información disponible.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ZeroTTS (Vietnamese) | 213,4 M | No disponible | No disponible | MIT / Apache-2.0 | Hugging Face (GGUF) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias
- El servidor de vwedjat acepta el parámetro `voice` pero aún no lo aplica: todas las peticiones hablan con la voz `maichi`. Las demás voces no son utilizables desde la API sin modificaciones.
- El soporte para el modelo está únicamente en una rama del PR #34, no en una versión publicada de vwedjat, por lo que la interfaz puede cambiar.
- El modelo está orientado a vietnamita; las lenguas distintas del vietnamita y el inglés no están garantizadas.
- No se dispone de información sobre sesgos, riesgo de alucinación o calidad subjetiva de las voces.
- La licencia del modelo es MIT, pero el códec MOSS-Audio-Tokenizer-Nano está bajo Apache-2.0: el uso comercial debe respetar ambas licencias.
- El archivo publicado está en f32, sin cuantizaciones alternativas, lo que aumenta el requisito de almacenamiento (repositorio de 2,6 GB) y ancho de banda.
- No se han publicado resultados de benchmarks que permitan verificar la calidad de síntesis frente a alternativas.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/rootonchair/zerotts-vi
- Checkpoints originales del backbone y tokenizador: https://huggingface.co/zeroweight-ai/ZeroTTS-GGUF
- Checkpoints originales de voces: https://huggingface.co/zeroweight-ai/ZeroTTS
- Códec MOSS-Audio-Tokenizer-Nano: https://huggingface.co/OpenMOSS-Team/MOSS-Audio-Tokenizer-Nano
- Repositorio vwedjat: https://github.com/dotieuthien/vwedjat
- PR con soporte del modelo: https://github.com/dotieuthien/vwedjat/pull/34
