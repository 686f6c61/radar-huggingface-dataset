# rolandnsharp/oscillator-asr

## Resumen

Oscillator-asr es un reconocedor de voz en ingles de 10,4 millones de parametros desarrollado por rolandnsharp, publicado bajo licencia MIT y distribuido como un unico fichero C sin dependencias externas. Su proposito no es competir en precision con los modelos grandes, sino demostrar una arquitectura de bajo coste computacional que transcribe en tiempo real sobre hardware muy limitado, concretamente una ClockworkPi uConsole con un SoC Rockchip RK3399 y un solo nucleo Cortex-A53.

El modelo sustituye los mecanismos habituales de atencion y convolucion por un banco de 64 osciladores complejos amortiguados que operan a la frecuencia de muestreo de 16 kHz, seguido de seis bloques recurrentes de polos complejos a 50 Hz. Esta eleccion hace que el estado sea de tamano fijo, de modo que el coste y la memoria por segundo de audio son constantes independientemente de la duracion de la entrada, algo que los transformers con atencion cuadratica no pueden ofrecer.

Es relevante ahora porque demuestra empiricamente que es posible obtener transcripcion en streaming con un WER de 8,7 % en LibriSpeech test-clean consumiendo 86 MB de memoria pico y con un factor de tiempo real de 0,45 en un nucleo lento, superando en velocidad a Zipformer, Moonshine y Whisper en ese mismo escenario. El autor califica explicitamente el modelo como de investigacion: el interes esta en la arquitectura y su perfil de coste, no en la precision absoluta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Banco de 64 osciladores complejos amortiguados (front end) + 6 bloques recurrentes de polos complejos con MLP con compuertas (backbone) + CTC sobre caracteres |
| Parametros totales | 10,4 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica en el sentido de transformers; estado de tamano fijo, coste constante por segundo de audio (sin limite de duracion) |
| Tipos de cuantizacion | int8 (build int8 documentado); pesos originales en punto flotante dentro del fichero `model.bin` |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | binario propio (`model.bin`) consumido por el ejecutable C; modelo de lenguaje separado en formato `.zlm` |
| Frecuencia de muestreo | 16 kHz mono |
| Latencia de salida | texto cada 320 ms (20 ms por trama de caracteristicas, 50 Hz de backbone) |
| Memoria pico | 86 MB (clips cortos, 3-gram de 23,9 MB); 111 MB (audio de 87 s); 117 MB con el 3-gram por defecto de 56,4 MB |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

El front end es un banco de 64 osciladores complejos amortiguados que corren a la frecuencia de muestreo completa de 16 kHz, con la recursion z_t = c · z_(t-1) + x_t donde c = exp(-dt/tau + 2·pi·i·f·dt). Tanto las frecuencias f como las constantes de decaimiento tau son parametros aprendidos. No hay FFT ni convolucion: cada 20 ms se extrae el estado del banco (parte real, parte imaginaria y energia) y ese vector constituye la caracteristica de entrada. El backbone son seis bloques recurrentes de polos complejos a 50 Hz, con tiempos de decaimiento aprendidos que van desde menos de una trama hasta unos 8 segundos, cada uno seguido de un MLP con compuertas. No existe atencion en ningun punto de la red.

La decodificacion es CTC sobre caracteres, con decodificacion voraz durante el habla y re-decodificacion en cada pausa mediante busqueda de haz de prefijos con un modelo de lenguaje 3-gram de LibriSpeech (OpenSLR 11), tambien implementado en el mismo fichero C. El modelo se entreno con LibriSpeech 960 h (train-clean-100, train-clean-360 y train-other-500) en mu-law a 16 kHz, con un esquema de 150.000 actualizaciones sobre lotes de 240 s de audio. Los hiperparametros del decodificador se ajustaron exclusivamente sobre conjuntos de desarrollo, nunca sobre test.

El autor documenta tambien los experimentos que no funcionaron, cada uno pre-registrado con una prediccion numerica antes de medirse: aumento de datos (ganancias relativas de 1-3,5 %, por debajo del efecto minimo), unidades BPE de 256 en lugar de caracteres (3,5 % peor en test-clean con decodificacion voraz), lookahead de 200 ms (sin efecto significativo) y decaimiento dependiente de la entrada al estilo Mamba (+2,7 puntos de WER). El modelo puntua aproximadamente el doble de bien sobre audio de entrenamiento que sobre audio de test, lo que sugiere margen de mejora por capacidad.

## Capacidades

- Transcripcion de voz en ingles en streaming: emite texto mientras el usuario habla, con actualizaciones cada 320 ms, sin esperar al final del enunciado.
- Decodificacion en dos modos: voraz durante el habla y busqueda de haz de prefijos con 3-gram en cada pausa, con parametros alpha y beta configurables.
- Coste y memoria constantes por segundo de audio gracias al estado de tamano fijo, sin degradacion en grabaciones largas.
- Ejecucion sin dependencias: un unico fichero C compilable con `cc -O3`, mas la biblioteca matematica.
- Modo fichero (WAV de 16 kHz mono) y modo streaming (entrada raw por tuberia, por ejemplo desde `arecord`).
- Cuantizacion int8 integrada en el ejecutable para reducir memoria y acelerar la inferencia.
- Modelo de lenguaje 3-gram opcional en dos tamanos (23,9 MB y 56,4 MB) con ajuste de pesos de interpolacion.
- No soporta tool calling, function calling, agentes, vision, audio de entrada distinto de voz, ni capacidades multilingues mas alla del ingles.

## Casos de uso

- Dictado en dispositivos de bolsillo: el modelo esta disenado para una uConsole con RK3399 y transcribe mientras se habla con 86 MB de memoria pico, lo que permite dictar en un dispositivo ARM de gama baja sin conexion a red.
- Subtitulado en directo de bajo consumo: la salida cada 320 ms y el coste constante por segundo permiten generar subtitulos incrementales en retransmisiones largas sin que la memoria crezca con la duracion.
- Asistentes de voz embebidos: al ser un unico binario C sin dependencias, se integra en firmwares o sistemas minimos donde no es viable desplegar un runtime de Python ni una libreria de inferencia completa.
- Notas de reunion en grabaciones de larga duracion: con RTF 0,34 sobre un fichero de 87 segundos y 111 MB de memoria pico, procesa audio extenso en menos que tiempo real en un solo nucleo, algo que Whisper no consigue en ese hardware.
- Procesamiento por lotes en servidores modestos: al no requerir GPU ni framework de deep learning, se puede ejecutar en contenedores ligeros o en el propio servidor de telefonia para transcribir llamadas grabadas.
- Prototipado e investigacion en arquitecturas de estado: sirve como referencia reproducible para estudiar modelos recurrentes de polos complejos y osciladores aprendidos, con todos los experimentos y resultados publicados.
- Transcripcion de comandos de voz en ingles en entornos con restricciones de memoria: para clips cortos en hardware de cuatro nucleos, el modelo ofrece un equilibrio razonable entre velocidad y precision, aunque Moonshine tiny sea mas preciso en ese escenario.

## Benchmarks y rendimiento

LibriSpeech, WER (menor es mejor) sobre las 2.620 y 2.939 utterances completas de test-clean y test-other. Velocidad y memoria medidas en una uConsole (Rockchip RK3399), como mediana de tres pasadas, incluyendo carga de modelo y LM. RTF es segundos de computo por segundo de audio. "Joined" es un fichero de 87 s construido uniendo los 12 clips de banco (EXP-0052).

| Sistema | test-clean | test-other | RTF, 1 nucleo A53 | RTF, 4 nucleos | RTF, joined 87 s, 1 nucleo | RSS pico, MB (clips / joined) |
|---|---|---|---|---|---|---|
| Oscillator-asr, int8 + 3-gram | 9,1 % | 26,1 % | 0,45 | (1 hilo) | 0,34 | 86 / 111 |
| sherpa-onnx streaming Zipformer 20M, int8 | 11,1 % | 19,0 % | 0,53 | (1 hilo) | 0,55 | 166 / 106 |
| Moonshine tiny | 4,6 % | 11,8 % | 0,63 | 0,39 | 2,58 | 256 / 1.752 |
| Moonshine base | 3,4 % | 8,3 % | 1,26 | 0,62 | 4,66 | 459 / 2.157 |
| whisper tiny.en | 5,1 % | 12,4 % | 5,18 | 1,33 | 2,66 | 182 / 258 |
| whisper base.en | 3,9 % | 9,5 % | 11,47 | 2,88 | 5,38 | 290 / 367 |

La fila de este modelo usa el 3-gram original de 23,9 MB con alpha 0,7 y beta 1,0. En el nucleo Cortex-A72, el mismo build int8 con 3-gram corre a RTF 0,16.

Comparativa interna de decodificadores (anchura de haz 64, programa C int8, EXP-0049 y EXP-0054):

| Decodificador | test-clean | test-other | RSS pico | RTF en A53 |
|---|---|---|---|---|
| Voraz (PyTorch) | 16,8 % | 37,9 % | no disponible | no disponible |
| 3-gram 3e-7 (23,9 MB), alpha 0,7, beta 1,0 (primera release) | 9,05 % | 26,1 % | 86 MB | no disponible |
| 3-gram 3e-7 (23,9 MB), alpha 0,7, beta 2,0 | 9,08 % | 25,7 % | 86 MB | 0,40 |
| 3-gram 1e-7 (56,4 MB), alpha 0,7, beta 2,0 (por defecto) | 8,65 % | 25,3 % | 117 MB | 0,42 |

Los RTF de esta segunda tabla proceden de una sesion distinta a la de la comparativa general; el autor advierte que los tiempos en A53 varian hasta un 40 % entre sesiones, por lo que solo deben compararse numeros dentro de una misma tabla.

## Requisitos de hardware

- Memoria: 86 MB de RSS pico con clips cortos y el 3-gram de 23,9 MB; 111 MB con audio de 87 s; 117 MB con el 3-gram por defecto de 56,4 MB.
- CPU: funciona en un solo nucleo Cortex-A53 (RTF 0,45) y en Cortex-A72 (RTF 0,16); no requiere GPU.
- GPU recomendadas: no aplica; el modelo no usa aceleracion grafica. Cualquier CPU x86-64 o ARM moderna ejecutaria el binario con holgura.
- Cabe en cualquier GPU de consumo y en la mayoria de microcontroladores de gama alta con suficiente RAM, aunque el despliegue previsto es puramente CPU.
- Opciones de despliegue: compilacion directa del fichero C con `cc -O3 -ffast-math -fno-finite-math-only -o zara_stt zara_stt.c -lm`; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Entrada: WAV de 16 kHz mono en modo fichero, o flujo raw por tuberia con `--stream` (por ejemplo `arecord -q -f S16_LE -r 16000 -c 1 -t raw`).
- Latencia: salida de texto cada 320 ms; en la uConsole con auriculares se recomienda el script `dictate.sh` porque el codec entrega el microfono como canal izquierdo menos derecho.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / estado | WER test-clean | WER test-other | RTF 1 nucleo A53 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Oscillator-asr | 10,4 M | estado fijo, coste constante | 8,7-9,1 % | 25,3-26,1 % | 0,45 | MIT | Hugging Face, fichero C |
| sherpa-onnx streaming Zipformer 20M int8 | 20 M | streaming | 11,1 % | 19,0 % | 0,53 | no disponible en la informacion | sherpa-onnx |
| Moonshine tiny | no disponible | no disponible | 4,6 % | 11,8 % | 0,63 (0,39 con 4 nucleos) | no disponible en la informacion | disponible |
| Moonshine base | no disponible | no disponible | 3,4 % | 8,3 % | 1,26 (0,62 con 4 nucleos) | no disponible en la informacion | disponible |
| whisper tiny.en | no disponible | 30 s (ventana fija) | 5,1 % | 12,4 % | 5,18 (1,33 con 4 nucleos) | no disponible en la informacion | disponible |

El modelo gana en velocidad y huella de memoria en un solo nucleo y en audio largo, pero pierde claramente en precision frente a Moonshine y Whisper. Con cuatro nucleos libres y clips cortos, Moonshine tiny es la opcion mas solida; con un solo nucleo o grabaciones extensas, este modelo es preferible.

## Limitaciones y advertencias

- Precision limitada: 8,7 % de WER en test-clean y 25,3 % en test-other, muy por detras de Whisper y Moonshine. Apto para dictado sobre voz limpia, no para transcripcion de audio ruidoso o con acentos marcados.
- Solo ingles: no hay soporte multilingue ni deteccion de idioma.
- Modelo de investigacion: el propio autor lo presenta como una demostracion de arquitectura y coste, no como un producto listo para produccion.
- Brecha train/test: el modelo puntua aproximadamente el doble de bien en audio de entrenamiento que en test, lo que indica sobreajuste y margen de mejora por capacidad.
- Sin atencion: aunque el coste es constante, la arquitectura no puede aprovechar contexto global de la misma forma que un transformer, lo que probablemente contribuye al WER en test-other.
- Dependencia del modelo de lenguaje: buena parte de la precision depende del 3-gram de LibriSpeech, entrenado sobre el mismo corpus que los datos de evaluacion; en dominios distintos el WER puede degradarse.
- Variabilidad de medida: los tiempos en Cortex-A53 varian hasta un 40 % entre sesiones, por lo que las cifras de RTF no son directamente comparables entre tablas.
- Licencia MIT: permite uso comercial y modificacion, pero el modelo de lenguaje 3-gram derivado de LibriSpeech y los pesos deben revisarse por separado en cuanto a sus condiciones de origen.
- Formato propietario: los pesos no estan en safetensors ni GGUF, sino en un binario propio consumido por el ejecutable C, lo que limita la integracion con herramientas del ecosistema.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso comunitario ni de mantenimiento a largo plazo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rolandnsharp/oscillator-asr
- Experimento EXP-0052 (comparativa de reconocedores): https://experiments.blah.dev/EXP-0052
- Experimento EXP-0049 (decodificadores): https://experiments.blah.dev/EXP-0049
- Experimento EXP-0054 (decodificadores): https://experiments.blah.dev/EXP-0054
- Experimento EXP-0053 (aumento de datos): https://experiments.blah.dev/EXP-0053
- Experimento EXP-0055 (unidades BPE): https://experiments.blah.dev/EXP-0055
- Experimento EXP-0063 (lookahead de 200 ms): https://experiments.blah.dev/EXP-0063
- Experimento EXP-0064 (decaimiento tipo Mamba): https://experiments.blah.dev/EXP-0064
- Dataset LibriSpeech (OpenSLR): https://www.openslr.org/12/
- Modelo de lenguaje 3-gram de LibriSpeech (OpenSLR 11): https://www.openslr.org/11/
