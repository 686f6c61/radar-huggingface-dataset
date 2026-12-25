# Ray00000/PhotoQueryNLU-CoreML-ANE

## Resumen

PhotoQueryNLU-CoreML-ANE es un modelo de comprensión del lenguaje natural (NLU) conjunto, desarrollado por Ray00000, especializado en interpretar consultas de búsqueda de fotos y vídeos en chino y en chino-inglés mixto directamente en el dispositivo. Deriva mediante fine-tuning y destilación de conocimiento de `hfl/chinese-electra-180g-small-discriminator` y se distribuye como paquetes Core ML optimizados para la Apple Neural Engine (ANE) de iOS y macOS, con un total de 12,29 millones de parámetros.

El modelo resuelve un problema concreto: descomponer una consulta en lenguaje natural en restricciones simbólicas estructuradas (10 tipos de etiquetas BIO, 21 etiquetas BIO en total, decodificadas con un CRF lineal de cadena con Viterbi y marginales Forward-Backward) y 4 cabeceras de intención a nivel de frase con pooling por atención. De este modo separa la semántica visual (destinada a recuperación multimodal con embeddings como EmbeddingGemma 2 o SigLIP 2) de las restricciones simbólicas estructuradas.

Su relevancia actual radica en la eficiencia: 290 operaciones en ANE, 0 en CPU y 0 en GPU, con una latencia mediana de 0,366 ms y p95 de 0,386 ms en Apple M4 Neural Engine, y un peso total de 10,31 MB (7,55 MB de Core ML LUT6 más 2,76 MB de tabla de embeddings INT8 mapeada en memoria). Todo ello sin conexión y sin depender de Apple Intelligence.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo ELECTRA (discriminador) con cabecera CRF lineal de cadena y pooling por atención; exportado a Core ML MLProgram Multi-Function (`s32`/`s64`) |
| Parametros totales | 12.290.309 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (metadatos del Hub); el modelo expone grafos Multi-Function `s32` para consultas cortas y `s64` para consultas largas |
| Tipos de cuantizacion | LUT6 (6 bits, 7,55 MB), INT8 (9,43 MB), FP16 (18,39 MB), LUT4 (4 bits, 5,08 MB); tabla de embeddings INT8 con bloques de 32 y tabla de posiciones/lexicón FP16 |
| Idiomas soportados | Chino (zh) e inglés (en), incluido texto mixto chino-inglés; el campo `language` del Hub solo declara `zh` |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML MLProgram `.mlpackage` (LUT6, INT8, FP16, LUT4), `model.safetensors` FP32 (215 tensores) y `joint_nlu_embed.bin` (mmap INT8/FP16) |

## Arquitectura y entrenamiento

El modelo parte de `hfl/chinese-electra-180g-small-discriminator` y se obtiene por fine-tuning con destilación de conocimiento desde un profesor de 12 capas `hfl/chinese-macbert-base` (102,30 M de parámetros), con pooling por atención enmascarado (`[CLS]` + AttnPool) para las 4 cabeceras de intención y R-Drop aplicado sobre el CRF bidireccional completo. El objetivo conjunto combina etiquetado de secuencias BIO (10 tipos de slot, 21 etiquetas BIO) y clasificación de intención a nivel de frase.

Entre las innovaciones técnicas destacan: la fusión de 12 capas QKV y de cuatro cabeceras de intención en una única salida `intent_logits [1, 12]`; la inclusión de los parámetros del CRF y de la calibración de temperatura en los metadatos `userDefined["nlu_meta_json"]` de Core ML; la deduplicación de pesos entre las funciones `s32` y `s64`; y la adición de un lexicón de límites de lugar offline (`tokenizer/place_lexicon.zlib`, 119 KB, con 19.495 lugares chinos y 6.081 ingleses) con dropout de lexicón a nivel de muestra de 0,12. El conjunto de entrenamiento consta de 56.000 muestras y se evaluó con una suite adversaria de 166 casos (165/166, 99,40 %). Según el autor, la cuantización LUT6 no produce pérdida de precisión (0,00 % de caída sobre 3.488 grupos de canales).

## Capacidades

- Etiquetado de secuencias BIO conjunto con CRF lineal de cadena (decodificación Viterbi y marginales Forward-Backward) para 10 tipos de slot ortogonales.
- Clasificación de 4 intenciones de consulta a nivel de frase mediante pooling por atención.
- Comprensión de consultas de búsqueda de fotos y vídeos en chino y en chino-inglés mixto.
- Desambiguación de topónimos e instituciones poco frecuentes mediante lexicón offline (por ejemplo, «都灵», «鹿特丹», «焦作», «雷克雅未克», «因特拉肯»).
- Distinción entre canales de texto/OCR y de voz (SPEECH) en las consultas.
- Placeholder dinámico de nombres propios OOV mediante el token `[unused1]` para integrar contactos o bibliotecas privadas del usuario sin exponer datos.
- Ejecución 100 % en Apple Neural Engine (290 operaciones ANE, 0 CPU, 0 GPU) con grafos Multi-Function `s32`/`s64`.
- Inferencia offline sin dependencia de Apple Intelligence.
- No se documentan capacidades de generación de texto libre, razonamiento multimodal directo, visión propiamente dicha ni tool calling.

## Casos de uso

- Búsqueda de fotos en iOS: el modelo convierte «最近三个月在海边拍的照片» en restricciones estructuradas (rango temporal, lugar, semántica visual) que alimentan un índice de embeddings multimodales, con 0,366 ms de latencia mediana en ANE.
- Búsqueda de vídeo con restricciones temporales y de persona: distingue expresiones como «最近几个人运动» frente a «最近几个月运动», asignando la restricción temporal y el criterio visual correctos.
- Búsqueda por texto contenido en imágenes (OCR): etiqueta como OCR consultas del tipo «含林远», «图片里有林远», «带林远俩字的» o «文字:林远», y como SPEECH las que incluyen indicadores explícitos de voz.
- Desambiguación geográfica en consultas globales: el lexicón offline de 19.495 lugares chinos y 6.081 ingleses permite filtrar por ciudades poco frecuentes que el modelo base no habría visto.
- Integración de nombres privados: mediante el token `[unused1]`, la aplicación puede sustituir nombres de la agenda del usuario y mantener la privacidad sin reentrenar el modelo.
- Filtrado de instituciones y platos como semántica visual: consultas como «北京儿童医院», «上海交通大学», «北京烤鸭» o «新疆大盘鸡» se etiquetan como VIS y no como restricciones duras de lugar.
- Ejecución completamente offline en dispositivos Apple: útil en escenarios sin red o con requisitos de privacidad, al no enviar las consultas a servidores externos.

## Benchmarks y rendimiento

| Metrica | Resultado | Contexto |
|---|---|---|
| Latencia p50 (ANE, Apple M4) | 0,366 ms | Core ML LUT6, Multi-Function |
| Latencia p95 (ANE, Apple M4) | 0,386 ms | Core ML LUT6, Multi-Function |
| Latencia p50 (ANE, Apple M4) | 0,349 ms | Core ML LUT4 |
| Suite adversaria v4 (166 casos) | 165/166 (99,40 %) | Según el autor |
| Suite adversaria v3 (130 casos) | 129/130 (99,23 %) | Según el autor |
| Pares de badcases nuevos v4 | 36/36 (100,0 %) | Según el autor |
| Profesor MacBERT-base sobre suite adversaria v3 | 130/130 | Según el autor |
| Precisión en casos no vistos del profesor | 99,60 % | Según el autor |
| Caída por cuantización LUT6 | 0,00 % | Sobre 3.488 grupos de canales |
| Similitud coseno de la tabla de embeddings INT8 | 0,999985 | Frente a la tabla original |
| Operaciones en ANE / CPU / GPU | 290 / 0 / 0 | Core ML LUT6 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/tamaño en disco: 10,31 MB en la variante LUT6 (7,55 MB de modelo más 2,76 MB de tabla de embeddings); 12,19 MB en INT8; 7,84 MB en LUT4; 18,39 MB en FP16 sin cuantizar; 49,19 MB para los pesos FP32 en `safetensors`.
- Hardware objetivo: Apple Neural Engine de Apple M4 (mediciones publicadas); los paquetes Core ML MLProgram requieren iOS 18 o macOS con soporte de Multi-Function.
- GPU recomendadas: no aplica; el modelo está diseñado para ejecutarse en ANE, no en GPU dedicada. No se documentan requisitos para CUDA, A100, H100 ni RTX 4090.
- Cabe en dispositivos de consumo: sí, en iPhone/iPad/Mac con Neural Engine y iOS 18 o posterior.
- Opciones de despliegue: Core ML en iOS y macOS (integración en PhotoHub para iOS); también se ofrece un script de inferencia en PyTorch con lexicón y CRF y una demo en navegador con WASM FP32 más CRF.
- Latencia y throughput: p50 de 0,366 ms y p95 de 0,386 ms en Apple M4 ANE con LUT6; p50 de 0,349 ms con LUT4. El throughput no se ha publicado explícitamente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PhotoQueryNLU-CoreML-ANE (LUT6) | 12,29 M | no disponible | NLU conjunto (slot filling + intención) en ANE | Apache 2.0 | Hugging Face (Core ML y safetensors) |
| hfl/chinese-electra-180g-small-discriminator | no disponible en la información | no disponible | Codificador de chino para tareas NLU | no disponible en la información | Hugging Face |
| hfl/chinese-macbert-base (profesor) | 102,30 M | no disponible | Codificador de chino para tareas NLU | no disponible en la información | Hugging Face |

No se dispone de datos comparativos de rendimiento entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado en NLU de consultas de búsqueda de fotos y vídeos; no es un modelo generativo ni un sistema general de razonamiento.
- Los datos de evaluación proceden del autor (suite adversaria de 166 casos); no hay validación independiente en la información disponible.
- Soporte de idiomas declarado en el Hub únicamente como `zh`, aunque la model card indica chino e inglés; la cobertura fuera de esos dos idiomas no está documentada.
- La longitud de contexto no está publicada; solo se indica la existencia de grafos `s32` y `s64` para consultas cortas y largas.
- Requiere Core ML MLProgram con soporte Multi-Function (iOS 18 o posterior); no es portable directamente a otros runtimes sin conversión.
- El lexicón de lugares cubre 25.576 entradas; topónimos fuera de ese conjunto pueden clasificarse de forma incorrecta.
- Riesgo de alucinación de etiquetas en entradas mal formadas o fuertemente ambiguas; no se documentan tasas de error fuera de la suite adversaria.
- El placeholder `[unused1]` implica que la aplicación debe gestionar la sustitución de nombres privados antes de la inferencia; su uso incorrecto puede producir etiquetas erróneas.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base `hfl/chinese-electra-180g-small-discriminator` y del profesor `hfl/chinese-macbert-base`, cuya licencia no se detalla en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Ray00000/PhotoQueryNLU-CoreML-ANE
- Demo en el navegador: https://huggingface.co/spaces/Ray00000/PhotoQueryNLU-Demo
- Repositorio PhotoHub (iOS): https://github.com/elloray/photohub
- Modelo base: https://huggingface.co/hfl/chinese-electra-180g-small-discriminator
