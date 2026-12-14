# VIP4UL4/opus-mt-es-ca-onnx

## Resumen

`VIP4UL4/opus-mt-es-ca-onnx` es una exportación a ONNX con cuantización dinámica a int8 del modelo de traducción automática `Helsinki-NLP/opus-mt-es-ca`, desarrollado originalmente por el grupo de investigación en tecnología del lenguaje de la Universidad de Helsinki dentro del proyecto OPUS-MT. La conversión la ha realizado el usuario VIP4UL4 para su uso offline en dispositivos móviles y ordenadores, en concreto para la traducción de letras de canciones en la aplicación Nimbus.

Se trata de un modelo encoder-decoder basado en la arquitectura Marian (transformer seq2seq) especializado en traducción directa de español a catalán. El paquete incluye el encoder y un decoder fusionado con soporte de caché (`use_cache_branch`), junto con los tokenizadores SentencePiece (`source.spm`, `target.spm`) y los ficheros de configuración necesarios para ejecutar la inferencia sin dependencias de PyTorch.

Su relevancia radica en que ofrece una alternativa ligera (el repositorio ocupa aproximadamente 0,1 GB) y ejecutable con ONNX Runtime para entornos sin GPU o con recursos limitados, manteniendo la calidad del modelo original bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder seq2seq) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (cuantizacion dinamica QInt8, per channel, con sub-grafos) |
| Idiomas soportados | es (espanol), ca (catalan) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`encoder_model_quantized.onnx`, `decoder_model_merged_quantized.onnx`) |

## Arquitectura y entrenamiento

El modelo original sigue la arquitectura Marian, un transformer seq2seq con encoder y decoder, entrenado por el proyecto OPUS-MT de la Universidad de Helsinki sobre corpus paralelos de OPUS. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de ajuste como RLHF o DPO, por lo que esos datos deben considerarse no disponibles en esta ficha.

La versión aquí descrita se ha generado con `optimum-cli export onnx --task text2text-generation-with-past` (Optimum, transformers 4.57) y posteriormente se ha cuantizado con `onnxruntime.quantization.quantize_dynamic` en modo QInt8 por canal e incluyendo sub-grafos. El decoder se ha fusionado en un único grafo (`decoder_model_merged_quantized.onnx`) que cubre tanto el primer paso como los pasos siguientes mediante la rama `use_cache_branch`. Según la model card, la decodificación greedy produjo el mismo texto que el modelo original en PyTorch en todas las frases de prueba.

## Capacidades

- Traducción automática directa de español a catalán.
- Generación de texto secuencial con decoder autorregresivo y caché de atención.
- Ejecución offline en dispositivos sin GPU mediante ONNX Runtime.
- Tokenización integrada con SentencePiece para origen y destino.
- No soporta tool calling, function calling ni modo agente.
- No dispone de capacidades de visión, audio ni razonamiento multi-paso.
- Soporte multilingüe limitado exclusivamente al par es-ca.

## Casos de uso

- Traducción de letras de canciones en aplicaciones móviles: el modelo se ha creado específicamente para la app Nimbus, donde traduce letras del español al catalán de forma local sin conexión, aprovechando su tamaño reducido (0,1 GB) y su ejecución con ONNX Runtime.
- Traducción de contenido editorial y subtítulos en catalán: adecuado para procesar textos cortos y medios en pipelines batch donde no se requiere GPU, gracias a la cuantización int8 que reduce el consumo de memoria.
- Localización de interfaces y documentación de producto: permite traducir cadenas de texto de aplicaciones del español al catalán en tiempo de compilación o de ejecución en entornos de escritorio y móvil.
- Integración en aplicaciones de escritorio offline: al no depender de servicios en la nube, encaja en herramientas que deben funcionar sin conexión y con requisitos de privacidad estrictos.
- Procesamiento por lotes de corpus paralelos: útil para generar borradores de traducción en proyectos de anotación o evaluación de sistemas de traducción automática.
- Servicio de traducción ligero en el edge: puede desplegarse en dispositivos con recursos limitados (Raspberry Pi, móviles) usando ONNX Runtime, con latencia baja para frases cortas.
- Traducción de mensajes en chats o foros catalanoparlantes: el modelo puede integrarse en un backend para traducir mensajes de usuario en tiempo real, siempre que las frases no superen la longitud de contexto soportada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con el repositorio de 0,1 GB en int8, la inferencia cabe holgadamente en CPU y en GPUs de gama baja.
- GPU recomendadas: no se especifican; al ser un modelo ONNX int8 de pequeño tamaño, funciona en CPU y en cualquier GPU compatible con ONNX Runtime (CUDA o DirectML).
- Cabe en consumer GPU: sí, en cualquier GPU consumer e incluso en CPU y dispositivos móviles.
- Opciones de despliegue: ONNX Runtime (Python, C++, JS/Web, móvil); no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput estimados: no disponibles; la model card solo indica que la decodificación greedy coincide con el modelo original en PyTorch.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| VIP4UL4/opus-mt-es-ca-onnx | no disponible | no disponible | es-ca | Apache-2.0 | ONNX int8 |
| Helsinki-NLP/opus-mt-es-ca (original) | no disponible | no disponible | es-ca | Apache-2.0 | PyTorch/safetensors |
| Xenova/opus-mt-es-ca (conversión ONNX) | no disponible | no disponible | es-ca | Apache-2.0 | ONNX |

La diferencia principal frente al modelo original es el formato y la cuantización: esta versión está pensada para inferencia offline con ONNX Runtime, mientras que el original requiere PyTorch o transformers. Frente a las conversiones de Xenova, el layout de ficheros es equivalente, pero aquí se aplica cuantización dinámica int8 adicional.

## Limitaciones y advertencias

- Solo traduce en la dirección español a catalán; no cubre la dirección inversa.
- Al estar cuantizado a int8, puede haber pérdidas de calidad en frases largas o ambiguas, aunque la model card afirma paridad con el original en las pruebas realizadas.
- No se han publicado métricas de calidad (BLEU, chrF, COMET) en la información disponible.
- Riesgo de alucinación y errores en terminología especializada, nombres propios o expresiones coloquiales.
- La longitud máxima de contexto no está documentada; frases muy largas pueden truncarse o degradar la traducción.
- Licencia Apache-2.0: permite uso comercial, pero conviene conservar los avisos de atribución al proyecto OPUS-MT y a la Universidad de Helsinki.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VIP4UL4/opus-mt-es-ca-onnx
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-es-ca
- Proyecto OPUS-MT: https://github.com/Helsinki-NLP/Opus-MT
- Aplicación Nimbus: https://github.com/VIP4UL4/Nimbus
- Conversiones de referencia de Xenova: https://huggingface.co/Xenova
