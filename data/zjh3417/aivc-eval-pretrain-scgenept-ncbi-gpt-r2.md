# zjh3417/aivc-eval-pretrain-scgenept-ncbi-gpt-r2

## Resumen

AIVC-Eval pretrain-scgenept-ncbi-gpt-r2 es un artefacto de investigación publicado por el usuario zjh3417 en Hugging Face, no un modelo de lenguaje generativo al uso. Contiene un fichero de embeddings de genes en formato pickle (`gene_embeddings/NCBI_gene_embeddings-gpt3.5-ada.pickle`, 460.797.248 bytes) generado a partir de la base de datos NCBI y de la metodología scGenePT, empaquetado bajo el marco AIVC-Eval para reproducibilidad académica.

El artefacto está pensado para evaluaciones de preentrenamiento y para servir como "prior" o representación previa en pipelines de biología computacional de célula única. Su relevancia es acotada: no se trata de un modelo con pesos de transformer entrenados para generación de texto, sino de un volcado de embeddings y configuración asociada. La model card remite a un dataset de fuentes (`aivc-eval-dataset-sources`) para atribuciones y términos de uso.

No hay información sobre arquitectura de red, tamaño en parámetros, longitud de contexto ni idiomas soportados, porque el objeto publicado no es un modelo generativo. Cualquier uso debe atenerse a los términos upstream de scGenePT y NCBI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (artefacto de embeddings, no modelo generativo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (términos upstream de scGenePT y NCBI) |
| Formato de pesos | pickle (Python) |
| Tamano del repo | 0,5 GB |
| Fichero principal | `gene_embeddings/NCBI_gene_embeddings-gpt3.5-ada.pickle` (460.797.248 bytes) |
| SHA-256 del fichero | `fd297510ddd3040744033fde0b0f2cf15a40ac8b2fd2fb02f10667295e55c862` |
| Pipeline declarado | no disponible |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

No se dispone de información sobre arquitectura de red neuronal, número de tokens de entrenamiento, composición del dataset, ni fases de RLHF o DPO. El artefacto publicado es un fichero pickle que contiene embeddings de genes derivados del modelo gpt3.5-ada (según el nombre del fichero) y de la base de datos NCBI, siguiendo la metodología del proyecto scGenePT (zou-group).

La model card indica únicamente que se trata de checkpoints, priors y configuración asociada para reproducibilidad académica, y que las atribuciones de estudio y modelo están en el dataset de fuentes. No se documentan innovaciones técnicas de entrenamiento ni detalles de la generación de embeddings en la información proporcionada.

## Capacidades

- Almacenamiento de embeddings de genes en formato pickle para su uso como representación previa (prior) en tareas de biología computacional.
- Base para evaluaciones de preentrenamiento dentro del marco AIVC-Eval.
- Integración con pipelines de scGenePT (proyecto upstream) para análisis de expresión génica de célula única.
- No dispone de generación de texto, razonamiento, código ni matemáticas: no es un modelo de lenguaje.
- No se documenta soporte de tool calling, function calling ni agentes.
- No se documentan capacidades multilingües.
- No se documentan capacidades de visión ni audio.

## Casos de uso

- Reproducibilidad académica: cargar el pickle con `pickle.load` en un entorno Python para replicar experimentos de scGenePT que dependan de los embeddings de NCBI con gpt3.5-ada.
- Evaluación comparativa de preentrenamiento: usar el artefacto como referencia fija (baseline) en la suite AIVC-Eval para contrastar representaciones génicas alternativas.
- Anotación de tipos celulares: emplear los embeddings como espacio latente de genes para tareas de clasificación o agrupamiento en datos de célula única, siempre que el pipeline downstream esté adaptado al formato pickle.
- Análisis de expresión génica: alimentar modelos de integración de datos single-cell con las representaciones previas para tareas de imputación o transferencia de etiquetas.
- Trazabilidad y auditoría de datos: verificar la integridad del fichero mediante el SHA-256 publicado antes de incorporarlo a un pipeline de producción científica.
- Docencia e investigación en bioinformática: servir como material de partida para prácticas sobre embeddings de genes y su uso en modelos fundacionales de biología.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No aplica inferencia de red neuronal: el artefacto es un pickle de embeddings de 0,5 GB que se carga en memoria RAM.
- RAM estimada: aproximadamente 0,5-1 GB para cargar el fichero completo, dependiendo de la expansión en memoria de las estructuras Python.
- GPU: no necesaria para la carga; solo si el pipeline downstream que consume los embeddings requiere aceleración.
- Cabe en cualquier equipo consumer con al menos 2 GB de RAM libre.
- Opciones de despliegue: scripts Python con `pickle`, integración en pipelines de scGenePT; no aplican vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; dependen exclusivamente del pipeline downstream.

## Comparativa con modelos similares

| Artefacto | Tipo | Tamano | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aivc-eval-pretrain-scgenept-ncbi-gpt-r2 | Embeddings de genes | 0,5 GB | pickle | other (upstream scGenePT/NCBI) | Hugging Face, 0 descargas |
| Embeddings scGenePT originales | Embeddings de genes | no disponible | no disponible | según proyecto scGenePT | Repositorio zou-group/scGenePT |
| Modelos fundacionales single-cell (p. ej. scGPT) | Modelo generativo de célula única | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparables en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no responde a prompts.
- El formato pickle es inseguro para cargar ficheros de origen no verificado; conviene validar el SHA-256 antes de deserializar.
- La licencia "other" remite a los términos upstream de scGenePT y NCBI; es necesario revisar ambas fuentes antes de cualquier uso comercial.
- No se documentan sesgos, pero los embeddings heredan los sesgos y coberturas de la base de datos NCBI y del modelo gpt3.5-ada empleado para generarlos.
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí de representaciones poco fiables para genes con escasa cobertura en NCBI.
- Sin descargas ni likes: no hay evidencia de uso comunitario ni validación externa.
- No se especifican idiomas, contexto ni cuantizaciones porque no aplican al artefacto.
- Fecha de creación declarada en 2026, lo que puede indicar metadatos inconsistentes; conviene verificar la procedencia antes de usarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/zjh3417/aivc-eval-pretrain-scgenept-ncbi-gpt-r2
- Dataset de fuentes AIVC-Eval: https://huggingface.co/datasets/zjh3417/aivc-eval-dataset-sources
- Repositorio upstream scGenePT: https://github.com/zou-group/scGenePT
- Términos y descargo de NCBI: https://www.ncbi.nlm.nih.gov/About/disclaimer.html
