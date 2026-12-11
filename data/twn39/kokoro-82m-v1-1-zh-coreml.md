# twn39/Kokoro-82M-v1.1-zh-CoreML

## Resumen

Kokoro-82M-v1.1-zh-CoreML es una conversión a CoreML del modelo de síntesis de voz hexgrad/Kokoro-82M-v1.1-zh, publicada por el usuario twn39. El modelo original es un sistema text-to-speech de 81,81 millones de parámetros que genera audio a 24 kHz en mandarín y en inglés, con 103 voces oficiales. Esta versión reempaqueta los pesos en formato CoreML `MLProgram` precompilado (`.mlmodelc`) para ejecutarse de forma nativa en la Apple Neural Engine (ANE) de dispositivos iOS 18+ y macOS 15+.

La aportación principal no es un nuevo modelo de lenguaje, sino una reingeniería de despliegue: los pesos ocupan 142 MB (frente a los 327,2 MB del checkpoint PyTorch en FP32) y el conjunto completo con las 103 voces llega a 194 MB. El autor reporta una verificación end-to-end en un iPhone 17 Pro físico (A19 Pro, iOS 26.2) con velocidades de 28 a 35 veces tiempo real, un consumo de 121 a 182 MB de RAM y una SNR de forma de onda de entre 34,2 y 42,8 dB respecto a la referencia en FP32.

El interés actual es práctico: permite ejecutar TTS multilingüe de calidad en el propio dispositivo, sin conexión a red ni servidores, con residencia casi total en la ANE. La licencia Apache 2.0 del modelo base se mantiene, lo que facilita su integración en aplicaciones comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS neural basado en Kokoro (encoder ALBERT + TextEncoder convolucional + DurationEncoder BiLSTM + decoder AdaIN ResBlk + vocoder ISTFTNet 2D time-folded); empaquetado CoreML `MLProgram` con MultiFunction y weight sharing |
| Parametros totales | 81,81 M (modelo base Kokoro-82M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; cubre utterances de hasta ~18 s por chunk en un solo forward pass (bucket `f720`) |
| Tipos de cuantizacion | FP16 puro en módulos ANE; W8A32 (pesos INT8, cómputo FP32) en los módulos RNN de CPU; FP32 en iSTFT de host |
| Idiomas soportados | Chino mandarín (zh) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | CoreML `.mlmodelc` precompilado, `config.json`, `source_module.json` y voces en binario `float32` LE (`[510, 256]`) |

## Arquitectura y entrenamiento

El modelo subyacente Kokoro-82M-v1.1-zh es un sistema TTS que combina un encoder de texto basado en ALBERT con un TextEncoder convolucional de 4 dimensiones, un DurationEncoder BiLSTM con predictor de duración, un decoder acústico con bloques residuales AdaIN que fusiona F0 (tono), N (energía) y características `asr`, y un vocoder ISTFTNet. Esta conversión no reentrena el modelo: parte del checkpoint oficial y redistribuye sus operaciones en cinco artefactos CoreML con estrategias de precisión distintas según el hardware objetivo.

Las innovaciones técnicas documentadas son de despliegue. El autor aplica un plegado 2D del eje temporal en el vocoder para sortear el límite de 16.384 elementos por eje de la ANE, con padding Halo y reflexión sin artefactos de costura. Reescribe la convolución `noise_conv[0]` como un esquema space-to-depth de 6 fases que reduce el tiempo de compilación de 44,04 s a 0,38 s. Sustituye la función seno por una aproximación minimax branchless de grado 7, convierte las convoluciones transpuestas en Conv2d sub-pixel y repliega las convoluciones con `dilation=5` en 5 fases. Los módulos RNN se aíslan en CPU con W8A32 para evitar fallos de Metal y desbordamientos FP16, y el iSTFT Hann de 20 puntos se ejecuta en FP32 sobre CPU de host con `vDSP`. No se dispone de información sobre el dataset de entrenamiento original ni sobre si hubo RLHF o DPO.

## Capacidades

- Síntesis de voz en mandarín e inglés a 24 kHz con 103 voces oficiales (100 mandarín `zf_*`/`zm_*` y 3 inglesas `af_maple`, `af_sol`, `bf_vale`).
- Generación de audio en el propio dispositivo con residencia del 98,4% al 100% en la Apple Neural Engine en los módulos de encoder, decoder y vocoder.
- Ejecución con MultiFunction y weight sharing, con buckets de longitud (`t128`, `t256`, `t512` para texto; `f160`, `f240`, `f400`, `f720` para frames) que cubren utterances de hasta aproximadamente 18 segundos por chunk.
- Soporte de code-switching entre mandarín e inglés dentro de una misma utterance, según los clips de evaluación del autor.
- Control de prosodia mediante predictores separados de F0 (tono) y N (energía).
- Formato binario de voces sin dependencia de PyTorch en tiempo de ejecución.
- No se documentan capacidades de tool calling, agentes, visión ni audio de entrada.

## Casos de uso

- Lectura por voz en aplicaciones iOS: integración de los `.mlmodelc` en una app Swift para leer textos de interfaz o contenido, con 28 a 35 veces tiempo real en A19 Pro y sin conexión a red.
- Asistentes de voz offline en macOS: uso de la variante macOS 15+ para dictar respuestas de un asistente local manteniendo la privacidad, ya que todo el cómputo ocurre en el dispositivo.
- Accesibilidad: conversión de texto a voz para usuarios con discapacidad visual o lectora, aprovechando las 100 voces en mandarín y las 3 en inglés y el bajo consumo de RAM (121 a 182 MB).
- Aprendizaje de idiomas: generación de pronunciación en mandarín e inglés con voces nativas y control de prosodia (F0 y energía) para practicar entonación.
- Audiolibros y contenido largo por chunks: división del texto en segmentos de hasta 18 segundos, sintetizados en un solo forward pass por chunk con el bucket `f720`.
- Aplicaciones de navegación o conducción: anuncios de voz dinámicos generados localmente con latencia baja, sin depender de servicios TTS en la nube.
- Prototipado de interfaces conversacionales: uso del vocoder y decoder en la ANE libera CPU y GPU para otras tareas de la app, útil en pipelines de agentes de voz en el dispositivo.

## Benchmarks y rendimiento

El autor publica una auditoría end-to-end frente al modelo PyTorch FP32 oficial en un iPhone 17 Pro (A19 Pro, iOS 26.2) sobre 6 clips en mandarín, code-switching e inglés de hasta 17,70 s. Los datos disponibles en la información proporcionada incluyen:

| Metrica | Valor reportado |
|---|---|
| Footprint de pesos del modelo | 142 MB (194 MB con las 103 voces) |
| Reduccion frente a PyTorch FP32 | 56,6% (327,2 MB → 142 MB) |
| Velocidad end-to-end | 28–35× tiempo real |
| RAM en dispositivo | 121–182 MB |
| SNR de forma de onda vs FP32 | 34,2–42,8 dB |
| NFΔ | ≤ 0,04 dB |
| RMS | 1,0007–1,0023 |
| Valores NaN | 0 |
| Residencia ANE en KokoroAlbert | 98,4% (487/495, GPU=0) |
| Residencia ANE en KokoroDecoderPre | 100,0% (277/277, CPU=0) |
| Residencia ANE en KokoroGeneratorFold | 100,0% (2627–2688/2688, CPU=0) |
| Tiempo de DurationRNN en CPU | 3,4–11,0 ms |
| Tiempo de Prosody en CPU | 4,8–15,0 ms |
| Tiempo de iSTFT en host | 3,7–17,6 ms |
| Mejora de SNR por plegado de convoluciones dilatadas | +8,5 dB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- Ejecución objetivo: Apple Neural Engine de dispositivos con iOS 18+ o macOS 15+; verificado en iPhone 17 Pro (A19 Pro) con iOS 26.2.
- Huella de pesos: 142 MB para el modelo y 194 MB incluyendo las 103 voces; RAM en ejecución de 121 a 182 MB según el clip.
- Los módulos RNN (`KokoroDurationRNN`, `KokoroProsody`) se ejecutan en CPU con W8A32 y consumen entre 3,4 y 15,0 ms; el iSTFT final corre en CPU de host con `vDSP` en 3,7 a 17,6 ms.
- No se documenta compatibilidad con GPU NVIDIA, AMD ni con hardware no Apple; el formato CoreML limita el despliegue a dispositivos Apple.
- Opciones de despliegue: CoreML en apps iOS/macOS mediante Swift; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: 28 a 35 veces tiempo real en A19 Pro; no se dispone de datos para otros chips Apple (A16, M1, M2, etc.).

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| twn39/Kokoro-82M-v1.1-zh-CoreML | 81,81 M | zh, en | CoreML `.mlmodelc` | Apache 2.0 | Optimizado para ANE, 28–35× tiempo real en A19 Pro |
| hexgrad/Kokoro-82M-v1.1-zh | 81,81 M | zh, en | PyTorch (checkpoint FP32) | Apache 2.0 | Modelo base; requiere PyTorch y no está optimizado para ANE |
| Kokoro-82M original (sin sufijo zh) | 81,81 M | en (principalmente) | PyTorch, ONNX y otros | Apache 2.0 | No cubre mandarín con 100 voces; no disponible en esta búsqueda como referencia directa |

No se dispone de datos de benchmarks comparativos con otros modelos TTS en la información proporcionada.

## Limitaciones y advertencias

- Solo funciona en hardware Apple con CoreML; no es desplegable en servidores Linux con GPU NVIDIA ni en entornos sin ANE.
- Cubre utterances de hasta aproximadamente 18 segundos por chunk; textos más largos requieren segmentación manual y pueden introducir discontinuidades en la prosodia entre chunks.
- Solo soporta chino mandarín e inglés; no hay soporte documentado de otras lenguas.
- El autor reporta haber evitado desbordamientos FP16 y fallos de Metal mediante aislamiento en CPU de los módulos RNN, pero no se documentan pruebas en chips distintos del A19 Pro.
- Riesgo de alucinación y sesgos: no se documentan en la información disponible; al ser un modelo TTS, el riesgo se traslada a pronunciación incorrecta o entonación anómala en textos fuera de dominio.
- La licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso de licencia y atribuir al modelo base hexgrad/Kokoro-82M-v1.1-zh.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la validación por parte de la comunidad es inexistente.
- El formato binario de voces es propietario del autor (sin PyTorch); la interoperabilidad con otras herramientas requiere conversión manual.

## Enlaces

- Hugging Face: https://huggingface.co/twn39/Kokoro-82M-v1.1-zh-CoreML
- Modelo base: https://huggingface.co/hexgrad/Kokoro-82M-v1.1-zh
