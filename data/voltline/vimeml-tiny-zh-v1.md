# Voltline/vimeml-tiny-zh-v1

## Resumen

VimeML Tiny Chinese GPT v1 es un modelo de lenguaje decoder-only de 20.036.736 parámetros, desarrollado por Voltline para una tarea muy concreta: el reranking contextual de candidatos en un método de entrada (IME) de pinyin para chino simplificado, además de la predicción de frases cortas. No es un modelo conversacional ni una integración de `AutoModel` de Transformers, sino una implementación propia en PyTorch pensada para ejecutarse localmente en iOS mediante paquetes Core ML. La versión publicada corresponde al paso 844.730 del entrenamiento y se distribuye como bundle de inferencia FP32 junto con varias variantes Core ML cuantizadas a INT8.

El modelo emplea una arquitectura transformer pre-norm con RMSNorm, SwiGLU, capas lineales sin sesgo, posiciones absolutas aprendidas y atención causal. Con 128 tokens de contexto, anchura 384, 9 capas y 6 cabezas de dimensión 64, está dimensionado para latencia baja en dispositivo, no para razonamiento general. La relevancia actual reside en su enfoque de despliegue: paquetes Core ML con KV-cache troceado y por lotes que permiten puntuar candidatos de pinyin y frases en el teclado de iOS sin salir del dispositivo.

El repositorio ocupa 0,1 GB e incluye pesos, tokenizador SentencePiece de 12.288 piezas, código fuente congelado y scripts de verificación. La licencia es GPL-3.0, lo que condiciona su uso comercial. No se han publicado resultados de benchmarks estándar en la información disponible; las métricas que menciona la model card son de alineación y rendimiento en dispositivo, no de calidad lingüística general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only pre-norm con RMSNorm y SwiGLU, capas lineales sin sesgo, posiciones absolutas aprendidas, atención causal |
| Parametros totales | 20.036.736 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens |
| Tipos de cuantizacion | FP32 (bundle de inferencia); INT8 block32 con cómputo FP32 en Core ML |
| Idiomas soportados | Chino simplificado (zh) |
| Licencia | GPL-3.0 |
| Formato de pesos | PyTorch `state_dict` (FP32, `torch.load` con `weights_only=True`); Core ML `.mlpackage` (INT8 block32) |

Especificaciones adicionales: vocabulario de 12.288 piezas (SentencePiece Unigram), anchura 384, 9 capas, 6 cabezas de dimensión 64, anchura SwiGLU 960, dropout 0, epsilon de RMSNorm 1e-5, embedding de entrada y cabeza LM con pesos compartidos. IDs especiales: PAD/UNK/BOS/EOS = 0/1/2/3; IDs 4-6 reservados para marcadores `<CTX>`, `<READ>`, `<OUT>` (no entrenados); ID 7 es salto de línea. Un token de 12K cubre de media 1,40 caracteres chinos.

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only compacto con pre-norm RMSNorm y SwiGLU, sin sesgos en las capas lineales, posiciones absolutas aprendidas y atención causal. El modelo tiene 20.036.736 parámetros, 9 capas, anchura 384 y 6 cabezas de atención de dimensión 64. El tokenizador es SentencePiece Unigram con 12.288 piezas, normalización de identidad, preservación de espacios, fallback a bytes y `add_dummy_prefix=false`.

La información disponible no detalla el número de tokens de entrenamiento, la composición exacta del corpus ni si hubo RLHF o DPO. La model card indica que el tokenizador se entrenó sobre una muestra de un corpus limpio y que el checkpoint original con optimizador no se distribuye; los pesos de inferencia son idénticos a los tensores del modelo del checkpoint, con la cabeza LM atada almacenada una sola vez. La innovación técnica destacable no está en el modelo en sí, sino en el empaquetado Core ML: variantes con KV-cache troceado (`kvchunk`), por lotes (`kvbatch`, `kvbatch-v2`), de secuencia (`kvsequence`) y multifunción (`kvbatch-v3`, `kvbatch-v4`) que comparten una copia de pesos y exponen funciones `logits`, `scored`, `score` y `prefix` para beam search de pinyin y puntuación de frases.

## Capacidades

- Generación de texto a nivel de frase corta en chino simplificado, con decodificación de predicción de frases incluida en `infer.py`.
- Reranking contextual de candidatos de pinyin: puntúa cadenas candidatas dadas un contexto previo.
- Puntuación de continuaciones conocidas mediante la variante `kvsequence`, que devuelve la log-probabilidad de un token en cada posición nueva.
- Beam search de pinyin sobre lotes de candidatos con las variantes `kvbatch` y `kvbatch-v2` (prefill y decode multi-token en un solo paquete).
- Multifunción con prefijo compartido en `kvbatch-v4`: las funciones `logits`, `scored`, `score` y `prefix` operan sobre una única copia de pesos.
- Inferencia local en iOS mediante Core ML, con paquetes INT8 block32 y cómputo FP32.
- No soporta tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.
- No es un modelo de instrucciones ni de chat; no se integra como `AutoModel` de Transformers ni requiere `trust_remote_code`.

## Casos de uso

- Reranking de candidatos en un teclado de pinyin en iOS: el modelo recibe el contexto previo y una lista de candidatos, y devuelve una puntuación que reordena las opciones; encaja porque el contexto de 128 tokens cubre la frase en curso y el paquete Core ML se ejecuta dentro de la extensión de teclado.
- Predicción de la siguiente frase corta: dado un contexto como "我们明天一起去", el decodificador de `infer.py` genera continuaciones probables para ofrecerlas como sugerencia de escritura rápida.
- Puntuación de continuaciones en lote para autocompletado: con `kvsequence` se evalúan varias continuaciones conocidas en una sola llamada, útil para clasificar sugerencias sin generar token a token.
- Búsqueda de candidatos con beam search de pinyin: las variantes `kvbatch-v2` y `kvbatch-v4` permiten prefill y decode en un único paquete, reduciendo el número de invocaciones Core ML por pulsación.
- Filtrado contextual de homófonos: el modelo distingue entre candidatos como "吃饭" y "迟返" según el contexto, lo que mejora la precisión del IME en frases ambiguas.
- Despliegue en dispositivos Apple sin conexión: al ser un bundle Core ML con pesos INT8 block32, puede ejecutarse localmente en iPhone sin enviar texto del usuario a servidores, lo que resulta adecuado para requisitos de privacidad.
- Integración en pipelines de IME de escritorio: el bundle FP32 y el código fuente en `source/` permiten reutilizar el cargador y la lógica de puntuación fuera de Core ML, por ejemplo en un servicio de reranking en Python.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona métricas de alineación en Mac y mediciones en iPhone 16 Pro Max, tanto en un host de prueba como dentro de la extensión de teclado de Vime, pero no proporciona cifras concretas de MMLU, HumanEval, GSM8K ni de calidad lingüística. El archivo `evaluation/summary.json` contiene resultados agregados de calidad, alineación y medición, pero no textos de benchmark ni trazas.

## Requisitos de hardware

- El modelo completo en FP32 ocupa aproximadamente 80 MB (20,04 M de parámetros × 4 bytes), más el tokenizador; el repositorio completo es de 0,1 GB.
- La variante INT8 block32 reduce el peso a unos 20 MB, adecuada para el límite de memoria de una extensión de teclado en iOS.
- Cabe en cualquier GPU de consumo: RTX 3060, RTX 4090, etc., aunque su tamaño no requiere GPU dedicada; la CPU es suficiente para inferencia FP32.
- Despliegue principal mediante Core ML en iOS 18 o superior; el bundle FP32 se ejecuta con PyTorch en Python 3.11 o superior.
- No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI; el modelo no es compatible con esos servidores al no ser un `AutoModel` de Transformers.
- La model card reporta mediciones en iPhone 16 Pro Max dentro de la extensión de teclado, pero no publica cifras de latencia ni throughput en la información disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (reranking de pinyin o modelos tiny para IME en chino) ni datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Contexto muy limitado: 128 tokens, insuficiente para documentos largos o conversaciones multi-turno.
- Solo chino simplificado; no soporta otros idiomas ni code-switching.
- No es un modelo de instrucciones ni de chat; no debe usarse para generación abierta de texto, razonamiento o código.
- Riesgo de alucinación en la predicción de frases, ya que se trata de un modelo generativo pequeño sin verificación factual.
- No se han publicado evaluaciones de sesgos; al entrenarse sobre un corpus no detallado, puede reflejar sesgos del mismo.
- Licencia GPL-3.0: el uso comercial exige cumplir las obligaciones de copyleft, lo que puede ser incompatible con productos propietarios que distribuyan el modelo o trabajos derivados.
- El checkpoint con optimizador no se distribuye y la model card no detalla el corpus ni el proceso de entrenamiento, lo que dificulta la reproducibilidad.
- El reranking no convierte pinyin ni recupera candidatos: esas funciones dependen de librime con rime-ice y quedan fuera del grafo Core ML.
- Los marcadores `<CTX>`, `<READ>` y `<OUT>` están reservados y el modelo no se entrena con ellos; su uso indebido puede degradar la puntuación.

## Enlaces

- Hugging Face: https://huggingface.co/Voltline/vimeml-tiny-zh-v1
- Repositorio fuente: https://github.com/Voltline/VimeML (commit `54ace39b7fbbce4c362d55677c638ea2db7b83c6`)
- No se han encontrado en la información disponible papers, blogs, demos ni otros repositorios adicionales.
