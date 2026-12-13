# tphakala/silero-vad

## Resumen

Silero VAD es un detector de actividad de voz (VAD) de tipo streaming, es decir, procesa el audio ventana a ventana manteniendo un estado recurrente. Lo desarrolla el equipo de Silero (snakers4) y este repositorio concreto, tphakala/silero-vad, es un re-host sin modificaciones de los pesos de la versión v6.2.1 (commit 7e30209), empaquetado con una especificación de interfaz y sumas de comprobación para integrarlo como filtro de privacidad en BirdNET-Go. El modelo no transcribe: emite una probabilidad de habla por ventana, de modo que responde a la pregunta de si alguien está hablando sin registrar el contenido.

La relevancia práctica del modelo está en su tamaño y coste: los ficheros ONNX ocupan entre 1,3 y 2,8 MB y el coste en CPU es inferior a 1 ms por ventana de 32 ms en un solo hilo. Eso permite ejecutarlo en el mismo proceso que un clasificador de aves (Perch v2, BirdNET v3.0) sin añadir dependencias nuevas, ya que ambos usan onnxruntime. La arquitectura es una red recurrente con estado LSTM explícito (estado de forma [2, 1, 128]), no un transformer, y trabaja a 16 kHz u 8 kHz con ventanas fijas de 512 o 256 muestras respectivamente.

El caso de uso que motiva el repositorio es concreto: en grabaciones de paisaje sonoro (soundscapes) se detectan segmentos con voz humana para descartarlos o anonimizarlos antes de almacenarlos. El autor advierte de que algunas vocalizaciones de aves tienen estructura armónica similar al habla y pueden elevar la puntuación, por lo que recomienda validar los falsos positivos con grabaciones reales antes de confiar en el modelo como puerta de privacidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal recurrente con estado LSTM explicito (entrada/salida de estado [2, 1, 128]); no es transformer ni MoE |
| Parametros totales | no disponible (pesos de 1,3 a 2,8 MB segun variante ONNX) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; procesamiento streaming por ventanas fijas de 32 ms (512 muestras a 16 kHz, 256 a 8 kHz) |
| Tipos de cuantizacion | no disponible (se distribuyen pesos ONNX en float32; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (el modelo detecta habla, no idioma; no depende de idioma) |
| Licencia | MIT |
| Formato de pesos | ONNX (tres variantes) y TorchScript (.jit) |

Variantes de fichero documentadas en la model card:

| Fichero | Rol | Tamano | Opset / IR | Frecuencias |
|---|---|---|---|---|
| silero_vad.onnx | principal, recomendado | 2,3 MB | 16 / 8 | 16 kHz + 8 kHz |
| silero_vad_16k_op15.onnx | compacto, solo 16 kHz | 1,3 MB | 15 / 8 | 16 kHz |
| silero_vad_op18_ifless.onnx | movil / delegates | 2,8 MB | 18 / 10 | 16 kHz + 8 kHz |
| silero_vad.jit | referencia TorchScript | 2,3 MB | no aplica | 16 kHz + 8 kHz |

## Arquitectura y entrenamiento

El modelo es un detector de voz recurrente con estado explícito. La interfaz es stateful: recibe `input` float32 de forma [1, samples] con PCM mono en el rango [-1, 1], un estado `state` float32 de forma [2, 1, 128] que debe inicializarse a ceros por cada flujo independiente y propagarse entre llamadas, y un escalar `sr` int64 con valor 16000 u 8000. Devuelve `output` float32 [1, 1] con la probabilidad de habla en [0, 1] y `stateN` float32 [2, 1, 128] para la siguiente llamada. La ventana de entrenamiento es de 32 ms (512 muestras a 16 kHz, 256 a 8 kHz); el autor advierte de que tamaños de ventana fuera de especificación pueden ejecutarse pero producen puntuaciones poco fiables.

No se dispone de información sobre el número de tokens de audio, la composición del dataset de entrenamiento ni si se aplicaron etapas de ajuste fino con RLHF o DPO; la model card de este repositorio es un re-host y no documenta el proceso de entrenamiento. La innovación técnica destacable en el empaquetado es la variante `silero_vad_op18_ifless.onnx`, que elimina casi todos los nodos de control de flujo `If` para hardware delegates (NNAPI, CoreML) que no pueden ejecutar subgrafos; requiere onnxruntime >= 1.17 por su IR 10. Los tres ficheros ONNX pasan `onnx.checker` (comprobación completa) y una prueba de humo con `CPUExecutionProvider` de onnxruntime (onnx 1.22.0, onnxruntime 1.27.0).

## Capacidades

- Detección de actividad de voz en streaming con probabilidad por ventana de 32 ms.
- Procesamiento a 16 kHz y 8 kHz en la variante principal; solo 16 kHz en la variante compacta.
- Ejecución en CPU con coste inferior a 1 ms por ventana de 30-32 ms en un solo hilo.
- Funcionamiento como puerta de privacidad: clasifica presencia de habla sin transcribir ni almacenar contenido.
- Integración con onnxruntime, sin dependencias de runtime adicionales en proyectos que ya lo usan.
- Compatibilidad con delegates de hardware mediante la variante sin nodos `If`.
- No soporta tool calling, function calling, agentes, visión, audio generativo ni modo de razonamiento; es un clasificador binario probabilístico.
- No dispone de capacidades multilingües en el sentido de generación de texto: la detección de habla es independiente del idioma.
- Umbral de decisión configurable: el valor por defecto aguas arriba es 0,5; para una puerta de privacidad se recomienda sesgar a la baja (umbral más bajo) para filtrar habla dudosa en lugar de dejarla pasar.

## Casos de uso

- Filtro de privacidad en grabaciones de paisaje sonoro: se procesa el audio a 16 kHz en ventanas de 512 muestras y se descartan o anonimizan los segmentos con probabilidad de habla superior al umbral, de modo que las grabaciones almacenadas no contienen conversaciones de personas.
- Integración en BirdNET-Go: el modelo se enlaza con el mismo runtime onnxruntime que ya usan Perch v2 y BirdNET v3.0, con lo que se añade la comprobación de voz al pipeline de clasificación de aves sin nuevas dependencias.
- Preprocesado en dispositivos de campo: la variante de 1,3 MB y el coste inferior a 1 ms por ventana permiten ejecutar el filtro en hardware de bajas prestaciones o en un único hilo junto al resto del pipeline.
- Segmentación previa a ASR: usar la probabilidad por ventana para recortar silencio y ruido antes de enviar audio a un sistema de reconocimiento de voz, reduciendo el cómputo aguas abajo.
- Detección de presencia de habla en sistemas de vigilancia acústica o domótica: activar la grabación o el procesamiento solo cuando se detecta voz, con la ventaja de que el modelo no interpreta el contenido.
- Puerta de privacidad en pipelines de datos de investigación: auditar lotes de grabaciones antes de compartirlos o publicarlos, marcando las ventanas con posible voz humana para revisión manual.
- Despliegue en delegates móviles: la variante `op18_ifless` permite ejecutar el detector en NNAPI o CoreML cuando el backend no admite subgrafos de control de flujo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente aporta datos de coste computacional (menos de 1 ms por ventana de 30 ms en un solo hilo de CPU) y de verificación de integridad (paso de `onnx.checker` y prueba de humo con `CPUExecutionProvider`), sin métricas de precisión, recall ni tasas de falsos positivos sobre conjuntos de evaluación.

## Requisitos de hardware

- VRAM: no aplica; el modelo está pensado para inferencia en CPU y sus pesos ocupan entre 1,3 y 2,8 MB.
- GPU: no se documentan requisitos ni aceleración por GPU; la verificación del autor se realizó con `CPUExecutionProvider`.
- GPU de consumo: irrelevante para este modelo por su tamaño y coste; cabe en cualquier CPU moderna y en hardware embebido.
- Opciones de despliegue: onnxruntime (verificado con la versión 1.27.0 y onnx 1.22.0), TorchScript mediante el fichero `.jit` de referencia, y delegates de hardware (NNAPI, CoreML) con la variante `op18_ifless` y onnxruntime >= 1.17.
- Latencia y throughput: menos de 1 ms por ventana de 30 ms en un solo hilo, según la model card; no se publican cifras de throughput agregado.
- Nota de integración: BirdNET-Go opera a 48 kHz, por lo que es necesario remuestrear a 16 kHz y alimentar ventanas exactas de 512 muestras.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos en la información proporcionada, por lo que la comparación cuantitativa no está disponible. Como referencia cualitativa, el propio repositorio identifica el modelo base snakers4/silero-vad (misma versión v6.2.1) como origen sin modificaciones; este re-host solo añade metadatos de integración, especificación de interfaz y sumas de comprobación.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tphakala/silero-vad | no disponible (1,3-2,8 MB en ONNX) | ventanas de 32 ms en streaming | no disponible | MIT | Hugging Face (este repo) |
| snakers4/silero-vad (base) | no disponible | ventanas de 32 ms en streaming | no disponible | MIT | GitHub y Hugging Face |
| Alternativas de VAD | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Falsos positivos con vocalizaciones de aves: algunas tienen estructura armónica parecida al habla y pueden elevar la probabilidad; el autor recomienda probar el comportamiento en grabaciones de campo reales antes de confiar en el modelo como puerta de privacidad.
- Ventanas fuera de especificación: tamaños distintos de 512 muestras a 16 kHz o 256 a 8 kHz pueden ejecutarse pero producen puntuaciones poco fiables.
- Gestión de estado obligatoria: el estado LSTM debe reiniciarse a ceros por cada flujo independiente y propagarse correctamente; un manejo incorrecto del estado degrada la detección.
- Umbral sensible al contexto: el valor por defecto de 0,5 proviene de aguas arriba; para privacidad conviene bajarlo, lo que aumenta los falsos positivos y puede descartar audio válido.
- Sin transcripción ni comprensión semántica: el modelo solo indica presencia de habla, no quién habla ni qué se dice.
- Sin datos de sesgo ni de evaluación por idioma o acento: no se documentan métricas de equidad ni de rendimiento diferencial entre poblaciones o condiciones acústicas.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de clasificación errónea (falsos positivos y falsos negativos) sin métricas publicadas que lo acoten.
- Licencia MIT sin restricciones para uso comercial, pero el crédito corresponde al equipo de Silero; este repositorio no modifica el modelo.
- Dependencia de versión en la variante móvil: `silero_vad_op18_ifless.onnx` requiere onnxruntime >= 1.17 por su IR 10.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de adopción comunitaria que respalde su uso en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/tphakala/silero-vad
- Modelo base en Hugging Face: https://huggingface.co/snakers4/silero-vad
- Repositorio original y pesos: https://github.com/snakers4/silero-vad
- Proyecto BirdNET-Go (contexto de integración): no disponible en la información proporcionada
