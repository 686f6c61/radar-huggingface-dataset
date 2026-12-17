# strangelab/MOSS-TTSD-v1.0-Dialogue-audio.cpp-GGUF-Q4_K

## Resumen

MOSS-TTSD-v1.0-Dialogue-audio.cpp-GGUF-Q4_K es una cuantizacion GGUF Q4_K del modelo de sintesis de voz conversacional MOSS-TTSD v1.0 de OpenMOSS-Team, preparada por el usuario strangelab para su uso con el runtime audio.cpp. El modelo convierte un guion de texto con etiquetas de hablante (`[S1]`, `[S2]`) en una conversacion de audio en ingles o chino, orientado a podcasts, lecturas dramatizadas y dialogos multi-hablante sin necesidad de grabaciones de referencia.

La particularidad de esta edicion es que se han eliminado los 685 tensores que codifican el audio de referencia (el encoder de clonacion de voz), reduciendo el paquete de 10,20 GB a 8,42 GB (un 17,4 % menos). Los 1.346 tensores restantes se conservan byte a byte, incluidos el decoder y las cabezas de prediccion, y el autor reporta que las tres pruebas de dialogo corto (dos en ingles y una en chino) producen WAV identicos byte a byte respecto al Q4_K completo.

Es relevante porque permite ejecutar TTS conversacional offline en hardware Apple silicon mediante Metal con un unico archivo GGUF y sin codec ni modelo de lenguaje separados, a costa de perder la capacidad de clonar voces.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base MOSS-TTSD v1.0; runtime audio.cpp) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K (esta edicion); el catalogo menciona Q8 como opcion por defecto |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (audio.cpp) |

Datos adicionales del paquete: tamano del repo 8,4 GB; tamano del archivo de dialogo Q4_K 8.419.125.408 bytes (8,42 GB); paquete Q4_K completo con encoder de referencia 10.195.508.192 bytes (10,20 GB); ahorro de 1.776.382.784 bytes (17,4 %). La cuantizacion se aplica sobre el modelo base OpenMOSS-Team/MOSS-TTSD-v1.0 y el tokenizador de audio MOSS-Audio-Tokenizer.

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base en la informacion proporcionada (numero de capas, dimensiones, mecanismo de atencion o datos de entrenamiento). Lo que si se documenta es la estructura del paquete cuantizado: el modelo original contiene tensores para codificar audio de referencia y tensores para la generacion de dialogo. Esta edicion elimina los 685 tensores del encoder de referencia y mantiene intactos los 1.346 tensores restantes, incluidos el decoder y las cabezas de prediccion, ademas de los cinco activos de runtime necesarios.

El modelo base emplea el tokenizador de audio MOSS-Audio-Tokenizer de OpenMOSS-Team y funciona como un sistema de texto a voz conversacional de extremo a extremo: el runtime audio.cpp no requiere un codec ni un modelo de lenguaje externos. La generacion se controla mediante semilla (`--seed`), lo que permite variar la interpretacion de la entrega; en las pruebas del autor, con semillas fijas y los mismos ajustes, los WAV resultantes coinciden byte a byte con el Q4_K completo.

## Capacidades

- Sintesis de voz conversacional multi-hablante a partir de un guion con etiquetas `[S1]`, `[S2]`, etc.
- Generacion de voces a partir de texto: no requiere grabaciones de referencia para funcionar.
- Salida de audio a 24 kHz mono en formato WAV (ejemplo verificado: 2,64 s para un dialogo de dos turnos).
- Soporte de dos idiomas: ingles y chino, seleccionables mediante `--language English` o `--language Chinese`.
- Control de la entrega mediante semilla (`--seed`).
- Ejecucion completamente offline con el runtime audio.cpp.
- Aceleracion por Metal en Apple silicon (probado en Apple M4 con audio.cpp 0.9.8).
- No soporta clonacion de voz: el encoder de referencia fue eliminado en esta edicion. Si se pasa una grabacion de voz, la aplicacion puede devolver un error de encoder.
- No se documentan capacidades de tool calling, agentes, vision ni audio de entrada.

## Casos de uso

- Borradores de podcast: el modelo convierte un guion con etiquetas de hablante en una conversacion de audio en ingles o chino, util para validar ritmo y estructura antes de grabar con locutores reales.
- Lecturas dramatizadas y audiolibros dialogados: permite generar escenas con dos o mas personajes a partir de texto, con la salvedad de que las voces pueden sonar parecidas entre hablantes.
- Prototipado de asistentes de voz: al ejecutarse offline con audio.cpp, sirve para probar flujos de voz en local sin depender de APIs en la nube.
- Generacion de contenido educativo en chino e ingles: dialogos explicativos entre dos voces para material de aprendizaje de idiomas o simulaciones de entrevista.
- Integracion en pipelines de produccion de audio: el CLI de audio.cpp acepta el archivo GGUF directamente, lo que facilita automatizar la generacion de WAV por lotes con semillas fijas y resultados reproducibles.
- Evaluacion de TTS en local en Apple silicon: con 8,42 GB de descarga y backend Metal, es una opcion practica para comparar variantes de cuantizacion o semillas en un Mac con Apple M4.
- Pruebas de regresion de audio: el autor publica scripts, ajustes y hashes SHA-256 que permiten repetir la comparacion byte a byte frente al Q4_K completo.

## Benchmarks y rendimiento

Los datos disponibles provienen del model-index declarado por el autor (no verificados de forma independiente). No son metricas de calidad percibida, sino de acuerdo entre cuantizaciones y de tamano de descarga.

| Metrica | Valor |
|---|---|
| Paquete Q4_K completo con encoder de referencia | 10.195.508.192 bytes (10,20 GB) |
| Paquete Q4_K de dialogo (esta edicion) | 8.419.125.408 bytes (8,42 GB) |
| Reduccion de descarga | 1.776.382.784 bytes (17,4 %) |
| Guiones cortos comparados | 3 (dos en ingles, uno en chino) |
| Pares WAV identicos byte a byte frente al Q4_K completo | 3 de 3 |

Entorno de prueba: audio.cpp 0.9.8 Metal en Apple M4, sin audio de referencia. Duraciones de los guiones: ingles "finding a book", 2 turnos, semilla 173, 2,64 s; ingles "catching a train", 3 turnos, semilla 253, 5,36 s; chino "after the rain", 2 turnos, semilla 311, 4,24 s.

El propio autor advierte de que estas comprobaciones no miden preferencia de oyentes, precision de pronunciacion ni rendimiento en conversaciones largas, y que el audio puede variar en otro hardware. Tampoco se ha publicado informacion sobre latencia o throughput.

## Requisitos de hardware

- Tamano de descarga: 8,42 GB para el archivo GGUF de dialogo; el paquete completo con encoder de referencia ocupa 10,20 GB.
- VRAM/RAM estimada para inferencia: no disponible en la informacion proporcionada. El autor advierte explicitamente de que una descarga menor no implica menor uso de memoria ni generacion mas rapida.
- Hardware probado: Apple M4 con backend Metal y 4 hilos (`--threads 4`), mediante audio.cpp 0.9.8-mr3-acemusic.
- GPU recomendadas: no disponible; la unica configuracion documentada es Apple silicon con Metal.
- Compatibilidad con GPU de consumo (RTX 4090, etc.): no disponible.
- Opciones de despliegue: audio.cpp (CLI `audiocpp_cli` con `--task tts --family moss_ttsd --backend metal`). No se documentan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles. Como referencia de salida, un dialogo de dos turnos genero 2,64 s de audio a 24 kHz mono.

## Comparativa con modelos similares

| Modelo | Formato | Tamano | Referencia de voz | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MOSS-TTSD v1.0 Dialogue Q4_K (esta edicion) | GGUF audio.cpp | 8,42 GB | No | Apache 2.0 | Hugging Face (strangelab) |
| MOSS-TTSD v1.0 Full Q4_K | GGUF audio.cpp | 10,20 GB | Si | Apache 2.0 | Hugging Face (christopherthompson81/MOSS-TTSD-GGUF) |
| MOSS-TTSD v1.0 original | no disponible | no disponible | Si | Apache 2.0 | Hugging Face (OpenMOSS-Team/MOSS-TTSD-v1.0) |

La diferencia clave entre las tres variantes es la presencia del encoder de referencia: la edicion de dialogo ahorra 1,78 GB y mantiene salidas identicas en las pruebas del autor, pero pierde la clonacion de voz. No se dispone de datos para comparar con otros modelos de TTS de la misma categoria.

## Limitaciones y advertencias

- Sin clonacion de voz: los 685 tensores del encoder de referencia fueron eliminados; pasar una grabacion de voz puede provocar un error de encoder. Para ese flujo hay que usar el paquete Q4_K completo.
- Voces potencialmente similares: aunque el modelo acepta etiquetas de hablante, el autor advierte de que las voces pueden sonar parecidas entre si.
- Solo ingles y chino: no se documenta soporte de otros idiomas.
- Validacion limitada: las pruebas cubren tres guiones cortos (2-3 turnos); no hay datos de calidad subjetiva, precision de pronunciacion ni conversaciones largas.
- Reproducibilidad dependiente del hardware: el audio puede variar en equipos distintos al Apple M4 probado.
- Dependencia del runtime: el archivo usa el formato GGUF de audio.cpp y necesita ese runtime; no es directamente interoperable con llama.cpp u otros motores.
- Sin datos de memoria ni velocidad: el menor tamano de descarga no garantiza menor consumo de RAM/VRAM ni mayor velocidad.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los archivos LICENSE y NOTICE del repositorio y las condiciones del modelo base OpenMOSS-Team/MOSS-TTSD-v1.0.
- Riesgo de alucinacion y sesgos: no hay informacion disponible sobre sesgos del modelo base ni sobre fidelidad del texto al audio generado.

## Enlaces

- Repositorio Hugging Face de esta edicion: https://huggingface.co/strangelab/MOSS-TTSD-v1.0-Dialogue-audio.cpp-GGUF-Q4_K
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-TTSD-v1.0
- Tokenizador de audio: https://huggingface.co/OpenMOSS-Team/MOSS-Audio-Tokenizer
- Paquete Q4_K completo (con encoder de referencia): https://huggingface.co/christopherthompson81/MOSS-TTSD-GGUF/blob/84c3a5cbbf5fbd395bb311de9e4a73738adebf92/moss_ttsd_q4_k_codec_f16.gguf
- Repositorio de christopherthompson81: https://huggingface.co/christopherthompson81/MOSS-TTSD-GGUF/tree/84c3a5cbbf5fbd395bb311de9e4a73738adebf92
- Runtime audio.cpp (release probada): https://github.com/0xShug0/audio.cpp/releases/tag/v0.9.8-mr3-acemusic
- Benchmark reproducible (scripts, ajustes y hashes): https://huggingface.co/strangelab/MOSS-TTSD-v1.0-Dialogue-audio.cpp-GGUF-Q4_K/blob/main/benchmark.json
- Licencia: https://huggingface.co/strangelab/MOSS-TTSD-v1.0-Dialogue-audio.cpp-GGUF-Q4_K/blob/main/LICENSE
- Creditos: https://huggingface.co/strangelab/MOSS-TTSD-v1.0-Dialogue-audio.cpp-GGUF-Q4_K/blob/main/NOTICE
