# NhanSoHocCode/xlmr-base-tapt-jd-ner-4labels

## Resumen

`NhanSoHocCode/xlmr-base-tapt-jd-ner-4labels` es un modelo de clasificación de tokens (NER) basado en XLM-RoBERTa Base, afinado por el usuario NhanSoHocCode para extraer cuatro tipos de entidades de descripciones de puesto (job descriptions) del sector de TI en vietnamita: `HARD_SKILL`, `SOFT_SKILL`, `EDUCATION` y `MAJOR`. El modelo parte de un checkpoint intermedio (`xlmr-base-jd-tapt_checkpoint_02`) obtenido mediante entrenamiento adaptativo continuado (TAPT, Task-Adaptive Pretraining) sobre el dominio de descripciones de empleo, y se publica con cabecera de token classification en formato safetensors.

Con 277.459.977 parámetros, el modelo se enmarca en la familia XLM-RoBERTa Base (encoder transformer multilingüe), por lo que hereda su tokenizador SentencePiece y su soporte para vietnamita e inglés. Su relevancia práctica radica en que aborda una tarea de extracción de información estructurada muy concreta (perfilado de ofertas de empleo tecnológicas) con métricas publicadas de F1 por entidad, lo que permite evaluar su idoneidad antes de integrarlo en pipelines de reclutamiento o análisis de mercado laboral.

El modelo se distribuye sin licencia declarada, con 0 descargas y 0 likes en el momento de la consulta, y un tamaño de repositorio de 1,1 GB. No se dispone de información sobre el dataset de entrenamiento, la composición de las clases ni los hiperparámetros más allá de la época óptima reportada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa Base (encoder transformer, token classification) |
| Parametros totales | 277.459.977 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la arquitectura XLM-RoBERTa Base admite hasta 512 tokens, dato no confirmado en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | vietnamita (vi), ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Pipeline | token-classification |
| Etiquetas de entidad | HARD_SKILL, SOFT_SKILL, EDUCATION, MAJOR |
| Checkpoint base | NhanSoHocCode/xlmr-base-jd-tapt_checkpoint_02 |
| Tamano del repositorio | 1,1 GB |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de la familia XLM-RoBERTa en su variante Base, con 277,46 millones de parámetros, adaptado a clasificación de tokens mediante una cabecera lineal sobre las representaciones del último estado oculto. El punto de partida declarado es el checkpoint `NhanSoHocCode/xlmr-base-jd-tapt_checkpoint_02`, lo que indica una fase previa de Task-Adaptive Pretraining (TAPT) sobre texto del dominio de descripciones de empleo antes del afinado supervisado para NER.

La model card reporta una época óptima de 5,5 y métricas de validación y test, pero no detalla el número de tokens de entrenamiento, la composición del dataset, la estrategia de etiquetado (BIO, BIOES u otra), ni si se aplicaron técnicas de regularización, aumento de datos o ajuste de umbrales. Tampoco se especifica si el entrenamiento se realizó con precisión mixta, qué framework se empleó ni la semilla o configuración de búsqueda de hiperparámetros. La innovación técnica destacable es precisamente el uso de TAPT específico de dominio sobre el corpus de job descriptions antes del afinado, lo que suele mejorar la cobertura léxica de términos técnicos y jerga de reclutamiento.

## Capacidades

- Extracción de entidades nombradas de tipo token classification sobre descripciones de puesto en vietnamita e inglés.
- Identificación de cuatro clases de entidad: `HARD_SKILL` (competencias técnicas), `SOFT_SKILL` (competencias transversales), `EDUCATION` (nivel o titulación formativa) y `MAJOR` (especialidad o área de estudio).
- Procesamiento de texto bilingüe vi/en gracias al tokenizador multilingüe de XLM-RoBERTa.
- Salida a nivel de token con etiquetas de entidad, apta para post-procesado con esquemas BIO/BIOES.
- No dispone de soporte declarado de tool calling, function calling, razonamiento multi-paso, modo thinking, visión, audio ni generación de texto libre: es un modelo discriminativo de clasificación, no un modelo generativo.

## Casos de uso

- Enriquecimiento de ofertas de empleo en portales de reclutamiento: el modelo etiqueta cada token de la descripción y permite extraer automáticamente listas estructuradas de habilidades duras, habilidades blandas, nivel educativo y titulación requerida para indexar y filtrar vacantes.
- Construcción de taxonomías de competencias: a partir de las entidades `HARD_SKILL` y `SOFT_SKILL` extraídas de miles de job descriptions, se pueden agregar frecuencias y coocurrencias para construir un mapa de demanda de habilidades por rol y región.
- Sistemas de recomendación de empleo: las entidades extraídas se usan como features para calcular similitud entre el perfil de un candidato y las ofertas, mejorando el matching más allá de la búsqueda por palabras clave.
- Analítica de mercado laboral: el modelo permite monitorizar la evolución temporal de la demanda de tecnologías concretas (por ejemplo, frameworks o lenguajes) y de requisitos formativos en el sector TI vietnamita.
- Pre-filtrado en pipelines de RRHH: las entidades `EDUCATION` y `MAJOR` permiten descartar o priorizar candidaturas según titulación y especialidad antes de la revisión humana, reduciendo el volumen de CVs a revisar.
- Normalización de datos para bases de conocimiento: las entidades extraídas pueden mapearse a un diccionario controlado de skills y niveles educativos para poblar un grafo de conocimiento de empleo.
- Análisis de brechas formativas: comparando las entidades `HARD_SKILL` demandadas con las `EDUCATION` y `MAJOR` requeridas, se pueden identificar desajustes entre la oferta académica y la demanda empresarial.

## Benchmarks y rendimiento

Los únicos resultados publicados en la model card son las métricas de validación y test del propio modelo:

| Conjunto | Micro-F1 | Macro-F1 |
|---|---|---|
| Validación | 0,7776 | 0,7742 |
| Test | 0,7848 | 0,7907 |

Desglose por entidad en test:

| Entidad | F1 |
|---|---|
| HARD_SKILL | 0,8137 |
| SOFT_SKILL | 0,6362 |
| EDUCATION | 0,8282 |
| MAJOR | 0,8847 |

No se han publicado resultados de benchmarks en la informacion disponible comparando este modelo con alternativas externas (MMLU, HumanEval, GSM8K u otros no aplican a un modelo de NER). Tampoco se reportan métricas de precisión y recall por clase, ni resultados en validación cruzada o en dominios distintos al de entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,1 GB solo para pesos (277,46 M de parámetros × 4 bytes), más overhead de activaciones y tokenizador; en la práctica, entre 1,5 y 2 GB para lotes pequeños.
- VRAM estimada en fp16/bf16: aproximadamente 0,55 GB de pesos, con overhead total en torno a 1 GB para inferencia por lotes pequeños.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; modelos como RTX 3050, RTX 3060, RTX 4090, A100 o H100 funcionan sin problema, aunque para este tamaño las GPU de gama media son más que suficientes.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna (GTX 1650 en adelante) e incluso en CPU para volúmenes moderados.
- Opciones de despliegue: Hugging Face `transformers` con `AutoModelForTokenClassification`, servidores de inferencia como TorchServe o FastAPI con ONNX Runtime, y exportación a ONNX para optimización. No se declara compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos generativos.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Para un encoder Base de 277 M de parámetros, la latencia por secuencia de 512 tokens en GPU suele ser de decenas de milisegundos, pero no se ha medido ni publicado para este checkpoint concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| NhanSoHocCode/xlmr-base-tapt-jd-ner-4labels | 277,46 M | no disponible | NER de job descriptions (4 entidades) | vi, en | no disponible | Hugging Face, 0 descargas |
| xlm-roberta-base (FacebookAI) | 278 M | 512 tokens | Modelo base multilingüe | 100 idiomas | MIT | Hugging Face, ampliamente usado |
| PhoBERT-base (VinAI) | ~135 M | 258 tokens | Modelo base en vietnamita | vi | MIT | Hugging Face / GitHub VinAI |
| Nguyen et al. viNER (modelos NER vietnamitas) | variable | variable | NER general en vietnamita | vi | variable | Hugging Face |

La comparativa se limita a modelos base o de NER en vietnamita porque no se han identificado en la información disponible alternativas específicas de NER de job descriptions con las mismas cuatro entidades. El modelo aquí descrito es un afinado especializado de XLM-RoBERTa Base, por lo que su rendimiento en la tarea concreta (Micro-F1 0,7848 en test) no es directamente comparable con los modelos base, que no están entrenados para esta tarea. Frente a PhoBERT, el modelo emplea un tokenizador multilingüe y soporta inglés además de vietnamita, a costa de un mayor número de parámetros.

## Limitaciones y advertencias

- Licencia no declarada: no se especifica si se permite uso comercial, modificación o redistribución. En producción conviene contactar con el autor o asumir restricciones hasta que se aclare.
- Rendimiento desigual por entidad: `SOFT_SKILL` obtiene F1 = 0,6362 en test, notablemente inferior al resto (0,81–0,88), lo que sugiere dificultades para delimitar habilidades blandas, posiblemente por menor frecuencia o mayor ambigüedad en el corpus.
- Sesgo de dominio: el modelo está entrenado sobre descripciones de empleo del sector TI en vietnamita; su rendimiento en otros dominios (sanidad, finanzas, educación) o en inglés puro no está evaluado y previsiblemente será inferior.
- Riesgo de alucinación de entidades: como todo modelo de token classification, puede etiquetar incorrectamente tokens ambiguos o fragmentar entidades compuestas; se recomienda post-procesado con diccionarios y reglas.
- Longitud de contexto no confirmada: la model card no especifica la ventana máxima; si se hereda la de XLM-RoBERTa Base (512 tokens), las job descriptions largas requerirán truncado o segmentación con solapamiento.
- Dataset y metodología no documentados: no se detalla el corpus de entrenamiento, el esquema de etiquetado ni el proceso de anotación, lo que dificulta evaluar la calidad de las etiquetas y la reproducibilidad.
- Sin métricas de precisión/recall ni intervalos de confianza: las métricas F1 publicadas no permiten estimar la tasa de falsos positivos ni la variabilidad entre ejecuciones.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso comunitario ni de validación independiente del modelo.
- Modelo pequeño y especializado: no debe usarse para generación de texto, razonamiento ni tareas fuera de la clasificación de tokens.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NhanSoHocCode/xlmr-base-tapt-jd-ner-4labels
- Checkpoint base TAPT: https://huggingface.co/NhanSoHocCode/xlmr-base-jd-tapt_checkpoint_02
- XLM-RoBERTa Base (modelo original de FacebookAI): https://huggingface.co/FacebookAI/xlm-roberta-base
- PhoBERT (VinAI, alternativa en vietnamita): https://huggingface.co/VinAI/phobert-base
- Paper de XLM-RoBERTa: https://arxiv.org/abs/1911.02116
