# TalqinApp/talqin-zipformer-warsh

## Resumen

Talqin Zipformer (Warsh) es un modelo de reconocimiento automatico del habla (ASR) en streaming especializado en recitacion del Coran en la riwaya de Warsh an Nafi, desarrollado por TalqinApp para su aplicacion libre de recitacion y memorizacion. Se trata de un Zipformer causal con cabeza CTC de 22,3 millones de parametros, cuantizado a 8 bits en un unico fichero ONNX de 26 MB, disenado para funcionar integramente en el dispositivo del usuario: Android, iPhone, escritorio y navegador mediante WebAssembly.

El modelo no transcribe palabras, sino 60 sonidos de la recitacion definidos en `tokens.txt`, que emite aproximadamente cada 40 ms y con unos 0,4 s de latencia respecto al audio pronunciado; la aplicacion busca despues esos sonidos en el texto coranico para seguir la recitacion palabra a palabra y localizar la aleya. Es relevante porque demuestra que un ASR de dominio muy especifico puede ejecutarse en movil a entre 2 y 15 veces el tiempo real sin servidor, con una tasa de acierto de busqueda del 98,3 % en las pruebas del autor.

La licencia es AGPL-3.0, con la salvedad de que el nombre y el logotipo de Talqin no quedan cubiertos por ella. El modelo es de diciembre de 2026 y, en el momento de redactar esta ficha, no tiene descargas registradas en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer causal (streaming) con cabeza CTC |
| Parametros totales | 22,3 millones |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible; procesa audio en ventanas de 0,32 s de forma continua |
| Tipos de cuantizacion | int8 (modelo distribuido en `model.int8.onnx`) |
| Idiomas soportados | arabe (ar), en la riwaya de Warsh an Nafi |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX (`model.int8.onnx`) |
| Tamano en disco | 26 MB |
| Emision | 60 sonidos definidos en `tokens.txt`, uno cada 40 ms |
| Latencia | unos 0,4 s tras la pronunciacion |
| Runtime | sherpa-onnx |
| Trampa de streaming | 0,32 s |

## Arquitectura y entrenamiento

El modelo es un Zipformer causal, es decir, una variante de conformer/Zipformer adaptada a decodificacion en streaming, acoplado a una cabeza CTC. La salida no es texto articulado, sino un conjunto cerrado de 60 unidades foneticas que representan los sonidos de la recitacion; ese diseno reduce el tamano de la matriz de salida y permite que un modelo de apenas 22,3 millones de parametros sea util en un dominio tan acotado. El fichero distribuido esta optimizado por adelantado con onnxruntime para abrirse mas rapido en dispositivos moviles, y se carga mediante `sherpa_onnx.OnlineRecognizer.from_zipformer2_ctc`.

El entrenamiento empleo 1.511 horas de audio de 59 recitadores, con aumento de datos orientado a reproduccion domestica: eco de sala, ruido, una segunda voz detras del recitador, tonos mas agudos para simular voces de mujeres y ninos, velocidad de lectura hasta 1,3 veces, microfono saturado y frases unidas con pausas cortas. La model card no documenta las horas exactas originales frente a las generadas por aumento, ni si hubo etapas de ajuste fino adicionales; tampoco se mencionan RLHF ni DPO, algo coherente con un modelo de reconocimiento supervisado.

## Capacidades

- Reconocimiento de voz en streaming en tiempo real, con trampas de 0,32 s y emision cada 40 ms.
- Deteccion de 60 sonidos de la recitacion coranica en la riwaya de Warsh an Nafi (no de texto libre en arabe clasico).
- Seguimiento de la recitacion palabra a palabra cuando se combina con la busqueda sobre el texto coranico de la aplicacion Talqin.
- Localizacion de la aleya: la busqueda asociada encuentra la posicion correcta para el 98,3 % de las frases en las pruebas del autor.
- Ejecucion sin servidor en Android, Windows, Linux, navegador (WebAssembly) y en el dispositivo; en moviles, entre 2 y 15 veces mas rapido que el tiempo real.
- No soporta tool calling, function calling ni modo agente: es un modelo de ASR puro.
- No tiene modo de razonamiento ni etiquetas think.
- No hay capacidades de vision ni de audio salvo el propio reconocimiento.

## Casos de uso

- Seguimiento de recitacion guiada en movil: la aplicacion recibe el audio en trampas de 320 ms y resalta en pantalla la palabra que el recitador esta pronunciando, sin conexion a red, gracias a los 26 MB del modelo y a la latencia de unos 0,4 s.
- Memorizacion coranica tipo "repite conmigo": el sistema compara la secuencia de sonidos emitida con el texto esperado de la aleya y avanza solo cuando el recitador ha completado el fragmento.
- Localizacion automatica de aleyas en grabaciones caseras: a partir de una recitacion continua, el reconocedor genera la secuencia de sonidos y la busqueda del 98,3 % de acierto identifica en que punto del Coran se encuentra el recitador.
- Aplicacion web de recitacion en navegador: el mismo `model.int8.onnx` se carga en WebAssembly, lo que permite ofrecer asistencia de recitacion sin backend ni descarga de pesos adicionales.
- Asistencia a distancia o en aulas: el modelo procesa audio de microfonos con ruido y reverberacion de sala (tasa de error de sonido del 3,64 % en sala simulada), lo que lo hace viable en entornos donde no se usa un microfono profesional.
- Deteccion de fragmento en bibliotecas de audio: un generador de contenido puede etiquetar automaticamente cientos de clips de recitacion con la aleya correspondiente a partir de horas de audio.
- Prototipado de investigacion en ASR de bajo recurso: el modelo sirve como linea base reproducible para experimentos de adaptacion a otras riwayat, al tener 22,3 millones de parametros y un entrenamiento documentado con 1.511 horas.

## Benchmarks y rendimiento

El autor publica tasas de error de sonido sobre recitadores no vistos durante el entrenamiento. La primera tabla corresponde a 200 clips en cuatro condiciones; la segunda, a 3.656 clips de 7 recitadores (8,45 horas).

| Condicion | Error de sonido (200 clips) |
|---|---|
| Audio tal cual grabado | 0,81 % |
| En sala (eco y ruido) | 3,64 % |
| Lectura rapida (1,25x) | 0,94 % |
| Voz mas aguda | 1,14 % |

| Condicion | Error de sonido (3.656 clips, 8,45 h) |
|---|---|
| Audio tal cual grabado | 0,8 % |
| Sala simulada (eco, ruido, microfono de movil) | 4,3 % |

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K, LibriSpeech, Common Voice) en la informacion disponible. Tampoco se comparan cifras con otros modelos de ASR arabe en la model card.

## Requisitos de hardware

- Inferencia muy ligera: un unico fichero int8 de 26 MB y 22,3 millones de parametros; la VRAM necesaria es minima (del orden de decenas de MB), aunque el autor no publica cifras exactas.
- Dispositivos objetivo declarados: Android, iPhone, Windows y Linux, ademas de navegador via WebAssembly.
- No se especifican GPU concretas (A100, H100, RTX 4090); el modelo esta pensado para CPU y moviles, no para aceleracion de datacenter.
- En telefonos rinde entre 2 y 15 veces el tiempo real, segun el autor.
- Despliegue: sherpa-onnx, con la API `OnlineRecognizer.from_zipformer2_ctc`. No se mencionan vLLM, TGI ni llama.cpp, que no son aplicables a un modelo ASR ONNX.
- Opciones de cuantizacion: solo se distribuye la version int8; no consta la version en float en este repositorio.
- Throughput y consumo de bateria: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se han publicado en la informacion disponible comparativas con otros modelos de ASR arabigo o de recitacion coranica (por ejemplo, whisper, otros modelos de sherpa-onnx o reconocedores especificos de Coran). Los unicos datos contrastables son los del propio autor.

| Modelo | Parametros | Contexto/streaming | Licencia | Observaciones |
|---|---|---|---|---|
| Talqin Zipformer (Warsh) | 22,3 M | streaming, trampas de 0,32 s | AGPL-3.0 | 60 sonidos, dominio Coran/Warsh, 26 MB int8 |
| Alternativas de ASR arabe | no disponible | no disponible | no disponible | sin datos en la informacion suministrada |

## Limitaciones y advertencias

- No evalua la correccion de la recitacion: sigue el audio, no juzga errores. La propia aplicacion Talqin detecta faltas con otro modelo mas grande.
- Al haber escuchado el mismo texto coranico repetidas veces, el modelo "se sabe de memoria" parte del contenido, lo que puede enmascarar errores del recitador; no es un detector fiable de desviaciones.
- Las condiciones de sala y de voces agudas de los tests se generaron con el mismo procedimiento que el aumento de datos del entrenamiento, por lo que el rendimiento en salas reales y con mujeres y ninos puede ser peor que el de las tablas (3,64 % y 4,3 % en sala).
- Riesgo de confusion en recitaciones muy rapidas, con microfonos saturados o con voces superpuestas; el propio autor documenta estas condiciones en el entrenamiento pero no publica errores especificos por condicion fuera de las tablas.
- Idiomas: solo arabe y solo la riwaya de Warsh an Nafi; no hay soporte para texto coranico general ni arabe conversacional.
- Licencia AGPL-3.0: obliga a compartir bajo la misma licencia las versiones modificadas que se ofrezcan a terceros, incluso como servicio en red. El nombre "Talqin" y su logotipo no estan incluidos en la licencia.
- Es un sistema de asistencia: no sustituye a un profesor autorizado y competente, segun advierte el propio autor.
- Sin datos de benchmarks estandar ni de evaluacion independiente; las cifras proceden exclusivamente del autor.
- Uso en produccion: la cuantizacion int8 y el ONNX preoptimizado reducen el tiempo de arranque en movil, pero no hay informacion sobre el coste de integracion en servidores ni sobre el numero de hilos recomendado (el ejemplo usa `num_threads=1`).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TalqinApp/talqin-zipformer-warsh
- Web de la aplicacion: https://talqin.app
- Web alternativa: https://talqin.pages.dev
- Aplicacion (GitHub): https://github.com/TalqinApp/talqin-app
- Motor (GitHub): https://github.com/TalqinApp/talqin-api
- Dataset de recitaciones: https://huggingface.co/datasets/TalqinApp/warsh-recitations
- Aplicacion web: https://web.talqin.app
- Aplicacion web alternativa: https://webtalqin.pages.dev
- sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Licencia: https://huggingface.co/TalqinApp/talqin-zipformer-warsh/blob/main/LICENSE
