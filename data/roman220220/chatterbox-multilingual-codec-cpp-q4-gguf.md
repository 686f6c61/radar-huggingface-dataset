# roman220220/chatterbox-multilingual-codec-cpp-Q4-GGUF

## Resumen

Chatterbox Multilingual en formato GGUF para codec.cpp es una cuantización del modelo de síntesis de voz (text-to-speech) de Resemble AI, preparada por el usuario roman220220 para su ejecución en CPU. El paquete distribuye dos ficheros GGUF: `t3.gguf` (el modelo T3, un transformer tipo Llama que convierte texto en tokens de voz, cuantizado a Q4_0) y `codec.gguf` (S3Gen, el decodificador que transforma los tokens en audio a 24 kHz, con matrices en Q8_0 y el resto en F32), junto con 38 voces predefinidas derivadas de hablantes de LibriTTS-R.

El conjunto completo ocupa 0,65 GB, lo que permite ejecutar síntesis de voz en hardware muy modesto: el autor reporta una prueba en un Mac mini de 2014 (Intel i5-4260U, 2 núcleos, AVX2) con un pico de 1,16 GB de memoria. Es relevante porque demuestra que un TTS multilingüe de calidad puede correr sin GPU, algo útil para sistemas embebidos, terminales y aplicaciones de accesibilidad.

El modelo base tiene 176.451.714 parámetros y soporta 23 idiomas. La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T3 (transformer tipo Llama, texto a tokens de voz) + S3Gen (decodificador de tokens a audio, 24 kHz) |
| Parametros totales | 176.451.714 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 (t3.gguf), Q8_0 + F32 (codec.gguf) |
| Idiomas soportados | ar, da, de, el, en, es, fi, fr, he, hi, it, ja, ko, ms, nl, no, pl, pt, ru, sv, sw, tr, zh |
| Licencia | MIT |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo se compone de dos etapas. La primera, T3, es un transformer de arquitectura tipo Llama que recibe texto y produce tokens de voz; en este paquete está cuantizado a Q4_0 (286 MB). La segunda, S3Gen, es el decodificador de tokens de voz a audio a 24 kHz, que emplea el decodificador de dos pasos de Chatterbox Turbo con matrices en Q8_0 y el resto en F32 (359 MB). Las 38 voces incluidas son ficheros GGUF de 164 KB cada uno, clonadas a partir de hablantes de LibriTTS-R (Koizumi et al. 2023, CC BY 4.0), cuyas grabaciones provienen de LibriVox y son de dominio público.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO en la información proporcionada. El modelo base es ResembleAI/chatterbox y ResembleAI/chatterbox-turbo. El autor indica que no se realizó una prueba de escucha ciega frente al modelo sin cuantizar.

## Capacidades

- Síntesis de voz (text-to-speech) multilingüe en 23 idiomas.
- Generación de audio a 24 kHz mediante el decodificador S3Gen.
- 38 voces predefinidas clonadas de hablantes de LibriTTS-R, seleccionables por identificador (por ejemplo, `libritts-1284`).
- Ejecución en CPU sin GPU, con un pico de memoria medido de 1,16 GB.
- Integración con codec.cpp para `codec.gguf` y con una versión de llama.cpp que conozca el tokenizador de Chatterbox Multilingual para `t3.gguf`.
- No incluye la parte de clonación de voz a partir de una grabación (480 MB omitidos); las voces nuevas deben crearse con el modelo completo.
- No se documentan capacidades de tool calling, agentes, visión ni audio de entrada.

## Casos de uso

- Lectura de texto en sistemas embebidos y terminales: el paquete permite convertir texto en voz en equipos sin GPU, como un Mac mini de 2014, usando el comando `say` de trinix o codec.cpp directamente.
- Accesibilidad en aplicaciones de escritorio: integrar la síntesis en lectores de pantalla o asistentes de voz para usuarios con discapacidad visual, aprovechando el bajo consumo de memoria.
- Automatización de avisos y notificaciones: generar mensajes de voz pregrabados dinámicamente para sistemas de monitorización, con la ventaja de funcionar en servidores de recursos limitados.
- Contenido multilingüe: producir locuciones en cualquiera de los 23 idiomas soportados (español, inglés, alemán, japonés, árabe, etc.) desde una única instalación.
- Pruebas y prototipado de pipelines de TTS: validar flujos de texto a audio en local antes de desplegar el modelo completo en producción.
- Generación de audio para entornos sin conexión: aplicaciones de campo o dispositivos aislados donde no es viable depender de servicios en la nube.
- Investigación sobre cuantización de modelos de voz: comparar el rendimiento del Q4_0/Q8_0 frente al modelo original, aunque el autor advierte que no se ha hecho una prueba de escucha ciega.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato medido por el autor es una prueba en un Mac mini de 2014 (i5-4260U, 2 núcleos, AVX2) con trinix: una frase en ruso de 5,2 s tardó 13,5 s en T3, 9,8 s en S3Gen y 4 s de carga, con un pico de 1,16 GB de memoria. whisper.cpp (modelo small) transcribió la frase palabra por palabra.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo está diseñado para ejecutarse en CPU.
- Memoria RAM: pico medido de 1,16 GB en la prueba del autor.
- GPU recomendadas: no disponible; no se requieren GPU.
- Cabe en hardware consumer: sí, incluso en un Intel i5-4260U de 2014 con AVX2.
- Opciones de despliegue: codec.cpp (para `codec.gguf`), llama.cpp con soporte del tokenizador de Chatterbox Multilingual (para `t3.gguf`), y el comando `say` de trinix en x86_64.
- Latencia y throughput: en el hardware de prueba, una frase de 5,2 s tardó aproximadamente 27,3 s en total (13,5 s T3 + 9,8 s S3Gen + 4 s de carga). El autor indica que es suficiente para leer texto, no para conversación en tiempo real.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros modelos en la información proporcionada. El modelo base es ResembleAI/chatterbox y ResembleAI/chatterbox-turbo (versiones sin cuantizar, MIT), que serían las alternativas naturales, pero no se han publicado métricas comparativas en esta ficha.

## Limitaciones y advertencias

- No se ha realizado una prueba de escucha ciega frente al modelo sin cuantizar; la calidad percibida no está validada.
- La parte de clonación de voz está omitida (480 MB); no se pueden crear voces nuevas con este paquete.
- La latencia es alta para conversación en tiempo real (aproximadamente 27 s para una frase de 5,2 s en CPU de 2014).
- `t3.gguf` requiere una versión de llama.cpp que conozca el tokenizador de Chatterbox Multilingual; llama.cpp 1.1.1 estándar no lo soporta.
- Las voces provienen de LibriTTS-R (CC BY 4.0), cuyas grabaciones son de dominio público; el fichero `voices/index.json` documenta el hablante y capítulo de cada una.
- No se documentan sesgos conocidos ni riesgos de alucinación específicos.
- La licencia MIT permite uso comercial, pero conviene verificar las condiciones de las voces derivadas de LibriTTS-R.
- No se dispone de información sobre el contexto máximo ni sobre el rendimiento en los 23 idiomas soportados.

## Enlaces

- Hugging Face: https://huggingface.co/roman220220/chatterbox-multilingual-codec-cpp-Q4-GGUF
- Modelo base: https://huggingface.co/ResembleAI/chatterbox
- codec.cpp: https://github.com/mybigday/codec.cpp
- trinix: https://trinixos.com
- LibriTTS-R: https://www.openslr.org/141/
