# trysem/koyal-ml-120m-1.0

## Resumen

Koyal Malayalam ASR 120M (ONNX) es la exportación a formato ONNX del modelo de reconocimiento automático de voz en malabar `adalat-ai/koyal-ml-120m-1.0`, desarrollado por Adalat AI y redistribuido por el usuario `trysem`. Se trata de un modelo de tipo Conformer con decodificador TDT (Token-and-Duration Transducer), diseñado específicamente para transcribir audio en malabar con ortografía enriquecida: puntuación y numerales escritos, como los produciría un documento mecanografiado. El problema que resuelve es la transcripción fiable de voz en malabar sin depender de PyTorch ni de NeMo en producción.

La relevancia de esta versión concreta es su empaquetado: al estar exportada a ONNX, puede ejecutarse en Python, en otros lenguajes con bindings de ONNX Runtime o directamente en el navegador, lo que reduce drásticamente la fricción de despliegue. El repositorio ofrece tres variantes de cuantización (float32, fp16 e int8) con pesos de 500 MB, 250 MB y 201 MB respectivamente, lo que permite elegir entre precisión y tamaño según el hardware disponible.

El modelo cuenta con 120 millones de parámetros, una ventana de contexto no especificada en la información disponible y una licencia CC-BY-4.0. Está orientado exclusivamente al idioma malabar (`ml`) y su uso previsto es la transcripción de voz en ese idioma. No se trata de un modelo de propósito general, sino de un componente especializado dentro de un pipeline de ASR.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer con decodificador TDT (Token-and-Duration Transducer); modelo híbrido TDT-CTC (solo se exporta la cabeza TDT) |
| Parametros totales | 120 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de ASR; procesa audio en ventanas de 40 ms por frame) |
| Tipos de cuantizacion | float32, fp16, int8 (cuantización dinámica de pesos MatMul y Gemm) |
| Idiomas soportados | malabar (`ml`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (`encoder-model.onnx`, `decoder_joint-model.onnx` y variantes `.fp16` e `.int8`) |

## Arquitectura y entrenamiento

El modelo es un Conformer, una arquitectura que combina capas convolucionales con mecanismos de atención, adaptada para reconocimiento de voz. El decodificador es de tipo TDT (Token-and-Duration Transducer), que predice tanto el token como su duración, lo que permite un alineamiento más eficiente que los transductores clásicos. El modelo original es híbrido TDT-CTC, aunque en esta exportación ONNX solo se incluye la cabeza TDT; la cabeza CTC auxiliar no se exporta. El encoder se inicializó a partir del modelo preentrenado MahaDhwani de AI4Bharat, con licencia MIT.

La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card original (enlazada desde este repositorio) contiene los detalles de datos de entrenamiento, evaluación e intención de uso. La exportación a ONNX se realizó con `export_onnx.py` a partir del checkpoint `.nemo` original, usando versiones fijadas de NeMo, PyTorch y ONNX Runtime para reproducibilidad byte a byte. La cuantización int8 se aplicó mediante cuantización dinámica de ONNX Runtime sobre los pesos de MatMul y Gemm, manteniendo las convoluciones en float32. La conversión fp16 usó onnxconverter-common, manteniendo entradas y salidas en float32 y ajustando los casts internos del bloque de subsampling.

## Capacidades

- Reconocimiento automático de voz (ASR) en malabar con ortografía enriquecida: puntuación y numerales escritos.
- Transcripción de audio mono a 16 kHz; onnx-asr remuestrea otras frecuencias de WAV.
- Decodificación greedy TDT, equivalente al comportamiento por defecto de NeMo.
- Ejecución sin PyTorch ni NeMo: en Python, en otros lenguajes con bindings de ONNX Runtime o en navegador web.
- Tres variantes de precisión para adaptarse a CPU, GPU o WebAssembly.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni otras capacidades de modelos generativos de texto.
- Capacidad multilingüe limitada al malabar.

## Casos de uso

- Transcripción de reuniones y entrevistas en malabar: el modelo convierte audio mono a 16 kHz en texto con puntuación y numerales, adecuado para actas y documentación posterior.
- Subtitulado automático de vídeo en malabar: al ejecutarse en ONNX Runtime, puede integrarse en pipelines de procesamiento de vídeo sin dependencias de PyTorch.
- Aplicaciones web de dictado en malabar: la variante int8 (201 MB) cabe en WebAssembly y permite transcripción en el navegador sin enviar audio a un servidor.
- Digitalización de archivos de audio históricos en malabar: la variante float32 ofrece la máxima precisión para material con ruido o calidad variable.
- Integración en sistemas de atención al cliente por voz en malabar: el modelo transcribe la entrada de audio para su posterior procesamiento en un pipeline de NLP.
- Despliegue en dispositivos con recursos limitados: la variante int8 en CPU permite transcripción local en entornos sin GPU.
- Investigación en ASR para lenguas dravídicas: sirve como línea base reproducible gracias a la exportación byte a byte documentada.

## Benchmarks y rendimiento

La única métrica publicada en la información disponible es el WER_SCRIBE del modelo original:

| Benchmark | Resultado |
|---|---|
| FLEURS-RO (WER_SCRIBE) | 14,74 % |

No se han publicado en la información disponible resultados de otros benchmarks (MMLU, HumanEval, GSM8K u otros) ni comparativas numéricas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño de los pesos, la variante float32 (500 MB) requiere al menos ~1 GB de VRAM o RAM, la fp16 (250 MB) ~0,5 GB y la int8 (201 MB) ~0,4 GB, sin contar el overhead de ONNX Runtime.
- GPU recomendadas: no especificadas; la variante fp16 se probó con WebGPU en Chrome y CoreML en macOS. Cualquier GPU consumer moderna (por ejemplo, RTX 4090) puede ejecutar el modelo con holgura.
- Cabe en GPU consumer: sí, en todas las variantes; la int8 está pensada para CPU y WebAssembly.
- Opciones de despliegue: onnx-asr (Python), ONNX Runtime en otros lenguajes, navegador con WebGPU o WebAssembly, CoreML en macOS.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos sobre modelos comparables de ASR en malabar (parámetros, contexto, rendimiento, licencia y disponibilidad). Por tanto, la comparativa se indica como no disponible.

## Limitaciones y advertencias

- El modelo solo soporta malabar; no es multilingüe.
- No se detallan sesgos conocidos en la información disponible; al ser un modelo entrenado con datos de voz, puede heredar sesgos de acento, género o registro del corpus original.
- Riesgo de alucinación en la transcripción: como todo modelo ASR, puede producir texto plausible pero incorrecto en audio ruidoso o con habla solapada.
- El front-end de audio (80 bandas log-mel con normalización por característica) no forma parte de los archivos ONNX; lo aporta onnx-asr, por lo que es necesario usar esa librería o replicar el preprocesado.
- La cabeza CTC auxiliar no se exporta; solo está disponible la decodificación TDT.
- La licencia CC-BY-4.0 permite uso comercial con atribución; es necesario citar las referencias de la model card original.
- La reproducibilidad byte a byte requiere las versiones exactas de Python, NeMo, PyTorch y ONNX Runtime indicadas; versiones más recientes producen archivos distintos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una redistribución reciente sin validación comunitaria amplia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/trysem/koyal-ml-120m-1.0
- Modelo original: https://huggingface.co/adalat-ai/koyal-ml-120m-1.0
- Librería onnx-asr: https://github.com/istupakov/onnx-asr
- Repositorio de NeMo: https://github.com/NVIDIA-NeMo/NeMo
- Modelo preentrenado MahaDhwani de AI4Bharat: no disponible en la información proporcionada (mencionado como origen del encoder, licencia MIT)
