# rootonchair/zerotts-vi

## Resumen

ZeroTTS (Vietnamese) es un modelo de síntesis de voz (text-to-speech) zero-shot para vietnamita, con soporte de cambio de código a inglés, a 48 kHz y dos canales. Lo ha entrenado ZeroWeight AI y esta ficha corresponde a la conversión a GGUF publicada por el usuario rootonchair (repo `rootonchair/zerotts-vi`). El modelo resuelve la generación de voz natural en vietnamita a partir de texto y de una referencia de voz de solo 10 vectores latentes, sin necesidad de reentrenamiento por hablante.

La arquitectura combina un codificador de texto y un decodificador global de 9 capas cada uno con anchura 768, más un decodificador de profundidad de 4 capas, que alimentan el decodificador del códec MOSS-Audio-Tokenizer-Nano del equipo OpenMOSS. El total de parámetros es de 213,4 M (202,3 M del backbone y 11,0 M del decodificador del códec), con una ventana de texto de 8192 tokens BPE. El modelo genera 16 códigos de 1024 por trama a 12,5 tramas por segundo, lo que permite streaming de audio.

Su relevancia actual radica en que ofrece TTS zero-shot de alta fidelidad (48 kHz estéreo) para un idioma con poca cobertura en modelos abiertos, en un único archivo GGUF de 2,6 GB con pesos en float32 y licencia MIT para el backbone, tokenizer y voces (Apache-2.0 para el códec).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Codificador de texto y decodificador global (9 capas cada uno, 768 de anchura), decodificador de profundidad (4 capas) y decodificador del códec MOSS-Audio-Tokenizer-Nano |
| Parámetros totales | 213,4 M (202,3 M backbone + 11,0 M decodificador del códec) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 8192 tokens BPE de texto de entrada; referencia de voz de 10 vectores latentes |
| Tipos de cuantización | GGUF en float32 (f32); no se documentan otras cuantizaciones |
| Idiomas soportados | Vietnamita (vi) con cambio de código a inglés |
| Licencia | MIT (backbone, tokenizer y voces) y Apache-2.0 (códec) |
| Formato de pesos | GGUF (`zerotts.f32.gguf`, 377 tensores de backbone + 178 del decodificador del códec) |
| Frecuencia de salida | 48 kHz, 2 canales |
| Voces incluidas | `maichi`, `baotrang`, `kimoanh`, `giahuy`, `huuduc`, `quangminh`, `tiendat`, `hamy` |

## Arquitectura y entrenamiento

El modelo sigue un esquema de TTS neural basado en códecs de audio discretos. Un codificador de texto procesa hasta 8192 tokens BPE y, junto con una referencia de voz representada como 10 vectores latentes, alimenta un decodificador global de 9 capas (768 de anchura) y un decodificador de profundidad de 4 capas. La salida son 16 códigos de 1024 valores por trama a una tasa de 12,5 tramas por segundo, que el decodificador del códec MOSS-Audio-Tokenizer-Nano convierte en audio de 48 kHz y dos canales.

En la conversión a GGUF se conservan las claves y tensores originales del backbone sin cambios y, del códec, solo se mantiene el decodificador con la normalización de pesos de las proyecciones del cuantizador plegada. El archivo GGUF registra el sha256 de los ficheros originales de backbone, códec y latentes de voz bajo claves `zerotts.source.*`, lo que permite verificar la procedencia. No se documentan en la model card el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Síntesis de voz zero-shot en vietnamita a partir de una referencia de voz de 10 vectores latentes.
- Cambio de código (code-switching) entre vietnamita e inglés dentro de la misma locución.
- Audio de salida a 48 kHz en dos canales.
- Streaming: la tasa de 12,5 tramas por segundo y la estructura por tramas permiten generación incremental de audio.
- Ocho voces predefinidas incluidas en el propio GGUF (`maichi`, `baotrang`, `kimoanh`, `giahuy`, `huuduc`, `quangminh`, `tiendat`, `hamy`).
- Entrada de texto de hasta 8192 tokens BPE.
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada ni modo de razonamiento.

## Casos de uso

- Audiolibros y narración en vietnamita: el modelo acepta textos de hasta 8192 tokens BPE y permite seleccionar entre ocho voces, lo que facilita narrar capítulos largos con una voz consistente y cambiar de voz por personaje.
- Atención al cliente con voz sintética: las ocho voces predefinidas permiten asignar timbres distintos a flujos de soporte; el streaming a 12,5 tramas por segundo reduce la latencia percibida en respuestas habladas.
- Doblaje y locución con cambio de código: al soportar vietnamita con inserción de inglés, es adecuado para contenido técnico o comercial donde aparecen términos en inglés sin traducir.
- Generación de avisos y locuciones dinámicas: integrado en un backend que reciba texto de un sistema (notificaciones, alertas, mensajes de estado) y devuelva audio a 48 kHz estéreo listo para difusión.
- Prototipado de asistentes de voz en vietnamita: al ser un GGUF de 2,6 GB con pesos float32, se puede cargar en entornos de desarrollo para evaluar calidad de voz antes de invertir en infraestructura.
- Accesibilidad y lectura de contenidos: conversión de artículos o documentación en vietnamita a audio para usuarios con discapacidad visual, aprovechando la ventana de 8192 tokens para procesar secciones completas.
- Investigación en TTS zero-shot: la referencia de voz de solo 10 vectores latentes y la licencia MIT del backbone facilitan experimentos de clonación de voz y evaluación comparativa con otros códecs.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF en float32 ocupa 2,6 GB en disco; en memoria se requiere aproximadamente esa cifra más el estado de inferencia y los búferes de audio, por lo que un presupuesto de 4 a 6 GB de VRAM es razonable para el modelo en f32.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM; tarjetas como RTX 3060, RTX 4060 o superiores son suficientes. Para despliegue en servidor, A100 o H100 no son necesarias dado el tamaño del modelo.
- Cabe en GPU de consumo: sí, en tarjetas consumer con 6 GB o más de VRAM.
- Opciones de despliegue: al distribuirse como GGUF, es compatible con llama.cpp y con runtimes que carguen GGUF; no se documenta soporte específico de vLLM, TGI u Ollama en la información disponible.
- Latencia y throughput estimados: no disponibles. La tasa de 12,5 tramas por segundo del códec define la cadencia de generación de audio, pero no se publican cifras de latencia extremo a extremo.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la información proporcionada. A modo de referencia estructural, se puede contrastar con otros sistemas de TTS zero-shot abiertos, aunque sin cifras de rendimiento verificadas:

| Modelo | Parámetros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| ZeroTTS (Vietnamese) | 213,4 M | 8192 tokens BPE + 10 vectores de voz | MIT (backbone) / Apache-2.0 (códec) | GGUF en Hugging Face |
| Alternativas de TTS zero-shot | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El modelo está entrenado únicamente para vietnamita con cambio de código a inglés; no se garantiza calidad en otros idiomas.
- No se documentan sesgos conocidos, pero al ser un modelo de voz entrenado con datos de hablantes concretos puede heredar sesgos de pronunciación, acento y prosodia de esos datos.
- Riesgo de alucinación en TTS: el modelo puede generar audio plausible pero incorrecto en textos ambiguos, con números, siglas o nombres propios poco representados.
- La ventana de 8192 tokens BPE limita la longitud de texto por petición; textos más largos deben trocearse y gestionar la continuidad de la voz.
- Solo se ofrece cuantización float32 en el repositorio; no hay versiones cuantizadas a menor precisión que reduzcan el uso de memoria, lo que limita el despliegue en dispositivos muy restringidos.
- La licencia es MIT para backbone, tokenizer y voces, y Apache-2.0 para el códec; es necesario cumplir ambas al redistribuir o usar comercialmente.
- El repo tiene 181 descargas y 0 likes en el momento de la consulta, por lo que la validación comunitaria es escasa.
- No se documentan métricas de calidad (MOS, WER, similitud de hablante) ni pruebas de latencia en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/rootonchair/zerotts-vi
- Checkpoints originales del backbone y tokenizer: https://huggingface.co/zeroweight-ai/ZeroTTS-GGUF
- Checkpoints originales de voces: https://huggingface.co/zeroweight-ai/ZeroTTS
- Códec MOSS-Audio-Tokenizer-Nano: https://huggingface.co/OpenMOSS-Team/MOSS-Audio-Tokenizer-Nano
