# segue/bidirlm-omni-2.5b-wolof10min-repair

## Resumen

`segue/bidirlm-omni-2.5b-wolof10min-repair` es un conjunto de tensores ajustados (fine-tuning parcial) sobre el modelo base `BidirLM/BidirLM-Omni-2.5B-Embedding`, un modelo multimodal de audio y texto orientado a recuperación audio-texto (audio-text retrieval). Lo publica el usuario `segue` con licencia Apache 2.0 y está pensado para el idioma wolof (`wo`), una lengua de bajos recursos.

No se distribuye como modelo completo: el repositorio contiene únicamente las capas modificadas durante el ajuste (53,5 M de parámetros, aproximadamente el 3 % del modelo), que sustituyen dos capas de proyección, las últimas 4 de las 24 capas del codificador de audio y la normalización final. El objetivo declarado es mejorar la recuperación audio-texto en lenguas africanas no vistas durante el ajuste, tanto en habla leída como espontánea, usando solo 44 clips (615,4 segundos) de FLEURS-train en wolof.

Su relevancia radica en que demuestra que un ajuste muy pequeño y de bajo coste sobre la interfaz de audio puede producir mejoras sustanciales en recuperación de voz en lenguas de bajos recursos: en WAXAL (19 lenguas africanas, habla espontánea) la métrica R@1 audio-texto pasa de 0,103 a 0,353, y en la tarea oficial de FLEURS (101 lenguas) el hit@5 audio-texto sube de 0,728 a 0,766.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo multimodal de audio y texto (base `BidirLM-Omni-2.5B-Embedding`); se ajustan 2 capas de proyección, las últimas 4 de 24 capas del codificador de audio y la layer norm final. La arquitectura interna detallada del backbone no está disponible en la información proporcionada |
| Parametros totales | 2.500 M (aproximado, según el nombre del modelo base); los tensores publicados suman 53,5 M (54 M según la model card), el 3 % del modelo |
| Parametros activos | No disponible (no se indica que sea un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Wolof (`wo`) como idioma de ajuste; el modelo base se evalúa en 101 lenguas (FLEURS) y 19 lenguas africanas (WAXAL) |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (bfloat16, 70 tensores, 53,5 M de parámetros); archivo `repair.safetensors` más `training_history.json` |

## Arquitectura y entrenamiento

El modelo es un ajuste parcial de `BidirLM/BidirLM-Omni-2.5B-Embedding` (revisión `447a6e31be61b84443144afda21374339ce408e6`). Los tensores publicados reemplazan dos capas de proyección, las últimas 4 de las 24 capas del codificador de audio y la normalización final; el modelo de lenguaje y la ruta de texto no se modifican. El repositorio ocupa 0,1 GB e incluye también `training_history.json` con la semilla, los datos y la pérdida en cada paso.

El ajuste se realizó con 44 clips de FLEURS-train en wolof (máximo 30 segundos por clip, 16 kHz, 615,4 segundos en total), cada uno emparejado con su transcripción. La función de pérdida es InfoNCE simétrico entre audio y transcripción con temperatura 0,05. Se usó AdamW con weight decay 0,01, tasa de aprendizaje de 1e-4 para el proyector y 2e-5 para las capas del codificador, calentamiento lineal durante el 5 % de los pasos y decaimiento lineal posterior. El entrenamiento duró 120 pasos con batch 24 y semilla 20260921; se publica el checkpoint del último paso sin selección.

## Capacidades

- Extracción de características (feature-extraction) y embeddings conjuntos de audio y texto para recuperación audio-texto.
- Recuperación audio-a-texto: dada una consulta hablada, devolver la transcripción correspondiente.
- Recuperación texto-a-audio en el modelo base (aunque la model card indica que esta dirección puede degradarse tras el ajuste en FLEURS).
- Generalización a lenguas africanas no vistas durante el ajuste, en habla leída y espontánea.
- Procesamiento de audio a 16 kHz con clips de hasta 30 segundos en el entrenamiento.
- No se documentan capacidades de generación de texto, tool calling, agentes, visión ni modo de razonamiento; el pipeline declarado es exclusivamente de extracción de características.

## Casos de uso

- Búsqueda de grabaciones por transcripción: indexar un archivo de audio en wolof y recuperar el segmento cuya transcripción coincide con una consulta hablada, gracias a que el modelo alinea audio y texto en un espacio común.
- Transcripción asistida por recuperación: en lugar de un sistema ASR completo, emparejar una consulta de voz con un corpus de transcripciones conocidas (por ejemplo, subtítulos de radio), usando la mejora de R@1 en habla espontánea (0,353 frente a 0,103).
- Archivado y catalogación de material oral en lenguas africanas de bajos recursos: construir un índice multimodal que permita localizar entrevistas o grabaciones por contenido hablado.
- Evaluación de modelos multilingües: usar este ajuste como referencia para medir cuánto mejora la recuperación de voz en lenguas africanas con muy pocos datos (615 segundos) frente al modelo base.
- Sistemas de accesibilidad para hablantes de wolof: permitir que una persona formule una consulta en voz alta y recupere documentos o pasajes de texto relacionados.
- Investigación en adaptación de bajo coste: replicar el esquema (ajuste de proyecciones y últimas capas del codificador de audio con InfoNCE) para otras lenguas de bajos recursos, dado que solo requiere decenas de minutos de audio.
- Filtrado y limpieza de datasets de voz: detectar pares audio-transcripción mal alineados comparando los embeddings del audio con los de su transcripción.

## Benchmarks y rendimiento

Resultados publicados en la model card, sin centrado, antes y después del ajuste (las lenguas de test distintas del wolof no se usaron en el ajuste):

| Test | Modelo base | Ajustado | Semillas |
|---|---|---|---|
| Tarea oficial FLEURS, 101 lenguas, audio-to-text hit@5 | 0,728 | 0,766 | una semilla |
| WAXAL, 19 lenguas africanas, habla espontánea, audio-to-text R@1 | 0,103 | 0,353 | una semilla |

La model card señala que BidirLM es la excepción entre los modelos ajustados: su ganancia audio-a-texto es la más pequeña y, en la tarea oficial de FLEURS, la media text-to-audio baja 0,030 tras el ajuste.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. El modelo base tiene unos 2.500 M de parámetros, por lo que en bfloat16 requiere aproximadamente 5 GB solo para pesos; el repositorio publicado (0,1 GB) no ejecuta por sí solo, pues necesita cargar el modelo base completo.
- GPU recomendadas: no disponible.
- ¿Cabe en GPU de consumo?: no disponible.
- Opciones de despliegue: la model card solo documenta la carga mediante `AutoModel.from_pretrained(..., trust_remote_code=True)` con la revisión indicada y la sobreescritura de tensores con `safetensors.torch.load_file`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se han proporcionado datos de otros modelos comparables con parámetros y benchmarks detallados. La model card menciona que se evaluó Jina nano (modelo ajustado) en recuperación por significado entre lenguas, donde el modelo ajustado queda por debajo de un pipeline de transcripción, pero sin cifras comparativas completas.

| Modelo | Parámetros | Contexto | Rendimiento (FLEURS audio-to-text hit@5) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `segue/bidirlm-omni-2.5b-wolof10min-repair` | 2.500 M (ajuste de 53,5 M) | No disponible | 0,766 | Apache 2.0 | Hugging Face (requiere el modelo base) |
| `BidirLM/BidirLM-Omni-2.5B-Embedding` (base) | 2.500 M (aprox.) | No disponible | 0,728 | Apache 2.0 | Hugging Face |
| Jina nano (ajustado) | No disponible | No disponible | No disponible (la card solo indica que queda por debajo de un pipeline de transcripción en recuperación semántica) | No disponible | No disponible |

## Limitaciones y advertencias

- Se publica una única semilla; no hay estimación de varianza en los resultados.
- El ajuste cubre solo el wolof como lengua de entrenamiento.
- Las ganancias se miden en recuperación de la transcripción de una consulta hablada; la recuperación por significado entre lenguas solo se probó para Jina nano, donde el ajustado queda por debajo de un pipeline de transcripción.
- Todos los corpus de evaluación son públicos, por lo que el modelo base pudo haberlos visto durante el preentrenamiento (riesgo de contaminación de benchmarks).
- La modalidad texto-a-audio se degrada en FLEURS (caída media de 0,030) tras el ajuste.
- Advertencia de privacidad y consentimiento: la model card señala que estos idiomas se hablan más de lo que se escriben y que un sistema que busca en voz puede indexar grabaciones de personas que no consintieron; recomienda medirlo con las voces de los propios usuarios antes de desplegar.
- No es un modelo completo: sin el base en la revisión especificada y la sobreescritura correcta de tensores (con los nombres de módulo coincidentes), no funcionará.
- Licencia Apache 2.0 heredada del modelo base; no se indican restricciones adicionales para uso comercial.
- No hay datos sobre sesgos, alucinación generativa (el pipeline es de extracción de características) ni límites de longitud de contexto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/segue/bidirlm-omni-2.5b-wolof10min-repair
- Modelo base: https://huggingface.co/BidirLM/BidirLM-Omni-2.5B-Embedding
- Revisión del modelo base usada en la carga: `447a6e31be61b84443144afda21374339ce408e6`
- Paper: en revisión según la model card; no disponible enlace.
- No se han proporcionado otros enlaces (repositorios, demos o blogs).
