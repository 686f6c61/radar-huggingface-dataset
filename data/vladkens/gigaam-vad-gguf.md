# vladkens/gigaam-vad-gguf

## Resumen

gigaam-vad-gguf es una conversión al formato GGUF del detector de actividad de voz (VAD) incluido en ai-sage/GigaAM-v4, el modelo de reconocimiento de voz de Sber (familia GigaAM). No se trata de un modelo de lenguaje generativo, sino de un clasificador binario de habla: procesa audio y devuelve, cada 40 ms, la probabilidad de que en esa ventana haya voz. Su utilidad es práctica: permite segmentar audios largos en pausas antes de pasarlos a un sistema de transcripción, reduciendo coste y errores en pipelines ASR.

El modelo es un Conformer de aproximadamente 1,34 millones de parámetros (1.339.777, según los safetensors del modelo base), una arquitectura híbrida que combina atención y convoluciones, habitual en tareas de audio. El autor de la conversión es vladkens, que lo empaqueta para su herramienta wavo, un pipeline de transcripción que usa este VAD con la opción `--vad`. El artefacto es un único fichero de 2,9 MB en F16.

Su relevancia es acotada pero clara: es un componente especializado, ligero y de licencia MIT, que puede integrarse en cualquier flujo de procesamiento de audio sin depender de servicios externos. No compite con modelos ASR completos; complementa a GigaAM-v4 como etapa de preprocesado. Al ser una conversión de pesos (relación "quantized"), su comportamiento debe entenderse como el del VAD original de GigaAM-v4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (híbrido de atención y convoluciones), detector de voz |
| Parametros totales | 1.339.777 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa audio en ventanas de 40 ms; longitud máxima de audio no especificada) |
| Tipos de cuantizacion | F16 (único publicado; el autor descarta Q8_0 por degradación de segmentos) |
| Idiomas soportados | no disponible (el VAD es independiente del idioma; el modelo base GigaAM está orientado a ruso) |
| Licencia | MIT |
| Formato de pesos | GGUF (`gigaam-vad-F16.gguf`, 2,9 MB) |

## Arquitectura y entrenamiento

El modelo es un Conformer de 1,3 millones de parámetros que emite una probabilidad de habla cada 40 ms. La conversión a GGUF no reentrena ni modifica los pesos: se leen los tensores `vad.safetensors` y el `vad_config.json` del repositorio ai-sage/GigaAM-v4 (rama `main`, commit 180301a) con numpy y se escriben en F16 mediante el script `convert-gigaam-vad.py` de wavo. El fichero GGUF incluye también el banco de filtros mel y la ventana de análisis, de modo que el artefacto es autocontenido para la inferencia.

No hay información sobre el dataset de entrenamiento del VAD original (número de horas, composición, idiomas) más allá de que proviene de GigaAM-v4. El autor justifica explícitamente el uso de F16 frente a Q8_0: en las evaluaciones sobre FLEURS y AMI, los segmentos de habla producidos con F16 coinciden con los del modelo original, mientras que con Q8_0 algunos segmentos se desplazan. Es una decisión de fidelidad, no de ahorro de espacio.

## Capacidades

- Detección de actividad de voz: probabilidad de habla cada 40 ms sobre audio de entrada.
- Segmentación de audio largo en pausas, pensada para alimentar etapas posteriores de transcripción.
- Acepta cualquier formato y frecuencia de muestreo a través de wavo (que normaliza la entrada).
- Autocontenido: el GGUF incluye filtros mel y ventana, sin dependencias externas de preprocesado.
- No realiza reconocimiento de voz, traducción, diarización ni generación de texto.
- No soporta tool calling, agentes ni razonamiento multi-paso.
- Capacidades multilingües: no aplica de forma directa; el VAD detecta habla con independencia del idioma, pero no se han publicado evaluaciones por idioma.
- No dispone de modo thinking, visión ni audio generativo.

## Casos de uso

- Preprocesado de reuniones y entrevistas: `wavo run gigaam-v4 --vad meeting.m4a` corta el audio en pausas antes de transcribir, evitando pasar silencios al ASR y reduciendo tiempo de cómputo.
- Transcripción por lotes de podcasts o grabaciones largas: el VAD segmenta cada fichero en fragmentos con habla, lo que facilita el procesamiento paralelo y la gestión de memoria.
- Filtrado de audio sin voz en archivos de vigilancia o grabaciones de campo: se descartan tramos de silencio o ruido antes de análisis posteriores.
- Integración en pipelines de subtitulado: los límites de segmento detectados sirven como candidatos para cortes de subtítulos, que luego se ajustan con el texto transcrito.
- Detección de presencia de habla en sistemas de atención al cliente: permite activar la transcripción solo cuando hay voz, ahorrando recursos en llamadas con largos silencios.
- Prototipado y pruebas en local: al ser un GGUF de 2,9 MB, se puede ejecutar en cualquier máquina sin GPU y validar el comportamiento del VAD de GigaAM antes de desplegar el modelo completo.
- Evaluación comparativa de VADs: sirve como referencia fiel (F16) frente a variantes cuantizadas como Q8_0 en experimentos sobre FLEURS o AMI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo menciona evaluaciones cualitativas sobre FLEURS y AMI para justificar la elección de F16 frente a Q8_0, sin cifras.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el fichero pesa 2,9 MB y el modelo tiene 1,34 M de parámetros.
- GPU recomendadas: no requiere GPU; cualquier CPU moderna es suficiente. Funciona en A100, H100 o RTX 4090, pero no las aprovecha.
- Cabe en cualquier GPU de consumo, incluida una GTX 1050 o una iGPU; también en Raspberry Pi.
- Opciones de despliegue: wavo (herramienta del autor, con `--vad`); al ser GGUF, es compatible con el ecosistema llama.cpp en la medida en que wavo implemente la arquitectura Conformer del VAD (no es un transformer de lenguaje estándar).
- Latencia y throughput: no disponibles. Por el tamaño del modelo, se espera procesamiento en tiempo real o superior en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / ventana | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| gigaam-vad-gguf | 1,34 M | ventanas de 40 ms | MIT | GGUF F16 | Conversión del VAD de GigaAM-v4 para wavo |
| VAD de GigaAM-v4 (original) | 1,34 M | ventanas de 40 ms | MIT | safetensors | Referencia de la que deriva esta conversión |
| Silero VAD | no disponible | ventanas de 30 ms | MIT | ONNX, JIT | VAD genérico muy extendido, sin dependencia de GigaAM |
| WebRTC VAD | no aplica (algoritmo) | tramas de 10-30 ms | BSD | código | VAD clásico basado en energía y GMM, sin red neuronal |

La comparación con Silero y WebRTC es orientativa: no se dispone de métricas comunes publicadas en la información proporcionada. La ventaja de esta conversión es la fidelidad al VAD de GigaAM y su integración directa con wavo; su limitación es el ecosistema reducido frente a Silero.

## Limitaciones y advertencias

- Es un componente especializado: no transcribe ni entiende el contenido del habla.
- Solo se publica la variante F16; el autor advierte de que Q8_0 altera algunos segmentos en FLEURS y AMI.
- No hay datos publicados sobre sesgos, robustez a ruido, acentos o idiomas distintos del ruso (idioma principal de GigaAM).
- Riesgo de falsos positivos y negativos en audio con música, ruido o habla solapada; no se han publicado tasas de error.
- Dependencia de wavo para el uso previsto; la compatibilidad con otras herramientas GGUF no está documentada.
- Licencia MIT, que permite uso comercial, pero conviene revisar la licencia y condiciones del modelo base ai-sage/GigaAM-v4 y citar al equipo de Sber.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema pequeño y poca validación externa.
- El modelo se creó y actualizó el 2026-12-06; verificar que el commit del modelo base referenciado sigue siendo el esperado.

## Enlaces

- Hugging Face: https://huggingface.co/vladkens/gigaam-vad-gguf
- Modelo base: https://huggingface.co/ai-sage/GigaAM-v4
- Commit del modelo base: https://huggingface.co/ai-sage/GigaAM-v4/tree/180301a192bb45bc2b2ca122e0d4aab24ffe7a96
- Repositorio wavo: https://github.com/vladkens/wavo
- Script de conversión: https://github.com/vladkens/wavo/blob/main/scripts/convert-gigaam-vad.py
- Repositorio GigaAM de Sber: https://github.com/salute-developers/GigaAM
