# sakasegawa/Irodori-TTS-v5-Small-GGUF

## Resumen

Irodori-TTS-v5-Small-GGUF es la conversión al formato GGUF propietario de speech.cpp del modelo de síntesis de voz Irodori-TTS v5-Small, desarrollado originalmente por Aratako. El modelo base es un sistema text-to-speech de aproximadamente 1.280 millones de parámetros (1.3B) especializado en japonés, que incorpora además el códec de audio Semantic-DACVAE-Japanese-32dim como componente integrado. Esta versión GGUF ha sido empaquetada por el usuario sakasegawa para su uso exclusivo con el runtime speech.cpp 0.15.0 o superior.

La relevancia de esta ficha radica en que no se trata de un GGUF estándar compatible con llama.cpp, LM Studio u Ollama, sino de un formato propio de speech.cpp que incluye tanto el modelo como el códec en un único archivo. El modelo permite tres modos de control de voz: clonación a partir de una grabación de referencia, descripción de la voz mediante texto libre (`voice_caption`) e instrucciones de estilo de habla (`instructions`), además de etiquetas insertadas en el propio texto para dirigir la interpretación de cada fragmento.

El modelo está pensado para generar audio en japonés con un máximo de aproximadamente un minuto por petición, con muestreo por defecto de 40 pasos Euler y guiado según la implementación oficial. Su licencia MIT y su tamaño contenido (1.1-2.75 GB según cuantización) lo hacen apto para despliegue en hardware de consumo, aunque condicionado al uso del runtime speech.cpp.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de difusión para TTS (sampling Euler, 40 pasos por defecto) con codificador de texto, codificador de caption, codificador de estilo, codificador de hablante, codificador de prefijo y códec Semantic-DACVAE-Japanese-32dim |
| Parámetros totales | 1.279.598.980 (1.3B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (párrafos de hasta un minuto de audio por petición) |
| Tipos de cuantización | F16, Q8_0, Q6_K, Q5_K, Q4_K |
| Idiomas soportados | Japonés (ja) |
| Licencia | MIT (modelo y códec); el modelo base del códec usa Apache 2.0 |
| Formato de pesos | GGUF específico de speech.cpp (no compatible con llama.cpp, LM Studio ni Ollama) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del transformer subyacente ni los datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO). Lo que sí se documenta es el pipeline de inferencia: el modelo integra en un único archivo GGUF el modelo generativo de 1.3B y el códec de audio Semantic-DACVAE-Japanese-32dim a 48 kHz. La síntesis se realiza mediante muestreo con 40 pasos Euler por defecto y guiado conforme a la implementación oficial, aunque una petición puede sobrescribir el número de pasos mediante el parámetro `steps`.

El proceso de conversión a GGUF incluye verificaciones de precisión por etapas contra los tensores de la implementación oficial en float32 sobre CPU. En los archivos Q6_K, Q5_K y Q4_K, las matrices cuyas filas no son bloques completos de 256 valores se almacenan en Q8_0, y las proyecciones down del FFN de los codificadores de hablante y de prefijo, cuyas filas no son bloques completos de 32, se mantienen en F16.

## Capacidades

- Síntesis de voz en japonés a partir de texto, con salida de audio a 48 kHz mediante el códec integrado.
- Clonación de voz a partir de una grabación de referencia WAVE de hasta 120 segundos.
- Creación de archivos de voz reutilizables mediante `speech voice`, que codifica una o varias referencias en un archivo `.voice.gguf`.
- Descripción de la voz mediante texto libre con `voice_caption` (por ejemplo, "hombre de mediana edad de voz baja y tranquila").
- Control del estilo de habla mediante `instructions` (por ejemplo, "de forma calmada y lenta").
- Etiquetas insertadas en el texto para dirigir la interpretación de fragmentos concretos (por ejemplo, etiquetas de susurro o de narración medida).
- Continuación de una grabación previa manteniendo su voz, mediante `--original-audio` y `--original-text`.
- Modo de voz `none`, en el que el modelo elige la voz o la deriva de `voice_caption`.
- Servidor HTTP con API compatible con la API de voz de OpenAI mediante `speech serve`.
- Interoperabilidad de archivos de voz entre Irodori-TTS v4.1 y v5, gracias al hash del códec incluido en el archivo de voz.

## Casos de uso

- Audiolibros y narración en japonés: el modelo acepta párrafos de hasta un minuto por petición y permite dirigir la interpretación con etiquetas y con `instructions`, lo que facilita mantener un estilo narrativo consistente a lo largo de un texto largo troceado en párrafos.
- Clonación de voz para doblaje o contenido personal: a partir de una grabación de referencia de hasta 120 segundos se genera un archivo de voz reutilizable que puede aplicarse a nuevos textos, útil para creadores que quieran mantener una voz consistente entre episodios.
- Continuidad de audio en producción: la opción de continuar una grabación existente con su misma voz permite encadenar segmentos generados y ampliar locuciones ya publicadas sin regrabar.
- Asistentes de voz y atención al cliente en japonés: el servidor HTTP con API compatible con OpenAI permite integrar la síntesis en un backend existente que ya consuma dicha interfaz, sirviendo respuestas habladas en japonés.
- Accesibilidad y lectura de contenido: conversión de artículos, documentación o mensajes a audio en japonés con control del estilo de locución, útil para aplicaciones de lectura por voz.
- Prototipado de voces en desarrollo de videojuegos o aplicaciones: el modo `voice_caption` permite generar voces descritas en texto sin necesidad de disponer de grabaciones de referencia, agilizando la creación de maquetas de audio.
- Pruebas de localización al japonés: generación rápida de pistas de voz para validar la duración y el tono de guiones traducidos antes de contratar grabaciones definitivas.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MOS, WER, similitud de hablante). Sí incluye una tabla de verificación de precisión numérica por etapas frente a la implementación oficial en float32 sobre CPU:

| Comprobación | CPU, F32 | Metal, F32 | RTX 2080, Vulkan |
|---|---|---|---|
| Texto y captions | 110 dB SNR | 63 dB | 62 dB en F32 y con F16 |
| Cada paso de muestreo | 86 dB o más | 30 dB o más | 3 (dato truncado en la información disponible) |

No se han publicado resultados de benchmarks de calidad de audio en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1.1 GB con Q4_K, 1.25 GB con Q5_K, 1.39 GB con Q6_K, 1.66 GB con Q8_0 y 2.75 GB con F16, según el tamaño de cada archivo (incluye el códec en F32).
- GPU recomendadas: no se especifican modelos concretos; la verificación de precisión se realizó sobre Metal (Apple) y sobre una RTX 2080 con Vulkan.
- Cabe en GPU de consumo: sí, todas las cuantizaciones caben en GPUs de consumo con al menos 3-4 GB de VRAM libre, dado el tamaño de los archivos.
- Opciones de despliegue: exclusivamente speech.cpp 0.15.0 o superior, mediante los comandos `speech tts`, `speech voice` y `speech serve`. No es compatible con llama.cpp, LM Studio, Ollama ni otros runtimes que lean GGUF estándar.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de rendimiento ni de especificaciones de modelos comparables de la misma categoría (TTS en japonés de tamaño similar) que permitan una comparación rigurosa. La comparación se limita a aspectos estructurales conocidos del propio ecosistema:

| Modelo | Parámetros | Contexto | Licencia | Formato / runtime |
|---|---|---|---|---|
| Irodori-TTS-v5-Small (GGUF, esta ficha) | 1.3B | No disponible (audio de hasta 1 min por petición) | MIT | GGUF propio de speech.cpp |
| Irodori-TTS v4.1 | No disponible | No disponible | No disponible | Runtime oficial de Irodori-TTS (compatible con archivos de voz de v5) |
| Alternativas TTS en japonés de tamaño similar | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Solo genera voz en japonés; no se documenta soporte de otros idiomas.
- El formato GGUF es específico de speech.cpp: no funciona en llama.cpp, LM Studio, Ollama ni otras herramientas que lean GGUF estándar. Requiere speech.cpp 0.15.0 o superior.
- El modelo está pensado para párrafos de hasta un minuto de audio por petición; textos más largos deben trocearse.
- La clonación de voz a partir de grabaciones de referencia plantea riesgos de uso indebido (suplantación de identidad, deepfakes de audio); la licencia MIT no impone restricciones de uso, por lo que la responsabilidad ética y legal recae en el desplegador.
- No se han publicado datos de sesgos, tasas de alucinación ni evaluaciones de calidad subjetiva (MOS) en la información disponible.
- Las verificaciones de precisión en Metal y Vulkan muestran una SNR notablemente inferior a la de CPU en F32 (30 dB frente a 86 dB o más por paso de muestreo), lo que puede afectar a la fidelidad en determinados backends.
- El modelo base del códec usa licencia Apache 2.0, distinta de la MIT del modelo; conviene revisar ambas licencias antes de su uso comercial.
- La fecha de creación del repositorio indicada en la información (2026-12-08) debe tratarse con cautela.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sakasegawa/Irodori-TTS-v5-Small-GGUF
- Modelo base: https://huggingface.co/Aratako/Irodori-TTS-v5-Small
- Códec base: https://huggingface.co/Aratako/Semantic-DACVAE-Japanese-32dim
- Repositorio oficial de Irodori-TTS: https://github.com/Aratako/Irodori-TTS
- Runtime speech.cpp: https://github.com/nyosegawa/speech.cpp
- Instalación de speech.cpp: https://github.com/nyosegawa/speech.cpp#install
- Documentación del modelo en speech.cpp: https://github.com/nyosegawa/speech.cpp/blob/main/docs/models/irodori-tts.md#irodori-tts-v5
- Documentación de la línea de comandos: https://github.com/nyosegawa/speech.cpp/blob/main/docs/cli.md
- Documentación del servidor: https://github.com/nyosegawa/speech.cpp/blob/main/docs/server.md
