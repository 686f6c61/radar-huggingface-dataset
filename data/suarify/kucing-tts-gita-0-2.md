# Suarify/kucing-tts-gita-0.2

## Resumen

Kucing TTS: Gita es un modelo de sintesis de voz (text-to-speech) en malayo desarrollado por Suarify, un proyecto independiente no afiliado a Kitten TTS. Se trata de la voz femenina suave y delicada de la serie Kucing TTS, distribuida como un unico archivo ONNX por voz que puede ejecutarse tanto en navegador (WebGPU o WASM) como en Node.js y Python con un solo hilo de CPU. El modelo resuelve el problema de sintesis de voz ligera en malayo para entornos con recursos muy limitados, sin necesidad de GPU dedicada.

Tecnicamente es un decoder compacto de tipo source-filter entrenado sobre habla en malayo, con aproximadamente 7,9 millones de pesos cuantizados a int8 y constantes en fp16. El archivo ONNX cuantizado ocupa 8,46 MB (8,07 MiB) y el repositorio completo ronda los 8,7 MB incluyendo el G2P, la configuracion y el codigo de inferencia. La salida es audio float32 a 24 kHz.

Su relevancia actual radica en el despliegue en el borde: el modelo sintetiza a unas 24 veces el tiempo real en un solo hilo de CPU con ONNX Runtime y a unas 4,4 veces en navegador sobre WASM. La calidad, sin embargo, esta declarada como no verificada por el propio autor: no se ha medido CER ni UTMOS ni se ha realizado prueba de escucha humana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder compacto source-filter (text-to-speech) |
| Parametros totales | ~7,9 M (7.795.388 pesos int8) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el texto largo se trocea en fragmentos) |
| Tipos de cuantizacion | int8 en pesos, constantes fp16, bases DFT generadas |
| Idiomas soportados | Malayo (ms) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`onnx/model_quantized.onnx`) |
| Frecuencia de muestreo | 24 kHz, salida float32 |
| Tamano del archivo | 8.461.467 bytes (8,46 MB / 8,07 MiB) |
| Tamano del repositorio | ~8,7 MB (con G2P, config y codigo) |

## Arquitectura y entrenamiento

El modelo es un decoder compacto de tipo source-filter entrenado sobre habla en malayo. La card no documenta la voz profesora o voz objetivo de esta hablante, ni el volumen o la composicion del dataset de entrenamiento. El front end de texto en malayo es el G2P basado en reglas del propio proyecto, que incorpora correcciones especificas: la palabra "setengah" se procesa sin la /h/ final y el termino ingles code-switched "confirmed" se pronuncia como "kohn-firm".

La version 0.2 introduce un grafo seguro para WebGPU: elimina operaciones en float64 y limita los limites de slice en int64. Los pesos no cambian respecto a la version 0.1. No se documenta el uso de RLHF, DPO ni tecnicas de decodificacion especulativa; el modelo se distribuye unicamente como ONNX cuantizado a int8.

## Capacidades

- Sintesis de voz a partir de texto en malayo, con salida de audio float32 a 24 kHz.
- Voz femenina suave y delicada (perfil "Gita" de la serie Kucing TTS).
- Ejecucion en navegador mediante WebGPU o WASM.
- Ejecucion en Node.js y Python con un solo hilo de CPU a traves de ONNX Runtime.
- G2P basado en reglas con correcciones para palabras concretas del malayo y para terminos ingleses code-switched.
- Troceado automatico de texto largo en fragmentos.
- No soporta tool calling, function calling, agentes, vision, audio de entrada ni modo de razonamiento; es exclusivamente TTS.

## Casos de uso

- Lectura de contenido web en malayo dentro del navegador: el modelo se ejecuta sobre WebGPU o WASM sin backend, lo que permite sintetizar articulos o avisos directamente en el cliente con un archivo de 8,46 MB.
- Asistentes de voz embebidos en dispositivos de bajos recursos: con unas 24 veces el tiempo real en un solo hilo de CPU, puede generar respuestas habladas en Raspberry Pi o moviles sin GPU dedicada.
- Accesibilidad para personas con discapacidad visual: lectura de interfaces y documentos en malayo en aplicaciones de escritorio o moviles mediante el paquete de Node.js o Python.
- Anuncios y avisos automatizados en malayo: generacion de mensajes de voz pregrabados para transporte publico, comercio o telefonia con el SDK de Suarify.
- Prototipado rapido de productos de voz: al ocupar menos de 9 MB, se integra en pipelines de CI/CD y entornos de test sin coste de infraestructura.
- Sistemas de navegacion o kioscos interactivos offline: sintesis local en malayo sin conexion a servicios en la nube, adecuada para entornos con conectividad limitada.
- Investigacion en TTS de bajos recursos: modelo de referencia para comparar estrategias de cuantizacion int8 y despliegue ONNX en malayo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad en la informacion disponible. La card indica explicitamente que no se ha medido CER para Gita, ni UTMOS, ni se ha realizado prueba de escucha humana.

| Metrica | Valor |
|---|---|
| CER | No medido |
| UTMOS | No medido |
| Prueba de escucha humana | No realizada |
| Velocidad en CPU (1 hilo, ONNX Runtime) | ~24x tiempo real (medido en la voz Elena) |
| Velocidad en navegador (WASM) | ~4,4x tiempo real (medido en la voz Elena) |

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo esta pensado para CPU y navegador. En GPU, el archivo de 8,46 MB cabe en cualquier VRAM disponible.
- GPU recomendadas: no requiere GPU dedicada; funciona en cualquier GPU integrada o discreta con soporte WebGPU para el modo navegador.
- Cabe en GPU de consumo: si, en cualquier GPU de consumo actual e incluso en GPUs integradas, dado el tamano del modelo.
- Opciones de despliegue: ONNX Runtime (Python y Node.js), navegador via WebGPU o WASM, paquete `@suarify/kucing-tts` y libreria `kucing` de Python.
- Latencia y throughput: aproximadamente 24x tiempo real en un hilo de CPU y 4,4x en navegador sobre WASM, segun mediciones del autor sobre la voz Elena (no cronometrado por voz).

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. Como referencia cualitativa, se trata de un TTS de malayo extremadamente compacto (8,46 MB, ~7,9 M de parametros) orientado a ejecucion en CPU y navegador, frente a sistemas TTS neuronales de mayor tamano que requieren GPU. La comparacion con Piper, Coqui TTS u otros motores ligeros no puede realizarse con rigor sin datos publicados de CER o UTMOS para este modelo.

## Limitaciones y advertencias

- Calidad no verificada: el autor declara que no se ha medido CER ni UTMOS y que no hay prueba de escucha humana; recomienda escuchar antes de desplegar.
- No es calidad de estudio: la propia card califica el modelo como no apto para produccion de audio de alta fidelidad.
- Pronunciacion de nombres, acronimos y prestamos del ingles: el G2P basado en reglas puede fallar en estos casos, y no hay puntuacion publicada de code-switching.
- El troceado de texto largo puede alterar el ritmo de la locucion.
- Solo soporta malayo (ms); no hay capacidades multilingues documentadas.
- Sesgos conocidos: no documentados en la card.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si puede producir pronunciaciones incorrectas por las limitaciones del G2P.
- Licencia Apache 2.0: permite uso comercial, pero se exige indicar que la voz es sintetica cuando se utilice.
- Proyecto independiente: no es un producto oficial de Kitten TTS ni esta afiliado o respaldado por sus autores; consultar el archivo `NOTICE` para creditos de modelo base y datos.
- El repositorio figura con 0.0 GB en los metadatos de Hugging Face, aunque la card detalla un tamano real de unos 8,7 MB.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/kucing-tts-gita-0.2
- Demo en navegador: https://huggingface.co/spaces/Suarify/kucing-tts-web
- Paquete npm: `@suarify/kucing-tts` (referenciado en la card)
- Libreria Python: `kucing` (referenciada en la card)
