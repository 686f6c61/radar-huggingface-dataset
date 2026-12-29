# yui-mhcp/WaveGlow

## Resumen

WaveGlow es un vocoder neuronal desarrollado originalmente por NVIDIA que convierte espectrogramas mel en audio a 22050 Hz. Esta version ha sido portada a Keras 3 por el proyecto yui-mhcp y se distribuye como pesos listos para usar dentro del ecosistema text_to_speech del mismo autor, actuando como vocoder por defecto de todos los modelos Tacotron-2 del proyecto, con independencia del idioma.

La relevancia de esta publicacion es de caracter practico: permite ejecutar la fase de sintesis de voz (mel a onda) en Keras 3 en lugar de PyTorch, lo que simplifica el despliegue en entornos que ya usan Keras o TensorFlow. El repositorio ocupa aproximadamente 1,1 GB y esta publicado bajo licencia BSD 3-Clause, compatible con uso comercial.

No se trata de un modelo de lenguaje ni de un sistema TTS extremo a extremo: es exclusivamente la etapa de vocoder, por lo que requiere un modelo acustico (Tacotron-2) que genere los espectrogramas mel de entrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | WaveGlow (flujo normalizador generativo basado en convoluciones) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de audio; recibe espectrogramas mel) |
| Tipos de cuantizacion | no disponible (pesos en formato Keras) |
| Idiomas soportados | no disponible (el vocoder es independiente del idioma; depende del modelo Tacotron-2 asociado) |
| Licencia | BSD 3-Clause |
| Formato de pesos | formato nativo de Keras 3 (libreria `keras`) |

## Arquitectura y entrenamiento

WaveGlow es un flujo normalizador generativo (normalizing flow) que modela la distribucion de la onda de audio condicionada al espectrograma mel mediante una secuencia de capas invertibles basadas en convoluciones 1D y capas de tipo affine coupling. Su entrenamiento original de NVIDIA se realizo sobre el dataset LJSpeech (dominio publico), que contiene grabaciones de una unica hablante en ingles a 22050 Hz, y los pesos originales en PyTorch fueron liberados bajo BSD 3-Clause.

La version publicada aqui es una conversion de esos pesos originales a Keras 3, sin informacion disponible sobre reentrenamiento, ajuste fino ni cambios en los datos de entrenamiento. No se mencionan tecnicas adicionales como RLHF, DPO o decodificacion especulativa, que no aplican a un vocoder de este tipo.

## Capacidades

- Conversion de espectrogramas mel a audio PCM a 22050 Hz.
- Integracion directa con el pipeline `text_to_speech` del proyecto yui-mhcp como vocoder por defecto.
- Compatibilidad con cualquier modelo Tacotron-2 del proyecto, independientemente del idioma del modelo acustico.
- Ejecucion en Keras 3, lo que facilita el despliegue en stacks basados en Keras/TensorFlow.
- No realiza sintesis de texto a voz por si solo: no incluye front-end linguistico ni modelo acustico.
- No dispone de tool calling, capacidades de agente, vision, audio de entrada ni modos de razonamiento.

## Casos de uso

- Sintesis de voz dentro del proyecto yui-mhcp: se invoca mediante `tts('Hello world !', lang='en', vocoder='WaveGlow', directory='outputs')` para generar audio a partir del texto usando el Tacotron-2 correspondiente al idioma.
- Pipeline TTS multilingue: al ser independiente del idioma, puede combinarse con distintos modelos Tacotron-2 del proyecto para producir voz en varios idiomas sin cambiar el vocoder.
- Prototipado de sistemas TTS en Keras: equipos que ya trabajan con Keras 3 pueden integrar la etapa de vocoder sin introducir dependencias de PyTorch.
- Investigacion en sintesis de voz: permite estudiar o comparar la calidad de la fase de vocoder manteniendo fijo el modelo acustico.
- Generacion de audio para narracion automatica en aplicaciones internas: entrada de espectrogramas mel generados por Tacotron-2 y salida de audio a 22050 Hz listo para reproduccion o postprocesado.
- Evaluacion comparativa de vocoders: util como linea base frente a otros vocoders (por ejemplo, HiFi-GAN) en experimentos de calidad percibida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el repositorio ocupa 1,1 GB, por lo que se espera que los pesos en memoria ocupen un orden de magnitud similar en funcion de la precision utilizada.
- GPU recomendadas: no disponible. Al ser un vocoder de WaveGlow, es habitual ejecutarlo en GPU consumer, aunque la informacion disponible no especifica modelos concretos.
- Cabe en GPU consumer: no confirmado en la informacion disponible.
- Opciones de despliegue: Keras 3 (libreria declarada); el proyecto text_to_speech descarga el modelo en su primer uso. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de alternativas en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible.

| Modelo | Tipo | Frecuencia de muestreo | Licencia | Disponibilidad |
|---|---|---|---|---|
| WaveGlow (yui-mhcp, Keras 3) | Vocoder (normalizing flow) | 22050 Hz | BSD 3-Clause | Hugging Face (este repo) |
| WaveGlow original (NVIDIA, PyTorch) | Vocoder (normalizing flow) | 22050 Hz | BSD 3-Clause | Repositorio NVIDIA DeepLearningExamples |
| Alternativas de vocoder (p. ej. HiFi-GAN) | Vocoder | no disponible | no disponible | no disponible en la informacion proporcionada |

## Limitaciones y advertencias

- Es un vocoder, no un sistema TTS completo: sin un modelo acustico (Tacotron-2) que genere los espectrogramas mel no produce voz.
- La calidad del audio dependera de la calidad de los espectrogramas mel de entrada y del modelo Tacotron-2 utilizado.
- No se especifican idiomas soportados; el vocoder es agnostico al idioma, pero los modelos Tacotron-2 asociados pueden tener cobertura limitada.
- Los pesos originales se entrenaron con LJSpeech (voz femenina en ingles), lo que puede introducir sesgos acusticos en la salida.
- No hay datos publicados de benchmarks, latencia ni requisitos de VRAM en la informacion disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica un uso muy limitado y poca validacion comunitaria.
- Licencia BSD 3-Clause: permite uso comercial con atribucion y sin endoso, pero conviene revisar las obligaciones de distribucion de la licencia.
- La integracion esta pensada para el proyecto yui-mhcp; usarla fuera de ese contexto requerira adaptar la carga de pesos Keras 3.

## Enlaces

- Hugging Face: https://huggingface.co/yui-mhcp/WaveGlow
- Proyecto text_to_speech: https://github.com/yui-mhcp/text_to_speech
- Pesos originales de NVIDIA (PyTorch, BSD 3-Clause): https://github.com/NVIDIA/DeepLearningExamples/tree/master/PyTorch/SpeechSynthesis/Tacotron2
- Dataset LJSpeech: https://keithito.com/LJ-Speech-Dataset/
