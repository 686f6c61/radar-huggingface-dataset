# UGREENDEV/RK182X-TTS-Qwen3-TTS-12Hz-1.7B-Base

## Resumen

UGREENDEV/RK182X-TTS-Qwen3-TTS-12Hz-1.7B-Base es una conversion a formato RKNN del modelo de sintesis de voz Qwen3-TTS-12Hz-1.7B-Base, orientada a la ejecucion en los aceleradores NPU Rockchip RK182X (chips RK1820 y RK1828). El modelo resuelve la necesidad de desplegar text-to-speech de alta calidad en hardware de borde con NPU dedicada, sin depender de GPU ni de servicios en la nube.

La conversion ha sido realizada por UGREENDEV y se distribuye con runtime RKNN v1.1.0. El repositorio ocupa 2,0 GB e incluye una configuracion de cuantizacion w4a16 para todos los componentes (Talker, Code Predictor, Speech Decoder y Text Projector), lo que reduce el peso de un modelo base de 1,7B parametros a una huella apta para dispositivos con memoria limitada.

Su relevancia radica en que demuestra la viabilidad de ejecutar TTS neuronal moderno sobre NPU Rockchip, un segmento donde tradicionalmente solo estaban disponibles modelos ligeros. La licencia Apache 2.0 del modelo base facilita su uso en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Qwen3-TTS-12Hz-1.7B-Base; componentes: Talker, Code Predictor, Speech Decoder y Text Projector) |
| Parametros totales | 1,7B (del modelo base Qwen3-TTS-12Hz-1.7B-Base) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | w4a16 (Talker, Code Predictor, Speech Decoder y Text Projector) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (modelo base) + terminos de licencia de RKNN Toolkit y RKNN Runtime |
| Formato de pesos | RKNN (runtime v1.1.0) |

Tabla adicional de configuracion:

| Version de runtime | Directorio | Chips soportados | Cuantizacion | Cores NPU |
|---|---|---|---|---|
| v1.1.0 | Qwen3-TTS-12Hz-1.7B-Base-w4a16-8 | RK1820, RK1828 | w4a16 en los cuatro componentes | Talker: 8; Code Predictor: 8; Speech Decoder: 8; Text Projector: 1 |

## Arquitectura y entrenamiento

El modelo es una conversion a RKNN del modelo de sintesis de voz Qwen3-TTS-12Hz-1.7B-Base, que emplea una frecuencia de funcionamiento de 12 Hz en su tokenizacion de audio y se descompone en cuatro submodulos: Talker, Code Predictor, Speech Decoder y Text Projector. La conversion aplica cuantizacion w4a16 a los cuatro componentes y reparte la carga entre 8 cores NPU para Talker, Code Predictor y Speech Decoder, y 1 core para el Text Projector.

El proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) no se detalla en la informacion disponible. Tampoco se describe la innovacion tecnica concreta del pipeline de conversion mas alla de la cuantizacion w4a16 y la asignacion de cores NPU.

## Capacidades

- Sintesis de voz (text-to-speech) a partir de texto.
- Ejecucion en NPU Rockchip RK182X (chips RK1820 y RK1828), sin GPU.
- Inferencia cuantizada en w4a16 en todos los submodulos.
- Despliegue con runtime RKNN v1.1.0.
- Verificacion de integridad de archivos mediante SHA256SUMS.
- No se documentan capacidades de clonado de voz, control de emocion, tool calling, agentes, razonamiento multilingue ni vision.

## Casos de uso

- Asistentes de voz en dispositivos IoT: el modelo puede generar audio hablado localmente en un RK1820/RK1828 sin conexion a la nube, lo que resulta adecuado para altavoces inteligentes y terminales industriales con memoria restringida.
- Lectura automatica de notificaciones en sistemas empotrados: la cuantizacion w4a16 reduce la huella, permitiendo alojar el modelo en dispositivos con memoria limitada para leer avisos o alertas de forma local.
- Audiolibros y contenido narrado en dispositivos de borde: la frecuencia de 12 Hz del tokenizador de audio permite generar voz con un coste computacional contenido en NPU.
- Interfaces de interaccion en equipos industriales: en paneles HMI con chip RK182X, el modelo puede emitir confirmaciones y mensajes de voz sin depender de conectividad.
- Sistemas de accesibilidad en wearables y terminales dedicados: se puede integrar en dispositivos que leen en voz alta texto de pantalla o documentos.
- Kioscos interactivos y senaletica hablada: la inferencia local en NPU evita latencias de red y costes de API, adecuada para puntos de informacion publica.
- Automatizacion de locucion en entornos aislados: en redes desconectadas, el modelo permite generar locuciones a partir de guiones en dispositivos con NPU Rockchip.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Tampoco se documentan metricas de latencia ni throughput para el modelo convertido.

## Requisitos de hardware

- Chips soportados: Rockchip RK1820 y RK1828 (familia RK182X).
- VRAM/GPU: no aplica; la ejecucion es sobre NPU integrada en el SoC Rockchip, no sobre GPU.
- Cores NPU: 8 cores para Talker, Code Predictor y Speech Decoder; 1 core para Text Projector.
- Tamano del repositorio en disco: 2,0 GB.
- Runtime: RKNN Runtime v1.1.0 y driver compatible. Verificar la version del dispositivo con `rknn-smi -v` antes de ejecutar.
- Cabe en hardware de borde basado en RK1820/RK1828; no es compatible con GPU consumer (RTX 4090, etc.) ni con backends como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Formato | Hardware objetivo | Parametros | Licencia |
|---|---|---|---|---|
| UGREENDEV/RK182X-TTS-Qwen3-TTS-12Hz-1.7B-Base | RKNN (w4a16) | NPU RK1820/RK1828 | 1,7B (base) | Apache 2.0 |
| Qwen/Qwen3-TTS-12Hz-1.7B-Base | Pesos del modelo base (no disponible en la informacion) | GPU/CPU | 1,7B | Apache 2.0 |
| Otras conversiones RKNN de TTS para RK182X | RKNN | NPU RK1820/RK1828 | No disponible | No disponible |

No se dispone de datos de rendimiento comparativo ni de otros modelos del mismo fabricante en la informacion proporcionada.

## Limitaciones y advertencias

- Solo es ejecutable en chips Rockchip RK1820 y RK1828 con RKNN Runtime v1.1.0; no es portable a GPU ni a otros NPU.
- Es obligatorio usar archivos del mismo directorio de configuracion de forma conjunta y verificar los checksums SHA256 antes del despliegue.
- La licencia del modelo base es Apache 2.0, pero se aplican adicionalmente los terminos de licencia de RKNN Toolkit y RKNN Runtime, que pueden restringir el uso comercial o la redistribucion.
- No se documentan sesgos conocidos ni riesgos de alucinacion especificos del modelo TTS, pero al ser una conversion cuantizada a w4a16 cabe esperar degradacion de calidad frente al modelo base.
- No se especifican los idiomas soportados, por lo que no se puede garantizar cobertura multilingue.
- No se han publicado benchmarks ni metricas de calidad subjetiva (MOS) en la informacion disponible.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria publica.

## Enlaces

- Hugging Face: https://huggingface.co/UGREENDEV/RK182X-TTS-Qwen3-TTS-12Hz-1.7B-Base
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-Base
- Documentacion de configuracion (ingles): Qwen3-TTS-12Hz-1.7B-Base-w4a16-8/README.md
- Documentacion de configuracion (chino): Qwen3-TTS-12Hz-1.7B-Base-w4a16-8/README_CN.md
