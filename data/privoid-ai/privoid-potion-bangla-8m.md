# Privoid-ai/Privoid-Potion-Bangla-8M

## Resumen
Privoid-Potion-Bangla-8M es un modelo de embeddings estáticos ultraligero (8,19 M de parámetros) desarrollado por Privoid-ai, orientado a recuperación semántica entre bengalí en escritura bengalí, banglish romanizado y inglés. Deriva de intfloat/multilingual-e5-small (modelo base) y se distribuye en formato sentence-transformers, model2vec y ONNX, con licencia Apache-2.0. Su vocabulario dedicado de 32.000 tokens se diseñó para preservar las matras (signos diacríticos) del bengalí e incluir vocabulario de banglish romanizado, con una dimensión de embedding de 256.

Resuelve un problema concreto: los modelos multilingües genéricos de 100 idiomas reparten los parámetros entre scripts no bengalíes y carecen de cobertura de banglish romanizado. Con solo 7,81 MB en INT8 (15,63 MB en FP16) y un throughput declarado de 476.679 frases/segundo en CPU (0,034 ms por consulta), el modelo está pensado para RAG, búsqueda semántica y enrutamiento de intención en entornos edge sin GPU.

Su relevancia actual radica en la combinación de tamaño mínimo, velocidad en CPU y espacio vectorial compartido entre tres variantes de escritura (bengalí Unicode, banglish y inglés), lo que permite consultar bases de conocimiento bengalíes o inglesas desde consultas informales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Embeddings estáticos (model2vec) derivados de intfloat/multilingual-e5-small; sin capas transformer en inferencia |
| Parametros totales | 8.192.000 (8,19 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 (modelo y ONNX cuantizado), FP16 (safetensors raíz) |
| Idiomas soportados | bn (bengalí), en (inglés) y banglish (bengalí romanizado) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (FP16 e INT8), ONNX (FP32 e INT8) |

## Arquitectura y entrenamiento
El modelo sigue el enfoque model2vec: se destila un transformer multilingual-e5-small en una tabla de embeddings estáticos de 32.000 tokens por 256 dimensiones, de modo que la inferencia es una simple agregación de vectores por token sin atención ni capas recurrentes. Esa es la razón de su huella de 7,81 MB en INT8 y de la velocidad declarada de 476.679 frases por segundo en CPU, unos 1.351,3× más rápido que un transformer de 12 capas en CPU según la model card.

Los datos de entrenamiento citados por el autor proceden de varios conjuntos de la comunidad: istiaqfuad/bangla-english-banglish-pairs, Ayon128/Banglish-English, AyonRoy29/informal_bn-en_machine_translation_dataset, Helsinki-NLP/opus-100 y Davlan/sib200. No se especifican en la información disponible el número total de tokens, la composición porcentual del dataset ni si se aplicaron técnicas de RLHF o DPO (no procede en un modelo de embeddings). El vocabulario de 32.000 tokens con conservación de matras y cobertura de romanización es la innovación técnica destacada.

## Capacidades
- Generación de embeddings de frases con salida de 256 dimensiones para similitud semántica y recuperación.
- Espacio vectorial compartido entre bengalí Unicode, banglish romanizado e inglés, lo que permite recuperación entre scripts sin traducción previa.
- Recuperación cross-script (consultas banglish contra documentos en inglés o bengalí).
- Búsqueda semántica y clustering.
- Clasificación de temas (evaluado con una sonda de 14 temas sobre SIB-200 en bengalí).
- Enrutamiento de intención para sistemas de diálogo y agentes.
- Uso como componente de recuperación en pipelines RAG.
- Ejecución sin GPU mediante ONNX Runtime y WebAssembly en navegador.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso por sí mismo.
- No dispone de modo thinking ni capacidades de visión o audio.

## Casos de uso
- RAG en bengalí y banglish: indexar una base de conocimiento en bengalí o inglés y aceptar consultas informales en banglish (por ejemplo, "train er online ticket cancel korle refund pabo kokhon?") directamente, gracias al espacio vectorial compartido de 256 dimensiones.
- Búsqueda semántica en atención al cliente: desplegar recuperación de artículos de ayuda y FAQs multilingües (bengalí, banglish, inglés) con baja latencia en CPU, sin necesidad de GPU ni de traducir las consultas.
- Enrutamiento de intención en chatbots: clasificar consultas de usuarios entre distintos flujos o servicios mediante similitud con prototipos, aprovechando la velocidad de 476.679 frases/segundo en CPU.
- Agrupación y deduplicación de contenido: agrupar reseñas, tickets o mensajes mixtos banglish/bengalí/inglés mediante clustering sobre embeddings de 256 dimensiones.
- Búsqueda en el navegador o en dispositivos de bajo consumo: usar el ONNX cuantizado (7,82 MB) con onnxruntime o WebAssembly para búsqueda semántica completamente local, sin backend GPU.
- Componente de filtrado previo en un pipeline de recuperación de dos etapas: usar el 8M para recuperar candidatos a alto rendimiento y reordenar después con un cross-encoder más grande.
- Clasificación de temas en corpus bengalíes: usar la representación para una sonda lineal de tópicos sobre textos en bengalí (fuente: sonda de 14 temas sobre SIB-200).

## Benchmarks y rendimiento
Resultados declarados por el autor (no verificados en el model-index):

| Tarea | Dataset | Métrica | Privoid-Potion-8M INT8 (7,8 MB) | Privoid-Potion-8M FP16 (15,6 MB) | potion-multilingual-128M (489 MB) | multilingual-e5-small (449 MB, profesor) |
|---|---|---|---|---|---|---|
| Recuperación banglish → inglés | Ayon128/Banglish-English (test, 600 muestras) | MRR@10 (R@1 / R@5) | 0,949 (92,2 % / 98,0 %) | 0,948 (92,0 % / 98,0 %) | 0,511 (46,5 % / 56,5 %) | 0,579 (53,3 % / 63,2 %) |
| RAG banglish → KB bengalí | BD 3-Way (24 muestras) | MRR@10 (R@1 / R@5) | 0,847 (75,0 % / 95,8 %) | 0,872 (79,2 % / 95,8 %) | 0,819 (75,0 % / 87,5 %) | 0,967 (95,8 % / 100,0 %) |
| Recuperación bengalí informal → inglés | Held-Out Test (800 muestras) | MRR@10 (R@1 / R@5) | 0,961 (94,5 % / 98,2 %) | 0,961 (94,6 % / 98,2 %) | 0,675 (61,4 % / 74,6 %) | 0,953 (93,2 % / 98,1 %) |
| Recuperación bengalí formal → inglés | OPUS-100 (test oficial, 800 muestras) | MRR@10 (R@1 / R@5) | 0,884 (85,8 % / 92,0 %) | 0,885 (85,8 % / 92,0 %) | 0,502 (40,1 % / 65,5 %) | 0,910 (88,9 % / 94,1 %) |
| Clasificación de temas en bengalí | SIB-200 ben_Beng (test oficial, 204 muestras) | Accuracy (Macro F1) | 78,4 % (0,767) | 78,4 % (0,767) | 76,5 % (0,764) | 83,8 % (0,799) |

Métricas del model-index (registradas como no verificadas): MRR@10 = 0,949 y Recall@5 = 0,98 en Ayon128/Banglish-English (INT8); Accuracy = 0,7843 y Macro F1 = 0,7675 en Davlan/sib200 (ben_Beng, INT8).

Comparativa de tamaño y velocidad declarada por el autor:

| Modelo | Parámetros | Tamaño en disco | Dimensión | Throughput CPU | Latencia CPU por consulta | Arquitectura |
|---|---|---|---|---|---|---|
| Privoid-Potion-Bangla-8M (INT8) | 8,19 M | 7,81 MB | 256 | 476.679 frases/s | 0,034 ms | Estática (model2vec / ONNX) |
| Privoid-Potion-Bangla-8M (FP16) | 8,19 M | 15,63 MB | 256 | 476.679 frases/s | 0,034 ms | Estática (sentence-transformers + model2vec) |
| minishlab/potion-multilingual-128M | 128,1 M | 488,6 MB | 256 | no disponible | no disponible | Estática |

## Requisitos de hardware
- Inferencia en CPU sin GPU: es el escenario principal; la model card declara 476.679 frases/s y 0,034 ms por consulta en CPU.
- Huella de memoria mínima: 7,81 MB (INT8) o 15,63 MB (FP16), por lo que cabe en cualquier GPU de consumo, incluso integrada, y en dispositivos edge.
- GPU recomendadas: no se requieren; cualquier GPU (incluso RTX 4090, A100 o H100) sería un sobredimensionamiento para este modelo.
- Despliegue: sentence-transformers, model2vec (StaticModel), onnxruntime (CPU y WebAssembly en navegador). No se indican configuraciones de vLLM o TGI, que no aplican a un modelo de embeddings estático.
- Latencia y throughput: 0,034 ms por consulta y 476.679 frases/s en CPU según el autor.
- Variantes disponibles: `model.safetensors` FP16 (15,63 MB) en la raíz, `int8/model.safetensors` (7,81 MB), `onnx/model_quantized.onnx` (7,82 MB) y `onnx/model.onnx` (31,3 MB).

## Comparativa con modelos similares

| Modelo | Parámetros | Tamaño | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Privoid-Potion-Bangla-8M | 8,19 M | 7,81 MB INT8 | no disponible | MRR@10 0,949 en banglish→inglés | Apache-2.0 | Hugging Face |
| minishlab/potion-multilingual-128M | 128,1 M | 488,6 MB | no disponible | MRR@10 0,511 en banglish→inglés | no disponible | Hugging Face |
| intfloat/multilingual-e5-small | no disponible en esta ficha | 449 MB | no disponible | MRR@10 0,579 en banglish→inglés | no disponible | Hugging Face (modelo base) |

## Limitaciones y advertencias
- Los resultados de benchmarks del model-index están marcados como no verificados; conviene reproducirlos antes de decisiones en producción.
- No es un modelo generativo: solo produce representaciones vectoriales; no responde preguntas ni ejecuta instrucciones.
- La ventana de contexto no está documentada y, al ser embeddings estáticos por token, la agregación puede degradar la representación de textos muy largos.
- La superioridad declarada del throughput (1.351,3× respecto a un transformer de 12 capas en CPU) no incluye datos detallados del hardware de referencia.
- El modelo está centrado en bengalí, banglish e inglés; su rendimiento en otros idiomas no está documentado.
- El tamaño reducido del conjunto BD 3-Way (24 muestras) hace que esa métrica tenga baja significación estadística.
- Riesgo de sesgo por la composición de los datasets de entrenamiento (pares bangla-english-banglish y traducciones informales), no analizado en la información disponible.
- La licencia Apache-2.0 permite uso comercial, pero el modelo deriva de intfloat/multilingual-e5-small, cuyas condiciones conviene revisar.
- Al no existir un mecanismo generativo, no hay riesgo de alucinación clásica, pero la recuperación puede devolver vecinos semánticamente próximos no relevantes en dominios fuera de la distribución (temas no bengalíes, jerga técnica específica).

## Enlaces
- Hugging Face: https://huggingface.co/Privoid-ai/Privoid-Potion-Bangla-8M
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
- Dataset istiaqfuad/bangla-english-banglish-pairs: https://huggingface.co/datasets/istiaqfuad/bangla-english-banglish-pairs
- Dataset Ayon128/Banglish-English: https://huggingface.co/datasets/Ayon128/Banglish-English
- Dataset AyonRoy29/informal_bn-en_machine_translation_dataset: https://huggingface.co/datasets/AyonRoy29/informal_bn-en_machine_translation_dataset
- Dataset Helsinki-NLP/opus-100: https://huggingface.co/datasets/Helsinki-NLP/opus-100
- Dataset Davlan/sib200: https://huggingface.co/datasets/Davlan/sib200
- Referencia comparable minishlab/potion-multilingual-128M: https://huggingface.co/minishlab/potion-multilingual-128M (optuido de la búsqueda web; enlace no verificado en la información disponible)
