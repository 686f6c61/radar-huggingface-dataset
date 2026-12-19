# tetiai/euphon-vad-r-GGUF

## Resumen

Euphon VAD-R GGUF es la version cuantizada en formato ggml/GGUF de Euphon VAD-R 1.1.1, un detector de actividad de voz (VAD) orientado a agentes conversacionales de voz, desarrollado por TetiAI S.r.l. (Milan). No es un modelo de lenguaje: es un modelo discriminativo pequeno (6.519.132 parametros) que cada 20 ms clasifica el audio entrante y emite eventos de habla, fin de turno, interrupcion real (*barge-in*) y momento adecuado para una reaccion corta (*backchannel*).

Su relevancia radica en que resuelve el problema de *turn-taking* en agentes de voz en tiempo real: distinguir cuando el usuario ha terminado de hablar, cuando una superposicion de voz es una interrupcion legitima y cuando conviene una reaccion breve, tareas que un VAD clasico no cubre. Ademas, se distribuye con un runtime en C++ basado unicamente en ggml, sin Python ni ONNX Runtime, lo que permite integrarlo en programas nativos con requisitos minimos de dependencias.

La cuantizacion Q8_0 ocupa 6,8 MB y procesa 20 ms de audio en aproximadamente 2 ms en un hilo de CPU (Linux x86-64, GCC 13), con una diferencia maxima de 0,035 en probabilidades de salida respecto al modelo original en fp32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal pequena para clasificacion por tramas de 20 ms (detalles de capas no disponibles) |
| Parametros totales | 6.519.132 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de audio por tramas); ventana de decision de 20 ms por trama |
| Tipos de cuantizacion | Q8_0 (6,8 MB) y F32 (24,9 MB) |
| Idiomas soportados | Multilingue (sin lista de idiomas concreta) |
| Licencia | Apache 2.0 (pesos y codigo); ggml bajo licencia MIT |
| Formato de pesos | GGUF (ggml) |

## Arquitectura y entrenamiento

El modelo base Euphon VAD-R 1.1.1 es un clasificador de audio que opera sobre tramas de 20 ms a 16 kHz y produce probabilidades por trama, que se convierten en eventos mediante reglas de decision con umbrales calibrados almacenados en el propio fichero. Los detalles de arquitectura interna (capas, atencion, convoluciones) no estan disponibles en la informacion proporcionada.

La version GGUF es una cuantizacion del modelo original: la variante Q8_0 reproduce los mismos eventos a los mismos tiempos que el original fp32 sobre 18 s de conversacion de dos hablantes, con una desviacion maxima de 0,035 en probabilidades (inferior a la del ONNX int8 original, que llega a 0,038). Los datos de entrenamiento, composicion del dataset y si hubo ajuste fino con RLHF/DPO se remiten a la model card original, pero no se detallan en la informacion disponible.

## Capacidades

- Deteccion de actividad de voz por trama de 20 ms con probabilidad calibrada.
- Deteccion de inicio y fin de habla con marcas de *onset* y *offset*.
- Deteccion de fin de turno (*end_of_turn*) para agentes conversacionales.
- Deteccion de interrupciones reales (*barge_in*) frente a ruido o solapamientos no intencionados.
- Deteccion de *backchannel*: momentos donde encaja una reaccion corta del agente sin cortar al usuario.
- Procesamiento en streaming con audio de 16 kHz mono en punto flotante.
- Entrada opcional del audio que esta reproduciendo el agente, para distinguir la voz del usuario de la del propio agente.
- Exposicion de probabilidades por trama sin reglas de decision (`listener.frame(...)`), para umbrales personalizados.
- Multilingue segun metadatos; no se especifica la lista de idiomas.
- No soporta generacion de texto, tool calling ni razonamiento: es exclusivamente un componente de deteccion de eventos de voz.

## Casos de uso

- Agentes de voz en tiempo real: integrar el modelo en el bucle de captura de audio para saber cuando el usuario ha terminado de hablar (`end_of_turn`) y disparar la respuesta del LLM sin esperas artificiales.
- Gestion de interrupciones en asistentes telefonicos: usar `barge_in` para detener la locucion del agente solo cuando la superposicion de voz es una interrupcion real, evitando cortes por ruido o por la propia voz del agente.
- Reacciones conversacionales naturales: emplear `backchannel` para insertar muletillas o asentimientos breves mientras el usuario sigue hablando, mejorando la percepcion de escucha activa.
- Sistemas embebidos y dispositivos sin Python: el runtime en C++ con ggml permite desplegar el VAD en firmware o aplicaciones nativas con un binario minimo y sin ONNX Runtime.
- Pipelines de transcripcion (ASR) con segmentacion: usar los eventos de inicio y fin de habla para trocear el audio antes de enviarlo a un modelo de reconocimiento, reduciendo coste y latencia.
- Atencion al cliente automatizada multi-turno: combinar el VAD con un LLM para gestionar conversaciones donde el agente debe saber cuando callar, cuando responder y cuando reaccionar brevemente.
- Analisis de grabaciones de dos hablantes: procesar ficheros WAV de 16 kHz con el binario incluido para extraer una linea temporal de eventos de habla, interrupciones y reacciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de rendimiento proporcionados son de fidelidad y coste computacional:

| Metrica | Q8_0 | F32 |
|---|---|---|
| Tamano del fichero | 6,8 MB | 24,9 MB |
| CPU por 20 ms de audio (un hilo) | aprox. 2 ms | aprox. 4 ms |
| Diferencia maxima frente al original fp32 | 0,035 | por debajo de 0,00001 |
| Eventos frente al original | identicos en tiempos y tipos | identicos en tiempos y tipos |

La comparacion se realizo sobre 18 s de una conversacion de dos hablantes, en Linux x86-64 con GCC 13. Como referencia, el ONNX int8 original difiere hasta 0,038.

## Requisitos de hardware

- VRAM: no aplica; el modelo corre en CPU. El fichero Q8_0 ocupa 6,8 MB y el F32 24,9 MB en memoria.
- GPU recomendadas: no disponible; no se menciona soporte GPU en la informacion proporcionada.
- Cabe en cualquier CPU moderna: aproximadamente 2 ms por trama de 20 ms en un solo hilo para Q8_0, lo que deja margen amplio para tiempo real.
- Despliegue: runtime C++ propio incluido en el repositorio, construido con CMake, que descarga ggml a una version fija. No es compatible con llama.cpp, Ollama ni LM Studio, porque no es un modelo de lenguaje.
- Integracion: `add_subdirectory(euphon-vad-r-gguf)` en CMake y enlace con `euphon_vadr`; API C++ con `euphon::Model::load`, `euphon::Listener` y `listener.push(user, agent, n)`.
- Latencia y throughput: no se proporcionan cifras agregadas de throughput; el dato disponible es el coste por trama indicado arriba.

## Comparativa con modelos similares

No se dispone de datos comparativos frente a otros VAD (por ejemplo, Silero VAD o WebRTC VAD) en la informacion proporcionada. La unica comparacion disponible es interna, frente a la version ONNX int8 del propio modelo original:

| Modelo | Tamano | Diferencia maxima vs. fp32 | Eventos | Licencia |
|---|---|---|---|---|
| Euphon VAD-R GGUF Q8_0 | 6,8 MB | 0,035 | identicos | Apache 2.0 |
| Euphon VAD-R GGUF F32 | 24,9 MB | por debajo de 0,00001 | identicos | Apache 2.0 |
| Euphon VAD-R ONNX int8 | no disponible | 0,038 | no disponible | Apache 2.0 |

## Limitaciones y advertencias

- No es un modelo de lenguaje: llama.cpp, Ollama y LM Studio no pueden abrirlo; requiere el runtime C++ del repositorio.
- El audio de entrada debe ser WAV a 16 kHz; no se documenta soporte para otras frecuencias de muestreo.
- Los umbrales calibrados vienen en el fichero; cambiarlos exige copiar `model->config`, editarlo y pasarlo al `Listener`, lo que puede alterar el comportamiento de los eventos.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no aplica en el sentido habitual, pero si existe riesgo de falsos positivos o negativos en la deteccion de eventos segun el audio y los umbrales.
- Cobertura de idiomas: se declara multilingue, pero no se detalla la lista de idiomas ni su rendimiento por idioma.
- Licencia Apache 2.0 permite uso comercial de pesos y codigo; ggml es MIT. Debe citarse el informe tecnico (DOI 10.5281/zenodo.25344354).
- El repositorio figura con 0,0 GB de tamano y 0 descargas en los metadatos, lo que puede indicar un lanzamiento muy reciente; conviene verificar la disponibilidad de los ficheros antes de integrarlo en produccion.
- La fecha de creacion indicada en los metadatos es 2026-12-19; conviene confirmar la vigencia de la informacion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/tetiai/euphon-vad-r-GGUF
- Modelo base: https://huggingface.co/tetiai/euphon-vad-r
- Informe tecnico: https://doi.org/10.5281/zenodo.25344354
- ggml: https://github.com/ggml-org/ggml
