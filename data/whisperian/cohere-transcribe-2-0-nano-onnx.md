# whisperian/cohere-transcribe-2.0-nano-onnx

## Resumen

Cohere Transcribe 2.0 Nano (ONNX) es una conversión al formato ONNX del modelo CohereLabs/cohere-transcribe-2.0-nano, un sistema de reconocimiento automático del habla (ASR) multilingüe desarrollado originalmente por Cohere Labs. La conversión la mantiene el usuario whisperian y su propósito es permitir la ejecución del modelo en entornos que dependen de ONNX Runtime, especialmente plataformas móviles y dispositivos con recursos limitados. La etiqueta de release `android-v1` sugiere que el objetivo principal es el despliegue en Android.

El modelo resuelve la transcripción de audio multilingüe en 14 idiomas (árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino) y ofrece dos modos de salida, "Clean" y "Verbatim", que comparten los mismos pesos y se seleccionan mediante el prompt de entrada. La conversión aplica cuantización simétrica de 4 bits a las operaciones MatMul del codificador, el inicializador de caché de atención cruzada y el decodificador, con un tamaño de bloque de 32.

La relevancia de esta ficha reside en que se trata de un artefacto de despliegue, no de un modelo entrenado desde cero: su interés está en la cuantización, el empaquetado de pesos y la posibilidad de ejecutar ASR multilingüe en dispositivos de borde. El payload empaquetado ocupa 284.767.339 bytes y el restaurado 481.566.885 bytes, lo que da una idea del ahorro que introduce la compresión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer codificador-decodificador (encoder-decoder) con atención cruzada; tres grafos ONNX (encoder, cache_init, decoder) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits simétrico en MatMul (encoder, cache_init, decoder), block size 32, accuracy_level=4; resto de operadores en coma flotante |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos empaquetados; frontend.f32 para extracción de características; tokenizer.json |
| Tamaño del payload | 284.767.339 bytes empaquetado; 481.566.885 bytes restaurado |
| Audio de entrada | mono, 16 kHz |
| Batch size | 1 (fijo en los grafos) |
| Operador requerido | com.microsoft::MatMulNBits (ONNX Runtime) |
| Salida | texto (sin marcas de tiempo ni alineación) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base más allá de lo que se deduce de la conversión: los tres grafos (encoder, cache_init y decoder) y la presencia de un inicializador de caché de atención cruzada indican una arquitectura transformer de tipo codificador-decodificador con atención cruzada y decodificación autorregresiva con caché. La conversión aplica cuantización simétrica de 4 bits exclusivamente a las operaciones MatMul del codificador, del inicializador de caché y del decodificador, lo que permite a ONNX Runtime cuantizar las activaciones internamente a INT8 para esas operaciones. El resto de operadores y las interfaces del grafo conservan tipos en coma flotante.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO en el modelo base. La model card de la conversión tampoco documenta innovaciones de decodificación más allá del bucle de decodificación voraz (greedy) descrito para la inferencia. La conversión omite las cabezas de marcas de tiempo y alineación, por lo que el modelo solo produce texto. Los modos "Clean" y "Verbatim" se seleccionan mediante el prompt de entrada y comparten pesos.

## Capacidades

- Transcripción automática del habla multilingüe en 14 idiomas.
- Dos modos de salida: "Clean" (texto limpio) y "Verbatim" (transcripción literal), seleccionables por prompt.
- Procesamiento de audio mono a 16 kHz con extracción de características previa mediante las tablas de frontend.f32.
- Decodificación voraz autorregresiva con caché de atención cruzada.
- Generación de texto sin marcas de tiempo ni alineación (cabezas omitidas en la conversión).
- No incluye soporte documentado de tool calling, function calling ni razonamiento multi-paso.
- No incluye capacidades de visión ni audio más allá de la transcripción.
- Ejecución en ONNX Runtime con el operador com.microsoft::MatMulNBits.

## Casos de uso

- Transcripción en dispositivos Android: el release `android-v1` y el tamaño compacto del payload (284 MB empaquetado) permiten integrar ASR multilingüe en aplicaciones móviles sin depender de la nube, usando ONNX Runtime Mobile.
- Subtitulado offline de contenido audiovisual: el modelo transcribe audio mono a 16 kHz en 14 idiomas, adecuado para generar subtítulos en lotes sin conexión, aunque sin marcas de tiempo.
- Dictado por voz en aplicaciones de productividad: con batch size 1 y decodificación voraz, encaja en flujos de dictado en tiempo casi real en dispositivos de gama media.
- Transcripción de reuniones y notas de voz: el modo "Clean" produce texto legible para actas, mientras que "Verbatim" conserva muletillas y repeticiones para análisis lingüístico.
- Procesamiento de audio en el borde para privacidad: al ejecutarse localmente con ONNX Runtime, los datos de audio no salen del dispositivo, lo que resulta útil en entornos sanitarios o legales.
- Investigación en ASR multilingüe de bajo consumo: la cuantización de 4 bits en MatMul permite estudiar el impacto de la compresión en la calidad de transcripción comparando con el modelo base en coma flotante.
- Integración en pipelines de accesibilidad: transcripción de audio a texto para personas con discapacidad auditiva en aplicaciones de escritorio o móviles con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card advierte que la cuantización puede cambiar los resultados de transcripción, pero no aporta métricas comparativas (WER, CER) frente al modelo base ni frente a alternativas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el payload restaurado ocupa 481.566.885 bytes (unos 0,48 GB), por lo que la huella de pesos es inferior a 1 GB y la memoria total dependerá del runtime y de las activaciones.
- GPU recomendadas: no disponibles; el formato ONNX con MatMulNBits está orientado a CPU y aceleradores de borde (NNAPI en Android) más que a GPU de datacenter.
- Compatibilidad con GPU de consumo: probable en términos de memoria por el tamaño reducido, pero no documentada.
- Opciones de despliegue: ONNX Runtime (con el operador com.microsoft::MatMulNBits); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: no disponibles.
- Requisitos de entorno: Python 3.11 o superior para el script de restauración (`unpack.py`), que verifica los checksums SHA-256.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Cohere Transcribe 2.0 Nano (ONNX) | no disponible | no disponible | 14 | Apache 2.0 | ONNX cuantizado 4 bits |
| CohereLabs/cohere-transcribe-2.0-nano | no disponible | no disponible | 14 | Apache 2.0 (segun modelo base) | safetensors (probable, no confirmado) |
| Whisper (variantes) | no disponible en la informacion | no disponible | no disponible | no disponible | no disponible |

La informacion disponible solo permite comparar la conversión con su modelo base. No se dispone de datos de benchmarks, parametros ni contexto de alternativas como Whisper en la informacion proporcionada, por lo que la comparativa cuantitativa no está disponible.

## Limitaciones y advertencias

- La cuantización de 4 bits puede alterar los resultados de transcripción respecto al modelo base; no se documenta la magnitud de la degradación.
- Se omiten las cabezas de marcas de tiempo y alineación: el modelo solo produce texto, no permite sincronizar subtítulos con precisión temporal.
- Batch size fijo de 1 en los grafos, lo que limita el throughput en procesamiento por lotes.
- Requiere el operador com.microsoft::MatMulNBits de ONNX Runtime; no funciona en runtimes que no lo implementen.
- Entrada de audio restringida a mono y 16 kHz; requiere preprocesamiento y extracción de características según FORMAT.md.
- No se documentan sesgos conocidos ni tasas de alucinación en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero debe respetarse la atribución indicada en NOTICE.md y las modificaciones documentadas.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.
- El campo `inference: false` en la model card sugiere que no está listo para inferencia directa a través del pipeline de Hugging Face sin restaurar y configurar los grafos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/whisperian/cohere-transcribe-2.0-nano-onnx
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Revisión del modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano/tree/1ea4724e9732ff393f54a14063c70fe1641fd6a6
- Pull request de exportación en Transformers: https://github.com/huggingface/transformers/pull/51833
- Documentación de formato (FORMAT.md): https://huggingface.co/whisperian/cohere-transcribe-2.0-nano-onnx/blob/main/FORMAT.md
- Interfaces de los grafos (model_io.json): https://huggingface.co/whisperian/cohere-transcribe-2.0-nano-onnx/blob/main/model_io.json
- Licencia: https://huggingface.co/whisperian/cohere-transcribe-2.0-nano-onnx/blob/main/LICENSE
- Atribución y modificaciones: https://huggingface.co/whisperian/cohere-transcribe-2.0-nano-onnx/blob/main/NOTICE.md
