# Ray00000/PhotoQueryNLU-CoreML-ANE

## Resumen

PhotoQueryNLU-CoreML-ANE es un modelo de comprensión del lenguaje natural (NLU) conjunto, desarrollado por el usuario Ray00000, especializado en el análisis de consultas en chino para búsqueda de fotos y vídeos en dispositivos Apple. Se trata de un modelo compacto de 12,29 millones de parámetros derivado de `hfl/chinese-electra-180g-small-discriminator` mediante destilación de conocimiento desde un profesor `hfl/rbt3` de 38,5 millones de parámetros, con regularización R-Drop y decodificación Viterbi restringida por gramática BIO.

El modelo resuelve un problema concreto: descomponer una consulta en lenguaje natural en una sola pasada forward (longitud de secuencia 64) en 10 tipos de slots BIO ortogonales (21 etiquetas) y 4 cabeceras de intención a nivel de oración. De este modo separa la semántica visual (destinada a recuperación multimodal por embeddings) de las restricciones simbólicas estructuradas (ubicación, fecha, hora del día, persona, texto OCR, habla de vídeo, atributos de medio, exclusiones, acciones de refinamiento, modalidad documental, orden cronológico y ámbito de viaje).

Su relevancia radica en que se distribuye como paquete Core ML cuantizado a INT8 de 11,98 MB, con una latencia de aproximadamente 0,5 ms en el Apple Neural Engine de un M4 y una caída de precisión del 0,00 % frente a FP32, lo que permite ejecutar NLU en el dispositivo sin conexión y sin depender de Apple Intelligence.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder ELECTRA-small (discriminador), con cabeceras conjuntas de clasificación de tokens BIO y de intención a nivel de oración |
| Parametros totales | 12.289.057 (12,29 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 64 tokens (longitud de secuencia de inferencia) |
| Tipos de cuantizacion | INT8 por canal (Core ML MLProgram), FP16 (Core ML MLProgram), FP32 (PyTorch) |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML `.mlpackage` (INT8 y FP16), `safetensors` (PyTorch FP32, 209 tensores) |

## Arquitectura y entrenamiento

El modelo parte del discriminador `hfl/chinese-electra-180g-small-discriminator`, un encoder transformer de tipo ELECTRA con tokenizador WordPiece de 21.128 tokens. Sobre esa base se añaden dos tipos de cabeceras: una cabecera de etiquetado de tokens que produce 21 etiquetas BIO correspondientes a 10 tipos de slot (LOC, VIS, PERSON, OCR, SPEECH, EXCL, entre otros), y cuatro cabeceras de intención a nivel de oración (`action`, `modality`, `sort_order`, `trip_scope`).

El entrenamiento combina destilación de conocimiento desde un profesor `hfl/rbt3` de 38,5 M de parámetros, regularización R-Drop basada en divergencia KL bidireccional y minería de negativos duros centrada en negativos de persona, ciudades raras sin preposición y modalidad documental. La decodificación en inferencia aplica Viterbi con restricciones de gramática BIO, lo que reduce los errores en 2.000 ciudades no vistas en entrenamiento en un factor de 8 (del 99,60 % al 99,95 % de joint EM). El modelo incorpora además un token placeholder `[unused1]` para insertar nombres de persona privados sin riesgo de OOV.

## Capacidades

- Clasificación conjunta de intención y extracción de slots (joint NLU) en una sola pasada forward.
- Descomposición de consultas en 10 tipos de slot BIO: ubicación, semántica visual, persona, texto OCR, habla de vídeo, atributos de medio, exclusiones, acciones de refinamiento y otros.
- Cuatro cabeceras de intención a nivel de oración: acción (`action`), modalidad (`modality`), orden cronológico (`sort_order`) y ámbito de viaje (`trip_scope`).
- Desambiguación de topónimos homógrafos con alimentos o razas (por ejemplo, distinguir "深圳草地" como ubicación frente a "北京烤鸭" como semántica visual).
- Manejo de múltiples lugares en una misma oración y de texto que contiene topónimos (OCR, habla).
- Reconocimiento de acciones conversacionales de seguimiento: refinamiento (`refine`) y ranking (`rank`).
- Placeholder dinámico de nombres de persona mediante `[unused1]` para integrar contactos privados del usuario sin OOV.
- Soporte de decodificación Viterbi restringida por gramática BIO.
- Capacidad multilingüe: no disponible (solo chino).

## Casos de uso

- Búsqueda de fotos en iOS y macOS: el modelo analiza la consulta del usuario y separa los términos visuales que se envían a un recuperador multimodal por embeddings de las restricciones duras (ubicación, fecha, persona), que se aplican como filtros estructurados sobre el índice local.
- Búsqueda offline en el dispositivo: al ejecutarse en el Apple Neural Engine con 11,98 MB en INT8 y ~0,5 ms de latencia, permite NLU sin conexión y sin enviar las consultas a servidores, algo adecuado para aplicaciones de galería con requisitos de privacidad.
- Filtrado por persona mediante contactos privados: el uso del token `[unused1]` permite mapear nombres de la agenda del usuario a un único token y distinguir consultas como "[persona] en la playa" (slot PERSON) de "un café como el de [persona]" (semántica visual).
- Búsqueda documental dentro de la galería: la cabecera de modalidad detecta consultas como "la tarjeta de embarque azul que pone Aeropuerto de Shenzhen" y las enruta a texto OCR y a filtro de documento.
- Búsqueda en vídeos por contenido hablado: el slot SPEECH permite localizar vídeos donde se menciona un lugar o término concreto, combinándolo con filtros temporales.
- Refinamiento conversacional de resultados: las acciones `refine` y `rank` permiten interpretar seguimientos como "quita las capturas de pantalla" o "muéstrame diez puestas de sol bonitas" y reordenar o filtrar el conjunto de resultados ya mostrado.
- Ordenación cronológica y ámbito de viaje: las cabeceras `sort_order` y `trip_scope` habilitan consultas como "las fotos antiguas del año pasado guardadas la semana pasada", distinguiendo fecha de captura y fecha de guardado.

## Benchmarks y rendimiento

Evaluación con decodificación Viterbi restringida por gramática BIO sobre particiones estrictamente disjuntas: `val` (2.400 consultas), `test_unseen` (2.000 consultas con ciudades regionales no vistas en entrenamiento) y `test_adversarial` (104 consultas difíciles).

| Modelo | Parametros / Tamano | Val jointEM (2.400) | Val person_negative | Ciudades no vistas jointEM (2.000) | Ciudades no vistas LOC F1 | Adversarial (95 orig.) | Adversarial (104 ext.) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| PhotoQueryNLU v1 (electra-small INT8) | 12,29 M / 11,98 MB | 99,79 % | 92,11 % | 99,60 % (8 fallos) | 99,45 % | 94/95 (98,95 %) | no disponible |
| v2 Teacher (hfl/rbt3, R-Drop) | 38,50 M / ~38,5 MB | 99,75 % | 100,00 % | 99,80 % (4 fallos) | 99,72 % | 94/95 (98,95 %) | 101/104 (97,12 %) |
| v2 Student FP32 (electra-small, KD + R-Drop) | 12,29 M / 49,18 MB | 100,00 % | 100,00 % | 99,95 % (1 fallo) | 100,00 % | 95/95 (100 %) | 102/104 (98,08 %) |
| v2 Core ML FP16 | 23,62 MB | no disponible | no disponible | 100,00 % (subconjunto de 300) | no disponible | 95/95 (100 %) | 102/104 (98,08 %) |
| v2 Core ML INT8 | 11,98 MB | no disponible | no disponible | 100,00 % (subconjunto de 300) | no disponible | 95/95 (100 %) | 102/104 (98,08 %) |

Las cuatro cabeceras de intención a nivel de oración (`action`, `modality`, `sort_order`, `trip_scope`) alcanzan el 100,0 % de precisión en `val`, `test_unseen` y `test_adversarial`. La cuantización a INT8 no produce caída de precisión respecto a FP32/FP16 (0,00 %).

Latencia medida en Apple M4 con `MLComputeUnits.cpuAndNeuralEngine` y `seq_len = 64`: aproximadamente 0,5 ms por inferencia. Los percentiles p50 y p95 concretos de los conjuntos adversarial y unseen-300 no están disponibles en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido habitual; el modelo se ejecuta en Apple Neural Engine o CPU. El paquete INT8 ocupa 11,98 MB y el FP16 23,62 MB en disco y en memoria.
- GPU recomendadas: no requiere GPU dedicada; está diseñado para el Apple Neural Engine de chips Apple Silicon (M4 medido).
- Compatibilidad con GPU de consumo: no aplica; el formato Core ML está orientado a hardware Apple. Los pesos PyTorch en `safetensors` (49,18 MB en FP32) pueden ejecutarse en cualquier GPU con PyTorch.
- Opciones de despliegue: Core ML MLProgram (iOS 18+ y macOS) con `MLComputeUnits.cpuAndNeuralEngine`, y PyTorch con los scripts de ejemplo incluidos. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~0,5 ms por inferencia en ANE de Apple M4 con secuencia de 64 tokens; el throughput no está disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
| --- | ---: | ---: | --- | --- | --- |
| PhotoQueryNLU v2 Student (electra-small) | 12,29 M | 64 tokens | Joint NLU chino para búsqueda de fotos, Core ML INT8 | Apache 2.0 | Hugging Face, Core ML y PyTorch |
| PhotoQueryNLU v2 Teacher (hfl/rbt3) | 38,50 M | no disponible | Joint NLU chino, profesor de destilación | no disponible | Uso interno en destilación |
| hfl/chinese-electra-180g-small-discriminator | ~12 M | 512 tokens (modelo base) | Encoder chino de propósito general | Apache 2.0 | Hugging Face |
| hfl/rbt3 | 38,50 M | 512 tokens (modelo base) | Encoder chino de propósito general | Apache 2.0 | Hugging Face |

El modelo base `hfl/chinese-electra-180g-small-discriminator` y `hfl/rbt3` son encoders de propósito general sin cabeceras de NLU conjunto; PhotoQueryNLU añade las 10 cabeceras BIO y las 4 cabeceras de intención, además del empaquetado Core ML y la decodificación Viterbi. No se dispone de otros modelos comparables específicos de NLU conjunto chino para búsqueda de fotos en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta chino; no hay capacidades multilingües documentadas.
- La longitud de contexto de inferencia es de 64 tokens, insuficiente para consultas largas o conversaciones multi-turno extensas.
- El modelo está especializado en el dominio de búsqueda de fotos y vídeos; su rendimiento fuera de ese dominio no está evaluado.
- El formato Core ML requiere iOS 18+ o macOS con Apple Silicon; no es portable a otros sistemas sin conversión desde los pesos PyTorch.
- Riesgo de alucinación en la extracción de slots: la evaluación adversarial muestra un 98,08 % en el conjunto extendido de 104 casos, es decir, 2 fallos, por lo que persisten errores en consultas atípicas.
- La desambiguación de topónimos depende de la cobertura de entrenamiento; aunque se han medido 2.000 ciudades no vistas con un 99,95 % de joint EM, no hay garantía para topónimos muy raros o inexistentes en el corpus.
- El placeholder `[unused1]` requiere que la aplicación gestione el mapeo de nombres de contacto a ese token; un uso incorrecto puede degradar la precisión en el slot PERSON.
- Licencia Apache 2.0: permite uso comercial con atribución y sin garantías; conviene revisar las obligaciones de la licencia del modelo base.
- Los datos de latencia percentil p50/p95 y de throughput no están completos en la información disponible, por lo que las estimaciones de producción deben medirse en el hardware objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ray00000/PhotoQueryNLU-CoreML-ANE
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/Ray00000/PhotoQueryNLU-Demo
- Repositorio PhotoHub (iOS): https://github.com/elloray/photohub
- Modelo base: https://huggingface.co/hfl/chinese-electra-180g-small-discriminator
- Profesor de destilación: https://huggingface.co/hfl/rbt3
- Snapshot v2 con checksums: https://huggingface.co/Ray00000/PhotoQueryNLU-CoreML-ANE/tree/60583a7a4b670f4a69dca95575c4e1e430657d96
