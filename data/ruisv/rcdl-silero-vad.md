# ruisv/rcdl-silero-vad

## Resumen

`ruisv/rcdl-silero-vad` es una compilación del detector de actividad de voz Silero VAD v6.2.3 (16 kHz) para la NPU de los SoC Rockchip RK3588 y RK3588S. El autor, ruisv, publica dos builds en fp16 listos para cargar sin necesidad de exportar a ONNX ni de ejecutar rknn-toolkit2: un fichero `.rknn` compilado con rknn-toolkit2 2.3.2 para el runtime oficial librknnrt, y un fichero `.rnpu` compilado con el compilador propio de RCDL para el runtime NPU abierto de RCDL, que solo requiere el driver de kernel rknpu incluido en la imagen de la placa.

El modelo resuelve la detección de voz en tiempo real en dispositivos edge: recibe bloques de 32 ms de audio a 16 kHz y devuelve una probabilidad de voz junto con el estado LSTM actualizado. Su relevancia radica en que elimina la fricción de despliegue en placas RK3588 (pipelines de STFT en CPU más inferencia en NPU con cero copias) y en que mantiene una licencia MIT redistribuible, incluso comercialmente, tanto en el código como en los pesos originales de Silero.

No es un modelo de lenguaje: es un componente de preprocesado de audio pensado para alimentar sistemas de reconocimiento de voz, asistentes por voz o pipelines de grabación activada por voz en placas embebidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal recurrente (LSTM) sobre espectro de magnitud; grafo de inferencia con estado LSTM `h`, `c` de 128 unidades |
| Parametros totales | No disponible (peso del fichero compilado: 0.6 MB en `.rknn`, 0.5 MB en `.rnpu`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; procesa bloques de 32 ms con estado recurrente entre bloques |
| Tipos de cuantizacion | fp16 (ambos builds) |
| Idiomas soportados | No disponible (deteccion de voz independiente del idioma) |
| Licencia | MIT (codigo y pesos de Silero VAD); RCDL es Apache-2.0 y se distribuye aparte |
| Formato de pesos | `.rknn` (librknnrt) y `.rnpu` (runtime NPU de RCDL) |
| Entrada | `mag [1,129,4]` (espectro de magnitud) y estado LSTM `h`, `c [1,128]` |
| Salida | `prob [1,1]` y nuevo estado LSTM |
| Frecuencia de muestreo | 16 kHz mono PCM16 |
| Upstream | Silero VAD v6.2.3 |

## Arquitectura y entrenamiento

El modelo es una red recurrente LSTM que opera sobre el espectro de magnitud de tramas de audio de 32 ms a 16 kHz. El grafo compilado comienza directamente en el espectro de magnitud (`mag [1,129,4]`), de modo que el cálculo de la STFT queda fuera del grafo y se ejecuta en CPU: 64 muestras de contexto, 512 nuevas y 64 reflejadas, divididas en cuatro tramas con ventana Hann periódica de 256 muestras. El estado LSTM (`h`, `c` de 128 dimensiones) se pasa de un bloque al siguiente, lo que permite detección continua en streaming.

La decisión de mantener la STFT fuera del grafo es deliberada: si se incluyera, elevar al cuadrado las partes real e imaginaria generaría espectros de potencia con un rango de aproximadamente 5000, y una compilación en precisión reducida perdería los bins de baja energía, provocando deriva en la probabilidad a mitad de frase. Alimentar con magnitud evita ese problema. Los parámetros de segmentación por defecto (umbral 0.5, 250 ms para abrir, 300 ms para cerrar, 30 ms de padding y 20 s máximo por segmento) se ajustaron sobre sesiones de AISHELL a 10 y 0 dB SNR con ruido MUSAN.

No se dispone de información sobre el dataset de entrenamiento original de Silero VAD v6.2.3 ni sobre si hubo etapas de ajuste fino posteriores a la conversión; los pesos proceden del proyecto upstream de Silero.

## Capacidades

- Detección de actividad de voz (VAD) en audio de 16 kHz mono PCM16, con salida de probabilidad de voz por bloque de 32 ms.
- Procesamiento en streaming: `seg.feed(block)` acepta audio de longitud arbitraria y devuelve las locuciones cerradas durante la llamada, apto para micrófono en vivo.
- Segmentación de audio en locuciones con parámetros configurables (`rcdl.VadConfig`): umbral, tiempos de apertura y cierre, padding y duración máxima.
- Estado LSTM mantenido entre bloques, lo que evita cortes artificiales en mitad de una frase.
- Ejecución en NPU de RK3588/RK3588S con pipeline de cero copias junto con RGA y VPU mediante RCDL.
- Dos backends intercambiables: librknnrt (`.rknn`) o runtime NPU abierto de RCDL (`.rnpu`), con cambio mediante la variable de entorno `RCDL_OPEN_NPU=1`.
- No soporta tool calling, razonamiento multi-paso, visión ni audio más allá de la detección de voz.

## Casos de uso

- Activación por voz en asistentes embebidos: el modelo filtra audio de micrófono en tiempo real (0.83 ms por bloque de 32 ms, factor de tiempo real 0.026) y solo despierta al reconocedor cuando detecta voz, reduciendo consumo y falsos positivos en placas RK3588.
- Preprocesado para reconocimiento de voz: cada segmento devuelto por `VadSegmenter` incluye el PCM listo para pasar a un ASR como `ruisv/rcdl-paraformer`, encadenando VAD y transcripción en el mismo pipeline edge.
- Grabación activada por voz en dispositivos de vigilancia o domótica: el segmentador con umbral 0.5 y 300 ms de cierre evita grabar silencio y declara el fin de la locución una mediana de 0.36 s tras el cese del habla.
- Telefonía y VoIP en gateway embebido: procesamiento de flujos de audio en tiempo real con estado recurrente entre bloques, sin necesidad de exportar ONNX ni de herramientas de compilación adicionales.
- Filtrado de ruido y música en pipelines de audio: los valores por defecto ajustados sobre MUSAN no generan segmentos falsos en ruido puro, lo que permite descartar audio no vocal antes de etapas costosas.
- Sistemas de subtitulado o transcripción por lotes en placa: segmentación previa de ficheros WAV de 16 kHz mono en locuciones de hasta 20 s para alimentar un ASR con bloques manejables.
- Integración en pipelines de visión y voz con RCDL: al compartir runtime con módulos de visión en la misma NPU, el VAD puede formar parte de una aplicación multimodal edge con una sola pila de ejecución.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Un bloque de 32 ms (STFT + NPU + estado) | 0.83 ms (factor de tiempo real 0.026) |
| Diferencia media de probabilidad frente al modelo float | 0.0010 (maximo 0.015) |
| Acuerdo en decisiones voz / no voz frente al modelo float | 100% |
| Entorno de medida | librknnrt 2.3.2, driver NPU 0.9.8, RK3588S con gobernadores por defecto, a traves de RCDL `SileroVad` |

No se han publicado resultados de benchmarks estandar (como MMLU, HumanEval o GSM8K) en la informacion disponible; no aplican a un modelo de deteccion de voz. El autor indica que el modelo no tiene fila propia en la tabla de benchmarks de RCDL y que la suite de pruebas de placa de RCDL, incluidas las pruebas de VAD, da los mismos resultados en ambos builds.

## Requisitos de hardware

- VRAM: no aplica; el modelo corre en la NPU del SoC, no en GPU. El peso compilado ocupa 0.6 MB (`.rknn`) o 0.5 MB (`.rnpu`).
- Hardware objetivo: Rockchip RK3588 o RK3588S con driver de kernel rknpu (version 0.9.8 en las medidas).
- Para el build `.rknn`: requiere librknnrt 2.3.2 en la placa.
- Para el build `.rnpu`: requiere RCDL 0.3.0 o superior y no necesita librknnrt.
- No cabe ni esta pensado para GPU consumer (RTX 4090, etc.) ni para A100/H100; es un modelo especifico de NPU Rockchip.
- Despliegue: mediante la libreria RCDL (C++17 / Python), instalable en linux-aarch64 con conda desde `https://mirrors.ruis.ai/conda` y conda-forge.
- Latencia y throughput: 0.83 ms por bloque de 32 ms en RK3588S, lo que equivale a un factor de tiempo real de 0.026 (unas 38 veces mas rapido que tiempo real en un solo hilo de audio).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / bloque | Licencia | Disponibilidad |
|---|---|---|---|---|
| `ruisv/rcdl-silero-vad` (este) | No disponible (0.6 MB compilado) | Bloques de 32 ms con estado LSTM | MIT | Hugging Face, builds `.rknn` y `.rnpu` para RK3588 |
| Silero VAD v6.2.3 (upstream) | No disponible | Bloques de 32 ms, 16 kHz | MIT | Repositorio GitHub de Silero; pesos en ONNX/PyTorch |
| WebRTC VAD | No disponible (basado en reglas GMM) | Tramas de 10/20/30 ms | BSD (parte de WebRTC) | Codigo fuente en Chromium/WebRTC |

La comparativa se limita a estos tres porque no se dispone de datos de otros detectores de voz compilados especificamente para NPU Rockchip. Frente al upstream de Silero, este paquete anade la compilacion para NPU y el pipeline de RCDL, con precision fp16 y acuerdo del 100% en decisiones frente al modelo float. Frente a WebRTC VAD, Silero VAD es una red neuronal con mejor comportamiento en ruido, aunque no se dispone de numeros comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especifico de NPU Rockchip RK3588/RK3588S: no funciona en GPU, CPU generica ni en otras NPU sin recompilacion.
- El build `.rnpu` exige RCDL 0.3.0 o superior; el `.rknn` exige librknnrt 2.3.2. Mezclar versiones puede impedir la carga.
- La STFT debe calcularse en CPU con el contrato exacto (64 muestras de contexto, 512 nuevas, 64 reflejadas, ventana Hann periodica de 256, cuatro tramas); no es un modelo de audio de proposito general.
- Los parametros de segmentacion por defecto se ajustaron sobre AISHELL a 10 y 0 dB SNR con ruido MUSAN; en dominios muy distintos (audio muy limpio, musica, habla susurrada) puede requerir reajuste mediante `rcdl.VadConfig`.
- No se dispone de informacion sobre sesgos por idioma, acento o genero; el modelo detecta voz, no transcribe, pero su calibracion puede variar segun el tipo de habla.
- Riesgo de alucinacion no aplica en el sentido habitual, pero si existe riesgo de falsos positivos o negativos en condiciones acusticas fuera de la distribucion de ajuste.
- La licencia MIT cubre los pesos y los ficheros compilados; RCDL se distribuye bajo Apache-2.0 y es un componente separado con sus propios terminos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamano del repo figura como 0.0 GB; conviene verificar la integridad de los ficheros al descargarlos.
- No hay mediciones independientes del modelo en el runtime `.rnpu`; el autor solo reporta paridad con el build `.rknn` en la suite de pruebas de RCDL.

## Enlaces

- Hugging Face: https://huggingface.co/ruisv/rcdl-silero-vad
- Repositorio RCDL: https://github.com/ruisv/rcdl
- Runtime NPU abierto de RCDL: https://github.com/ruisv/rcdl/blob/main/docs/OPEN_NPU.md
- Compilador NPU de RCDL: https://github.com/ruisv/rcdl/blob/main/docs/NPU_COMPILER.md
- Contrato de entrada de modelos de voz: https://github.com/ruisv/rcdl/blob/main/docs/MODELS.md#speech
- Recetas de compilacion de modelos de voz: https://github.com/ruisv/rcdl/tree/main/model_zoo/speech
- Silero VAD upstream: https://github.com/snakers4/silero-vad
- Modelo ASR complementario: https://huggingface.co/ruisv/rcdl-paraformer
