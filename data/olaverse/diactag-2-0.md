# olaverse/diactag-2.0

## Resumen

diactag-2.0 es un modelo de restauración de diacríticos, marcas de tono y vocalización árabe (tashkīl) desarrollado por olaverse. A diferencia de los enfoques generativos, no produce texto nuevo: clasifica cada carácter de la entrada y le asigna marcas, copiando siempre los caracteres base. Esto garantiza por construcción que la salida es la entrada con marcas añadidas, sin posibilidad de corromper el texto original.

El modelo cubre 11 idiomas: yoruba, igbo, hausa, vietnamita, polaco, turco, portugués, español, francés, italiano y árabe. La versión 2.0 añade árabe con diacritización completa (fatḥa, ḍamma, kasra, sukūn, tanwīn, shadda) y un modo sin terminaciones de caso (iʿrāb) para la vocalización parcial habitual en árabe moderno. Mantiene la precisión de la versión 1.0 en los diez idiomas originales.

Se trata de un transformer bidireccional a nivel de carácter de 37,9 millones de parámetros (12 capas, 512 de dimensión oculta, 8 cabezas, RoPE, SwiGLU, RMSNorm), con cabezas separadas de forma (SHAPE) y tono (TONE), además de una cabeza de identificación de idioma. Se distribuye con exportación ONNX en int8 de solo 38,6 MB, lo que permite inferencia en CPU sin GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer bidireccional a nivel de carácter con cabezas por carácter SHAPE y TONE (más cabezas de language-ID y masked-character usadas en entrenamiento) |
| Parametros totales | 37,9 M (12 capas, 512 hidden, 8 cabezas, RoPE, SwiGLU, RMSNorm) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | cualquier longitud mediante ventanas deslizantes de 384 caracteres con stride 256 |
| Tipos de cuantizacion | fp32 (ONNX) e int8 (ONNX); checkpoint PyTorch fp32 |
| Idiomas soportados | yo, ig, ha, vi, pl, tr, pt, es, fr, it, ar |
| Licencia | apache-2.0 |
| Formato de pesos | PyTorch (`ckpt_final.pt`, 151,6 MB), ONNX fp32 (152,1 MB), ONNX int8 (38,6 MB) |

## Arquitectura y entrenamiento

El modelo es un transformer bidireccional que opera sobre caracteres, no sobre tokens subword. Cada posición de entrada pasa por 12 capas con atención RoPE, activación SwiGLU y normalización RMSNorm. La salida se reparte en dos cabezas independientes por carácter: una de clase de forma (18 clases) y otra de clase de tono (15 clases), con un espacio de etiquetas versionado (spec 2.0.0) que cubre 986 caracteres y está enmascarado por legalidad según el idioma, de modo que cada idioma solo puede recibir las marcas que le corresponden. Adicionalmente, el modelo incorpora una cabeza de identificación de idioma y una cabeza de carácter enmascarado empleada durante el entrenamiento.

El diseño de clasificación por carácter es la innovación central: los caracteres base se copian de la entrada y nunca se predicen, lo que elimina el riesgo de corrupción del texto y permite afirmar una tasa de cumplimiento (compliance) de 1,0000 en todos los benchmarks por construcción. El procesamiento de textos largos se resuelve con ventanas deslizantes de 384 caracteres y stride 256. El repositorio incluye el código completo de entrenamiento e inferencia (`code/`, `notebooks/`), así como ficheros auxiliares `labels.json`, `calibration.json`, `lexicon.json`, `density_floors.json` y `config.json`. No se detalla en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset, ni si se emplearon RLHF o DPO.

## Capacidades

- Restauración de diacríticos y marcas de tono en 11 idiomas, clasificando carácter a carácter.
- Diacritización árabe completa (tashkīl): fatḥa, ḍamma, kasra, sukūn, tanwīn y shadda.
- Modo árabe sin terminaciones de caso (`case_endings=False`), que elimina vocal, tanwīn y sukūn de la última letra de cada palabra conservando la shadda.
- Detección de idioma integrada: si no se especifica el idioma, la propia cabeza del modelo lo identifica.
- Garantía de no corrupción: la salida es siempre la entrada con marcas añadidas; los caracteres base se copian, nunca se predicen.
- Opciones de inferencia: `min_confidence` (deja los caracteres de baja confianza tal como se escribieron), `respect_existing` (no elimina marcas ya presentes, activado por defecto) y `lexicon_mode="rerank"` con el léxico incluido.
- Restauración por lotes mediante `restore_batch()` y detalles por carácter con `return_details=True`.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo de etiquetado de tokens (token-classification), no generativo.
- No soporta visión ni audio.

## Casos de uso

- Vocalización de textos árabes para enseñanza: el modo `case_endings=True` produce diacritización completa con iʿrāb, adecuada para material didáctico, textos religiosos y clásicos donde la vocalización plena es necesaria.
- Preprocesado para síntesis de voz (TTS) en árabe: la vocalización completa mejora la pronunciación en sistemas TTS que requieren marcas vocálicas para generar fonemas correctos.
- Normalización de texto en yoruba, igbo y hausa: restauración de marcas de tono en corpus de lenguas africanas de bajos recursos, donde el texto suele escribirse sin diacríticos por limitaciones de teclado o de introducción de datos.
- Limpieza de corpus multilingües: el modelo puede procesar lotes de texto en los 11 idiomas con `restore_batch()` para homogeneizar la presencia de diacríticos antes de entrenar otros modelos o de indexar contenido.
- Detección de idioma en pipelines de NLP: la cabeza de language-ID permite clasificar fragmentos de texto entre los 11 idiomas soportados, útil como paso previo de enrutamiento en sistemas multilingües.
- Procesamiento en el borde o en servidores sin GPU: la exportación int8 ONNX de 38,6 MB restaura una frase típica en unos 8 ms en la CPU de un portátil, lo que permite integrar la diacritización en aplicaciones de escritorio, móviles o funciones serverless de bajo coste.
- Integración vía API sin infraestructura propia: el servicio Olaverse expone el modelo en `POST /v1/diacritize`, de modo que aplicaciones que no quieran desplegar el modelo pueden consumirlo como API.
- Corrección asistida de texto en editores: con `respect_existing=True` y `min_confidence`, el modelo añade marcas sin eliminar las que el usuario ya escribió, lo que encaja en correctores y asistentes de escritura.

## Benchmarks y rendimiento

La información disponible indica que diactag-2.0 mantiene la misma precisión que diactag-1.0 en sus diez idiomas originales, medida en el mismo benchmark, y que en benchmarks de árabe estándar moderno (Modern Standard Arabic) se sitúa segundo de cinco diacritizadores árabes abiertos evaluados, sin alterar nunca la entrada a diferencia de los generativos. También se afirma una compliance de 1,0000 en todos los benchmarks por construcción. No se han publicado en la información disponible las cifras concretas de MMLU, HumanEval, GSM8K ni métricas numéricas de exactitud por idioma.

| Benchmark | Resultado |
|---|---|
| Precisión en los 10 idiomas originales | igual que diactag-1.0 (sin cifra numérica disponible) |
| Ranking en árabe estándar moderno | 2.º de 5 diacritizadores abiertos (sin cifra numérica disponible) |
| Compliance (texto no corrompido) | 1,0000 en todos los benchmarks, por construcción |

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint PyTorch fp32 ocupa 151,6 MB y el ONNX fp32 152,1 MB; la inferencia cabe holgadamente en cualquier GPU con más de 1 GB de VRAM. La versión int8 ONNX ocupa 38,6 MB y está pensada para CPU.
- GPU recomendadas: no requiere GPU; funciona de forma nativa en CPU. Si se usa GPU, cualquier modelo consumer sirve (por ejemplo, RTX 4090, RTX 3060 o inferiores), ya que el modelo es muy pequeño. El código admite `device="cuda"`.
- Cabe en cualquier GPU consumer y también en CPU de portátil: la exportación int8 ONNX restaura una frase típica en unos 8 ms en CPU de portátil.
- Opciones de despliegue: el repositorio incluye código propio de inferencia (`diactag.infer`), la librería `olaverse` (v0.4.0+, con extra `[onnx]` para el backend int8 ONNX) y la API Olaverse (`POST /v1/diacritize`). No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, lo cual es coherente con un modelo de clasificación de tokens y no generativo.
- Latencia y throughput: aproximadamente 8 ms por frase típica con int8 ONNX en CPU de portátil; no se dispone de cifras de throughput por lotes.

## Comparativa con modelos similares

La información disponible solo permite una comparación cualitativa parcial con diacritizadores árabes abiertos (el modelo se sitúa segundo de cinco en benchmarks de árabe estándar moderno, sin nombrar a los competidores). No se dispone de datos de otros modelos comparables de restauración de diacríticos multilingües.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| diactag-2.0 | 37,9 M | ventanas de 384 caracteres, sin límite global | 2.º de 5 en árabe MSA; igual que diactag-1.0 en 10 idiomas | apache-2.0 | Hugging Face, ONNX, API Olaverse |
| diactag-1.0 | no disponible | no disponible | referencia de precisión en 10 idiomas (sin árabe) | no disponible | no disponible |
| Otros diacritizadores árabes abiertos (sin identificar) | no disponible | no disponible | por debajo de diactag-2.0 en el ranking citado (3 de 5 restantes) | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo generativo: no puede reescribir, traducir ni completar texto; solo añade marcas sobre los caracteres existentes.
- Las letras hamza (أ إ آ ؤ ئ) son ortografía, no diacríticos: el modelo nunca las añade ni las elimina, por lo que la entrada debe usarlas correctamente de antemano.
- El modo `case_endings=False` en árabe elimina vocal, tanwīn y sukūn de la última letra de cada palabra, lo que puede no ser adecuado para textos que requieran iʿrāb completo.
- Riesgo de alucinación bajo por diseño (los caracteres base se copian), pero las marcas predichas pueden ser incorrectas en palabras ambiguas u fuera de vocabulario; `min_confidence` permite mitigarlo dejando los caracteres de baja confianza sin tocar.
- Cobertura limitada a 11 idiomas; no se garantiza comportamiento en otros idiomas ni en variantes dialectales del árabe.
- El espacio de etiquetas está versionado (spec 2.0.0): es necesario cargar el modelo con el código que se distribuye en el repositorio para evitar incompatibilidades con versiones anteriores.
- No se detallan en la información disponible los sesgos conocidos ni las características del dataset de entrenamiento, lo que limita la evaluación de riesgos en producción.
- Licencia apache-2.0, que permite uso comercial con atribución y sin garantías; conviene revisar los términos de la API Olaverse si se usa el servicio alojado en lugar del modelo local.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/olaverse/diactag-2.0
- Consola de desarrollador de Olaverse: https://console.olaverselab.com
- Documentación de la API de diacríticos: https://docs.olaverselab.com/api/diacritics/
- Librería olaverse: https://olaverse-labs.github.io/olaverse/
- Banner del modelo: https://cdn-uploads.huggingface.co/production/uploads/69949cbacd82af728f850c12/l_GlylijsOlB-fpc7GtJl.png
