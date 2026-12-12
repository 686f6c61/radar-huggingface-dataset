# smkrv/rubert-base-collection3-ner-int8-coreml

## Resumen

rubert-base-collection3-ner-int8-coreml es un modelo de reconocimiento de entidades nombradas (NER) para ruso, distribuido como un bundle Core ML precompilado de 8 bits para inferencia en dispositivo en Apple Silicon (iOS y macOS). Lo publica el desarrollador smkrv (Sergey Makarov) y deriva de la cadena ai-forever/ruBert-base, afinado por viktor-shcherb sobre el corpus Sberbank Collection3 para las etiquetas PER, ORG y LOC.

El modelo resuelve un problema concreto: ejecutar NER en ruso de forma local y privada, sin enviar texto a servidores externos. Se usa en la aplicacion Letopis para la redaccion local de informacion personal identificable (PII) en transcripciones de llamadas y reuniones en ruso. Al estar ya compilado como `.mlmodelc` (MLProgram `ios17`) con forma fija `(1, 256)`, las apps de iOS lo cargan directamente con `MLModel(contentsOf:configuration:)` sin duplicar el modelo en la cache `compiled/` del dispositivo.

La relevancia actual esta en el empaquetado: combina cuantizacion int8 por canal en las 73 capas lineales, paletizacion k-means de 8 bits en la tabla de embeddings WordPiece `[120138, 768]` y una compilacion previa que reduce el peso en disco a unos 172 MiB, frente a los aproximadamente 680 MiB de la version fp16. La paridad medida frente a fp16 es del 99,92 % de coincidencia en el argmax por token y del 98,72 % de coincidencia exacta de spans BIO por frase.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT base (ruBert-base), encoder bidireccional para token classification |
| Parametros totales | no disponible (deriva de ruBert-base, tamano base) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 256 tokens (forma fija `(1, 256)`) |
| Tipos de cuantizacion | int8 `linear_symmetric` por canal en 73 capas lineales; paletizacion k-means de 8 bits en la tabla de embeddings |
| Idiomas soportados | ruso (ru) |
| Licencia | Apache-2.0 |
| Formato de pesos | Core ML precompilado `.mlmodelc` (MLProgram `ios17`); `weight.bin` de 170,16 MiB; bundle de 170,35 MiB |
| Vocabulario | 120138 tokens WordPiece (`do_lower_case = true`, acentos eliminados segun BasicTokenizer de BERT) |
| Etiquetas de salida | O, B-PER, I-PER, B-ORG, I-ORG, B-LOC, I-LOC (7 clases) |
| Entradas / salidas | `input_ids` y `attention_mask` (int32) / `logits` `(1, 256, 7)` |

## Arquitectura y entrenamiento

La arquitectura es un encoder transformer BERT base (ruBert-base de ai-forever) con cabeza de clasificacion de tokens, afinado sobre el corpus Sberbank Collection3 para las categorias PER, ORG y LOC. El autor del fine-tune reporta un F1 de test de 0,948 en Collection3. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento ni sobre la composicion del dataset mas alla de la referencia a Collection3.

La innovacion tecnica de esta publicacion no esta en el entrenamiento sino en la compresion y el empaquetado para Apple Silicon. Las 73 capas lineales usan cuantizacion int8 simetrica lineal por canal mediante `constexpr_affine_dequantize`, mientras que la tabla de embeddings WordPiece se comprime con paletizacion k-means de 8 bits mediante `constexpr_lut_to_dense`. El bundle se entrega ya compilado, lo que evita la duplicacion de espacio en la cache de compilacion del dispositivo. La paridad frente a fp16 se midio en CPU y Neural Engine sobre 78 frases rusas (14 fixtures de tokenizacion, 32 frases con mayusculas y puntuacion y 32 frases estilo ASR en minusculas y sin puntuacion), con 1.256 tokens WordPiece no de relleno.

## Capacidades

- Reconocimiento de entidades nombradas en ruso con tres categorias: persona (PER), organizacion (ORG) y localizacion (LOC).
- Etiquetado BIO a nivel de token, con salida de logits `(1, 256, 7)` que permite reconstruir spans de entidad.
- Procesamiento de texto con mayusculas y puntuacion, y tambien de texto estilo ASR en minusculas y sin puntuacion.
- Tokenizacion WordPiece con `do_lower_case = true` y eliminacion de acentos segun el BasicTokenizer de BERT.
- Inferencia local en dispositivo (CPU y Neural Engine) en iOS y macOS mediante Core ML.
- Redaccion de PII en transcripciones: el caso de uso documentado en la app Letopis.
- No soporta tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Redaccion de PII en transcripciones de llamadas y reuniones: el modelo detecta nombres de persona, organizaciones y localizaciones en el texto ASR en ruso para enmascararlos antes de almacenar o compartir la transcripcion. Es el uso documentado por el autor en Letopis.
- Cumplimiento de privacidad en apps moviles: al ejecutarse en el dispositivo con Core ML, el texto no sale del terminal, lo que facilita el cumplimiento de requisitos de proteccion de datos en aplicaciones de notas, dictado o grabacion.
- Anonimizacion previa a analitica: integrado en un pipeline local que procesa lotes de transcripciones y sustituye entidades por marcadores antes de enviar datos agregados a un backend.
- Extraccion de entidades en buscadores locales de documentos rusos: indexacion de contratos, correos o actas en una app macOS que resalta personas, empresas y lugares sin conexion.
- Etiquetado asistido de corpus rusos: preanotacion de conjuntos de datos NER para revision humana, aprovechando la velocidad de inferencia (6,26 ms de latencia media en CPU y Neural Engine).
- Filtrado y enrutado de conversaciones: deteccion de organizaciones o localizaciones mencionadas en un chat para clasificar o derivar la conversacion a un departamento concreto, todo de forma local.
- Prototipado rapido en iOS: al cargarse directamente el `.mlmodelc` con `MLModel(contentsOf:configuration:)`, sirve para validar funcionalidades NER en una app sin montar infraestructura de servidor.

## Benchmarks y rendimiento

Los unicos datos publicados son las metricas de paridad y latencia frente a la version fp16, medidas en CPU y Neural Engine sobre 78 frases rusas y 1.256 tokens no de relleno:

| Metrica | Resultado |
|---|---|
| Coincidencia de argmax por token vs fp16 | 99,92 % (1.255 / 1.256 tokens) |
| Coincidencia exacta de spans BIO por frase vs fp16 | 98,72 % (77 / 78 frases) |
| Latencia media (`CPU_AND_NE`) | 6,26 ms (fp16: 6,93 ms) |
| F1 de test del fine-tune en Collection3 (reportado por el autor del fine-tune) | 0,948 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; no aplican a un modelo NER.

## Requisitos de hardware

- Inferencia exclusivamente en Apple Silicon (iOS y macOS) mediante Core ML; no hay pesos en safetensors ni GGUF para otros entornos.
- Tamano en disco del bundle: 170,35 MiB (`weight.bin` de 170,16 MiB); aproximadamente 172 MiB en total en el dispositivo, frente a unos 680 MiB en fp16.
- Aprovecha CPU y Neural Engine (`CPU_AND_NE`); no requiere GPU dedicada.
- Cabe en cualquier dispositivo Apple compatible con MLProgram `ios17`, incluidos iPhone y iPad recientes y Macs con Apple Silicon.
- Despliegue mediante `MLModel(contentsOf:configuration:)` en apps iOS/macOS; no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia media medida de 6,26 ms por inferencia de 256 tokens en CPU y Neural Engine; el throughput no se ha publicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Entorno |
|---|---|---|---|---|---|
| smkrv/rubert-base-collection3-ner-int8-coreml | no disponible (BERT base) | 256 tokens | Core ML int8 precompilado | Apache-2.0 | Apple Silicon (iOS/macOS) |
| smkrv/rubert-base-collection3-ner-coreml | no disponible (BERT base) | 256 tokens | Core ML fp16 | Apache-2.0 | Apple Silicon (iOS/macOS) |
| viktor-shcherb/sberbank-rubert-base-collection3 | no disponible (BERT base) | no disponible | safetensors/PyTorch | Apache-2.0 | Servidor (PyTorch) |
| ai-forever/ruBert-base | no disponible (BERT base) | no disponible | safetensors/PyTorch | Apache-2.0 | Servidor (PyTorch) |

La comparativa se limita a la propia cadena de derivacion del modelo, ya que no se dispone de datos de otros modelos NER rusos en la informacion proporcionada. La diferencia principal entre las variantes es el formato y el entorno de ejecucion: la version int8 Core ML prioriza tamano reducido e inferencia local en Apple, mientras que las versiones PyTorch requieren infraestructura de servidor.

## Limitaciones y advertencias

- Solo soporta ruso; no se ha entrenado ni evaluado para otros idiomas.
- Ventana de contexto fija de 256 tokens: los textos mas largos deben dividirse en fragmentos, con el riesgo de partir entidades en los limites.
- Solo detecta tres categorias (PER, ORG, LOC); no cubre fechas, cantidades, cargos ni otras entidades habituales en NER.
- Riesgo de alucinacion y de falsos positivos o negativos inherente a un modelo NER afinado; la paridad del 98,72 % a nivel de frase implica que una de cada 78 frases puede diferir de fp16 en los spans.
- La cuantizacion int8 y la paletizacion introducen una degradacion minima pero no nula frente a fp16.
- Dependencia exclusiva del ecosistema Apple: no es desplegable en Linux, Android ni servidores sin reconversion.
- El modelo tiene 0 descargas y 0 likes en Hugging Face, por lo que carece de validacion independiente de la comunidad.
- Aunque la licencia es Apache-2.0 y permite uso comercial, conviene verificar las condiciones de la cadena de modelos base y del corpus Collection3 antes de un despliegue en produccion.
- No se han publicado evaluaciones de sesgos; al ser un modelo NER en ruso puede reflejar sesgos presentes en los datos de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/smkrv/rubert-base-collection3-ner-int8-coreml
- Modelo base: https://huggingface.co/ai-forever/ruBert-base
- Fine-tune de origen: https://huggingface.co/viktor-shcherb/sberbank-rubert-base-collection3
- Conversion fp16 Core ML: https://huggingface.co/smkrv/rubert-base-collection3-ner-coreml
- Aplicacion Letopis: https://letopisapp.com/
