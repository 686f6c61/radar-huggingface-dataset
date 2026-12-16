# SingQ/singq-models

## Resumen

SingQ models es un repositorio de modelos empaquetados para la aplicacion SingQ, una app de macOS (y su version SingQ X para Windows) orientada a la practica de canto. No se trata de un modelo de lenguaje generativo, sino de un conjunto de modelos de audio que cubren dos tareas concretas: alineacion de letras con la voz cantada (lyric alignment) y separacion de voz y acompanamiento (source separation).

El repositorio agrupa conversiones a Core ML (macOS) y a ONNX (Windows) de tres modelos de terceros: dos wav2vec2 para alineacion CTC de letras en coreano e ingles, y Hybrid Transformer Demucs (HTDemucs) de Meta AI para separar la pista vocal del acompanamiento instrumental. Las conversiones se realizaron sin reentrenamiento, con cuantizacion a FP16/FP32 en Core ML e INT8 dinamica en ONNX.

Su relevancia es practica: permite a desarrolladores de aplicaciones de musica y canto integrar alineacion de letras y separacion de pistas en local, sin depender de servicios en la nube, con tamanos de repositorio de 2,8 GB y formatos listos para inferencia en escritorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2 (transformer convolucional + self-attention, salida CTC) y Hybrid Transformer Demucs (HTDemucs) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; entrada de audio fija de 34 s a 16 kHz en Core ML, variable en ONNX |
| Tipos de cuantizacion | Core ML: FP16 (ingles) y FP32 (coreano); ONNX: INT8 dinamica (solo pesos MatMul) |
| Idiomas soportados | Coreano e ingles (alineacion de letras); separacion de voz independiente del idioma |
| Licencia | other (repositorio); modelos subyacentes Apache-2.0 (wav2vec2) y MIT (HTDemucs) |
| Formato de pesos | Core ML (.mlpackage.zip) y ONNX (.int8.onnx) |

## Arquitectura y entrenamiento

Los modelos de alineacion de letras son wav2vec2 de tipo large: `wav2vec2-large-xlsr-korean` (kresnik), entrenado sobre Zeroth-Korean (CC BY 4.0), para coreano, y `wav2vec2-large-960h-lv60-self` (Facebook), para ingles. Ambos producen salidas log-softmax cada 20 ms y se usan con decodificacion CTC para alinear la transcripcion de la letra con el audio. La conversion a Core ML fija la entrada en 34 segundos a 16 kHz; la version ONNX (opset 17) admite entrada de longitud variable. El modelo coreano se mantiene en FP32 porque el XLS-R desborda en FP16.

El modelo de separacion es Hybrid Transformer Demucs (HTDemucs) de Meta AI, convertido a Core ML a partir de `slaughters85j/htdemucs-coreml`, con licencia MIT. No se realizo reentrenamiento en ninguna de las conversiones; el trabajo del repositorio es de exportacion y cuantizacion. Los ficheros `models.json` y `models-onnx.json` incluyen tamano y SHA-256 de cada artefacto para verificacion de integridad.

## Capacidades

- Alineacion de letras cantadas en coreano mediante CTC con wav2vec2-large-xlsr-korean.
- Alineacion de letras cantadas en ingles mediante CTC con wav2vec2-large-960h-lv60-self.
- Separacion de voz y acompanamiento instrumental con HTDemucs.
- Salida temporal densa: log-softmax cada 20 ms en los modelos de alineacion.
- Ejecucion local en macOS (Core ML) y Windows (ONNX Runtime), sin conexion a servicios externos.
- Verificacion de integridad de los ficheros mediante SHA-256 incluido en los manifiestos JSON.
- No dispone de generacion de texto, tool calling, agentes ni capacidades multimodales fuera del audio.

## Casos de uso

- Practica de canto con seguimiento en tiempo real: la app alinea la letra con la voz del usuario usando los modelos wav2vec2 y muestra el progreso verso a verso; la ventana fija de 34 s en Core ML encaja con fragmentos de cancion.
- Karaoke local en escritorio: la alineacion CTC con resolucion de 20 ms permite resaltar la silaba o palabra activa sin depender de servicios en la nube.
- Extraccion de pista vocal para analisis: HTDemucs separa voz y acompanamiento para evaluar afinacion, ritmo o timbre del cantante sobre la pista aislada.
- Aplicaciones de aprendizaje de idiomas con canciones: los modelos de coreano e ingles permiten sincronizar letras bilingues con el audio para practicar pronunciacion.
- Produccion musical amateur: la separacion vocal/instrumental sirve para crear versiones instrumentales o a capela de grabaciones propias en local.
- Pipeline de evaluacion de calidad vocal: combinar la alineacion de letras con la pista vocal separada permite medir desviaciones de tempo y sincronia en grabaciones de practica.
- Integracion en apps de escritorio multiplataforma: el mismo repositorio ofrece artefactos Core ML para macOS y ONNX INT8 para Windows, reduciendo el trabajo de portabilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio ocupa 2,8 GB en total y los modelos wav2vec2 large en FP32 rondan varios cientos de MB cada uno, mientras que las versiones ONNX INT8 reducen el peso de los pesos MatMul.
- GPU recomendadas: no se especifican; en macOS la inferencia usa Core ML (CPU, GPU o Neural Engine segun el dispositivo); en Windows se ejecuta con ONNX Runtime, con CPU o GPU segun el proveedor configurado.
- Compatibilidad con GPU de consumo: no hay datos publicados; por tamano, los modelos caben en equipos de escritorio convencionales, pero no se confirma un requisito minimo.
- Opciones de despliegue: Core ML en macOS (formato .mlpackage) y ONNX Runtime en Windows (opset 17, INT8 dinamica).
- Latencia y throughput: no disponibles. La salida de los modelos de alineacion es log-softmax cada 20 ms, lo que fija la resolucion temporal, pero no se publican tiempos de inferencia.

## Comparativa con modelos similares

| Modelo | Tarea | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SingQ models (este repo) | Alineacion de letras (ko/en) y separacion vocal | no disponible | Audio 16 kHz; 34 s fijos en Core ML, variable en ONNX | other (repo); Apache-2.0 y MIT en modelos base | Hugging Face, Core ML y ONNX |
| facebook/wav2vec2-large-960h-lv60-self | Reconocimiento de voz / alineacion CTC en ingles | ~317 M (large) | Audio 16 kHz, variable | Apache-2.0 | Hugging Face, PyTorch |
| kresnik/wav2vec2-large-xlsr-korean | Reconocimiento de voz / alineacion CTC en coreano | ~317 M (large) | Audio 16 kHz, variable | Apache-2.0 | Hugging Face, PyTorch |
| Hybrid Transformer Demucs (Meta AI) | Separacion de fuentes musicales | no disponible | Audio musical, estereo/mono | MIT | GitHub, PyTorch; conversion Core ML en slaughters85j/htdemucs-coreml |

## Limitaciones y advertencias

- La licencia del repositorio es "other": es necesario revisar los terminos del autor antes de redistribuir o usar comercialmente el paquete, aunque los modelos subyacentes sean Apache-2.0 y MIT.
- Los modelos de alineacion solo cubren coreano e ingles; no hay soporte para castellano ni otros idiomas.
- La version Core ML impone una entrada fija de 34 segundos a 16 kHz, lo que obliga a trocear audios mas largos.
- El modelo coreano debe ejecutarse en FP32 en Core ML porque el XLS-R desborda en FP16; usar FP16 produce resultados invalidos.
- La cuantizacion INT8 en ONNX solo afecta a pesos MatMul, por lo que la precision puede degradarse respecto a FP32; no se publican metricas de esa degradacion.
- No se han publicado benchmarks de precision de alineacion ni de calidad de separacion en este repositorio.
- Al ser conversiones sin reentrenamiento, heredan los sesgos y limitaciones de los modelos originales (dominio de voz cantada frente a hablada, calidad de grabacion, acentos).
- No hay informacion sobre latencia, throughput ni requisitos minimos de hardware, lo que dificulta planificar despliegues en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SingQ/singq-models
- Modelo base coreano: https://huggingface.co/kresnik/wav2vec2-large-xlsr-korean
- Dataset Zeroth-Korean: https://openslr.org/40/
- Modelo base ingles: https://huggingface.co/facebook/wav2vec2-large-960h-lv60-self
- Hybrid Transformer Demucs (Meta AI): https://github.com/facebookresearch/demucs
- Conversion Core ML de HTDemucs: https://huggingface.co/slaughters85j/htdemucs-coreml
