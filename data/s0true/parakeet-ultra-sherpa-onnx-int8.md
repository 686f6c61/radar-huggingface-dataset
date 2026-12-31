# s0true/parakeet-ultra-sherpa-onnx-int8

## Resumen

`s0true/parakeet-ultra-sherpa-onnx-int8` es una exportación a ONNX en precisión int8 del modelo de reconocimiento automático del habla `moondream/parakeet-ultra`, a su vez derivado de NVIDIA `parakeet-tdt-0.6B-v3`. El paquete está pensado para ejecutarse con el runtime `sherpa-onnx` (runner `nemo_transducer`) en CPU, sin necesidad de GPU, y cubre 25 idiomas europeos (inglés, alemán, francés, español, italiano, portugués, neerlandés, polaco, ruso, ucraniano, checo, eslovaco, húngaro, rumano, búlgaro, croata, esloveno, sueco, danés, finés, estonio, letón, lituano, griego y maltés).

La característica técnica diferencial es la cuantización a int8 con una escala por canal, en lugar de una escala por matriz, lo que mejora la fidelidad de los pesos comprimidos. Las convoluciones reales (submuestreo y convoluciones depthwise) se mantienen en precisión completa. El repositorio ocupa 0,6 GB y se descompone en tres grafos ONNX separados (encoder, decoder y joiner) más el vocabulario `tokens.txt`.

Es relevante porque permite desplegar un modelo transformer TDT de ~0,6 B de parámetros para transcripción en streaming/near-streaming en entornos modestos (CPU Intel en Windows, Apple Silicon) con el ecosistema sherpa-onnx, que es el estándar de facto para ASR y TTS offline en proyectos como k2-fsa. El modelo no ha sido reentrenado: sólo se ha convertido a ONNX y comprimido a int8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer TDT (token-and-duration transducer), exportado a ONNX para `nemo_transducer` |
| Parametros totales | ~0,6 B (derivado de Parakeet TDT 0.6B v3) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ASR de audio; no se indica ventana máxima en la model card) |
| Tipos de cuantizacion | int8 (8 bits sin signo, escala por canal en matrices; convoluciones depthwise y de submuestreo en precisión completa) |
| Idiomas soportados | en, de, fr, es, it, pt, nl, pl, ru, uk, cs, sk, hu, ro, bg, hr, sl, sv, da, fi, et, lv, lt, el, mt (25 idiomas) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (encoder.int8.onnx 615 MB, decoder.int8.onnx 12 MB, joiner.int8.onnx 5 MB) + tokens.txt 94 kB |

## Arquitectura y entrenamiento

Se trata de un modelo de la familia Parakeet TDT (Token-and-Duration Transducer) de NVIDIA, que combina un encoder acústico (transformer con submuestreo convolucional) con un predictor/decoder autoregresivo de tokens y un joiner que predice simultáneamente el siguiente token y su duración. En la exportación proporcionada, el encoder integra la proyección y produce 640 valores por frame (`feature_dim=128` en extracción de features, con `num_threads` configurable). El repo no ha sido reentrenado por `s0true`; sólo se ha convertido a ONNX y comprimido a int8.

La cuantización int8 usa una escala por canal (no por matriz) para reducir pérdida de precisión, y deja en fp32 las convoluciones reales (depthwise y de subsampling). Los pesos se almacenan como uint8, elección orientada a evitar desbordamientos en procesadores sin VNNI, aunque el autor advierte que no lo ha probado en ese tipo de CPU. No se detallan datos de entrenamiento (volumen de tokens, composición del dataset, técnicas de RLHF/DPO) en la información disponible; se remite al modelo base `moondream/parakeet-ultra` y a `nvidia/parakeet-tdt-0.6b-v3`.

## Capacidades

- Reconocimiento automático del habla (ASR) en 25 idiomas europeos, incluyendo lenguas con alfabeto cirílico (ruso, ucraniano, búlgaro) y griego, maltés, estonio, letón y lituano.
- Decodificación TDT (transducer con predicción de duración), adecuada para audio de larga duración sin segmentación manual en exceso.
- Inferencia sobre CPU en Windows (Intel) y macOS (Apple Silicon), verificada por el autor.
- Integración directa con `sherpa-onnx` mediante `OfflineRecognizer.from_transducer(..., model_type="nemo_transducer")`, lo que permite usarla en cualquier binding de sherpa-onnx (Python, C++, C#, Java, Kotlin, Rust, etc.).
- Ejecución offline sin dependencias de servicios en la nube.
- No es un modelo multimodal ni de texto generativo: no incluye tool calling, agentes, visión ni razonamiento.

## Casos de uso

- Transcripción offline en escritorio: integrada en una app de Windows o macOS vía sherpa-onnx, permite dictado y transcripción de reuniones locales sin GPU y sin enviar audio a terceros; el tamaño del encoder (615 MB en int8) es manejable en disco y el decoder/joiner añaden 17 MB.
- Subtitulado en 25 idiomas: útil para pipelines de subtitulado de vídeo en medios europeos; el soporte multiidioma cubre los principales idiomas de la UE más ucraniano y ruso, y la API de sherpa-onnx expone timestamps por token.
- Atención al cliente con transcripción de llamadas: se puede usar para convertir grabaciones de centro de contacto a texto antes de aplicar análisis de sentimiento o búsqueda; al ser offline y sin GPU, encaja en entornos con requisitos de privacidad.
- Sistemas embebidos y edge: el paquete puede desplegarse en dispositivos basados en Apple M1 o CPUs Intel sin acelerador, lo que lo hace apto para asistentes de voz en dispositivos locales.
- Investigación en ASR comparativo: como exportación ONNX cuantizada, sirve de baseline reproducible para medir degradación int8 frente a fp32 y frente al modelo original de NVIDIA.
- Archivado y búsqueda de audio en bibliotecas personales o corporativas: permite indexar podcasts, entrevistas o conferencias de forma batch en CPU.
- Pipelines de accesibilidad: generación de transcripciones en tiempo casi real para personas con discapacidad auditiva en aplicaciones de escritorio.

## Benchmarks y rendimiento

El autor publica una comparativa cualitativa frente a la transcripción automática de YouTube en tres grabaciones en ucraniano. No es un WER real (YouTube también comete errores) sino porcentaje de palabras distintas.

| Grabacion | int8, una escala por matriz | este modelo (escala por canal) |
|---|---:|---:|
| Entrevista, 86 min | 15,8 % | 12,8 % |
| Programa de humor, 20 min | 12,3 % | 10,2 % |
| Tercera grabacion, 12 min | 12,4 % | 11,6 % |

Otros idiomas no fueron medidos. No se reportan MMLU, HumanEval, GSM8K ni WER oficiales; para métricas del modelo base se debe consultar la model card de `moondream/parakeet-ultra` y de `nvidia/parakeet-tdt-0.6b-v3`.

## Requisitos de hardware

- VRAM/RAM para inferencia: el modelo ocupa ~632 MB en disco entre encoder (615 MB), decoder (12 MB) y joiner (5 MB). En ejecución como máximo suele requerir del orden de 1–2 GB de RAM adicionales para activaciones y features, según longitud de audio; no se proporcionan cifras oficiales.
- GPU recomendadas: no son necesarias; el autor probó en Intel (Windows) y Apple M1 (macOS). No hay datos de rendimiento en GPU.
- Cabe en hardware consumer: sí, en CPU de portátiles y Apple Silicon; no se ha validado en GPUs consumer tipo RTX 4090.
- Opciones de despliegue: `sherpa-onnx` (obligatorio para estos grafos ONNX), con bindings oficiales en Python, C++, C#, Java, Kotlin, Rust y Swift. No es compatible directamente con vLLM, llama.cpp, Ollama ni TGI, que no soportan este formato de transducer.
- Latencia y throughput: no disponibles en la model card; el autor menciona ejecución en Windows Intel y macOS M1 pero no publica tiempos.

Ejemplo de uso en Python según el README:

```python
import sherpa_onnx

recognizer = sherpa_onnx.OfflineRecognizer.from_transducer(
    encoder="encoder.int8.onnx", decoder="decoder.int8.onnx", joiner="joiner.int8.onnx",
    tokens="tokens.txt", model_type="nemo_transducer", feature_dim=128, num_threads=4)
```

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / cobertura | Precisión | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `s0true/parakeet-ultra-sherpa-onnx-int8` | ~0,6 B | ASR 25 idiomas europeos | int8 con escala por canal | CC BY 4.0 | ONNX para sherpa-onnx |
| `moondream/parakeet-ultra` (base) | ~0,6 B | ASR 25 idiomas europeos | precisión completa | CC BY 4.0 | Hugging Face |
| `nvidia/parakeet-tdt-0.6b-v3` (origen) | ~0,6 B | ASR multilingüe europeo | precisión completa | CC BY 4.0 | NeMo / Hugging Face |
| Whisper base (referencia) | ~0,15 B | ASR multilingüe universal | fp16 | MIT | múltiples runtimes |

No se dispone de datos de benchmarks cuantitativos frente a Whisper u otras alternativas para incluirlos en la tabla.

## Limitaciones y advertencias

- Sólo se ha medido la degradación cualitativa en ucraniano; no hay métricas de WER para el resto de los 24 idiomas, por lo que la calidad en castellano, griego o maltés no está verificada públicamente.
- La cuantización int8 con uint8 evita overflow en CPUs sin VNNI, pero el autor reconoce explícitamente que no ha probado el modelo en CPUs sin VNNI; el comportamiento en esas plataformas no está validado.
- El encoder produce 640 valores por frame con la proyección ya integrada: mezclar estos archivos con exportaciones distintas de Parakeet Ultra producirá errores de forma. Hay que usar el conjunto completo del repo.
- Riesgo de alucinación en audio ruidoso o con acentos no cubiertos por el dataset de entrenamiento del modelo base; los transducers TDT pueden insertar o eliminar tokens en segmentos de silencio o música.
- Licencia CC BY 4.0: permite uso comercial, pero exige atribución a Moondream (autor de Parakeet Ultra) y a NVIDIA (Parakeet TDT 0.6B v3), además de indicar los cambios realizados (conversión ONNX + cuantización int8).
- El autor declara no tener afiliación ni respaldo de Moondream ni NVIDIA; el modelo no ha sido reentrenado, por lo que los sesgos y limitaciones del modelo base permanecen.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: es una release reciente sin validación comunitaria.
- No soporta GPU por defecto: si se necesita latencia baja, este paquete está orientado a CPU y Apple Silicon; para GPU habría que recurrir al modelo base y a NeMo/sherpa-onnx con otros exports.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/s0true/parakeet-ultra-sherpa-onnx-int8
- Modelo base probable: https://huggingface.co/moondream/parakeet-ultra
- Modelo origen NVIDIA: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Runtime sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
