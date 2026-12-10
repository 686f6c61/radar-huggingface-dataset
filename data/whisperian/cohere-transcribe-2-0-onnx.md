# whisperian/cohere-transcribe-2.0-onnx

## Resumen

Cohere Transcribe 2.0 ONNX es una conversión al formato ONNX del modelo de reconocimiento automático del habla CohereLabs/cohere-transcribe-2.0, desarrollado originalmente por Cohere Labs. La conversión la mantiene el usuario whisperian y su objetivo es ofrecer una alternativa de inferencia en CPU mediante ONNX Runtime, con optimizaciones básicas de velocidad y memoria y, según el autor, sin pérdida de precisión detectada. El paquete completo ocupa 2,3 GB de descarga y 3,46 GB una vez descomprimido.

El modelo resuelve la transcripción de audio mono a 16 kHz en catorce idiomas (árabe, chino, neerlandés, inglés, francés, alemán, griego, italiano, japonés, coreano, polaco, portugués, español y vietnamita), con detección automática de idioma y dos modos de salida: verbatim, que transcribe el habla tal cual se pronuncia, y clean, que elimina las disfluencias del discurso. La arquitectura subyacente es de tipo encoder-decoder con atención, con un encoder que produce representaciones de dimensión 1280 y un decoder autorregresivo con vocabulario de 16384 tokens.

La relevancia de esta ficha radica en que permite ejecutar un sistema ASR multilingüe sin GPU, algo poco habitual en modelos de esta categoría, y en que expone la estructura interna de los grafos ONNX (encoder, inicializador de caché y decoder) para facilitar la integración en otros runtimes. El repo tiene 125 descargas y 2 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer con atención (encoder de salida 1280 dimensiones, decoder autorregresivo con 8 capas) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa audio por fragmentos; T frames de entrada y S posiciones de salida del encoder) |
| Tipos de cuantizacion | Pesos MatMul de 8 bits en encoder e inicializador de caché; decoder en FP32; requiere el operador `com.microsoft::MatMulNBits` de ONNX Runtime |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (grafos `encoder/model.onnx`, `cache_init/model.onnx`, `decoder/model.onnx` con ficheros `model.onnx.data`) |

## Arquitectura y entrenamiento

El modelo original es un sistema de reconocimiento automático del habla de tipo encoder-decoder con atención. La conversión ONNX divide el modelo en tres grafos: un encoder que recibe `input_features` en float32 con forma `[1, T, 128]` y una máscara de atención booleana, y devuelve `last_hidden_state` en float32 `[1, S, 1280]`; un inicializador de caché que, a partir de las salidas del encoder, genera las claves y valores de atención cruzada para cada una de las 8 capas del decoder; y un decoder que recibe `decoder_input_ids` en int64 `[1, 1]`, la máscara del encoder y ambas cachés de atención, y devuelve logits float32 `[1, 1, 16384]` junto con las claves y valores de autoatención actualizados.

Las cachés de atención cruzada son float32 `[1, 8, S, 128]` y las de autoatención float32 `[1, 4, P, 128]`, comenzando con P = 0 y creciendo un token por paso. El decoder se ejecuta token a token reutilizando la caché de atención cruzada y arrastrando la caché de autoatención actualizada. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada. La conversión aplica cuantización de 8 bits únicamente a los pesos MatMul del encoder y del inicializador de caché, manteniendo el decoder en FP32.

## Capacidades

- Transcripción de voz a texto en catorce idiomas con detección automática de idioma mediante `--language auto`.
- Modo verbatim: transcribe el habla tal como se pronuncia, incluyendo disfluencias.
- Modo clean: elimina las disfluencias del discurso para obtener una transcripción más limpia.
- Procesamiento de grabaciones largas dividiéndolas en fragmentos manejables.
- Inferencia en CPU mediante ONNX Runtime, sin necesidad de GPU.
- Integración en otros runtimes a través de los grafos ONNX documentados y del operador `MatMulNBits`.
- No soporta marcas de tiempo por palabra (word timestamps) en esta versión.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso, al tratarse de un modelo ASR.

## Casos de uso

- Transcripción de reuniones y actas: el modelo puede procesar grabaciones largas dividiéndolas en fragmentos y generar actas limpias en modo clean, eliminando muletillas y repeticiones para facilitar la lectura.
- Subtitulado multilingüe de vídeo: con detección automática de idioma y catorce idiomas soportados, permite generar subtítulos en el idioma original de forma desatendida en servidores sin GPU.
- Atención al cliente y análisis de llamadas: la transcripción verbatim permite conservar el habla literal para auditoría de calidad, mientras que el modo clean sirve para resúmenes y análisis de sentimiento posterior.
- Procesamiento por lotes en entornos sin GPU: al ejecutarse en CPU con ONNX Runtime, encaja en pipelines de transcripción masiva en servidores estándar o entornos contenerizados sin aceleradores.
- Investigación lingüística y creación de corpus: la salida verbatim y la cobertura de lenguas como griego, polaco o vietnamita permiten construir corpus anotados para estudios comparativos.
- Integración en aplicaciones de escritorio o edge: el tamaño descomprimido de 3,46 GB y la inferencia en CPU permiten desplegar transcripción local en equipos de sobremesa sin depender de servicios en la nube.
- Accesibilidad: generación de transcripciones para personas con discapacidad auditiva en aplicaciones de vídeo o podcast, con soporte de varios idiomas europeos y asiáticos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica para inferencia en CPU; el paquete descomprimido ocupa 3,46 GB en disco y el modelo se ejecuta con ONNX Runtime en CPU.
- GPU recomendadas: no se documentan; el pipeline oficial está diseñado para CPU con ONNX Runtime.
- ¿Cabe en GPU consumer? No se proporcionan datos de despliegue en GPU para esta conversión; el decoder en FP32 y el requisito del operador `MatMulNBits` condicionan la portabilidad a otros runtimes.
- Opciones de despliegue: ONNX Runtime (CPU) mediante `transcribe.py`; integración manual en otros runtimes que soporten `com.microsoft::MatMulNBits`.
- Latencia y throughput: no disponibles; el autor indica optimizaciones básicas de velocidad y memoria sin pérdida de precisión detectada, pero no publica cifras.
- Requisitos de software: Python 3.11 o superior, audio mono a 16 kHz, y ejecución de `unpack.py` una vez para restaurar los pesos comprimidos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| whisperian/cohere-transcribe-2.0-onnx | no disponible | fragmentos de audio, T frames de entrada | 14 | Apache 2.0 | ONNX |
| CohereLabs/cohere-transcribe-2.0 (original) | no disponible | no disponible | 14 | Apache 2.0 | safetensors (presumiblemente) |
| Whisper (variantes de OpenAI) | no disponible en la informacion | no disponible | multilingue | MIT | varios |

La comparación con Whisper u otros sistemas ASR no puede cuantificarse porque no se han proporcionado datos de benchmarks ni especificaciones del modelo original más allá de su existencia como modelo base. La ventaja diferencial de esta conversión frente al original es la ejecución en CPU sin GPU; la desventaja es la ausencia de marcas de tiempo por palabra y la dependencia del operador `MatMulNBits` de ONNX Runtime.

## Limitaciones y advertencias

- No soporta marcas de tiempo por palabra en esta versión, lo que limita su uso en subtitulado sincronizado.
- Requiere audio mono a 16 kHz; otras frecuencias o canales múltiples necesitan preprocesado previo.
- La cuantización de 8 bits se aplica solo a los pesos MatMul del encoder y del inicializador de caché; el decoder permanece en FP32, lo que condiciona el consumo de memoria.
- Dependencia del operador `com.microsoft::MatMulNBits` de ONNX Runtime, lo que puede impedir la ejecución en runtimes que no lo implementen.
- Es necesario ejecutar `unpack.py` antes del primer uso y mantener cada `model.onnx.data` junto a su grafo `model.onnx`.
- No se documentan sesgos conocidos, tasas de alucinación ni limitaciones específicas por idioma en la información proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero debe conservarse la atribución indicada en NOTICE.md y respetarse la autoría original de Cohere Labs.
- El repo tiene un volumen de descargas bajo (125) y pocos likes (2), por lo que la validación comunitaria es limitada.
- Al ser una conversión de terceros, no cuenta con el respaldo oficial de Cohere Labs para soporte o actualizaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/whisperian/cohere-transcribe-2.0-onnx
- Modelo base original: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Fichero de licencia: https://huggingface.co/whisperian/cohere-transcribe-2.0-onnx/blob/main/LICENSE
- Atribución y detalles de conversión: https://huggingface.co/whisperian/cohere-transcribe-2.0-onnx/blob/main/NOTICE.md
- Script de desempaquetado: https://huggingface.co/whisperian/cohere-transcribe-2.0-onnx/blob/main/unpack.py
- Script de transcripción: https://huggingface.co/whisperian/cohere-transcribe-2.0-onnx/blob/main/transcribe.py
