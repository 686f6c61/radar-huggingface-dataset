# ttsfree/mirror-simulacra-inc-chibi-tts

## Resumen

chibi-tts es un sintetizador de voz en japones de tamano muy reducido (4,53 millones de parametros) desarrollado por simulacra-inc. Convierte texto en audio de 24 kHz con dos voces, yamato y mio, y se apoya en chibi-yomi, un modulo separado que resuelve lecturas y acentos del japones. La arquitectura combina un transformer con un modelo source-filter, y los pesos se distribuyen en float32 (safetensors) y en GGUF int8/int4 para ejecucion en navegador mediante chibi-runtime.

El modelo no aprende directamente de grabaciones humanas: se destila del habla generada por Irodori-TTS v4.1-Small, un modelo mayor de Aratako, y el codigo de entrenamiento e inferencia es publico. Su relevancia practica esta en el coste de despliegue: los ficheros GGUF pesan 5,1 MB (int8) y 3,1 MB (int4), lo que permite sintesis local en el navegador sin servidor, con velocidades de 103,2 y 105,4 veces tiempo real en Chrome sobre un Apple M5.

La ficha que sigue corresponde al espejo publicado por ttsfree en Hugging Face (ID `ttsfree/mirror-simulacra-inc-chibi-tts`), que replica sin modificaciones el fichero `chibi-runtime/chibi-tts-int4.gguf` del repositorio original `simulacra-inc/chibi-tts`, fijado en la revision `f1d97065f3bd87586e2af41aef24e9acc8569c95`. La licencia declarada es Apache-2.0 y todos los derechos pertenecen a los autores originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con modelo source-filter (TTS) |
| Parametros totales | 4.533.067 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada por frase) |
| Tipos de cuantizacion | float32 (safetensors), int8 (GGUF), int4 (GGUF) |
| Idiomas soportados | Japones (ja); lecturas de palabras en ingles mediante el diccionario de chibi-yomi |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y GGUF (solo para chibi-runtime) |

## Arquitectura y entrenamiento

chibi-tts es un modelo de sintesis de voz texto-a-voz de 4,5 M de parametros que genera audio a 24 kHz. Combina un transformer con un componente source-filter, lo que explica tanto el tamano reducido como la velocidad de inferencia. El texto no se procesa de forma autonoma: chibi-yomi (modelo aparte) proporciona las lecturas y los acentos antes de la sintesis, y el resultado se decodifica a onda de audio con las dos voces entrenadas, yamato y mio.

El entrenamiento es enteramente sintetico y destilado. Las frases provienen de datos generados por un LLM bajo licencia CC0 1.0; el audio de entrenamiento es salida de Irodori-TTS v4.1-Small con el codec Semantic-DACVAE-Japanese-32dim (MIT) de Aratako, en las voces yamato y mio disenadas a partir de captions textuales. La verificacion de los clips paso por japanese-hubert-base-phoneme-ctc-v4 (CER y alineamiento de fonemas), torchfcpe (seguimiento de tono) y Qwen3-ASR-1.7B (segunda comprobacion de errores de lectura); las lecturas y acentos de las frases se obtuvieron con Haqumei 0.12.4. El codigo parte de tiny-voca (Apache-2.0). No se documenta RLHF ni DPO.

## Capacidades

- Sintesis de voz texto-a-voz en japones con salida de audio a 24 kHz.
- Dos voces seleccionables: yamato y mio.
- Resolucion de lecturas y acentos en japones mediante chibi-yomi (requerido en inferencia).
- Diccionario de palabras en ingles incluido en chibi-yomi para tratar prestamos y terminos en latin.
- Inferencia en Python mediante el paquete `chibi_tts` y en navegador mediante `chibi-runtime` (npm).
- Carga de pesos int8 e int4 (GGUF) pensada para ejecucion en el navegador con cache local.
- Extraccion de voces nuevas fuera de yamato y mio con `chibi-tts add-voice` a partir de grabaciones, usando el estado de entrenamiento bajo `base/`.
- No soporta tool calling, agentes, vision, audio de entrada ni modo de razonamiento.

## Casos de uso

- Lectura de paginas web en japones: el modelo puede integrarse via chibi-runtime en una extension de navegador que lea articulos con las voces yamato o mio; el peso int4 de 3,1 MB y la velocidad >100x tiempo real permiten voz local sin servidor.
- Gestion de contenidos en el navegador: reproductores de audio para listas de articulos o foros japoneses generados en cliente, con cache de los ficheros GGUF en IndexedDB para evitar descargas repetidas.
- Asistentes de voz embebidos en japonés: prototipos de agentes locales que devuelvan respuestas habladas en una interfaz web, con latencia baja al no depender de una API TTS remota.
- Aplicaciones educativas de japones: reproduccion de frases con lectura y acento controlados por chibi-yomi, con seleccion de voz entre yamato y mio para contrastar estilos.
- Generacion de voz para videojuegos o demos independientes: sintesis por frases en pipelines fuera de línea, aprovechando los 24 kHz de salida y el bajo coste de almacenamiento de las voces.
- Clonacion ligera de voz propia para uso personal: con `chibi-tts add-voice` y los 1.120 clips de `replay/` bajo `base/`, se puede ajustar una voz nueva a partir de grabaciones, manteniendo el propio modelo base para el resto de la infraestructura.
- Accesibilidad en interfaces web japonesas: lectura de avisos, formularios y notificaciones en cliente, sin necesidad de transporte de datos a terceros.

## Benchmarks y rendimiento

Las mediciones publicadas en la model card original se obtuvieron con un reconocedor de fonemas sobre las 191 frases de test reservadas, comparando la secuencia reconocida con la lectura de chibi-yomi (sin usar el texto como entrada):

| Tasa de error de fonemas | yamato | mio |
|---|---:|---:|
| chibi-tts | 0,43 % | 0,73 % |
| Irodori-TTS v4.1-Small (modelo maestro) | 0,67 % | 1,29 % |

Velocidad medida en Chrome sobre Apple M5 con chibi-runtime (lectura con chibi-yomi y sintesis incluidas): 103,2 veces tiempo real con yamato y 105,4 veces tiempo real con mio. No hay resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de texto, por ser un modelo exclusivamente TTS.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint float32 pesa 18,2 MB; los GGUF int8 e int4 pesan 5,1 MB y 3,1 MB. Con esa huella cabe en cualquier GPU consumer y en memoria de CPU.
- GPU recomendadas: no hay requisito de GPU dedicada; el checkpoint float32 cabe en cualquier tarjeta con >=1 GB de VRAM. El camino "oficial" en navegador y el paquete Python son CPU-first.
- Cabida en consumer GPU: si, en todas las consumer actuales (RTX 3060, RTX 4090, Apple Silicon, integradas) por el tamano de los pesos; el cuello de botella es la sintesis, no la memoria.
- Opciones de despliegue: paquete Python `chibi-tts` (junto a `chibi-yomi`) para servidor, y `chibi-runtime` (npm) para navegador con carga de los GGUF. No hay soporte documentado en vLLM, llama.cpp, Ollama ni TGI, porque el formato GGUF se consume solo con chibi-runtime.
- Latencia y throughput: >100 veces tiempo real en Chrome sobre Apple M5; no se han publicado cifras para GPU dedicada ni CPU de escritorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento TTS (PER) | Licencia | Disponibilidad |
|---|---|---|---|---|
| chibi-tts | 4,53 M | No disponible | 0,43 % (yamato) / 0,73 % (mio) | Apache-2.0 | Hugging Face, npm, Python |
| Irodori-TTS v4.1-Small | No disponible | No disponible | 0,67 % (yamato) / 1,29 % (mio) | No disponible en la informacion | Hugging Face (Aratako) |
| Semantic-DACVAE-Japanese-32dim | No disponible | No disponible | No aplica (codec) | MIT | Hugging Face (Aratako) |
| Phonon 40M (Gradium) | ~40 M | No disponible | No disponible | CC BY-NC 4.0 (no comercial) | Referenciado en el ecosistema TTSFree4U |

Nota: la comparacion se limita a los modelos citados en la model card del espejo; no hay datos suficientes para contrastar con otras familias TTS en espanol o multilingues.

## Limitaciones y advertencias

- Idioma: solo japones. Si se alimenta texto en otro alfabeto sin este soportado por chibi-yomi y su diccionario de ingles, el resultado es impredecible.
- Entrada de texto: el modelo no lee texto por si mismo; sin chibi-yomi y su `words.tsv` no hay lectura ni acentos, por lo que ambos componentes deben desplegarse juntos.
- Dependencia de formato: los ficheros GGUF solo los interpreta chibi-runtime; no se pueden cargar con llama.cpp u otros runtimes GGUF.
- Dependencia de origen: los pesos derivan de Irodori-TTS v4.1-Small y de Semantic-DACVAE-Japanese-32dim; las licencias de los componentes originales (MIT en el caso del codec) siguen aplicando a los derechos de terceros, aunque el espejo declare Apache-2.0. Confirmar con el repositorio original antes de uso comercial.
- Marca de agua: la salida oficial de Irodori-TTS lleva marca SilentCipher; no se documenta si chibi-tts la conserva ni si la eliminacion de la marca de agua tiene implicaciones legales.
- Voces: solo yamato y mio preentrenadas. Ampliarlas exige `chibi-tts add-voice` y el material bajo `base/`, con coste de entrenamiento adicional y sin datos publicados de calidad para voces nuevas.
- Espejo: el repositorio `ttsfree/mirror-simulacra-inc-chibi-tts` tiene 0 descargas y 0 likes en el momento de redactar; el autor del espejo no añade ninguna licencia propia. En caso de discrepancias, prevalece el repositorio original.
- Sin datos de sesgo, alucinacion o calidad de voz fuera del conjunto de test de 191 frases; la PER reportada no mide naturalidad prosodica.
- Uso comercial con los componentes premium del ecosistema TTSFree4U (Phonon 40M, CC BY-NC 4.0) queda excluido; si se combina chibi-tts con ese ecosistema, revisar la licencia de cada pieza por separado.

## Enlaces

- Repositorio espejo en Hugging Face: https://huggingface.co/ttsfree/mirror-simulacra-inc-chibi-tts
- Repositorio original: https://huggingface.co/simulacra-inc/chibi-tts
- Repositorio chibi-yomi: https://huggingface.co/simulacra-inc/chibi-yomi
- Codigo de chibi-tts (GitHub): https://github.com/simulacra-inc/chibi-tts
- Runtime de navegador (GitHub): https://github.com/simulacra-inc/chibi-runtime
- Paquete npm chibi-runtime: https://www.npmjs.com/package/chibi-runtime
- Modelo maestro Irodori-TTS v4.1-Small: https://huggingface.co/Aratako/Irodori-TTS-v4.1-Small
- Codec Semantic-DACVAE-Japanese-32dim: https://huggingface.co/Aratako/Semantic-DACVAE-Japanese-32dim
- Reconocedor de fonemas japanese-hubert-base-phoneme-ctc-v4: https://huggingface.co/prj-beatrice/japanese-hubert-base-phoneme-ctc-v4
- Qwen3-ASR-1.7B (verificacion): https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- torchfcpe: https://github.com/CNChTu/FCPE
- Haqumei (lecturas y acentos): https://github.com/o24s/haqumei
- tiny-voca (origen del codigo): https://github.com/n4ze3m/tiny-voca
- Aplicacion TTSFree4U: https://ttsfree4u.vercel.app
