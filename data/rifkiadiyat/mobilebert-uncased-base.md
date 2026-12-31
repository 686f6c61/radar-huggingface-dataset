# rifkiadiyat/mobilebert-uncased-base

## Resumen

MobileBERT uncased base es una reproducción del checkpoint preentrenado MobileBERT en inglés, originalmente desarrollado por Google, publicado en Hugging Face por el usuario rifkiadiyat bajo licencia Apache-2.0. Es un modelo tipo BERT pequeño y «deep-and-thin» (más capas y menos anchura) pensado para inferencia en dispositivos con recursos limitados ("on-device"). El repositorio fija la revisión upstream `1f90a6c24c7879273a291d34a849033eba2dbc0f` del checkpoint original y añade sumas SHA-256 de los ficheros para verificar su integridad.

El modelo se distribuye vía `transformers` como `MobileBertForPreTraining` con tokenizador WordPiece sin distinción de mayúsculas (uncased). No incluye una cabeza específica de clasificación de secuencias ni de tokens; es un punto de partida para *fine-tuning* local. El repo ocupa ~0,1 GB y contiene `config.json`, `pytorch_model.bin` (~147 MB), `tokenizer.json` y `vocab.txt`.

Su relevancia actual: sigue siendo una referencia práctica para tareas NLP clásicas (clasificación, NER, QA extractiva) que deben ejecutarse sin GPU en dispositivos locales o entornos con privacidad estricta (por ejemplo, datos financieros o personales que no deben salir del dispositivo). El autor advierte que no es un "receipt model" y no reclama exactitud para tareas específicas de documentos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileBERT (transformer encoder tipo BERT con bottleneck invertido, sin capa de embeddings de salida) |
| Parametros totales | no disponible (el binario PyTorch ocupa 146.863.759 bytes; tamaño del checkpoint, no recuento oficial publicado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la model card (MobileBERT original usa 512 tokens, pero no se afirma explícitamente) |
| Tipos de cuantizacion | no disponible (repo solo incluye `pytorch_model.bin` en fp32; sin versiones GGUF/ONNX oficiales) |
| Idiomas soportados | inglés (según el tag `en` y la etiqueta `language: en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`pytorch_model.bin`), tokenizador `tokenizer.json` + `vocab.txt` |

## Arquitectura y entrenamiento

Se trata de un checkpoint `MobileBertForPreTraining`, es decir, la arquitectura MobileBERT original con la cabeza de preentrenamiento (MLM + NSP). MobileBERT es un transformer de tipo encoder basado en BERT, con una estructura «deep-and-thin» que sustituye las Linear de cada bloque por bloques de cuello de botella invertido con capas lineales comprimidas y una capa de atención estándar, lo que reduce el tamaño y la latencia respecto a BERT-base manteniendo una capacidad de representación cercana.

El entrenamiento original corresponde a Google (MobileBERT: a Compact Task-Agnostic BERT for Resource-Limited Devices, Sun et al., 2020), con destilación conjunta desde BERT-large hacia una arquitectura MobileBERT. Este repositorio *no* incluye datos sobre tokens de entrenamiento, composición del dataset, procedimiento de RLHF/DPO ni innovaciones propias del publicador; la model card se limita a acreditar el checkpoint upstream y a fijar su revisión. Los detalles técnicos de entrenamiento (cuántos tokens, corpus, ajuste de destilación) están en el paper original, no en esta model card.

## Capacidades

- Codificación de texto en inglés mediante WordPiece uncased, con salidas de representaciones contextualizadas por token y por secuencia.
- Punto de partida para clasificación de secuencias, clasificación de tokens (NER, POS), QA extractiva y similitud semántica tras *fine-tuning*.
- Inferencia en CPU o en dispositivos móviles/embebidos, con tamaño de checkpoint ~147 MB en fp32.
- Compatible con `transformers` y con el pipeline estándar de PyTorch.
- No incluye tool calling, function calling, modo agente, capacidades multimodales ni razonamiento multi-paso declaradas.
- No es un modelo generativo en el sentido de producir texto libre: su salida es de representaciones + logits de tarea si se añade cabeza.
- Multilingüe: no; solo inglés (wordpiece uncased en inglés).

## Casos de uso

- Clasificación de correos o tickets en oncalls locales: tras fine-tuning con un clasificador ligero sobre las representaciones de `pooler_output` o `[CLS]`, se pueden categorizar textos (soporte, spam, phishing) sin GPU y con latencia de decenas de milisegundos por documento.
- Extracción de entidades en facturas o recibos sin datos salientes: el autor menciona explícitamente la intención de mantener texto financiero en el dispositivo, por lo que un modelo pequeño uncased sirve para NER sobre números de factura, fechas y proveedores si se entrena una cabeza específica.
- Búsqueda semántica local y deduplicación: generar embeddings de frases o párrafos y usar similitud coseno para motores de búsqueda offline o agrupación de documentos similares.
- Filtrado previo en pipelines de datos: primera fase de clasificación (por ejemplo, detección de idioma inglés, detección de PII o filtrado de contenido) que descarta rápidamente registros antes de pasar a modelos mayores.
- Asistente de autocompletado en formularios: AWS/Web frameworks pueden usar las representaciones para sugerir etiquetas o completar campos a partir del contexto, integrando el modelo como servicio HTTP local con `transformers` o `torchscript`.
- Evaluación y benchmarking reproducibles: al estar anclado a una revisión upstream con hashes SHA-256 de cada archivo, es útil como referencia fija para comparar experimentos de destilación o cuantificación posterior (int8/ONNX) en un entorno controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Este repositorio no reporta resultados de MMLU, GLUE, SQuAD u otros sets de evaluación; la model card solo describe el checkpoint y sus hashes.

## Requisitos de hardware

- VRAM estimada: del orden de 0,3–0,5 GB en fp32 (checkpoint de ~147 MB más activaciones), cómodo en cualquier GPU con ≥1 GB. En int8 o ONNX-Runtime puede reducirse a ~50 MB de peso y ejecutarse en CPU.
- GPU recomendadas: innecesaria para inferencia individual; útiles para entrenamiento por lotes: cualquier RTX 3060/4090, T4, A10 o superiores.
- Cabe holgadamente en GPU consumer (GTX 1650, RTX 3060, M1/M2 unificados) y en dispositivos móviles con NPU o cuantización.
- Opciones de despliegue: `transformers` (PyTorch/`torchscript`), conversión a ONNX Runtime Mobile, `optimum` para cuantización y exportación a OpenVINO; `llama.cpp`/`Ollama`/`vLLM` no aplican al ser un encoder BERT, no decodificador.
- Latencia y throughput: no se proporcionan cifras en la model card. Para MobileBERT original se suele estimar latencia en CPU de decenas de milisegundos por secuencia corta; consúltense esas cifras en el paper upstream si son críticas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Foco | Disponibilidad |
|---|---|---|---|---|---|
| `rifkiadiyat/mobilebert-uncased-base` (este) | no disponible (checkpoint ~147 MB) | no disponible en la card (MobileBERT original: 512) | Apache-2.0 | Reproductor fiel de MobileBERT upstream; inferencia en dispositivo | Repo Hugging Face pequeño (26 descargas, 1 like) |
| `google/mobilebert-uncased` | no disponible en la info (aprox. 25 M parámetros totales; no confirmado aquí) | 512 tokens (según BERT) | Apache-2.0 | Original de Google, con model card completa y soporte upstream | Hugging Face, ampliamente usado |
| `google/bert_uncased_L-2_H-128_A-2` | varía (BERT-Tiny, ~4 M) | 512 tokens | Apache-2.0 | Alternativa ultra-pequeña para CPU extremo | Hugging Face |
| `prajjwal1/bert-tiny` | no disponible en la info | 512 tokens | Apache-2.0 | Baseline para comparar latencia y tamaño en CPU | Hugging Face |

No se dispone de comparativas cuantitativas (GLUE, SQuAD) en la información facilitada; el único dato objetivo es el tamaño del checkpoint (~147 MB) y la licencia (Apache-2.0) frente a las alternativas también Apache-2.0.

## Limitaciones y advertencias

- Modelo entrenado exclusivamente en inglés y con tokenizador uncased: no es adecuado para español ni para tareas sensibles a mayúsculas y acentos.
- Es un checkpoint de preentrenamiento: sin *fine-tuning* adicional no ofrece ninguna tarea concreta; cualquier precisión dependerá del conjunto de ajuste.
- El autor indica que no es un "receipt model" y no reclama exactitud en documentos financieros: no usarlo en producción como extractor de recibos sin validación propia.
- Riesgo de sesgos heredados del corpus de preentrenamiento de BERT en inglés (Wikipedia, BookCorpus y datos adicionales de MobileBERT): posible sesgo de género, etnia o dominio.
- Riesgo de alucinación: al no ser generativo no produce texto libre, pero puede asignar etiquetas erróneas con alta confianza si se usa como clasificador sin umbral de rechazo.
- Licencia Apache-2.0 permite uso comercial, pero el autor solicita mantener el aviso de atribución de Google y del repositorio upstream; no eliminar la cabecera de licencia.
- Integridad: cargar el checkpoint solo desde una fuente fiable y verificar las sumas SHA-256 listadas en la model card; el binario PyTorch es un formato que permite ejecución de código en algunos entornos (pickle), por lo que conviene usar `safetensors` si se convierte.
- Repositorio muy joven (creado y actualizado el mismo par de días en diciembre de 2026) con pocas descargas; no hay pipeline declarado ni demo hosted, y no ofrece servicio de inferencia alojada.
- Longitud de contexto no declarada explícitamente en la model card; asumir la longitud estándar de MobileBERT (512) solo como referencia no verificada en este repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/rifkiadiyat/mobilebert-uncased-base
- Checkpoint upstream fijado (revisión): https://huggingface.co/google/mobilebert-uncased/tree/1f90a6c24c7879273a291d34a849033eba2dbc0f
- Modelo original de Google en Hugging Face: https://huggingface.co/google/mobilebert-uncased
- Paper de MobileBERT (Sun et al., 2020, arXiv:2004.02984): https://arxiv.org/abs/2004.02984
- Bibliografía de `transformers` sobre MobileBERT: https://huggingface.co/docs/transformers/model_doc/mobilebert
