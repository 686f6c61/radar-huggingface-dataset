# OpenVoiceOS-Model-Exports/audiobox-aesthetics-onnx

## Resumen

Audiobox-Aesthetics (ONNX) es una exportacion a formato ONNX del modelo de evaluacion estetica de audio desarrollado por Meta, disponible en el repositorio OpenVoiceOS-Model-Exports/audiobox-aesthetics-onnx. El modelo puntua grabaciones de voz, musica y sonido en cuatro ejes de calidad (CE, CU, PC y PQ) sin necesidad de una referencia, con puntuaciones nominales de 1 a 10. No es un MOS (Mean Opinion Score) en sentido estricto.

La relevancia de esta exportacion radica en que permite ejecutar el modelo fuera del ecosistema PyTorch, con un unico archivo de 416 MB en formato ONNX (opset 17) y una fidelidad numerica verificada frente al paquete original de Meta: diferencias maximas de 4,2e-05 en el peor caso y 1,0e-05 o menos en 22 de 23 grabaciones de prueba. Esta pensada para pipelines de evaluacion de calidad de audio en produccion, especialmente en entornos donde ONNX Runtime es preferible a PyTorch por portabilidad o despliegue en dispositivos.

El modelo original de Meta esta asociado a la publicacion arXiv:2502.05139 y se distribuye bajo licencia CC BY 4.0. El repo ocupa 0,4 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de evaluacion de audio (derivada de WavLM, MIT); detalles exactos de capas no disponibles |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; ventana de entrada fija de 10 s a 16 kHz mono (160.000 muestras) |
| Tipos de cuantizacion | No disponible; el archivo distribuido es float32 |
| Idiomas soportados | No disponible (modelo de audio, independiente del idioma) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (opset 17) |
| Tamano del archivo | 416.058.608 bytes (aproximadamente 397 MB) |
| Entrada | `wav` float32 [1, 160000] y `mask` bool [1, 160000] |
| Salida | `scores` float32 [1, 4]: CE, CU, PC, PQ |
| Hash SHA-256 del ONNX | `13f85b253b55633dde0b8e96741a58d3d913e599a35705cd8c3d7fbd6862cce5` |
| Revision del modelo base | `9b1dd8e5df9af7216e836a98974fe3b82c56ded6` |
| Pipeline | audio-classification |

## Arquitectura y entrenamiento

El modelo base es Audiobox-Aesthetics de Meta, presentado en arXiv:2502.05139. Evalua calidad de audio en cuatro ejes independientes (CE, CU, PC y PQ) sin requerir una grabacion de referencia, lo que lo convierte en una metrica de calidad sin referencia. El codigo del modelo incluye partes de WavLM de Microsoft (licencia MIT), segun indica la model card. Los detalles completos de la arquitectura interna (numero de capas, dimensiones, mecanismo de atencion) no estan disponibles en la informacion proporcionada.

El entrenamiento corresponde al modelo original de Meta; esta exportacion no reentrena los pesos, solo realiza la conversion a ONNX. La exportacion se genera con torch 2.15.0 a opset 17 mediante el script `conversion/export_audiobox_aesthetics.py` del repositorio speechonnxmetrics. La paridad numerica se valido frente al paquete original de Meta en float32 sobre 23 grabaciones de 30 ms a 25 s y frecuencias de muestreo de 8 a 48 kHz, con una diferencia maxima de 4,2e-05 (en 3 s de ruido blanco) y de 1,0e-05 o menos en el resto. El grafo ONNX incorpora la media y la desviacion estandar de cada eje.

## Capacidades

- Evaluacion de calidad de audio sin referencia en cuatro ejes: CE, CU, PC y PQ (puntuaciones nominales de 1 a 10).
- Procesamiento de voz, musica y efectos de sonido.
- Entrada de ventana fija de 10 s a 16 kHz mono; para clips completos se segmenta en ventanas de 10 s sin solapamiento, se rellena la ultima con ceros y se pondera la media por las muestras reales (segun el procedimiento del paquete de Meta).
- Inferencia en ONNX Runtime, independiente de PyTorch en tiempo de ejecucion.
- No soporta generacion de texto, tool calling, razonamiento multi-paso ni capacidades de agentes: es un modelo de clasificacion/puntuacion de audio.
- Capacidades multilingues: no aplicables (modelo de audio acustico, no de texto).

## Casos de uso

- Control de calidad en produccion de TTS: puntuar automaticamente cada muestra generada por un sistema de sintesis de voz con los cuatro ejes y filtrar o marcar audios por debajo de un umbral, sin necesidad de escuchar manualmente cada salida.
- Evaluacion de musica generada por IA: usar el score como metrica objetiva adicional en pipelines de generacion musical para comparar variantes de modelo o de configuracion de muestreo.
- A/B testing de modelos de voz: puntuar un mismo conjunto de prompts generados por distintos modelos de TTS y compararlos con una metrica comun, sin referencia, integrada en un pipeline ONNX ligero.
- Filtrado de datasets de audio: limpiar corpus de voz o musica descartando grabaciones con puntuaciones bajas antes de usarlos en entrenamiento, reduciendo coste de revision manual.
- Monitorizacion de calidad en tiempo real en llamadas o streaming: segmentar el audio en ventanas de 10 s y puntuar continuamente para detectar degradaciones acusticas (ruido, distorsion, artefactos).
- Integracion en herramientas de la comunidad OpenVoiceOS: evaluar calidad de muestras de audio en pipelines de voz de codigo abierto con una dependencia ONNX ligera que no requiere PyTorch en produccion.
- Investigacion en metricas sin referencia: usar la exportacion ONNX como alternativa reproducible y portable al paquete PyTorch de Meta para validar resultados en distintos entornos de ejecucion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta la validacion de paridad numerica entre la exportacion ONNX y el paquete original de Meta en float32: diferencia maxima de 4,2e-05 en el peor caso (3 s de ruido blanco) y de 1,0e-05 o menos en 22 de 23 grabaciones de prueba.

## Requisitos de hardware

- Tamano del modelo: 416 MB en float32; la VRAM o RAM necesaria para inferencia es aproximadamente 0,4-0,6 GB, aunque no se publican cifras exactas.
- Cabe sin problemas en cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) e incluso en CPU; el cuello de botella en CPU puede ser el tiempo de inferencia, no la memoria.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), con integracion posible en pipelines de audio en Python; tambien puede ejecutarse en entornos con ONNX Runtime Mobile o Web.
- Aceleracion opcional: execution providers de ONNX Runtime (CUDA, TensorRT, CoreML, DirectML) segun disponibilidad.
- Latencia y throughput estimados: no disponible; depende del hardware y del número de ventanas de 10 s a procesar.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto/entrada | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Audiobox-Aesthetics (ONNX) | Puntuacion de calidad de audio sin referencia | Ventana fija de 10 s, 16 kHz mono | CC BY 4.0 | ONNX | Hugging Face (OpenVoiceOS-Model-Exports) |
| Audiobox-Aesthetics (original Meta) | Puntuacion de calidad de audio sin referencia | Ventana fija de 10 s, 16 kHz mono | CC BY 4.0 | safetensors / PyTorch | Hugging Face (facebook) |
| NISQA | Puntuacion de calidad de voz sin referencia | Ventana variable, orientado a voz | No disponible en esta ficha | PyTorch | Repositorio publico |
| DNSMOS | Puntuacion de calidad de voz sin referencia | Ventana variable, orientado a voz | No disponible en esta ficha | PyTorch / ONNX (segun version) | Repositorio publico |

No se dispone de datos de benchmarks comparativos publicados en la informacion proporcionada. La principal diferencia de esta exportacion frente al original es la portabilidad (ONNX sin PyTorch) manteniendo la misma funcionalidad y paridad numerica verificada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la model card; al ser un modelo de evaluacion acustica, puede verse afectado por el tipo de audio y las condiciones de grabacion de los datos de entrenamiento originales.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto; sin embargo, las puntuaciones son predictivas y no deben interpretarse como juicio humano absoluto.
- Las puntuaciones nominales de 1 a 10 no son un MOS (Mean Opinion Score) en sentido estricto; no deben compararse directamente con MOS subjetivos.
- Ventana de entrada fija de 10 s: los clips mas largos requieren segmentacion manual con el procedimiento descrito (ventanas de 10 s sin solapamiento, ultima ventana rellena con ceros, media ponderada por muestras reales).
- Requiere resamplear a 16 kHz mono con el resampler por defecto de torchaudio y promediar canales para reproducir el comportamiento del paquete original.
- Licencia CC BY 4.0: permite uso comercial con atribucion; es necesario citar a Meta y los autores originales, e indicar que la modificacion consiste en la conversion a ONNX.
- El modelo base incluye codigo de WavLM de Microsoft (MIT), con sus propias obligaciones de atribucion.
- No soporta tareas de generacion ni clasificacion general de audio; es especificamente un modelo de puntuacion en cuatro ejes.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta: no hay senales de adopcion comunitaria que avalen su uso en produccion a gran escala.

## Enlaces

- Hugging Face: https://huggingface.co/OpenVoiceOS-Model-Exports/audiobox-aesthetics-onnx
- Modelo base: https://huggingface.co/facebook/audiobox-aesthetics
- Paper: https://arxiv.org/abs/2502.05139
- Codigo original de Meta: https://github.com/facebookresearch/audiobox-aesthetics
- Script de exportacion: https://github.com/TigreGotico/speechonnxmetrics/blob/dev/conversion/export_audiobox_aesthetics.py
- WavLM (Microsoft): https://github.com/microsoft/unilm/tree/master/wavlm
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
