# Seif-Amjad/resumind-models

## Resumen
ResuMind models es un paquete de tres modelos entrenados por Seif-Amjad para ResuMind, un proyecto universitario (CSE389) que lee currículums y los clasifica en relación con una descripción de ocupación. El repositorio agrupa un BiLSTM-CRF para reconocimiento de entidades (nombres y otros detalles del currículum), un cross-encoder basado en `cross-encoder/ms-marco-MiniLM-L-6-v2` que predice tres niveles de ajuste (No Fit, Potential Fit, Good Fit) y un DistilBERT basado en `distilbert-base-uncased` que clasifica el currículum en una de 24 categorías profesionales.

La relevancia es limitada y de alcance experimental: el repositorio tiene 0 descargas y 0 likes, ocupa 0,4 GB y no declara licencia. El propio autor reconoce resultados débiles en el cross-encoder (accuracy 0,433 sobre 1.759 pares y macro-F1 0,347, frente al 48,7% que se obtendría respondiendo siempre "No Fit") y en el NER (macro-F1 0,474 sobre 21 currículums). Solo el clasificador de categorías con DistilBERT alcanza cifras utilizables (accuracy 0,839 y macro-F1 0,825 sobre 249 currículums).

El proyecto está pensado para un flujo de trabajo académico de parseo de currículums y ranking frente a ofertas de empleo, con soporte exclusivo de inglés y sin validación sobre decisiones reales de contratación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tres componentes: BiLSTM-CRF (entrenado desde cero), cross-encoder basado en `cross-encoder/ms-marco-MiniLM-L-6-v2` y clasificador `distilbert-base-uncased` |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El repositorio contiene tres modelos independientes, cada uno con un propósito distinto dentro del pipeline de ResuMind. El componente `bilstm_crf/` es una red recurrente bidireccional con capa de cadena condicional aleatoria (BiLSTM-CRF) entrenada desde cero para extracción de entidades nombradas en currículums. El componente `cross_encoder/` parte del checkpoint público `cross-encoder/ms-marco-MiniLM-L-6-v2` y se ajusta para predecir tres clases de ajuste entre currículum y descripción de ocupación. El componente `distilbert_category/` parte de `distilbert-base-uncased` y se ajusta para clasificar el currículum en 24 categorías de empleo.

Los datos de entrenamiento provienen de tres fuentes públicas: el Resume Dataset de Kaggle (snehaanbhawal), el Resume Entities for NER de Kaggle (DataTurks) y el conjunto `resume-job-description-fit` de Hugging Face (cnamuangtoun). La model card no detalla el número de tokens de entrenamiento, la composición exacta de los conjuntos, la presencia de RLHF/DPO ni los hiperparámetros utilizados.

## Capacidades
- Reconocimiento de entidades nombradas en currículums en inglés: extracción de nombres y otros datos personales mediante el modelo BiLSTM-CRF.
- Clasificación de categoría profesional: asignación del currículum a una de 24 categorías de empleo con DistilBERT.
- Evaluación de ajuste currículum-oferta: predicción de una de tres etiquetas (No Fit, Potential Fit, Good Fit) mediante el cross-encoder.
- Procesamiento de texto en inglés exclusivamente.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multipaso, visión, audio ni modo de pensamiento explícito.
- No se documenta ningún tipo de capacidad multilingüe más allá del inglés.

## Casos de uso
- Clasificación masiva de currículums por categoría profesional: el modelo DistilBERT puede asignar cada currículum a una de 24 categorías con accuracy 0,839 en el conjunto de prueba, lo que permite enrutar candidaturas a paneles o pipelines específicos en un sistema de gestión de candidatos.
- Extracción de entidades en currículums para alimentar una base de datos estructurada: el BiLSTM-CRF puede localizar nombres y otros detalles en texto libre, aunque su macro-F1 de 0,474 sobre 21 currículums limita su uso a entornos de prototipado o validación humana posterior.
- Ranking preliminar de candidatos frente a una oferta: el cross-encoder puede generar puntuaciones de ajuste (No Fit, Potential Fit, Good Fit) para ordenar candidaturas, siempre que se acompañe de revisión humana dado su bajo rendimiento.
- Proyecto académico o de investigación sobre parseo de currículums: el repositorio sirve como referencia reproducible de un pipeline completo (NER, clasificación de categoría y ajuste frente a oferta), con código asociado en GitHub.
- Prototipado de asistentes de contratación internos: los modelos pueden integrarse en una aplicación de demostración para explorar UX de lectura y ranking de currículums sin necesidad de entrenar desde cero.
- Análisis exploratorio de conjuntos de currículums: la combinación de los tres modelos permite etiquetar, categorizar y puntuar un lote de currículums para estudios de distribuciones de categorías o de calidad de ajuste.
- Filtrado previo en procesos de selección con supervisión humana: el clasificador de categorías puede funcionar como primer filtro de bajo coste, mientras que el cross-encoder queda relegado a una segunda fase revisada manualmente.

## Benchmarks y rendimiento

| Modelo | Conjunto de prueba | Accuracy | Macro-F1 |
|---|---|---:|---:|
| BiLSTM-CRF | 21 currículums | no disponible | 0,474 |
| Cross-encoder | 1.759 pares | 0,433 | 0,347 |
| DistilBERT | 249 currículums | 0,839 | 0,825 |

## Requisitos de hardware
- VRAM estimada: no disponible para los tres modelos; el tamaño total del repositorio es de 0,4 GB, lo que sugiere que la inferencia cabe en GPU de consumo, pero no se detalla el reparto por componente.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: sí, previsiblemente, dado el tamaño del repositorio (0,4 GB), aunque el autor no lo especifica.
- Opciones de despliegue: la model card documenta la descarga con `hf download Seif-Amjad/resumind-models --local-dir models` y el uso desde el código del proyecto en GitHub; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ResuMind models (BiLSTM-CRF + cross-encoder + DistilBERT) | Paquete de NER, clasificación y ranking de currículums | no disponible | Macro-F1 0,474 (NER), accuracy 0,433 (ajuste), accuracy 0,839 (categoría) | no disponible | Hugging Face, 0 descargas, 0 likes |
| `cross-encoder/ms-marco-MiniLM-L-6-v2` | Cross-encoder genérico de reordenamiento | no disponible en la información | no disponible en la información | no disponible en la información | Hugging Face (checkpoint base citado por el autor) |
| `distilbert-base-uncased` | Clasificador de texto en inglés destilado | no disponible en la información | no disponible en la información | no disponible en la información | Hugging Face (checkpoint base citado por el autor) |

La comparación se limita a los checkpoints base citados por el autor; no se dispone de datos de modelos alternativos específicos de parseo de currículums en la información proporcionada.

## Limitaciones y advertencias
- El cross-encoder tiene un rendimiento bajo: su accuracy de 0,433 sobre 1.759 pares está por debajo del 48,7% que se obtendría respondiendo siempre "No Fit", según reconoce el propio autor.
- El BiLSTM-CRF logra un macro-F1 de 0,474 sobre solo 21 currículums, una muestra muy pequeña que impide extraer conclusiones sobre su generalización.
- Los modelos solo leen currículums en inglés y no han sido probados en decisiones reales de contratación; el autor advierte explícitamente de que no deben usarse para rechazar candidatos.
- La licencia no está declarada en la información disponible, por lo que no se puede confirmar si se permite el uso comercial.
- No se documenta la longitud de contexto, los parámetros totales ni los tipos de cuantización, lo que dificulta evaluar su integración en producción.
- Riesgo de alucinación y sesgos: no se documentan análisis específicos en la model card.
- El repositorio tiene 0 descargas y 0 likes, lo que indica ausencia de validación por parte de la comunidad.

## Enlaces
- Hugging Face: https://huggingface.co/Seif-Amjad/resumind-models
- Código en GitHub: https://github.com/Seif-Amjad/Resume-Parser
- Conjunto Resume Dataset (Kaggle, snehaanbhawal): citado en la model card sin URL explícita.
- Conjunto Resume Entities for NER (Kaggle, DataTurks): citado en la model card sin URL explícita.
- Conjunto `resume-job-description-fit` (Hugging Face, cnamuangtoun): citado en la model card sin URL explícita.
