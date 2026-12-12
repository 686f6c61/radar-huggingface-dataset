# openEuler/silero-vad

## Resumen

Silero VAD v6 es un detector de actividad de voz (VAD) de tipo streaming, pequeño y ligero, empaquetado por el proyecto openEuler para el framework de robótica IB-Robot. El modelo consume fragmentos de audio de 576 muestras (512 de trama más 64 de contexto izquierdo) junto con un estado LSTM portado entre fragmentos, y devuelve una probabilidad de habla por trama y el siguiente estado. Su función en el pipeline es actuar como puerta delante de la etapa de reconocimiento de voz (STT): la palabra de activación abre la sesión y este modelo decide dónde termina el enunciado.

El modelo subyacente es Silero VAD v6.2, un detector basado en una red neuronal recurrente (LSTM) con arquitectura compacta, exportado a ONNX y compilado para aceleradores Ascend (310P1 y 310B1) mediante ATC. El bundle incluye tanto el ONNX dinámico original como un grafo especializado a 16 kHz con formas fijas, que es el que se usa como referencia de precisión para las compilaciones OM. La licencia es Apache 2.0 y el tamaño del repositorio es mínimo (unos 2,3 MB el ONNX original), lo que lo hace adecuado para despliegue en el borde.

Es relevante ahora porque el repositorio reemplaza una model card incorrecta (que era una copia de la de ZipVoice-Distill, con etiquetas de TTS) y corrige también el artefacto de 310P. Esta revisión documenta con rigor el contrato tensorial, las rutas de despliegue y la verificación a nivel de pesos de la derivación del grafo, lo que facilita su integración en pipelines de voz embebidos y en robótica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal recurrente (LSTM) en formato ONNX, exportada a grafos OM para Ascend |
| Parametros totales | no disponible (pesos ONNX de 2.327.524 bytes en el export original) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de 576 muestras por paso (512 de trama + 64 de contexto izquierdo), estado LSTM portado entre fragmentos |
| Tipos de cuantizacion | fp16 y mixed-precision (mixed16) en las compilaciones Ascend; fp32 en el ONNX de referencia |
| Idiomas soportados | no disponible (detección de voz independiente del idioma) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (dinámico y especializado a 16 kHz) y OM (Ascend) |

## Arquitectura y entrenamiento

El modelo es un detector de actividad de voz basado en LSTM que opera en modo streaming. La entrada son 576 muestras float32 (una trama de 512 muestras más 64 de contexto izquierdo) y un estado LSTM de forma [2, 1, 128] que debe portarse entre fragmentos; la salida es una probabilidad de habla en [0, 1] y el estado siguiente. El llamador avanza 512 muestras por paso y conserva las 64 últimas como contexto izquierdo del siguiente fragmento. Reiniciar el estado en cada fragmento altera la salida, por lo que el estado es parte esencial del contrato.

El bundle deriva del modelo upstream Silero VAD v6.2. El archivo `assets/silero_vad.onnx` es byte-idéntico al publicado en el repositorio upstream en las etiquetas v6.2 y v6.2.1 (sha256 `1a153a22…`). El grafo especializado a 16 kHz (`assets/silero_vad_openvino_16k_sim.onnx`) se deriva del OpenVINO 16 kHz upstream, con la LSTM bajada a MatMul y el grafo simplificado: de 167 nodos con 98 tensores Constant en línea se pasa a 32 nodos con 27 inicializadores. La derivación está verificada a nivel de pesos: 17 de los 27 inicializadores son bit-idénticos a un Constant upstream, y las matrices LSTM son permutaciones exactas de bloques de puertas de 128 filas con la misma permutación [0,2,3,1] para ambas, preservando todos los valores. No se dispone de información sobre el dataset de entrenamiento, el número de tokens ni si hubo RLHF o DPO.

## Capacidades

- Detección de actividad de voz en streaming con probabilidad por trama.
- Mantenimiento de estado LSTM entre fragmentos para continuidad temporal.
- Operación a 16 kHz con ventana fija de 576 muestras (trama de 512 más contexto de 64).
- Ejecución en CPU vía ONNX Runtime y en aceleradores Ascend 310P1 y 310B1 vía ACL.
- Independencia del idioma en la detección (no requiere modelo de idioma).
- Integración como puerta previa a la etapa STT en pipelines de voz.
- Soporte de despliegue en el borde (edge-deployment) y en robótica (IB-Robot).
- No soporta tool calling, function calling, agentes, visión ni audio más allá de la detección de voz.

## Casos de uso

- Puerta de STT en asistentes de voz: el modelo decide dónde termina el enunciado tras la palabra de activación, evitando enviar silencio al reconocedor y reduciendo coste y latencia.
- Robótica interactiva con IB-Robot: integrado en el framework para segmentar el habla del operador antes de la transcripción, con despliegue en Ascend 310P1 o 310B1 en la propia placa.
- Detección de voz en dispositivos de borde: al ser un modelo de unos 2,3 MB en ONNX, cabe en hardware con recursos limitados y permite filtrar audio no vocal localmente.
- Segmentación de llamadas y reuniones: identificación de intervalos con habla para trocear grabaciones largas antes de transcribirlas, usando el estado LSTM para mantener coherencia entre fragmentos.
- Reducción de ancho de banda en transmisión de audio: activar la codificación o el envío solo cuando hay voz detectada, con una probabilidad por trama como señal de control.
- Control de barge-in en sistemas de diálogo por voz: detectar si el usuario habla mientras el sistema reproduce audio, gracias a la evaluación por trama en streaming.
- Preprocesado en pipelines de subtitulado: eliminar segmentos sin habla antes de la transcripción para mejorar la alineación temporal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card indica que las tres compilaciones de 310P difieren en aproximadamente 1e-3 en el estado portado y que esa diferencia no afecta a la decisión del VAD, pero no se aportan métricas de precisión, recall ni latencia.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo es muy pequeño (ONNX original de 2,3 MB, grafo especializado de 1,25 MB), por lo que la huella de memoria es mínima.
- GPU recomendadas: no se especifican GPU; el despliegue documentado es en CPU (ONNX Runtime) y en aceleradores Ascend 310P1 y 310B1.
- Compatibilidad con GPU de consumo: no disponible en la información proporcionada; el foco es edge y Ascend.
- Opciones de despliegue: ONNX Runtime en CPU (`torch_cpu`, con entrada `sr` a 16000), Ascend ACL con los artefactos OM (`ascend_310p`, `ascend_310b`) y compilación vía ATC para nuevas variantes.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| openEuler/silero-vad (este) | no disponible (ONNX de 2,3 MB) | ventana de 576 muestras en streaming | Apache 2.0 | Hugging Face, empaquetado para IB-Robot | Compilaciones OM para Ascend 310P1 y 310B1 |
| Silero VAD upstream (v6.2) | no disponible | ventana de 576 muestras en streaming | MIT (según upstream) | GitHub snakers4/silero-vad | Origen del ONNX incluido; sin artefactos Ascend |
| WebRTC VAD | no disponible | tramas de 10, 20 o 30 ms | BSD | Librería WebRTC | Detector clásico basado en energía y estadísticas, sin red neuronal |
| no disponible | no disponible | no disponible | no disponible | no disponible | No se dispone de más alternativas en la información proporcionada |

## Limitaciones y advertencias

- No se dispone de información sobre sesgos; al ser un detector acústico, puede comportarse de forma distinta según el entorno, el micrófono y el ruido de fondo.
- Riesgo de falsos positivos y falsos negativos en condiciones de ruido; la probabilidad por trama debe umbralizarse según el caso de uso.
- El estado LSTM debe portarse entre fragmentos; reiniciarlo en cada fragmento cambia la salida y puede degradar la detección.
- Los artefactos OM tienen formas fijas y solo operan a 16 kHz; el ONNX dinámico acepta la entrada `sr` pero debe pasarse 16000.
- La model card anterior era incorrecta (copia de ZipVoice-Distill); conviene verificar la revisión usada en producción.
- No se documentan métricas de precisión ni de latencia, lo que dificulta comparar con alternativas.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo upstream y de las herramientas de compilación ATC.
- No apto para tareas de generación de texto, código, visión ni razonamiento; su única función es la detección de voz.

## Enlaces

- Hugging Face: https://huggingface.co/openEuler/silero-vad
- Framework IB-Robot: https://atomgit.com/openeuler/IB_Robot
- Silero VAD upstream v6.2: https://github.com/snakers4/silero-vad/blob/v6.2/src/silero_vad/data/silero_vad.onnx
- Commit del modelo OpenVINO upstream: https://github.com/snakers4/silero-vad/commit/1a26f187f9db
- Repositorio upstream Silero VAD: https://github.com/snakers4/silero-vad
