# qtoan23/ViVut-1.0

## Resumen

ViVut 1.0 es un modelo de texto a voz (TTS) en vietnamita disenado para ejecutarse en CPU sin GPU, sin conexion a red y sin claves de API. Lo desarrolla qtoan23 a partir de la arquitectura y los pesos iniciales de Chotu-TTS v0.3 (KingNish, Apache 2.0), y esta empaquetado con la libreria propia `vivut` (Python y JavaScript/WASM). Con 0,9 millones de parametros en un fichero ONNX de 3,8 MB, ofrece cuatro voces (dos femeninas y dos masculinas, con acentos del norte y del sur) a 24 kHz y con streaming dentro de la frase.

Su relevancia actual reside en la relacion entre calidad y coste: en mediciones del autor alcanza una velocidad de x196 respecto al tiempo real en un solo hilo de CPU con 5,1 ms hasta el primer audio, y una tasa de silabas mal reconocidas por Whisper large-v3 del 1,7 % en condiciones limpias, comparable a modelos de hasta 211 MB. El modelo convierte fonemas en audio; la normalizacion de texto (numeros, fechas, abreviaturas, tonos) la aportan los paquetes cliente.

No existe informacion sobre ventana de contexto ni sobre tipos de cuantizacion en el sentido habitual de los modelos de lenguaje: se trata de un modelo de sintesis de voz, y la "cuantizacion" descrita corresponde al redondeo de pesos a 12 y 8 bits para el paquete web.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de Chotu-TTS v0.3; grafo ONNX que toma tokens de fonemas, un vector de voz, la velocidad y el estado del flujo) |
| Parametros totales | 0,9 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS; procesa frase a frase en streaming) |
| Tipos de cuantizacion | float32 en el fichero principal; pesos redondeados a 12 y 8 bits en el paquete web (`model.bin`, 1,1 MB) |
| Idiomas soportados | vietnamita (vi) |
| Licencia | Apache 2.0, tambien para uso comercial |
| Formato de pesos | ONNX (`vivut-1.0.onnx`) y binario JS/WASM (`web/model.bin`) |

## Arquitectura y entrenamiento

La arquitectura concreta no esta detallada en la informacion disponible; el modelo parte de Chotu-TTS v0.3 de KingNish (Apache 2.0) y se distribuye como un grafo ONNX de 0,9 millones de parametros que recibe tokens de fonemas, un vector de voz de 224 numeros, la velocidad y el estado del flujo. La conversion de texto a fonemas (numeros, fechas, abreviaturas, tonos) se realiza fuera del grafo, en los paquetes de Python y JavaScript. El repositorio incluye `vocab.json`, los cuatro vectores de voz y unos 1,1 MB de pesos redondeados a 12 y 8 bits para navegador.

El entrenamiento utilizo 59 horas de voz generada por VieNeu-TTS v3 Turbo (Pham Nguyen Ngoc Bao, Apache 2.0) con cuatro de sus voces predefinidas, sin grabaciones de otras personas. Segun la model card de la fuente, los hablantes o titulares de derechos aceptaron el uso de su voz para entrenamiento de IA y voz sintetica, y la voz generada puede usarse comercialmente. Las risas, suspiros y respiraciones son clips generados por el mismo modelo y las mismas voces, y los estados de animo experimentales se guiaron con VoxCPM2 (Apache 2.0). No se describe el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Sintesis de voz en vietnamita a 24 kHz con cuatro voces: `mai-anh` (femenina, norte), `duc-tri` (masculina, norte), `kim-thanh` (femenina, sur) y `adam` (masculina, sur).
- Streaming de audio dentro de la frase, con 5,1 ms hasta el primer audio en un hilo de CPU.
- Ejecucion completa en CPU, sin GPU, sin clave de API y sin conexion a red.
- Paquetes cliente en Python (`vivut`, PyPI) y JavaScript/npm con WebAssembly para navegador.
- Normalizacion de texto en los paquetes cliente: numeros, fechas, abreviaturas y tonos.
- Servidor compatible con las APIs de voz de OpenAI y Google.
- Servidor MCP para asistentes de IA.
- Vectores de voz de 224 numeros y estados de animo experimentales, ademas de risas cortas, suspiros y respiraciones.
- No dispone de tool calling, razonamiento multi-paso, vision ni audio de entrada.

## Casos de uso

- Lectura de articulos y noticias en el navegador: con 1,1 MB de pesos redondeados y streaming dentro de la frase, el paquete JavaScript puede leer texto en la pagina del cliente sin enviar datos a ningun servidor.
- Asistentes de voz para aplicaciones moviles o de escritorio en vietnamita: el modelo cabe en 3,8 MB y corre en un hilo de CPU, por lo que resulta viable en dispositivos sin GPU dedicada o en entornos con recursos limitados.
- Servicios de atencion al cliente por voz con interfaz compatible OpenAI/Google: el servidor del proyecto puede sustituir llamadas a APIs de TTS en la nube y mantener el procesamiento en local, lo que reduce latencia y coste por peticion.
- Agentes de IA con salida hablada: el servidor MCP permite que un asistente conectado genere voz sintetica bajo demanda, con cuatro voces seleccionables y control de velocidad.
- Aplicaciones de accesibilidad: lectura de pantalla, avisos de navegacion y notificaciones por voz en entorno local, sin dependencia de red, con voces del norte y del sur para cubrir variantes regionales.
- Documentacion o tutoriales automatizados: generacion por lotes de pistas de audio para articulos, guias o notas de prensa en vietnamita; con x196 respecto al tiempo real en un hilo, una hora de texto se sintetiza en unos segundos.
- Prototipado offline y entornos aislados: al no requerir red ni GPU, encaja en intranets, entornos de desarrollo de bajo coste o pruebas unitarias que necesiten audio sintetico reproducible.

## Benchmarks y rendimiento

Mediciones del 24 de diciembre de 2026 en un hilo de CPU de una maquina GitHub `ubuntu-latest` (AMD EPYC 9V74), leyendo 12 frases por turnos. La columna "Silencio" es el porcentaje de silabas mal reconocidas por Whisper large-v3 en 60 frases no vistas durante el entrenamiento; "Ruido" repite la medicion con ruido tan intenso como la voz.

| Sistema | Velocidad respecto al tiempo real | Primer audio | Tamano del modelo | Silencio | Ruido |
|---|---|---|---|---|---|
| ViVut 1.0 | x196 | 5,1 ms | 3,8 MB | 1,7 % | 7,6 % |
| sanoTTS vi-nano | x224 | 1,9 ms | 0,2 MB | 4,8 % | 32,8 % |
| tiny-voca-vi 0.2.1 | x70 | 59 ms | 14 MB | 1,7 % | 10,7 % |
| Piper vais1000 medium | x13 | 270 ms | 63 MB | 3,9 % | 22,1 % |
| VieNeu-TTS v3 Turbo int8 | x2,7 | 222 ms | 211 MB | 2,5 % | 12,4 % |

Notas del autor: tiny-voca-vi y Piper no pueden hacer streaming dentro de la frase, por lo que su primer audio es la frase completa. Comparado frase a frase, la diferencia en claridad frente a tiny-voca-vi 0.2.1 y VieNeu-TTS v3 Turbo int8 queda dentro del margen de error de al menos uno de los dos modelos de reconocimiento empleados (Whisper large-v3 y PhoWhisper). Ambos modelos de reconocimiento tambien ayudaron a depurar los datos de entrenamiento de ViVut, por lo que los resultados pueden favorecerlo. La tabla no mide naturalidad: en una prueba ciega pequena con un oyente miembro del proyecto, se prefirio VieNeu-TTS v3 Turbo en 4 de 6 pares, 2 fueron iguales y ViVut no se prefirio nunca.

## Requisitos de hardware

- Inferencia completa en CPU: no requiere GPU ni VRAM.
- Recomendacion de hardware: cualquier CPU moderna; ademas, el modelo pesa 3,8 MB en float32 y 1,1 MB en el paquete web redondeado a 12 y 8 bits.
- Cabe en GPU de consumo en sentido amplio, aunque no es necesario usar GPU.
- Medido en un unico hilo de AMD EPYC 9V74: x196 respecto al tiempo real y 5,1 ms hasta el primer audio.
- Despliegue: paquete Python `vivut` (PyPI), paquete JavaScript/npm con WebAssembly para navegador, servidor compatible con las APIs de voz de OpenAI y Google, servidor MCP para asistentes de IA y fichero ONNX directo.
- No se publican datos de latencia o throughput para GPU ni para otros tipos de CPU.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto / streaming | Silencio | Ruido | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ViVut 1.0 | 3,8 MB | 0,9 M parametros; streaming en frase | 1,7 % | 7,6 % | Apache 2.0 | HF, PyPI, npm, ONNX |
| sanoTTS vi-nano | 0,2 MB | no disponible | 4,8 % | 32,8 % | no disponible | medido por el autor |
| tiny-voca-vi 0.2.1 | 14 MB | sin streaming en frase | 1,7 % | 10,7 % | no disponible | medido por el autor |
| Piper vais1000 medium | 63 MB | sin streaming en frase | 3,9 % | 22,1 % | no disponible | medido por el autor |
| VieNeu-TTS v3 Turbo int8 | 211 MB | streaming; 4 voces predefinidas | 2,5 % | 12,4 % | Apache 2.0 | HF |

En claridad, ViVut empata con tiny-voca-vi 0.2.1 y supera a VieNeu-TTS v3 Turbo int8 en margen de error, con una huella de 3,8 MB frente a 211 MB. En naturalidad percibida, segun la prueba ciega del autor, VieNeu-TTS v3 Turbo fue preferido. Frente a sanoTTS vi-nano, ViVut es mas lento (x196 frente a x224) pero mucho mas robusto al ruido y mas claro en silencio.

## Limitaciones y advertencias

- Solo vietnamita: las palabras en ingles se leen con los sonidos vietnamitas mas cercanos.
- Las voces son menos naturales que las de modelos grandes; los estados de animo son experimentales (en la primera prueba, un oyente reconocio 5 de 22 clips, sin superar el azar).
- Las silabas sueltas son mas dificiles de entender que las frases completas, y las abreviaturas poco frecuentes pueden leerse mal.
- Riesgo de alucinacion en forma de mala pronunciacion o lectura erronea de abreviaturas y numeros; los paquetes cliente incluyen normalizacion de texto para mitigarlo.
- Los resultados de los benchmarks pueden estar sesgados a favor de ViVut porque Whisper large-v3 y PhoWhisper ayudaron a depurar los datos de entrenamiento.
- La licencia Apache 2.0 permite uso comercial, tambien de la voz sintetica generada, pero se advierte expresamente de no usar el modelo para imitar a personas reales ni para enganar, y de informar a los oyentes de que la voz es sintetica cuando sea relevante.
- La naturalidad no esta medida con rigor: la evaluacion subjetiva se limita a un oyente del proyecto.
- El modelo convierte texto ya normalizado a fonemas; sin los paquetes cliente, la entrada debe prepararse manualmente.

## Enlaces

- Hugging Face: https://huggingface.co/qtoan23/ViVut-1.0
- Demo en navegador: https://vivut.org y https://vivut.org/en/
- Documentacion: https://vivut.org/en/docs/
- Codigo fuente: https://github.com/toantranct/vivut-tts
- Evaluacion detallada: https://github.com/toantranct/vivut-tts/blob/main/docs/evaluation.md
- Informar de errores de lectura: https://github.com/toantranct/vivut-tts/issues/new?template=misreading.yml
- PyPI: https://pypi.org/project/vivut/
- npm: https://www.npmjs.com/package/vivut
- Modelo base Chotu-TTS v0.3: https://huggingface.co/KingNish/Chotu-TTS-v0.3
- Modelo fuente de datos VieNeu-TTS v3 Turbo: https://huggingface.co/pnnbao-ump/VieNeu-TTS-v3-Turbo
- Muestras de audio: https://huggingface.co/qtoan23/ViVut-1.0/resolve/main/samples/mai-anh.wav, https://huggingface.co/qtoan23/ViVut-1.0/resolve/main/samples/duc-tri.wav, https://huggingface.co/qtoan23/ViVut-1.0/resolve/main/samples/kim-thanh.wav, https://huggingface.co/qtoan23/ViVut-1.0/resolve/main/samples/adam.wav
