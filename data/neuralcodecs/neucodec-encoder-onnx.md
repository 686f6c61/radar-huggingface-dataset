# NeuralCodecs/neucodec-encoder-ONNX

## Resumen

NeuCodec encoder ONNX es la exportación a formato ONNX del codificador del códec neuronal NeuCodec, desarrollado originalmente por Neuphonic y empaquetado para ONNX Runtime por NeuralCodecs. Su función es convertir audio mono a 16 kHz en códigos FSQ (finite scalar quantization) a una tasa de 50 Hz, es decir, un token cada 320 muestras. Se utiliza, por ejemplo, para construir voces de referencia para el sistema de síntesis de voz NeuTTS.

El grafo incluye tres componentes: el codificador acústico de NeuCodec, un codificador semántico derivado de facebook/w2v-bert-2.0 truncado tras la capa 16 y el cuantizador FSQ. El resultado es un único fichero `model.onnx` de aproximadamente 1,8 GB en fp32 con opset 17, con ejes de batch y longitud dinámicos. El extractor de características (filterbank estilo Kaldi con normalización por enunciado) queda fuera del grafo y debe implementarse aparte; la librería NeuralCodecs.Onnx lo reproduce en C#.

La relevancia de esta ficha radica en que permite ejecutar el codificador de NeuCodec sin PyTorch, en entornos .NET o mediante ONNX Runtime, manteniendo una correspondencia verificada con la implementación de referencia: los códigos son idénticos en CPU y coinciden al menos en el 99,9 % en otras configuraciones. El decodificador se publica por separado en versiones fp32 e int8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador acústico NeuCodec + codificador semántico w2v-BERT 2.0 (truncado tras capa 16) + cuantizador FSQ; exportado como grafo ONNX (opset 17) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada de audio con longitud dinámica (múltiplo de 320 muestras), salida de 1 código FSQ por cada 320 muestras (50 Hz) |
| Tipos de cuantizacion | Pesos del codificador en fp32; el decodificador asociado se publica en fp32 e int8 |
| Idiomas soportados | no disponible (el modelo opera sobre señal de audio, no sobre texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`model.onnx`, ~1,8 GB, fp32, opset 17) |

## Arquitectura y entrenamiento

El modelo es un codificador de audio neuronal que combina una ruta acústica propia de NeuCodec con una ruta semántica basada en facebook/w2v-bert-2.0. El codificador semántico se trunca tras la capa 16, conservando únicamente las capas que NeuCodec consume en su implementación original. La salida de ambas rutas se cuantiza con FSQ, produciendo un código entero por cada 320 muestras de audio a 16 kHz, lo que equivale a una tasa de 50 Hz.

La exportación se realizó con `torch.onnx.export` (exportador TorchScript, opset 17) a partir de la versión 0.0.6 del paquete `neucodec`, envolviendo `NeuCodec.encode_code` sin el extractor de características. El proceso de verificación compara el grafo con la salida de PyTorch en clips de 1,0, 2,37, 5,0 y 11,0 segundos y falla si el wrapper no coincide exactamente o si el grafo ONNX no reproduce al menos el 99,9 % de los códigos. No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada.

## Capacidades

- Codificación de audio mono a 16 kHz en códigos FSQ discretos a 50 Hz.
- Extracción de representaciones acústicas y semánticas combinadas en un único paso.
- Procesamiento por lotes y longitudes variables gracias a los ejes dinámicos del grafo.
- Generación de voces de referencia para pipelines de clonación o síntesis de voz (NeuTTS).
- Ejecución en ONNX Runtime con aceleración por CPU o CUDA.
- Integración en aplicaciones .NET mediante la librería NeuralCodecs.Onnx.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto: es exclusivamente un codificador de audio.

## Casos de uso

- Creación de voces de referencia para NeuTTS: el codificador transforma un clip de voz en códigos FSQ que el decodificador de Neuphonic puede reconstruir, permitiendo clonar o condicionar la síntesis sin depender de PyTorch.
- Tokenización de audio para modelos de lenguaje sobre audio: los códigos a 50 Hz sirven como secuencia discreta de entrada para modelos autorregresivos de audio, reduciendo la longitud de secuencia frente a representaciones por muestra.
- Compresión y transmisión de voz: al pasar de 16 kHz a 50 códigos por segundo, se obtiene una representación compacta adecuada para almacenamiento o transmisión con posterior decodificación.
- Procesamiento en aplicaciones .NET: gracias a NeuralCodecs.Onnx, el codificador puede integrarse en servicios C# sin necesidad de un entorno Python, usando ONNX Runtime con backend CUDA o CPU.
- Preprocesamiento en pipelines de voz a voz: la codificación previa permite alimentar sistemas de conversión de voz o de mejora de audio que operen sobre códigos discretos.
- Investigación en códecs neuronales: la exportación verificada facilita reproducir y comparar el comportamiento del codificador NeuCodec frente a la implementación original de PyTorch en entornos heterogéneos.
- Despliegue en entornos con restricciones de dependencias: al ser un grafo ONNX autocontenido, se evita instalar PyTorch y se simplifica el empaquetado en contenedores ligeros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica de validación aportada es la fidelidad de la exportación: coincidencia exacta de códigos en CPU y coincidencia de al menos el 99,9 % en el grafo ONNX frente a la salida de PyTorch en clips de 1,0, 2,37, 5,0 y 11,0 segundos.

## Requisitos de hardware

- VRAM estimada: el fichero ONNX ocupa aproximadamente 1,8 GB en fp32; en GPU se requiere al menos ese espacio más memoria para activaciones, por lo que se recomienda un mínimo de 2 a 3 GB de VRAM para clips cortos.
- GPU recomendadas: cualquier GPU compatible con ONNX Runtime CUDA, como RTX 3060, RTX 4090, A100 o H100; el modelo es pequeño y no requiere aceleradores de gama alta.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más de VRAM.
- Opciones de despliegue: ONNX Runtime (CPU o CUDA), probado con la versión 1.32.0; la librería NeuralCodecs.Onnx 0.5.0 descarga automáticamente el repositorio y el decodificador int8 en el primer uso.
- Latencia y throughput: no disponibles en la información proporcionada.
- Nota: el decodificador asociado está en un repositorio con acceso restringido; es necesario aceptar sus términos en Hugging Face y autenticarse con `hf auth login` antes de usarlo.

## Comparativa con modelos similares

| Modelo | Tipo | Tasa de tokens | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| NeuCodec encoder ONNX (este) | Codificador de audio + FSQ | 50 Hz (1 código / 320 muestras) | Apache 2.0 | ONNX | Hugging Face, acceso abierto |
| neuphonic/neucodec | Códec completo (codificador + decodificador) | 50 Hz | Apache 2.0 | PyTorch | Hugging Face, acceso abierto |
| neuphonic/neucodec-onnx-decoder | Decodificador ONNX (fp32) | no aplica | Apache 2.0 | ONNX | Hugging Face, acceso restringido |
| neuphonic/neucodec-onnx-decoder-int8 | Decodificador ONNX cuantizado a int8 | no aplica | Apache 2.0 | ONNX | Hugging Face, acceso restringido |

No se dispone de datos de rendimiento comparativo con otros códecs neuronales (por ejemplo, EnCodec o DAC) en la información proporcionada.

## Limitaciones y advertencias

- Solo codifica: no incluye el decodificador, que debe obtenerse por separado y cuyo repositorio está restringido y requiere autenticación.
- El extractor de características no forma parte del grafo; es necesario replicar el filterbank estilo Kaldi con normalización por enunciado, lo que añade complejidad de integración.
- Requiere audio mono a 16 kHz con padding a múltiplo de 320 muestras; clips más cortos que `NeuCodecEncoder.MinSamples` lanzan `ArgumentException`.
- La verificación de la exportación se realizó con clips de hasta 11 segundos; no se documenta el comportamiento en audios muy largos.
- No se especifican sesgos, tasas de alucinación ni cobertura idiomática, ya que el modelo no procesa texto.
- Licencia Apache 2.0 para el codificador; los pesos semánticos derivan de facebook/w2v-bert-2.0, con licencia MIT, y deben respetarse ambas condiciones.
- Al ser una exportación ONNX, cualquier cambio en la versión de ONNX Runtime o en el grafo puede alterar la coincidencia de códigos; se recomienda validar contra la referencia de PyTorch en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/NeuralCodecs/neucodec-encoder-ONNX
- Modelo base NeuCodec: https://huggingface.co/neuphonic/neucodec
- Codificador semántico: https://huggingface.co/facebook/w2v-bert-2.0
- Decodificador ONNX fp32: https://huggingface.co/neuphonic/neucodec-onnx-decoder
- Decodificador ONNX int8: https://huggingface.co/neuphonic/neucodec-onnx-decoder-int8
- Librería NeuralCodecs.Onnx: https://github.com/DillionLowry/NeuralCodecs
- Script de exportación: https://github.com/DillionLowry/OnnxTools/tree/main/NeuCodec
