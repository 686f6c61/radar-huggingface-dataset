# VIP4UL4/opus-mt-ca-es-onnx

## Resumen

`opus-mt-ca-es-onnx` es una exportación a ONNX con cuantización dinámica int8 del modelo de traducción automática `Helsinki-NLP/opus-mt-ca-es`, desarrollado originalmente por el grupo de investigación en tecnología del lenguaje de la Universidad de Helsinki dentro del proyecto OPUS-MT. El modelo traduce de catalán a español y está pensado para ejecutarse de forma totalmente offline en dispositivos móviles y ordenadores personales.

Se trata de un transformer seq2seq de arquitectura Marian, con tokenizador SentencePiece y un tamaño de repositorio de aproximadamente 0,1 GB, lo que lo hace especialmente adecuado para aplicaciones ligeras donde no se quiere depender de servicios en la nube. La exportación la ha realizado el usuario VIP4UL4 para el proyecto Nimbus, una aplicación de traducción de letras de canciones.

Su relevancia actual radica en que demuestra el flujo estándar de conversión de modelos OPUS-MT a ONNX cuantizado con Optimum y ONNX Runtime, siguiendo el mismo diseño de ficheros que las conversiones de Xenova, lo que facilita su integración en pipelines de inferencia en el navegador o en dispositivos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer seq2seq Marian (encoder-decoder) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 dinamica (QInt8, per channel) sobre ONNX |
| Idiomas soportados | catalan (ca), espanol (es) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`encoder_model_quantized.onnx`, `decoder_model_merged_quantized.onnx`) |

## Arquitectura y entrenamiento

El modelo subyacente es `Helsinki-NLP/opus-mt-ca-es`, un transformer encoder-decoder de la familia Marian entrenado por el proyecto OPUS-MT sobre corpus paralelos de OPUS. La revisión utilizada para la exportación es `f7f2c138dbff4d4aa6b93190c8a9d84ae7bf0599`. No se dispone de información detallada sobre el número de tokens de entrenamiento ni sobre el uso de técnicas de alineación como RLHF o DPO.

La conversión se realizó con `optimum-cli export onnx --task text2text-generation-with-past` (Optimum con transformers 4.57) y posteriormente se aplicó `onnxruntime.quantization.quantize_dynamic` con QInt8, cuantización por canal e inclusión de subgrafos. El decoder se exporta como `decoder_model_merged_quantized.onnx`, que unifica el primer paso y los pasos siguientes mediante la rama `use_cache_branch`. Según el autor, la decodificación greedy produjo el mismo texto que el modelo original en PyTorch para todas las frases de prueba.

## Capacidades

- Traducción automática de catalán a español, tarea principal del modelo.
- Tokenización mediante SentencePiece (`source.spm`, `target.spm`) con vocabulario compartido (`vocab.json`).
- Inferencia offline en dispositivos móviles y ordenadores personales gracias al formato ONNX cuantizado.
- Compatible con el ecosistema ONNX Runtime y con el diseño de ficheros de las conversiones de Xenova.
- No dispone de soporte de tool calling, agentes, visión ni audio.
- Capacidad multilingüe limitada a los dos idiomas del par (ca → es).

## Casos de uso

- Traducción de letras de canciones en aplicaciones móviles: el modelo se integra en la app Nimbus para traducir letras de catalán a español sin conexión, aprovechando el tamaño reducido del repositorio (0,1 GB) y la inferencia local con ONNX Runtime.
- Traducción de contenido editorial y páginas web: se puede incorporar en un pipeline de procesamiento de texto para traducir artículos o documentación en catalán a español de forma por lotes, con decodificación greedy para resultados deterministas.
- Subtitulado y transcripción de vídeos: al ser un modelo ligeramente cuantizado, puede ejecutarse en tiempo real sobre segmentos de texto generados por un sistema ASR en catalán para obtener subtítulos en español.
- Atención al cliente en catalán: integrado en un chatbot o sistema de soporte, permite mostrar respuestas en español a partir de consultas en catalán sin depender de APIs externas.
- Aplicaciones de escritorio y extensiones de navegador: al exportarse a ONNX, puede cargarse en entornos como Transformers.js o en aplicaciones nativas con ONNX Runtime, ofreciendo traducción local sin enviar datos a servidores.
- Procesamiento de documentos administrativos: útil para traducir formularios, notificaciones o textos institucionales en catalán a español en entornos con requisitos de privacidad que impiden el uso de servicios en la nube.
- Evaluación y prototipado de pipelines de traducción: sirve como referencia ligera para comparar latencia y calidad frente a modelos más grandes en tareas de traducción ca-es.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa aproximadamente 0,1 GB en disco; al ser un modelo Marian de tamaño base cuantizado a int8, la memoria necesaria en ejecución es del orden de unos cientos de MB, aunque no se proporciona una cifra exacta.
- GPU recomendadas: no se especifican; el modelo está pensado para ejecutarse en CPU en dispositivos móviles y ordenadores personales.
- Cabe en GPU consumer: sí, por su tamaño reducido, aunque no hay datos específicos de modelos de GPU probados.
- Opciones de despliegue: ONNX Runtime (incluido en navegador vía Transformers.js), y potencialmente conversiones adicionales a otros runtimes; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| VIP4UL4/opus-mt-ca-es-onnx | no disponible | no disponible | ca, es | Apache-2.0 | ONNX int8 |
| Helsinki-NLP/opus-mt-ca-es | no disponible | no disponible | ca, es | Apache-2.0 | PyTorch (safetensors/bin) |
| Xenova/opus-mt-ca-es (conversión ONNX) | no disponible | no disponible | ca, es | Apache-2.0 | ONNX |

La comparativa se limita a variantes del mismo modelo base: la versión de Helsinki-NLP es el original en PyTorch, mientras que esta ficha y las conversiones de Xenova son exportaciones ONNX. No se dispone de datos de rendimiento para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- El modelo solo traduce de catalán a español; no soporta la dirección inversa ni otros pares de idiomas.
- Al ser una cuantización int8 dinámica, puede haber pérdidas menores de calidad frente al modelo original en PyTorch, aunque el autor indica que la decodificación greedy coincidió en sus pruebas.
- No se han publicado métricas de calidad (BLEU, chrF, etc.) en la información disponible.
- Riesgo de alucinación y errores en textos muy especializados, nombres propios o jerga técnica, como es habitual en modelos de traducción neuronal de tamaño base.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda conservar la atribución al proyecto OPUS-MT y a la Universidad de Helsinki.
- El modelo se creó para un caso de uso concreto (traducción de letras de canciones en Nimbus); su evaluación en otros dominios es limitada.
- No se especifica la longitud máxima de secuencia soportada, lo que puede afectar a la traducción de documentos largos sin segmentación previa.

## Enlaces

- Hugging Face: https://huggingface.co/VIP4UL4/opus-mt-ca-es-onnx
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-ca-es
- Proyecto OPUS-MT: https://github.com/Helsinki-NLP/Opus-MT
- Proyecto Nimbus: https://github.com/VIP4UL4/Nimbus
- Conversiones de Xenova: https://huggingface.co/Xenova
