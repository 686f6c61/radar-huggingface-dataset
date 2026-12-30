# Sigua778/CaLM_CLAG

## Resumen

CaLM_CLAG (ID `Sigua778/CaLM_CLAG`) es un repositorio de código y datos publicado por el usuario Sigua778 en Hugging Face, no un modelo de lenguaje en el sentido habitual. El contenido de la model card describe un entorno de ejecución en Python basado en PyTorch y PyTorch Geometric, junto con un conjunto de datos para el entrenamiento de un sistema de recomendación de prescripciones de medicina tradicional china: 360 síntomas, 753 hierbas y 19.474 prescripciones de entrenamiento, además de grafos y matrices de fuerza causal entre síntomas y hierbas.

El problema que aborda es la predicción o recomendación de combinaciones de hierbas a partir de síntomas, apoyándose en grafos heterogéneos (síntoma-síntoma y hierba-hierba) y en embeddings generados por un LLM para síntomas y hierbas. La relevancia de este tipo de publicación es limitada: se trata de un repositorio de investigación con cero descargas y cero likes en el momento de la consulta, sin licencia declarada y sin metadatos de pipeline o idioma, por lo que debe tratarse como artefacto experimental.

No hay información sobre arquitectura de red más allá de las dependencias de PyTorch Geometric, ni sobre tamaño de parámetros, contexto o cuantización. Todo lo que sigue refleja únicamente lo disponible en la ficha y en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible; el repositorio usa PyTorch y PyTorch Geometric (grafos heterogéneos) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | No disponible (el repositorio contiene datos en CSV, NPY y PKL, no pesos de modelo) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo. Las dependencias listadas (`torch >= 1.8`, `torch-geometric`, `torch-sparse`, `numpy`, `pandas`, `scipy`, `scikit-learn`) apuntan a un sistema basado en aprendizaje profundo sobre grafos, coherente con los ficheros de datos: `ssgraph_T.npy` (grafo síntoma-síntoma), `hhgraph_T.npy` (grafo hierba-hierba), `sh_causal_structured.csv` y `hh_causal_structured.csv` (fuerzas causales S-H y H-H) y `prescript_smgcn.csv` (datos de prescripciones, lo que sugiere un modelo de convolución de grafos del tipo SMGCN).

Los datos de entrenamiento son prescripciones: 19.474 filas de entrenamiento, 3.443 de validación y 3.443 de prueba, sobre 360 síntomas y 753 hierbas. El repositorio incluye además embeddings de síntomas y hierbas generados por un LLM (`symptom_embeddings_new.pkl`, `enhanced_item_embeddings.pkl`), ficheros de interacción síntoma-hierba (`hr.txt`, `hr_one.txt`) y categorías (`user_category.txt`, `item_category.txt`). No se documenta el número de tokens, la composición del dataset ni el uso de técnicas como RLHF o DPO. El punto de entrada indicado es `python -u main.py`.

## Capacidades

- No es un modelo de generación de texto: no hay evidencia de generación de lenguaje, razonamiento, código o matemáticas.
- Aparentemente implementa recomendación de prescripciones de hierbas a partir de síntomas mediante grafos y embeddings.
- Utiliza grafos de interacción síntoma-síntoma y hierba-hierba, con señal de causalidad entre síntomas y hierbas.
- Emplea embeddings precomputados generados por un LLM para representar síntomas y hierbas.
- Soporte de tool calling: no disponible.
- Soporte de agentes o razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Investigación académica en recomendación de medicina tradicional china: el repositorio permite reproducir experimentos de predicción de combinaciones de hierbas a partir de 360 síntomas y 753 hierbas con particiones train/val/test ya definidas.
- Experimentación con grafos heterogéneos: los ficheros `ssgraph_T.npy` y `hhgraph_T.npy` sirven para probar variantes de convolución de grafos sobre relaciones síntoma-síntoma y hierba-hierba.
- Estudio de señal causal en recomendación: las matrices `sh_causal_structured.csv` y `hh_causal_structured.csv` permiten analizar cómo la fuerza causal entre ítems afecta a las predicciones.
- Integración de embeddings de LLM en sistemas de recomendación: los pickle de embeddings de síntomas y hierbas permiten comparar inicializaciones basadas en LLM frente a embeddings aprendidos desde cero.
- Reproducción de resultados por terceros: el conjunto de datos y el script `main.py` permiten validar resultados publicados, con 3.443 ejemplos de test para medir métricas de ranking.
- Prototipado de demos de recomendación herbácea: los datos `hr.txt` y `hr_one.txt` (interacciones síntoma-hierba y prescripciones de una sola hierba) permiten construir prototipos de búsqueda o recuperación de hierbas por síntoma.
- Docencia sobre sistemas de recomendación con grafos: el repositorio es autocontenido en cuanto a datos y dependencias, lo que facilita usarlo como ejemplo en cursos de la materia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La ficha del repositorio no incluye métricas; los ficheros de validación y test existen en el repositorio, pero los valores obtenidos no se documentan.

## Requisitos de hardware

- No se indica el tamaño del modelo, por lo que no es posible estimar VRAM de inferencia.
- Las dependencias son `torch >= 1.8`, `torch-geometric`, `torch-sparse`, `numpy`, `pandas`, `scipy` y `scikit-learn`; no se listan GPUs recomendadas.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no aplicables ni documentadas; la ejecución indicada es `python -u main.py`.
- Latencia y throughput: no disponibles.
- Se recomienda disponer de espacio en disco para el conjunto `data2/` (19.474 + 3.443 + 3.443 prescripciones, grafos `.npy` y embeddings `.pkl`); el tamaño exacto no se indica.

## Comparativa con modelos similares

No disponible. No se han facilitado datos de benchmarks, tamaño de parámetros ni licencia que permitan comparar este repositorio con alternativas de la misma categoría.

## Limitaciones y advertencias

- El repositorio tiene cero descargas y cero likes, sin licencia declarada ni metadatos de pipeline o idioma: no hay indicios de uso en producción ni de soporte.
- Al ser un dominio de medicina tradicional china, cualquier aplicación real requiere validación clínica; las recomendaciones generadas no deben considerarse consejo médico.
- La model card no especifica sesgos, limitaciones de contexto ni riesgos de alucinación; no hay modelo de lenguaje en sentido estricto, por lo que esos riesgos aplican sobre todo a los embeddings proporcionados por un LLM.
- Sin licencia declarada no se puede asumir permiso para uso comercial; debe consultarse con el autor antes de reutilizar el código o los datos.
- El conjunto de datos es pequeño y de dominio muy específico (360 síntomas, 753 hierbas), lo que limita la generalización fuera de ese vocabulario.
- No se documenta el número de parámetros ni los formatos de pesos, lo que impide planificar despliegues o cuantizaciones.
- Cualquier autorreferencia a etiquetas think del modelo no aplica en este caso, ya que no se mencionan en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Sigua778/CaLM_CLAG
- No se han encontrado en la información proporcionada otros enlaces a papers, blogs, repositorios de código ni demos.
