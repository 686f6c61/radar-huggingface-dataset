# rootonchair/zerotts-vi

## Resumen

ZeroTTS (Vietnamese) es un modelo de síntesis de voz (text-to-speech) zero-shot para vietnamita, con soporte de cambio de código a inglés, desarrollado por ZeroWeight AI y empaquetado en formato GGUF por el usuario rootonchair. El modelo genera audio a 48 kHz en estéreo (2 canales) a partir de texto y una voz de referencia de solo 10 vectores latentes, lo que permite clonar voces sin necesidad de un ajuste fino por hablante. Su arquitectura combina un backbone de 202,3 M de parámetros con el decodificador de un códec de audio (MOSS-Audio-Tokenizer-Nano, 11,0 M), sumando 213,4 M de parámetros totales.

La relevancia de esta ficha radica en que el modelo está pensado para streaming y despliegue local: la salida se produce en tramas de 12,5 por segundo (16 códigos de 1024 valores por trama), lo que facilita la generación incremental de audio. Incluye ocho voces predefinidas (`maichi`, `baotrang`, `kimoanh`, `giahuy`, `huuduc`, `quangminh`, `tiendat`, `hamy`) y se distribuye con licencia MIT para el backbone, tokenizador y voces, y Apache-2.0 para el códec.

El repositorio ocupa 1,7 GB y contiene un único fichero `zerotts.f32.gguf` con pesos en float32, lo que implica un despliegue más pesado en memoria que si se ofrecieran cuantizaciones reducidas. No se han publicado resultados de benchmarks ni métricas de calidad (MOS, WER) en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone con text encoder y global decoder (9 capas cada uno, 768 de ancho) y depth decoder (4 capas); decodificador del códec MOSS-Audio-Tokenizer-Nano |
| Parametros totales | 213.430.544 (202,3 M del backbone + 11,0 M del decodificador del códec) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada de texto de hasta 8192 tokens BPE; voz de referencia de 10 vectores latentes) |
| Tipos de cuantizacion | Solo f32 en el fichero publicado (`zerotts.f32.gguf`); no se ofrecen otras cuantizaciones |
| Idiomas soportados | Vietnamita (`vi`) con cambio de código a inglés |
| Licencia | MIT (backbone, tokenizador y voces) y Apache-2.0 (códec) |
| Formato de pesos | GGUF (377 tensores del backbone en f32 con nombres originales, 178 tensores del decodificador del códec en float32) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de dos etapas típica de los sistemas TTS neuronales modernos basados en códecs de audio. La primera etapa es un backbone de tipo transformer con un text encoder y un global decoder de 9 capas y 768 unidades de ancho cada uno, más un depth decoder de 4 capas. El text encoder procesa hasta 8192 tokens BPE; el global decoder y el depth decoder producen la representación latente del audio a partir del texto y de una voz de referencia codificada en 10 vectores latentes, lo que habilita la síntesis zero-shot con clonación de voz. La segunda etapa es el decodificador del códec MOSS-Audio-Tokenizer-Nano (11,0 M de parámetros), que convierte las tramas latentes en audio PCM a 48 kHz y 2 canales.

La salida se estructura en tramas de 16 códigos de 1024 valores cada una, a una tasa de 12,5 tramas por segundo, lo que da una tasa de bits efectiva de 1600 valores por segundo antes de la decodificación del códec. En el empaquetado GGUF se conservan los tensores y claves originales del backbone sin cambios, y del códec solo se mantiene el decodificador con la normalización de pesos de las proyecciones del cuantizador plegada. El fichero registra los hashes SHA-256 de los ficheros originales del backbone y del códec (`zerotts.source.*`) para trazabilidad. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Síntesis de voz zero-shot en vietnamita a partir de una voz de referencia de 10 vectores latentes.
- Cambio de código (code-switching) vietnamita-inglés dentro de la misma locución.
- Audio de salida a 48 kHz en estéreo (2 canales), con calidad de muestreo superior a la habitual en TTS (16 o 24 kHz).
- Generación en streaming: la salida se produce a 12,5 tramas por segundo, apta para reproducción incremental.
- Ocho voces predefinidas incluidas en el fichero GGUF: `maichi`, `baotrang`, `kimoanh`, `giahuy`, `huuduc`, `quangminh`, `tiendat`, `hamy`.
- Entrada de texto de hasta 8192 tokens BPE.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada.

## Casos de uso

- Audiolibros y narración en vietnamita: el modelo acepta textos de hasta 8192 tokens BPE y permite seleccionar entre ocho voces, lo que facilita narrar capítulos completos con una voz consistente y cambiar de voz por personaje.
- Clonación de voz para doblaje: con solo 10 vectores latentes de referencia se puede reproducir la voz de un locutor en nuevas locuciones, útil para doblar contenido en vietnamita manteniendo la identidad vocal.
- Asistentes de voz en streaming: la generación a 12,5 tramas por segundo y el formato GGUF permiten integrar el modelo en un pipeline de baja latencia que empieza a reproducir audio antes de completar la frase.
- Contenido educativo con términos técnicos en inglés: el soporte de code-switching vietnamita-inglés evita pronunciaciones forzadas en cursos, tutoriales y vídeos donde aparecen términos técnicos en inglés.
- Atención al cliente con voz de marca: las ocho voces predefinidas permiten fijar una voz corporativa estable para respuestas automáticas en vietnamita sin entrenar un modelo por cliente.
- Prototipado de aplicaciones TTS locales: al distribuirse en un único GGUF de 1,7 GB, se puede ejecutar en entornos sin acceso a la nube para pruebas de concepto de locuciones en vietnamita.
- Accesibilidad: generación de audio para personas con discapacidad visual a partir de documentos en vietnamita, con la ventaja de que el modelo corre en local y no requiere enviar el texto a un servicio externo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas objetivas como MOS, WER/CER, similitud de hablante (SECS) ni comparaciones con otros sistemas TTS.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero GGUF en f32 ocupa 1,7 GB, por lo que se necesita aproximadamente esa cantidad de memoria más el overhead de ejecución (estimación orientativa de 2 a 3 GB de VRAM en total).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; tarjetas como RTX 3060, RTX 4060 o superiores son suficientes. En entornos de servidor, A100, H100 o L4 no aportan ventaja significativa por el tamaño reducido del modelo, salvo por concurrencia.
- Cabe en GPU de consumo: sí, en modelos con 4 GB o más de VRAM; también puede ejecutarse en CPU con latencia mayor.
- Opciones de despliegue: el formato GGUF es compatible con llama.cpp y con motores derivados como Ollama, si bien la pipeline es text-to-speech y no de generación de texto, por lo que el soporte depende del runtime concreto. No se documentan integraciones con vLLM ni TGI.
- Latencia y throughput estimados: no disponibles. La tasa de tramas de 12,5 por segundo es una propiedad del formato de salida, no una medida de rendimiento en tiempo real.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada, por lo que la comparativa cuantitativa no está disponible. Como referencia cualitativa, los sistemas TTS zero-shot multilingües habituales (por ejemplo, familias como XTTS o F5-TTS) suelen operar a 16-24 kHz y con tamaños de parámetros en el rango de cientos de millones, mientras que ZeroTTS-VI destaca por su salida a 48 kHz estéreo y su empaquetado GGUF autocontenido; no obstante, no se han verificado métricas comparativas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al estar entrenado para vietnamita con code-switching a inglés, el rendimiento en otros idiomas no está garantizado.
- Riesgo de alucinación: en TTS se manifiesta como pronunciaciones incorrectas, omisiones o repeticiones de texto; no se han publicado métricas de fidelidad (WER/CER) que permitan cuantificarlo.
- Limitaciones de contexto o idioma: la entrada de texto está limitada a 8192 tokens BPE y el modelo solo cubre vietnamita (con inglés como código secundario); no hay soporte documentado para otros idiomas.
- Restricciones de licencia: el backbone, el tokenizador y las voces son MIT, pero el códec es Apache-2.0; hay que cumplir ambas licencias al redistribuir, incluyendo avisos de copyright y la licencia Apache-2.0 para el decodificador del códec.
- Solo se publica una cuantización f32: no hay versiones f16, q8 o q4, lo que incrementa el uso de memoria y el ancho de banda frente a alternativas cuantizadas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el empaquetado GGUF es de un tercero (rootonchair) sobre los checkpoints originales de ZeroWeight AI; conviene verificar los hashes `zerotts.source.*` antes de usarlo en producción.
- No se documentan métricas de calidad subjetiva (MOS) ni pruebas de robustez ante textos largos o con caracteres especiales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/rootonchair/zerotts-vi
- Checkpoints originales del backbone, tokenizador y voces: https://huggingface.co/zeroweight-ai/ZeroTTS-GGUF
- Códec MOSS-Audio-Tokenizer-Nano: https://huggingface.co/OpenMOSS-Team/MOSS-Audio-Tokenizer-Nano
