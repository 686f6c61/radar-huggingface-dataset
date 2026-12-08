# XformAI-india/IndicTTS-Manipuri-xrt

## Resumen

IndicTTS-Manipuri-xrt es un paquete de pesos del modelo de sintesis de voz Indic-TTS Manipuri desarrollado originalmente por AI4Bharat, reempaquetado por XformAI-india para el runtime XRT. El modelo base combina una arquitectura FastPitch (generador de espectrogramas) con un vocoder HiFi-GAN, y sintetiza voz en manipuri (mni) a 22050 Hz con dos voces distintas. El paquete esta pensado para ejecucion local en el runtime XRT, no para PyTorch estandar.

La relevancia de esta publicacion es practica: ofrece el mismo checkpoint en seis anchos de cuantizacion (16, 8, 6, 5, 4 y 3 bits) que van de 137,7 MB a 41,4 MB, lo que permite desplegar TTS en manipuri en hardware modesto. El modelo fue entrenado con manipuri escrito en alfabeto bengali, pero el runtime acepta tambien Meetei Mayek y lo translitera internamente antes de sintetizar, de modo que sirve tanto para texto de reconocedores como para texto de usuarios.

El repositorio es pequeno (0,4 GB), tiene licencia MIT y no registra descargas ni interacciones en el momento de la consulta. La evaluacion publicada por el autor es limitada: cinco frases (17 palabras) transcritas por un reconocedor automatico, sin juicio de hablantes nativos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastPitch (acustica) + HiFi-GAN (vocoder) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no autoregresivo de texto) |
| Tipos de cuantizacion | 16, 8, 6, 5, 4 y 3 bits (formato XRT) |
| Idiomas soportados | manipuri (mni); entrada en alfabeto bengali o Meetei Mayek |
| Licencia | MIT |
| Formato de pesos | .xrt (runtime XRT); checkpoint original de AI4Bharat en formato propio |
| Frecuencia de muestreo | 22050 Hz |
| Numero de voces | 2 (speaker 0 y speaker 1) |
| Tamano del repo | 0,4 GB |

## Arquitectura y entrenamiento

El modelo base es el checkpoint Manipuri de Indic-TTS de AI4Bharat (release v1-checkpoints-release, archivo mni.zip), que emplea FastPitch como modelo acustico para generar mel-espectrogramas a partir de texto y un vocoder HiFi-GAN para convertirlos en forma de onda a 22050 Hz. FastPitch es una arquitectura no autoregresiva basada en Transformer con alineamiento por duracion explicita, lo que permite sintesis rapida y determinista. El modelo soporta dos hablantes mediante embeddings de voz.

No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del corpus ni si se aplicaron tecnicas de RLHF o ajuste fino preferencial (no aplicables de forma habitual en TTS). El entrenamiento se realizo con texto en manipuri escrito en caracteres bengalies. Los paquetes de 16 y 8 bits se generaron a partir del checkpoint publicado, mientras que los de 6, 5, 4 y 3 bits se derivaron del paquete de 16 bits, lo que implica una perdida acumulativa de precision en los anchos mas estrechos. La innovacion destacable es la transliteracion en tiempo de ejecucion de Meetei Mayek a bengali antes de la sintesis.

## Capacidades

- Sintesis de voz (text-to-speech) en manipuri a 22050 Hz.
- Dos voces seleccionables (speaker 0 y speaker 1).
- Entrada de texto en alfabeto bengali de forma nativa.
- Entrada en Meetei Mayek con transliteracion automatica a bengali en el runtime.
- Ejecucion en el runtime XRT con pesos cuantizados de 16 a 3 bits.
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo thinking, vision ni audio de entrada.
- Capacidad multilingue limitada al manipuri; no se documentan otros idiomas.

## Casos de uso

- Lectura de textos administrativos en manipuri: el modelo convierte documentos escritos en bengali o Meetei Mayek en audio, lo que resulta util para accesibilidad en regiones donde el manipuri es lengua oficial y la alfabetizacion en ambas escrituras es desigual.
- Interfaces de voz para personas con discapacidad visual: al aceptar Meetei Mayek directamente, permite leer en voz alta contenido web o aplicaciones sin conversiones manuales de escritura.
- Senalizacion y avisos publicos automatizados: los paquetes de 3 a 5 bits (41-57 MB) caben en dispositivos embebidos y permiten generar avisos pregrabados bajo demanda en lugar de almacenar audio fijo.
- Prototipado de asistentes conversacionales en manipuri: combinado con un reconocedor como IndicConformer, forma la mitad de sintesis de un pipeline de voz completo para idiomas de bajos recursos.
- Investigacion en TTS de bajos recursos: la publicacion de seis anchos de cuantizacion con recuento de palabras inteligibles permite estudiar el compromiso entre tamano y calidad en un idioma con pocos recursos.
- Educacion y aprendizaje de la lengua: la doble escritura de entrada facilita materiales de lectura que muestran la correspondencia entre Meetei Mayek y bengali con pronunciacion sintetizada.
- Despliegue en portatiles sin GPU: los paquetes cuantizados estan pensados para ejecucion en CPU mediante el runtime XRT, lo que rebaja la barrera de hardware para desarrolladores locales.

## Benchmarks y rendimiento

El autor publica una evaluacion de inteligibilidad basada en cinco frases manipuri (17 palabras, escritas en Meetei Mayek) sintetizadas en un portatil y transcritas por el reconocedor IndicConformer Manipuri. La metrica es el numero de palabras transcritas de forma distinta al texto original.

| Paquete | Bits | Tamano | Palabras distintas, speaker 0 | Palabras distintas, speaker 1 |
|---|---|---|---|---|
| indictts-manipuri-f16.xrt | 16 | 137,7 MB | 4 de 17 | 6 de 17 |
| indictts-manipuri-q8.xrt | 8 | 73,7 MB | 4 de 17 | 5 de 17 |
| indictts-manipuri-q6.xrt | 6 | 65,5 MB | 4 de 17 | 4 de 17 |
| indictts-manipuri-q5.xrt | 5 | 57,4 MB | 4 de 17 | 6 de 17 |
| indictts-manipuri-q4.xrt | 4 | 49,4 MB | 5 de 17 | 5 de 17 |
| indictts-manipuri-q3.xrt | 3 | 41,4 MB | 4 de 17 | 5 de 17 |

El propio autor advierte que tres de las palabras discrepantes pertenecen a una frase escrita por alguien sin dominio de la lengua y que el reconocedor introduce errores propios. La prueba solo indica que las palabras siguen siendo inteligibles en todos los anchos, no que el sonido sea equivalente. No se publican metricas objetivas como MOS, MCD ni WER sobre corpus amplios, ni comparaciones con otros sistemas TTS.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano de los pesos, los paquetes de 3 a 8 bits (41-74 MB) caben holgadamente en cualquier GPU consumer y en CPU.
- GPU recomendadas: no se especifican; el autor indica que las pruebas se hicieron en un portatil, lo que sugiere ejecucion en CPU.
- Cabe en GPU consumer: si, en cualquier GPU con al menos 1 GB de memoria, dado el tamano de los pesos.
- Opciones de despliegue: runtime XRT (unico soportado por estos paquetes); el checkpoint original de AI4Bharat puede ejecutarse con el codigo de Indic-TTS, no incluido en este repositorio.
- Latencia y throughput: no disponibles. El autor senala que el modelo aun no se ha probado en telefono movil.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de otros sistemas TTS en manipuri en la informacion proporcionada, por lo que la comparacion cuantitativa no esta disponible. A continuacion se comparan caracteristicas estructurales con alternativas del ecosistema Indic-TTS de AI4Bharat y con soluciones multilingues genericas.

| Modelo | Idioma | Arquitectura | Voces | Formato | Licencia |
|---|---|---|---|---|---|
| IndicTTS-Manipuri-xrt (este) | manipuri | FastPitch + HiFi-GAN | 2 | XRT cuantizado | MIT |
| Indic-TTS Manipuri original (AI4Bharat) | manipuri | FastPitch + HiFi-GAN | 2 | checkpoint original | la del modelo base |
| Otros paquetes Indic-TTS de AI4Bharat | otras lenguas indias | FastPitch + HiFi-GAN | variable | checkpoint original | la del modelo base |
| Sistemas TTS multilingues genericos | varios, cobertura de manipuri no confirmada | variable | variable | variable | variable |

La ventaja diferencial de este paquete frente al checkpoint original es el formato cuantizado para XRT y la transliteracion de Meetei Mayek; la desventaja es la ausencia de evaluacion con hablantes nativos y de metricas objetivas.

## Limitaciones y advertencias

- No se ha realizado una evaluacion perceptual con hablantes nativos de manipuri; la calidad de la voz no esta validada subjetivamente.
- La prueba de inteligibilidad se limita a 17 palabras y depende de un reconocedor automatico que introduce sus propios errores.
- Los paquetes de 3 a 5 bits se derivaron del paquete de 16 bits, no del checkpoint original, por lo que acumulan error de cuantizacion; el autor recomienda escucharlos antes de usarlos en produccion.
- El modelo no se ha probado en telefono movil; el rendimiento en dispositivos de gama baja es desconocido.
- La licencia MIT se aplica al reempaquetado, pero los pesos son del modelo base y quedan sujetos a su licencia original, que debe verificarse en el repositorio de AI4Bharat.
- Cobertura limitada al manipuri; no hay soporte documentado de otros idiomas ni de cambio de codigo.
- La transliteracion de Meetei Mayek a bengali es una funcion del runtime XRT y puede introducir errores en textos con ortografia irregular.
- Riesgo de alucinacion no aplica en el sentido de los modelos de lenguaje, pero si existe riesgo de pronunciacion incorrecta en palabras fuera del dominio de entrenamiento.
- El repositorio no registra descargas ni validacion de la comunidad, lo que reduce la confianza en su mantenimiento a largo plazo.

## Enlaces

- Hugging Face: https://huggingface.co/XformAI-india/IndicTTS-Manipuri-xrt
- Repositorio de Indic-TTS de AI4Bharat: https://github.com/AI4Bharat/Indic-TTS
- Release de checkpoints v1-checkpoints-release (archivo mni.zip): disponible en el repositorio anterior
- Reconocedor IndicConformer Manipuri (usado en la evaluacion): no se proporciona enlace directo en la informacion disponible
