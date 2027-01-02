# Suarify/kuih-tts-yvonne-cantonese-1mb-v0.1

## Resumen

Kuih TTS Yvonne Cantones 1 MB v0.1 es un modelo de sintesis de voz (text-to-speech) en cantonés desarrollado por Suarify, distribuido como un unico archivo ONNX de 985 KB que se ejecuta en CPU sin necesidad de GPU. Genera audio mono a 24 kHz a partir de caracteres chinos, tanto en escritura tradicional como simplificada, mediante un frontal que convierte texto a ids del vocabulario Kokoro v1.1 y una red neuronal de 1,09 millones de parametros en total (0,57 M en la parte de audio y 0,52 M en la de texto).

El modelo es relevante por su extrema ligereza: ocupa menos de 1 MB en disco y alcanza 32 veces tiempo real en un solo hilo de CPU (Ryzen 7 7730U), lo que lo hace apto para dispositivos embebidos, navegador o entornos sin aceleracion. No es un modelo de lenguaje: es un sintetizador acustico especializado en una unica voz femenina y en un unico idioma, el cantonés (codigo `yue`), con control de velocidad y de tono (pitch y rango en semitonos).

Se publico el 30 de diciembre de 2026 bajo licencia CC-BY-4.0 y forma parte de la familia Kuih TTS de Suarify, que incluye variantes de mayor tamano (9 MB) y una version Fast de este mismo modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal acustica TTS con frontal de texto basado en el vocabulario de Kokoro v1.1; arquitectura interna detallada no disponible |
| Parametros totales | 1,09 M (0,57 M parte de audio + 0,52 M parte de texto) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; el modelo procesa secuencias de ids de texto de longitud variable) |
| Tipos de cuantizacion | Pesos empaquetados en 8 bits (audio) y mayoritariamente en 4 bits (texto), desempaquetados al cargar el archivo |
| Idiomas soportados | Cantonés (`yue`) |
| Licencia | CC-BY-4.0 (codigo de ejecucion Apache-2.0) |
| Formato de pesos | ONNX (archivo unico de 985 KB) |

## Arquitectura y entrenamiento

El modelo se compone de dos bloques: una parte de audio de 0,57 M de parametros que partio del modelo Yvonne 1 MB (variante Singlish) y se adapto a esta voz con unas 600 lineas leidas a partir del modelo Yvonne Cantones 9 MB; y una parte de texto de 0,52 M de parametros que aprendio el tiempo, el tono y las caracteristicas del modelo de 9 MB a partir de 6.000 lineas. La entrada son `input_ids` en formato int64 de forma [1, T] generados por un frontal que usa el vocabulario de Kokoro v1.1, junto con controles escalares de `speed`, `pitch` (en semitonos) y `range` (movimiento de tono).

Los datos de entrenamiento de texto provienen del corpus Multi-purpose Cantonese life-scenarios (`leeduckgo/cantonese-life-scenarios-corpus`, CC-BY-4.0). El audio profesor se genero con OmniVoice (`k2-fsa/OmniVoice`) y la comprobacion automatica de calidad se hizo con SenseVoiceSmall (FunAudioLLM). La conversion de texto a jyutping y de escritura se realiza con ToJyutping y OpenCC, respectivamente. No se indica si hubo RLHF o DPO, ni el numero de tokens o horas de audio empleados.

## Capacidades

- Sintesis de voz femenina en cantonés (`yue`) a 24 kHz mono.
- Acepta entrada en caracteres chinos tradicionales y simplificados.
- Control de velocidad de habla (`speed`: 1 normal, mayor que 1 mas rapido).
- Control de tono en semitonos (`pitch`) y de movimiento tonal (`range`: 1 normal, 0,5 mas plano, 1,5 mas expresivo).
- Ejecucion en CPU sin GPU, con 32x tiempo real en un solo hilo (Ryzen 7 7730U).
- Distribucion en un unico archivo ONNX de 985 KB, facil de incrustar en aplicaciones ligeras.
- No dispone de tool calling, function calling, modo de razonamiento ni capacidades de agente: es un modelo exclusivamente de texto a voz.
- No soporta vision, audio de entrada ni otras modalidades.

## Casos de uso

- Avisos y notificaciones en aplicaciones moviles o de escritorio: el modelo ocupa menos de 1 MB y se ejecuta en CPU, por lo que puede incrustarse en clientes ligeros para leer en voz alta mensajes cortos en cantonés sin depender de la nube.
- Lectura de textos de interfaz para usuarios cantonoparlantes: su frontal acepta caracteres simplificados y tradicionales, lo que permite convertir etiquetas, botones y mensajes de la app a voz con control de velocidad.
- Sistemas embebidos y dispositivos IoT: la huella de 985 KB y la inferencia 32x tiempo real en un solo hilo de CPU lo hacen apto para Raspberry Pi, routers o microcontroladores con ONNX Runtime.
- Generacion de locuciones para contenidos educativos de aprendizaje de cantonés: los controles de `pitch` y `range` permiten ajustar la prosodia para ejercicios de pronunciacion o dictado.
- Prototipado rapido de asistentes por voz en cantonés: con cuatro dependencias Python (onnxruntime, soundfile, numpy, opencc y ToJyutping) se puede obtener un WAV en una linea de comandos, util para validar dialogos antes de invertir en un TTS mayor.
- Accesibilidad en paginas web y kioscos: la version Fast del modelo alcanza 69x tiempo real, lo que permite leer frases cortas en tiempo real en un navegador o en un terminal de atencion sin GPU dedicada.
- Pruebas de calidad de datos TTS: el modelo puede servir como referencia ligera para comparar pronunciacion cantonosa o como limitrofe de la familia Kuih TTS en experimentos de destilacion.

## Benchmarks y rendimiento

Los resultados publicados por el autor se orientan a calidad de sintesis y velocidad, no a benchmarks de lenguaje como MMLU o HumanEval (no aplican a un modelo TTS).

| Metrica | 1 MB Fast 0.1 | 1 MB v0.1 | 9 MB |
|---|---|---|---|
| UTMOS22 (naturalidad, 1-5) | 3,12 | 3,14 | 3,19 |
| Similitud de voz con el modelo 9 MB (1 = identica) | 0,93 | 0,93 | 1 |
| Lineas entendidas por SenseVoice (error de caracteres <= 35%) | 118 de 125 | no ejecutado | 110 de 125 |
| Error medio de caracteres en las mismas lineas | 13% | no ejecutado | 19% |
| Velocidad en 1 hilo de CPU (Ryzen 7 7730U) | 69x tiempo real | 32x tiempo real | 22x tiempo real |
| Tamano de archivo | 992 KB | 985 KB | 9,3 MB |

Nota del autor: UTMOS mide calidad de sonido, no acento ni tonos; las puntuaciones dependen de las lineas de test, por lo que solo deben compararse dentro de esta tabla. La velocidad en navegador no ha sido medida.

## Requisitos de hardware

- Inferencia en CPU: no requiere GPU ni VRAM dedicada; el archivo de pesos ocupa 985 KB y se desempaqueta al cargar.
- GPU recomendadas: no se indica ninguna; el modelo esta pensado para CPU.
- Cabe en cualquier GPU consumer, pero no la aprovecha; su encaje natural son CPU de portatil o de placa unica.
- Velocidad medida: 32x tiempo real en un hilo de Ryzen 7 7730U (muestras de 985 KB); la variante Fast 0.1 alcanza 69x en el mismo hilo.
- Opciones de despliegue: ONNX Runtime (Python), con el frontal en `frontend/` del repositorio; no se proporcionan guias para llama.cpp, Ollama, vLLM ni TGI porque no aplican a un modelo TTS.
- Dependencias de ejecucion indicadas en la model card: `onnxruntime`, `soundfile`, `numpy`, `opencc-python-reimplemented` y `ToJyutping`.
- Latencia y throughput en navegador: no disponibles. No se publican cifras de latencia por peticion ni de memoria pico.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables de otros autores; la unica comparativa publicada es la del propio autor dentro de la familia Kuih TTS:

| Modelo | Parametros | Tamano | Velocidad (1 hilo CPU) | UTMOS22 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Kuih TTS Yvonne Cantones 1 MB v0.1 | 1,09 M (0,57 M audio + 0,52 M texto) | 985 KB | 32x tiempo real | 3,14 | CC-BY-4.0 | ONNX en Hugging Face |
| Kuih TTS Yvonne Cantones 1 MB Fast 0.1 | no disponible | 992 KB | 69x tiempo real | 3,12 | no disponible en la informacion proporcionada | ONNX en Hugging Face |
| Kuih TTS Yvonne Cantones 9 MB v0.1 | no disponible | 9,3 MB | 22x tiempo real | 3,19 | no disponible en la informacion proporcionada | ONNX en Hugging Face |

No hay datos publicados para contrastar con otros sistemas TTS en cantonés (por ejemplo, modelos multilingues o de mayor tamano); por tanto, la comparativa con alternativas externas se considera no disponible.

## Limitaciones y advertencias

- Solo habla cantonés; no soporta mandarin, ingles ni otros idiomas.
- Frases cortas y palabras poco frecuentes pueden resultar poco inteligibles, segun indica el propio autor.
- Las metricas de calidad proceden de evaluaciones automaticas (UTMOS22 y SenseVoice), no de pruebas de escucha con personas.
- El error medio de caracteres de referencia es del 13% en las 125 lineas de test; en produccion, los errores de pronunciacion o tonos pueden ser perceptibles.
- Sesgos conocidos: el modelo esta entrenado con un corpus de escenarios cotidianos y una unica voz femenina; no se han evaluado sesgos de acento, edad o genero.
- Riesgo de alucinacion en el sentido TTS: puede generar pronunciaciones incorrectas o audio ininteligible en entradas fuera de dominio.
- La licencia CC-BY-4.0 exige mantener la atribucion al usar o compartir el modelo y el texto de entrenamiento; no hay restriccion de uso comercial, pero el autor descarga toda responsabilidad (sin garantia).
- El codigo de ejecucion es Apache-2.0, distinto de la licencia del modelo; hay que revisar ambos terminos en el repositorio GitHub.
- La velocidad en navegador no esta medida; no se deben extrapolar las cifras de CPU de escritorio a otros entornos.
- El modelo no incluye su propio frontal de texto dentro del archivo ONNX; es necesario desplegar el frontend para generar los `input_ids` de Kokoro v1.1.

## Enlaces

- Hugging Face: https://huggingface.co/Suarify/kuih-tts-yvonne-cantonese-1mb-v0.1
- Modelo hermano Fast 0.1: https://huggingface.co/Suarify/kuih-tts-yvonne-cantonese-1mb-fast-0.1
- Modelo hermano 9 MB: https://huggingface.co/Suarify/kuih-tts-yvonne-cantonese-9mb-v0.1
- Modelo base Yvonne 1 MB (Singlish): https://huggingface.co/Suarify/kuih-tts-yvonne-singlish-1mb-v0.2
- Repositorio GitHub: https://github.com/suarify/kuih-tts
- Audio profesor OmniVoice: https://huggingface.co/k2-fsa/OmniVoice
- Corpus de entrenamiento: https://huggingface.co/datasets/leeduckgo/cantonese-life-scenarios-corpus
- Muestras de audio: https://huggingface.co/Suarify/kuih-tts-yvonne-cantonese-1mb-v0.1/tree/main/samples
