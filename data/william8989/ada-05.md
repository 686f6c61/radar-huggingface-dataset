# william8989/ada-05

## Resumen

Ada 05 es un modelo de reconstruccion de voz desarrollado por william8989 (Cogitamus, William Beebe) que regenera una interpretacion hablada a partir de mediciones acusticas de una grabacion original. No es un modelo de texto a voz convencional: necesita esas mediciones (tono, confianza, codigos de nivel y observaciones de fase por fotograma) y no puede generarse voz solo con una transcripcion.

La parte aprendida es minima: una red neuronal de 804 parametros float32 que estima la distribucion de energia dentro de una banda de frecuencia acustica. El peso real del sistema recae en el formato de mediciones `ada04/1` (fotogramas de 5 ms, 96 codigos de nivel y 32 observaciones de fase dispersas), que a 204,8 kbit/s antes de codificacion de texto exige, por ejemplo, 78.747 bytes de JSON para la linea de apertura.

Es relevante como experimento de reconstruccion de alta fidelidad con un coste computacional minimo: el decodificador completo cabe en 3.544 bytes de SafeTensors y se ejecuta en Go sin GPU ni modulos externos. La ficha refleja que se trata de un lanzamiento muy reciente y especializado, con validacion limitada a un unico hablante de CMU ARCTIC SLT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal propia de estimacion de distribucion de energia por banda acustica; procesamiento posterior con algoritmo de pasadas iterativas (ademas del decodificador Go) |
| Parametros totales | 804 (float32) |
| Parametros activos | No aplicable (no es MoE) |
| Longitud de contexto | No aplicable en el sentido de ventana de tokens; la reconstruction trabaja por linea: entrada WAV de hasta 60 segundos, 16 kHz mono 16-bit PCM |
| Tipos de cuantizacion | No disponible; los pesos se publican en float32 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 (pesos y codigo Cogitamus); las mediciones y audio CMU ARCTIC SLT conservan su aviso propio en COPYING-SLT |
| Formato de pesos | SafeTensors (payload de 3.216 bytes; contenedor de 3.544 bytes con cabecera) |

## Arquitectura y entrenamiento

La red tiene una capa de entrada de 32x21 que combina 20 caracteristicas de contexto acustico mas una entrada constante para el sesgo oculto, 32 unidades ocultas con activacion ReLU y una matriz de salida de 32x4 con sesgo de 4 elementos. El mismo modulo se reutiliza a lo largo del tiempo y de la frecuencia. Los tensores nombrados son `decoder.input.weight` (672 valores), `decoder.output.weight` (128) y `decoder.output.bias` (4), sumando los 804 parametros indicados.

Ademas de la red, el sistema ejecuta un algoritmo de reconstruccion iterativo: parte de 56 pasadas de Ada 04 y anade 72 pasadas adicionales (128 en total), forzando la concordancia entre ventanas de audio solapadas segun la precision de las mediciones y compartiendo correcciones entre picos espectrales en competencia. El procesado de senal emplea float64 y complex128. Los parametros originales de Ada 04 permanecen sin cambios. El entrenamiento uso 854 enunciados CMU ARCTIC SLT de una unica lectora en ingles, con ajuste de hiperparametros sobre una particion de desarrollo de 82 lineas.

## Capacidades

- Reconstruccion de voz a partir de mediciones acusticas: recupera inteligibilidad, caracteristicas del hablante, ritmo y expresion contenidos en las mediciones de cada linea.
- Analisis (encode) de un WAV de entrada para generar el JSON de interpretacion en formato `ada04/1`.
- Decodificacion (decode) del JSON a WAV con el runtime Go incluido.
- Funcionamiento sin GPU, sin modulos Go externos y sin descargas de red.
- Demo de escucha en linea mediante un Space de Hugging Face.
- No soporta generacion de voz desde texto plano ni control por transcripcion.
- No soporta tool calling, agentes, vision ni razonamiento multimodal.
- Solo ingles; sin capacidad multilingue declarada.
- Etiquetas de tipo audio y speech-reconstruction; sin etiquetas de system prompt, thinking mode ni function calling.

## Casos de uso

- Archivado de audio con alta fidelidad: dado un WAV de hasta 60 segundos, se obtiene el JSON de mediciones y mas tarde se reconstruye una version escuchable sin necesidad de GPU, util para conservar actuaciones con un coste de almacenamiento conocido (204,8 kbit/s antes de codificacion de texto).
- Compresion de voz en aplicaciones embebidas: el runtime Go y los 804 parametros permiten integrar reconstruccion de voz en un dispositivo sin GPU y sin dependencias; el usuario puede decodificar localmente con Go 1.26 o superior.
- Investigacion en representaciones acusticas: el formato `ada04/1` con fotogramas de 5 ms, 96 codigos de nivel y 32 observaciones de fase permite analizar el compromiso entre tamano del JSON y fidelidad espectral o de tono en trabajos academicos.
- Prototipos de codificadores neuronales de voz: la tabla de resultados (error espectral, SNR, error de tono) sirve como linea base reproducible para comparar codecs o modelos de reconstruccion con hardware minimo.
- Distribucion en WebAssembly: las etiquetas `go` y `webassembly` sugieren despliegue en navegador; el tamano del contenedor (3.544 bytes) y la ausencia de dependencias externas facilitan el empaquetado de demos cliente.
- Validacion de pipelines de audio forense o de restauracion: se puede comparar la grabacion original con la reconstruida para detectar perdida de informacion en la representacion (error espectral medio del 2,8843 % en el conjunto de 168 lineas reservadas).
- Evaluacion de calidad perceptual en demos: el Space permite escuchar seis interpretaciones reconstruidas y comparar con el original, util para pruebas internas antes de integrar el modelo en un flujo de audio.

## Benchmarks y rendimiento

Resultados sobre 168 lineas reservadas, relativos a la grabacion original (cifras del autor, en datos ya inspeccionados por trabajos previos):

| Metrica | Ada 04, 56 pasadas | Ada 04, 128 pasadas | Ada 05, 128 total |
|---|---:|---:|---:|
| Error espectral (menor es mejor) | 3,3584 % | 3,0576 % | 2,8843 % |
| SNR de forma de onda (mayor es mejor) | 24,66 dB | 25,72 dB | 26,00 dB |
| Error de tono en fotogramas con voz conjunta | 1,027 cents | 0,851 cents | 0,715 cents |

Ada 05 redujo el error espectral en 168 de 168 lineas frente a Ada 04 estandar y en 144 de 168 frente a la ejecucion larga de Ada 04. Parte de la mejora proviene del calculo adicional. El error espectral promedio dos magnitudes relativas con ventanas de 256 y 1.024 muestras. No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente nula; los unicos pesos son 804 floats float32 y el procesado usa float64 y complex128 en CPU.
- GPU recomendadas: ninguna. No requiere GPU; el autor indica que no hace falta tarjeta grafica ni descargas de red.
- Ejecucion en GPU de consumo: no aplica; cabe en cualquier CPU.
- Entorno: Go 1.26 o superior; sin modulos Go externos; entrada WAV de 16 kHz mono 16-bit PCM de hasta 60 segundos.
- Opciones de despliegue: runtime Go propio (`go run ./cmd/ada05`); el autor indica que no hay pipeline de Transformers ni estado de optimizador.
- Latencia y throughput: no disponibles en la documentacion; el coste proviene de 128 pasadas iterativas y del procesado de senal en float64/complex128.
- Tamano en disco: 3.216 bytes de payload SafeTensors y 3.544 bytes de contenedor; las mediciones JSON por linea son el componente mayor (78.747 bytes para la linea de apertura).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Ada 05 | 804 (red) + algoritmo iterativo | WAV 60 s, 16 kHz mono | Error espectral 2,8843 %, SNR 26,00 dB, error de tono 0,715 cents | Apache 2.0 | SafeTensors + runtime Go, demo en Space |
| Ada 04 | 804 (red) | WAV 16 kHz mono | Error espectral 3,3584 % (56 pasadas) o 3,0576 % (128 pasadas) | Apache 2.0 | Version previa del mismo proyecto |
| Codecs neuronales de voz tipicos | Millones (no disponible en la informacion) | Audio general | No comparable en esta informacion | Variable | No disponible |

Como el modelo es una arquitectura propia extremadamente reducida y sin transformadores, no se dispone de alternativas directamente comparables dentro de la informacion proporcionada.

## Limitaciones y advertencias

- No genera voz a partir de una transcripcion; las mediciones acusticas son imprescindibles.
- La reconstruccion preserva la actuacion original, incluida buena parte de la voz original; cambiar de hablante no convierte automaticamente una grabacion en la voz de la demo.
- El JSON de interpretacion es sensible: quien lo reciba puede recuperar voz inteligible y caracteristicas del hablante; debe tratarse con el mismo cuidado que la grabacion.
- Entrenado con 854 enunciados de una unica lectora de CMU ARCTIC SLT; la generalizacion a hablantes no vistos y la preferencia de oyentes no se han evaluado.
- La comparacion de benchmarks se hizo sobre datos ya conocidos (20 ejemplos escuchados en el estudio de Ada 04), por lo que la cifra de mejora debe tomarse como una comparacion de ingenieria, no como una evaluacion a ciegas.
- La implementacion es una arquitectura personalizada: la configuracion descrita en el JSON es descriptiva y cambiar un campo no modifica la ejecucion; es obligado usar el runtime Go suministrado.
- No hay pipeline de Transformers ni estado de optimizador incluidos.
- El aviso de licencia de CMU ARCTIC SLT (COPYING-SLT) sigue aplicando a las mediciones y ejemplos; los pesos y el codigo del decodificador Cogitamus son Apache 2.0.
- El contenedor SafeTensors solo aloja los tensores; el runtime Go y las mediciones acusticas se distribuyen por separado.
- Solo ingles; sin soporte multilingue declarado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/william8989/ada-05
- Demo en Spaces: https://huggingface.co/spaces/william8989/ada-05-demo
- Ejemplos de audio: https://huggingface.co/william8989/ada-05/blob/main/examples/Ada-05.wav
- Linea de apertura: https://huggingface.co/william8989/ada-05/blob/main/examples/rock.wav
- Licencia del proyecto: https://huggingface.co/william8989/ada-05/blob/main/LICENSE
- Avios de adaptaciones: https://huggingface.co/william8989/ada-05/blob/main/NOTICE
- Aviso CMU ARCTIC SLT: https://huggingface.co/william8989/ada-05/blob/main/COPYING-SLT
- Corpus CMU ARCTIC SLT 0.95 (John Kominek y Alan W. Black, Carnegie Mellon University): no disponible como enlace en la informacion proporcionada.
