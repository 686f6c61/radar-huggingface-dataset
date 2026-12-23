# VoxRT/linnet-en-35m

## Resumen

Linnet `linnet-en-35m` v2 es un modelo de texto a voz (TTS) de codigo abierto desarrollado por VoxRT, disenado para inferencia en dispositivo (on-device) con streaming de audio desde el primer paso. Se trata de un modelo autorregresivo de tipo flow language model que emite un latente continuo de 48 dimensiones cada 80 ms (dos tramas de codec de 24 dimensiones a 25 Hz) con una unica evaluacion de flujo por paso, seguido de un decodificador de codec neuronal estilo Vocos que convierte los latentes en audio mono a 24 kHz.

El modelo cuenta con 41,4 millones de parametros en total (31,5 M en el flow LM, incluida una tabla de texto de 3,1 M, y 9,9 M en el decodificador de codec) y habla ingles con una voz proporcionada como latente de prompt de voz. Su relevancia actual radica en que ofrece sintesis de voz en tiempo real sobre un unico nucleo de CPU de clase telefono o escritorio, con licencia Apache-2.0 que permite uso comercial y redistribucion, y con bindings en Rust, C para Linux, rueda de Python, AAR de Android y paquete Swift para iOS.

El repositorio incluye dos voces integradas (`linnet-en-f1` y `linnet-en-m1`), pesos en fp16 para el runtime y fp32 de referencia, tokenizador SentencePiece y manifiestos de integridad. El codificador de voz que genera latentes a partir de grabaciones no forma parte de esta release: las voces personalizadas se crean a traves de VoxRT Studio con sus propios terminos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flow language model autorregresivo + decodificador de codec neuronal estilo Vocos |
| Parametros totales | 41,4 M (flow LM 31,5 M con tabla de texto de 3,1 M; decodificador de codec 9,9 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Prompt de voz (voces integradas: 6 s = 76 posiciones del LM; entrenamiento con prompts de ~5 s) + tokens de texto + pasos generados, limitado por `max_frames` (por defecto 300 pasos = 24 s) |
| Tipos de cuantizacion | fp16 (pesos de runtime) y fp32 (referencia); no se documentan otras cuantizaciones |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 (codigo, pesos, tokenizador y voces integradas) |
| Formato de pesos | safetensors (`linnet-en-35m.fp16.safetensors`, `linnet-en-35m.safetensors`) |
| Frecuencia de muestreo | 24 kHz, mono |
| Rejilla de latentes | Tramas de codec a 25 Hz (24 dim); paso del LM a 12,5 Hz (48 dim) |
| Frontend de texto | SentencePiece unigram, 6000 piezas, sin fonemizador |
| Runtime requerido | LinnetTTS 0.3.0 o posterior (normalizacion de texto desde 0.4.0) |
| Tamano del repositorio | 0,5 GB |

## Arquitectura y entrenamiento

Linnet es un modelo autorregresivo de flujo que genera un latente continuo de 48 dimensiones por cada paso de 80 ms, equivalente a dos tramas de codec de 24 dimensiones a 25 Hz, realizando una sola evaluacion de flujo por paso. Los latentes se decodifican a audio de 24 kHz mediante un decodificador de codec neuronal estilo Vocos. La guia (guidance) esta destilada en el modelo, con un valor por defecto de `default_cfg` de 1.0 declarado en el archivo de pesos, lo que evita aplicar una guia constante de 2.0 como hacian runtimes anteriores.

El modelo recibe como condicionamiento un prompt de voz en forma de latente (las voces integradas usan 6 s, equivalentes a 76 posiciones del LM, y el entrenamiento empleo prompts de aproximadamente 5 s), junto con los tokens de texto y los pasos ya generados. El frontend de texto es un tokenizador SentencePiece unigram de 6000 piezas sin fonemizador. El modelo en si no realiza normalizacion de texto: desde el runtime 0.4.0, la normalizacion basada en reglas (activada por defecto) expande numeros, fechas, horas, moneda, unidades y simbolos a palabras antes de la tokenizacion, mientras que palabras sueltas y abreviaturas como `Dr.` o `No.` se mantienen tal cual.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Tampoco se documenta el codificador de voz utilizado para producir latentes a partir de grabaciones, que no forma parte de esta release.

## Capacidades

- Sintesis de texto a voz en ingles con salida de audio mono a 24 kHz.
- Streaming de audio desde el primer paso de generacion.
- Ejecucion en tiempo real sobre un unico nucleo de CPU de clase telefono o escritorio.
- Dos voces integradas: `linnet-en-f1` (femenina) y `linnet-en-m1` (masculina), almacenadas como arrays float32 de forma `[T, 48]`.
- Condicionamiento por prompt de voz: el modelo acepta un latente de voz para determinar el timbre.
- Normalizacion de texto basada en reglas en el runtime 0.4.0 o posterior (numeros, fechas, horas, moneda, unidades y simbolos).
- Control de duracion maxima mediante `max_frames` (por defecto 300 pasos, 24 s).
- Parametros de muestreo configurables: `temp` (por defecto 0.3), `cfg` (por defecto 1.0) y `seed` (por defecto 0).
- Bindings multiplataforma: Rust, C para Linux, rueda de Python (`linnet-tts`), AAR de Android y paquete Swift para iOS.
- No se documentan capacidades de tool calling, agentes, vision, audio de entrada ni modo de razonamiento.

## Casos de uso

- Asistentes de voz en movil sin conexion: el modelo se integra mediante el AAR de Android o el paquete Swift de iOS y sintetiza respuestas en tiempo real sobre un nucleo de CPU, sin depender de servicios en la nube ni de conectividad.
- Lectura de notificaciones y mensajes en aplicaciones de escritorio: con 41,4 M de parametros y pesos fp16, el modelo cabe en el presupuesto de memoria de una aplicacion de escritorio y puede leer en voz alta texto dinamico con las voces integradas.
- Sistemas de navegacion y avisos por voz en dispositivos embebidos: la inferencia en un unico nucleo de CPU y el streaming desde el primer paso permiten anunciar indicaciones con baja latencia en hardware con recursos limitados.
- Accesibilidad para personas con discapacidad visual: el modelo puede convertir contenido de pantalla o documentos en audio en ingles, con la normalizacion de texto del runtime 0.4.0 encargada de expandir cifras, fechas y unidades.
- Aplicaciones de aprendizaje de idiomas: la sintesis de frases en ingles con dos timbres distintos permite generar material de escucha bajo demanda en el propio dispositivo.
- Integracion en pipelines de Python para generacion de audiolibros o avisos: la rueda `linnet-tts` permite sintetizar lotes de texto en un servidor sin GPU, con control de duracion mediante `max_frames` y de aleatoriedad mediante `seed`.
- Prototipado de voces de marca: aunque el codificador de voz no forma parte de la release, las voces generadas en VoxRT Studio se entregan como archivos de voz compatibles con este modelo, lo que permite evaluar timbres personalizados con los mismos pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo esta disenado para ejecutarse en CPU; con 41,4 M de parametros, los pesos fp16 ocupan aproximadamente 83 MB y los fp32 aproximadamente 166 MB, por lo que la huella de memoria es inferior a 0,5 GB en cualquier configuracion.
- GPU recomendadas: no se especifican; el caso de uso principal es CPU (telefono o escritorio). Cualquier GPU consumer moderna podria ejecutarlo, pero no se documenta soporte ni rendimiento en GPU.
- Cabe en cualquier GPU consumer y en CPU de clase telefono o escritorio; el autor afirma ejecucion en tiempo real sobre un unico nucleo de CPU.
- Opciones de despliegue: runtime Rust de LinnetTTS, binding C para Linux, rueda de Python `linnet-tts`, AAR de Android, paquete Swift de iOS y el Space de demostracion que ejecuta los pesos en CPU. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se proporcionan cifras concretas; el modelo transmite audio desde el primer paso y el autor indica tiempo real en un nucleo de CPU.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos sobre modelos comparables (parametros, contexto, rendimiento o licencia de alternativas), por lo que la comparativa no esta disponible.

## Limitaciones y advertencias

- Solo soporta ingles; no se documenta soporte multilingue.
- El modelo no realiza normalizacion de texto por si mismo: con el normalizador desactivado, el texto denso (importes de moneda, porcentajes, fechas con barra o ISO, numeros de telefono) debe convertirse a palabras antes de la sintesis.
- El codificador de voz no forma parte de la release; las voces personalizadas requieren VoxRT Studio y estan sujetas a sus terminos especificos, distintos de la licencia Apache-2.0 de los pesos.
- La duracion de la sintesis esta limitada por `max_frames` (por defecto 24 s); no se documenta generacion de audio mas largo en una sola pasada.
- Es necesario LinnetTTS 0.3.0 o posterior: runtimes anteriores aplican un `cfg` constante de 2.0 que se suma al valor por defecto destilado en los pesos.
- La revision `weights-v1` del repositorio es la version destinada a runtimes 0.1.0–0.2.1; mezclar pesos y runtime puede degradar la calidad.
- No se documentan sesgos conocidos, tasas de alucinacion ni evaluaciones de calidad subjetiva (MOS) en la informacion disponible.
- Al redistribuir los pesos, la licencia Apache-2.0 exige incluir la licencia, marcar los archivos modificados, conservar los avisos de copyright, patente, marca y atribucion, y transmitir las atribuciones de `NOTICE`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VoxRT/linnet-en-35m
- Demo Space: https://huggingface.co/spaces/VoxRT/linnet-tts
- Repositorio GitHub (codigo y bindings): https://github.com/VoxRT/LinnetTTS
- Modelo en aleman: https://huggingface.co/VoxRT/linnet-de-35m
- VoxRT Studio (voces personalizadas): https://app.voxrt.com/signup?product=linnet
- Terminos de voces personalizadas: https://app.voxrt.com/terms#custom-voices
- Contacto para voces de marca: https://voxrt.com/try
