# tyrannyme/firecrest

## Resumen

Firecrest es un sintetizador de voz en ingles desarrollado por Tyranny y escrito en Blood, un lenguaje de programacion propio del autor del modelo. El objetivo declarado es investigar la velocidad de sintesis en un unico nucleo de CPU manteniendo una calidad de voz natural, y el resultado es un paquete completo (programa, voz y listas de palabras) de 3,4 MB sin comprimir que no requiere GPU ni conexion de red.

El modelo se distribuye como biblioteca nativa con cabecera C, una CLI, un wheel de Python (`firecrest-tts`) y una demo web, y genera audio a 24 kHz mono en formato de 16 bits. Segun la model card, alcanza 2.493x tiempo real con AVX-512 en un Ryzen 9 7900X, 1.573x en modo AVX2 y 3.618x en un Apple M5 Max, con un tiempo hasta el primer sonido de entre 0,16 ms y 0,58 ms.

Su relevancia es nicho pero concreta: ofrece sintesis de voz en CPU mucho mas rapida que los modelos TTS neuronales habituales, con un peso de 3,4 MB y licencia Apache-2.0 sobre los propios pesos, lo que lo hace util para sistemas embebidos, lectura en tiempo real y aplicaciones sin GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (implementacion nativa en el lenguaje Blood; la model card no detalla si es neuronal, concatenativa o hibrida) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No aplica (modelo de text-to-speech) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 (incluidos los pesos) |
| Formato de pesos | Distribucion como archivo empaquetado propio del motor Blood; no se publican ficheros safetensors ni GGUF |

## Arquitectura y entrenamiento

La informacion disponible no especifica la arquitectura interna del modelo. La model card describe unicamente que Firecrest es una voz escrita en el lenguaje Blood, publicada como programa Linux, voz y listas de palabras en un archivo de 3,4 MB sin comprimir, y que se ejecuta en Linux (x86-64 con AVX2 y glibc 2.34+), Windows (x86-64 con AVX2), macOS 15+ sobre Apple Silicon M1 o superior y en el navegador.

No se detallan datos de entrenamiento, numero de tokens, composicion del corpus, uso de RLHF o DPO, ni innovaciones tecnicas concretas como decodificacion especulativa. Si se mencionan mecanismos de control de pronunciacion: marcado de silabas entre llaves con la silaba acentuada en mayusculas (`Loughborough{LUF-bruh}`), diccionarios de palabras personalizados mediante `--words` y soporte del alfabeto fonetico CMU.

## Capacidades

- Sintesis de texto a voz en ingles con salida de audio a 24 kHz, mono, muestras de 16 bits.
- Ejecucion en CPU sin GPU ni red; la model card reporta velocidades de 1.261x a 3.618x tiempo real segun la maquina.
- Lectura de numeros, horas y divisas (la model card incluye una muestra con "7:45 a.m.", "platform 12" y "$38.50").
- Control de pronunciacion mediante transcripcion silabica inline con acentos en mayusculas.
- Diccionarios de pronunciacion externos (`--words`) con formato de nombre por linea y dos espacios antes de la transcripcion.
- Soporte del alfabeto fonetico CMU.
- Interfaz de linea de comandos para generar WAV desde texto o desde un fichero (`-f book.txt -o book.wav`).
- Paquete Python `firecrest-tts` con API de sintesis a fichero (`save`) y en streaming de bytes (`stream`).
- Libreria C con cabecera para integracion nativa y ejemplo de uso en Blood.
- Demo web con seis frases y comparacion de pronunciacion.
- No se documentan capacidades de vision, audio de entrada, tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Lectura de documentos largos en servidores sin GPU: la CLI acepta un fichero de texto (`-f book.txt -o book.wav`) y sintetiza a mas de 1.200x tiempo real en un nucleo de Ryzen 7 5700X, idoneo para audiolibros o boletines generados por lotes.
- Asistentes de voz locales en escritorio: con un tiempo hasta el primer sonido de 0,16 ms en Apple M4 y 0,38 ms en Ryzen 9 7900X, la latencia de arranque de la locucion es despreciable frente a la de un motor neuronal alojado en la nube.
- Sistemas embebidos o appliances sin GPU: el paquete completo ocupa 3,4 MB, por lo que cabe en dispositivos con memoria limitada que no pueden cargar modelos TTS de cientos de megabytes.
- Notificaciones e interfaces accesibles en aplicaciones de escritorio: el wheel de Python `firecrest-tts` no depende de otros paquetes y permite integrar locuciones en aplicaciones Linux, Windows o macOS sin red.
- Correccion de pronunciacion de nombres propios y jerga tecnica: el marcado `PostgreSQL{POHST-gres-Q-L}` y los diccionarios `--words` resuelven nombres de producto o de persona sin reentrenar el modelo.
- Sintesis en streaming para respuesta en tiempo real: el metodo `stream` devuelve bytes PCM de 16 bits mono a 24 kHz de forma incremental, util para reproducir mientras se genera.
- Lectura de facturas, horarios y avisos con cifras: la model card incluye muestras especificas de horas, plataformas y precios que indican que el modelo normaliza numerales.
- Demo o servicio web ligero: la existencia de la demo en Hugging Face Spaces indica que puede ejecutarse en el navegador, util para pruebas rapidas de calidad antes de desplegar.

## Benchmarks y rendimiento

La model card publica comparativas de velocidad y de calidad subjetiva estimada con NISQA v2 y UTMOS, medidas en un nucleo de Ryzen 9 7900X:

| Modelo | Velocidad | Primer sonido | Tamano | NISQA v2 | UTMOS |
|---|---:|---:|---:|---:|---:|
| Firecrest | 2.493x | 0,38 ms | 3,4 MB | 5,08 | 4,47 |
| atlas-tts | 1.323x | 1,1 ms | 10,1 MB | 5,01 | 4,52 |
| Pingo | 1.285x | 0,30 ms | 0,6 MB | 3,25 | 4,20 |
| stealth-tts | 653x | 0,62 ms | 17,2 MB | 4,84 | 4,14 |
| mesm-tts HQ | Parcial: la tabla que aparece en la model card esta truncada a partir de esta fila | | | | |

Firecrest con AVX-512 y modo AVX2 en distintas maquinas:

| Plataforma | Velocidad | Primer sonido |
|---|---:|---:|
| Ryzen 9 7900X (AVX-512) | 2.493x | 0,38 ms |
| Ryzen 9 7900X (solo AVX2) | 1.573x | 0,45 ms |
| Ryzen 7 5700X (AVX2) | 1.261x | 0,58 ms |
| Apple M4 | 3.458x | 0,16 ms |
| Apple M5 Max (virtual) | 3.618x | 0,17 ms |
| Apple M4 sin matriz | 1.731x | no disponible |

El autor indica que en UTMOS Firecrest quedo sexto, por detras de cinco voces, tres de las cuales (atlas-tts, micro-voca y tiny-voca) comparten la zona alta de la grafica; segun la model card, ninguna otra voz supera a estas cuatro simultaneamente en velocidad y puntuacion. No se han publicado resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K), ya que no aplican a un modelo TTS.

## Requisitos de hardware

- No requiere GPU en ningun caso; el autor indica que no necesita tarjeta grafica ni conexion de red.
- CPU: x86-64 con AVX2 (Linux con glibc 2.34 o superior, Windows) o Apple Silicon M1 o superior con macOS 15 o superior.
- Se recomienda AVX-512 cuando este disponible: en Ryzen 9 7900X la velocidad pasa de 1.573x a 2.493x tiempo real.
- En Apple Silicon, la matriz de los nucleos M4 y posteriores aumenta el rendimiento de 1.731x (sin ella, en M4) a 3.458x.
- Memoria: el paquete completo ocupa 3,4 MB sin comprimir; no se documenta un requisito minimo de RAM.
- Metodos de despliegue: CLI nativa, libreria C con cabecera, wheel de Python `firecrest-tts` instalado desde fichero local (no esta en PyPI) y demo web en Hugging Face Spaces. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: tiempo hasta el primer sonido de 0,16 ms a 0,58 ms segun plataforma; throughput de 1.261x a 3.618x tiempo real en un nucleo.
- Nota: no se han probado los chips M1, M2 y M3.

## Comparativa con modelos similares

| Modelo | Tamano | Velocidad (Ryzen 9 7900X) | NISQA v2 | UTMOS | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| Firecrest | 3,4 MB | 2.493x | 5,08 | 4,47 | Apache-2.0 (pesos incluidos) | Hugging Face, GitHub, Space, wheel Python |
| atlas-tts | 10,1 MB | 1.323x | 5,01 | 4,52 | No disponible en la informacion | Hugging Face (devpatel19/atlas-tts) |
| Pingo | 0,6 MB | 1.285x | 3,25 | 4,20 | No disponible en la informacion | Hugging Face (semfence/pingo-en-edge) |
| stealth-tts | 17,2 MB | 653x | 4,84 | 4,14 | No disponible en la informacion | Hugging Face (shadow-line/stealth-tts) |

Firecrest es el mas rapido del grupo de cuatro, el segundo mejor en NISQA v2 (5,08, a 0,07 de atlas-tts) y el cuarto en UTMOS (4,47). Pingo es el mas pequeno y el de menor puntuacion de calidad; atlas-tts combina un rendimiento alto con el mejor UTMOS del grupo. La informacion sobre licencias y arquitectura de los modelos comparados no consta en el material disponible.

## Limitaciones y advertencias

- Solo soporta ingles; no se documenta multilenguaje.
- La model card reconoce que la voz falla al pronunciar nombres: la demo invita explicitamente a escuchar como "se equivoca" y a corregirla manualmente.
- La calidad es inferior en UTMOS a cinco voces del estudio, aunque el autor no identifica en la informacion disponible mas alla de las tres que comparte con la zona alta.
- No se documentan sesgos linguisticos, dialectales o de genero; la unica voz publicada es femenina, lo que limita la variedad de timbres.
- Los binarios se distribuyen sin firma, por lo que Windows puede mostrar advertencias y macOS exige `xattr -dr com.apple.quarantine .` si se descargan desde navegador; esto supone un riesgo de seguridad para despliegues automatizados.
- Requisitos de plataforma estrictos: Linux con glibc 2.34 o superior y AVX2, Windows x86-64 con AVX2, macOS 15 o superior en M1 o posterior; no funciona en CPUs sin AVX2 ni en Macs anteriores a M1.
- El wheel de Python no esta en PyPI y se instala localmente, por lo que no existe cadena de suministro verificada mas alla del repositorio del autor.
- No se han probado los chips M1, M2 y M3, de modo que el rendimiento en esos equipos es desconocido.
- La licencia Apache-2.0 cubre el codigo y los pesos, pero no consta informacion sobre patentes ni sobre el lenguaje Blood para uso comercial.
- Estructura de repo de 0,0 GB en el momento de la consulta, con 0 descargas y 0 likes; el proyecto depende de un unico autor y de un lenguaje de programacion no estandar (Blood), lo que condiciona el mantenimiento a largo plazo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tyrannyme/firecrest
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/tyrannyme/firecrest
- Repositorio y releases: https://github.com/tyrannyme/firecrest
- Descargas de binarios y wheels: https://github.com/tyrannyme/firecrest/releases
- Documentacion del lenguaje Blood: https://github.com/anomalyco/blood
- Articulo de investigacion con las graficas UTMOS y NISQA: https://firecrest.tyranny.me/research/
- Muestras de audio: https://huggingface.co/tyrannyme/firecrest/resolve/main/samples/hello.mp3, `ferry.mp3`, `numbers.mp3`, `question.mp3`, `corrected.mp3` en la misma ruta
- Modelos comparados citados en la model card: https://huggingface.co/devpatel19/atlas-tts, https://huggingface.co/semfence/pingo-en-edge, https://huggingface.co/shadow-line/stealth-tts
