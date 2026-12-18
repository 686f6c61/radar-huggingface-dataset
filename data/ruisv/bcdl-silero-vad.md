# ruisv/bcdl-silero-vad

## Resumen

`bcdl-silero-vad` es un artefacto de inferencia compilado para detección de actividad de voz (VAD) dirigido específicamente a las placas D-Robotics RDK S100 y RDK S100P, que integran una unidad de procesamiento neuronal BPU. Lo publica el autor `ruisv` dentro de su proyecto BCDL, una biblioteca de inferencia y medios en C++17 con bindings de Python para la serie RDK S. El modelo es una conversión del Silero VAD v6.2.3 de código abierto (16 kHz) a formato `.hbm`, el formato de modelo compilado que consume la BPU de estas placas.

El problema que resuelve es de despliegue: en lugar de obligar al desarrollador a exportar el modelo a ONNX, calibrar y compilar con `hb_compile`, el repositorio entrega un único archivo `.hbm` de 1,0 MB listo para cargar, con el estado LSTM de entrada y salida incluido en el grafo para permitir inferencia en streaming. La relevancia es práctica y muy acotada al ecosistema RDK: permite ejecutar VAD en tiempo real sobre hardware embebido con un coste de cómputo mínimo (0,27 ms de BPU por trama de 32 ms).

No es un modelo de propósito general ni un LLM: es un detector binario de voz/no voz pensado para preprocesar audio en pipelines de ASR, grabación activada por voz o segmentación de habla en dispositivos embebidos. El repositorio no declara idiomas soportados ni tamaño en parámetros, y su licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de detección de voz (Silero VAD v6.2.3) con capas recurrentes LSTM; STFT de 129 bins calculada en CPU, resto del grafo en BPU |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de audio en streaming; ventana de 512 muestras = 32 ms por paso) |
| Tipos de cuantizacion | int16 completo (all-int16); umbrales de calibración ajustables |
| Idiomas soportados | no disponible (detección de voz independiente del idioma en la práctica, pero no declarado) |
| Licencia | MIT (código y pesos publicados); BCDL runtime bajo Apache-2.0 |
| Formato de pesos | `.hbm` (modelo compilado para BPU D-Robotics), archivo `silero_vad_16k_int16_nashm.hbm` de 1,0 MB |

## Arquitectura y entrenamiento

El modelo subyacente es Silero VAD v6.2.3, una red neuronal ligera para clasificación de voz por tramas a 16 kHz. En esta conversión, la entrada es una ventana de 512 muestras (32 ms) y el grafo incluye explícitamente el estado LSTM de entrada y salida, de modo que cada paso de streaming es una inferencia independiente que arrastra el estado recurrente. La STFT de 129 bins se calcula a propósito en la CPU: según la model card, ejecutarla en la BPU provoca que las magnitudes al cuadrado pierdan los bins de baja frecuencia y las probabilidades deriven, por lo que el reparto CPU/BPU es una decisión de diseño deliberada.

Los pesos proceden de la release ONNX de Silero VAD, no del archivo `.safetensors` incluido en el mismo paquete pip (que contiene pesos más antiguos y difiere hasta 0,5 en probabilidad sobre el mismo audio). La cuantización a int16 se calibra con audio de AISHELL-1 (Apache-2.0) y MUSAN (CC BY 4.0), que no se distribuyen. La receta completa de conversión —exportación ONNX, calibración, configuración de `hb_compile` y números de aceptación— es pública en `bcdl-model-zoo`, por lo que el artefacto es reproducible y reorientable a otras placas. No se detalla el dataset de entrenamiento original de Silero VAD ni si hubo fases de ajuste fino adicionales en esta conversión.

## Capacidades

- Detección de actividad de voz binaria (voz / no voz) sobre audio mono a 16 kHz, 16 bits.
- Inferencia en streaming con estado LSTM persistente entre tramas de 32 ms.
- Segmentación de habla con umbral configurable (por defecto 0,5), 250 ms para abrir segmento y 300 ms para cerrarlo.
- Procesado por bloques en vivo mediante `VadSegmenter.feed(block)`, además del procesado de un buffer completo con `segments(pcm)`.
- Ejecución íntegra en la BPU de RDK S100/S100P con STFT en CPU; no requiere GPU ni aceleradores externos.
- No dispone de generación de texto, razonamiento, código, visión, tool calling ni capacidades de agente: es exclusivamente un clasificador de audio.

## Casos de uso

- Activación por voz en dispositivos embebidos: el modelo consume 0,27 ms de BPU por trama de 32 ms (0,39 ms extremo a extremo con STFT en CPU y Python), lo que permite mantener un micrófono siempre escuchando con un consumo de cómputo despreciable en una RDK S100/S100P.
- Preprocesado de ASR en robots D-Robotics: segmentar el audio entrante antes de enviarlo a un motor de reconocimiento, evitando transcribir silencio o ruido y reduciendo el coste del ASR aguas abajo.
- Grabación activada por voz (push-to-talk automático): abrir y cerrar ficheros de audio solo cuando hay habla, usando el segmentador con umbral 0,5 y los tiempos de apertura/cierre por defecto.
- Telefonía y comunicaciones en tiempo real: el margen de 1,2 % de tiempo real por trama deja holgura para pipelines de VoIP o intercomunicadores donde el VAD decide cuándo transmitir paquetes.
- Filtrado de ruido en pipelines de datos: descartar automáticamente tramos sin voz en grabaciones largas antes de etiquetar o entrenar modelos de habla.
- Detección de presencia de habla en entornos con ruido: los datos publicados muestran 0 falsos positivos de voz sobre 24 minutos de ruido puro y F1 de 0,924 a 10 dB SNR y 0,863 a 0 dB SNR con el umbral por defecto.
- Integración en aplicaciones Python sobre RDK: la API `bcdl.SileroVad` y `bcdl.VadSegmenter` permiten incorporar VAD en unas pocas líneas sin gestionar exportación ONNX ni compilación de modelos.

## Benchmarks y rendimiento

Latencia medida en una RDK S100P con `hrt_model_exec perf`, un hilo, 300 frames, mínimo de tres rondas alternando ficheros:

| Etapa | Latencia |
|---|---|
| Una trama de 32 ms, solo BPU | 0,27 ms |
| Una trama extremo a extremo (STFT en CPU y Python incluidos) | 0,39 ms (1,2 % de tiempo real) |

Calidad sobre 100 sesiones ruidosas de 30 s (utterances de AISHELL-1 separadas 0,3–3 s, ruido MUSAN a 10 y 0 dB SNR) más 24 minutos de ruido solo, con el segmentador por defecto (umbral 0,5, 250 ms para abrir, 300 ms para cerrar):

| Modelo | F1 de trama, 10 / 0 dB | Utterances perdidas | Falsos positivos de voz sobre ruido |
|---|---|---|---|
| Silero float (ONNX) | 0,929 / 0,870 | 2,3 % / 11,5 % | 0 |
| Esta build (`.hbm` int16) | 0,924 / 0,863 | 3,4 % / 13,2 % | 0 |

Ambos coinciden en la decisión voz/no voz en el 99,0 % de 253 000 tramas. Con `threshold = 0,4` esta build iguala el F1 del modelo float (0,929 / 0,872), a cambio de declarar el fin de habla más tarde (p90 de 0,61 s a 0 dB frente a 0,52 s).

## Requisitos de hardware

- Hardware objetivo exclusivo: placas D-Robotics RDK S100 o RDK S100P con BPU. No hay soporte documentado para otras plataformas en este artefacto.
- VRAM: no aplica; el modelo ocupa 1,0 MB en formato `.hbm` y se ejecuta en la BPU, no en GPU.
- No cabe ni está pensado para GPU de consumo (RTX 4090, etc.); el artefacto es específico de la BPU D-Robotics.
- Despliegue mediante la librería BCDL (`conda install -c https://mirrors.ruis.ai/conda -c conda-forge bcdl`), con API Python `bcdl.SileroVad` y `bcdl.VadSegmenter`.
- No se documenta despliegue con vLLM, llama.cpp, Ollama ni TGI: son runtimes de LLM y no aplican a este modelo.
- Latencia: 0,27 ms de BPU por trama de 32 ms; 0,39 ms extremo a extremo por trama (1,2 % de tiempo real) en S100P.
- Throughput estimado: no disponible de forma explícita, pero a 0,39 ms por trama de 32 ms el margen es de aproximadamente 80 tramas por cada trama de audio en tiempo real.

## Comparativa con modelos similares

| Modelo | Formato / plataforma | Parámetros | Contexto / ventana | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ruisv/bcdl-silero-vad` (esta build) | `.hbm` para BPU RDK S100/S100P | no disponible | 512 muestras (32 ms) por paso, streaming con LSTM | MIT | Hugging Face, 0 descargas, 0 likes |
| Silero VAD v6.2.3 (ONNX) | ONNX, CPU/GPU genérica | no disponible | 512 muestras (32 ms), streaming | MIT | GitHub snakers4/silero-vad y paquete pip |
| Silero VAD (`.safetensors` del paquete pip) | safetensors, CPU/GPU genérica | no disponible | 512 muestras (32 ms) | MIT | Paquete pip de Silero |

La diferencia clave frente a las versiones ONNX o safetensors es el soporte nativo de BPU en RDK S100/S100P y la inclusión del estado LSTM en el grafo compilado. Frente al ONNX float, esta build pierde entre 0,005 y 0,007 de F1 según el SNR y aumenta ligeramente las utterances perdidas (3,4 % frente a 2,3 % a 10 dB), a cambio de ejecutarse en la BPU con 0,27 ms por trama. No se dispone de comparativas con otros VAD (WebRTC VAD, Silero VAD v5, modelos de detección de voz de terceros) en la información proporcionada.

## Limitaciones y advertencias

- Artefacto específico de hardware: solo funciona en RDK S100/S100P con BCDL; no es portable a otras plataformas sin recompilar desde `bcdl-model-zoo`.
- La STFT debe ejecutarse en CPU; si se intenta mover a la BPU, las probabilidades derivan por pérdida de precisión en los bins de baja frecuencia.
- Los pesos son los de la release ONNX, no los del `.safetensors` del paquete pip; mezclar ambos puede producir diferencias de hasta 0,5 en probabilidad sobre el mismo audio.
- La cuantización int16 introduce una pérdida pequeña pero medible frente al modelo float: F1 de 0,924/0,863 frente a 0,929/0,870, y más utterances perdidas a 0 dB SNR (13,2 % frente a 11,5 %).
- El umbral por defecto (0,5) prioriza precisión sobre exhaustividad; bajarlo a 0,4 iguala el F1 del float pero retrasa la detección de fin de habla (p90 0,61 s a 0 dB).
- El dataset de entrenamiento original de Silero VAD no está divulgado; la licencia MIT se apoya en el código y en los pesos publicados, no en una cadena de datos verificable.
- No se declaran idiomas soportados ni sesgos conocidos; al ser un detector binario de voz, el riesgo de alucinación de contenido no aplica, pero sí el de falsos positivos/negativos en entornos con ruido no estacionario.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción por terceros.
- La licencia MIT permite uso comercial, pero el runtime BCDL (Apache-2.0) y los términos del artefacto compilado son independientes; conviene revisar ambos antes de redistribuir.

## Enlaces

- Hugging Face: https://huggingface.co/ruisv/bcdl-silero-vad
- Repositorio BCDL: https://github.com/ruisv/bcdl
- Resultados de benchmark de BCDL: https://github.com/ruisv/bcdl/blob/main/benchmarks/RESULTS.md
- API Python de BCDL (VAD): https://github.com/ruisv/bcdl/blob/main/docs/API.md#voice-activity-detection-silero-vad
- API Python de BCDL (chino): https://github.com/ruisv/bcdl/blob/main/docs/API.zh.md
- Receta de conversión y model zoo: https://github.com/ruisv/bcdl-model-zoo
- Silero VAD upstream: https://github.com/snakers4/silero-vad
- Mirror conda de BCDL: https://mirrors.ruis.ai/conda
