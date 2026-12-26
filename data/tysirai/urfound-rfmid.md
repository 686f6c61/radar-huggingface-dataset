# tysirai/UrFound-RFMiD

## Resumen

UrFound-RFMiD es un modelo de clasificación multilabel de imagen médica publicado por TysirAI (usuario `tysirai` en Hugging Face) que aplica el modelo fundacional de retina UrFound al conjunto de datos RFMiD (Retinal Fundus Multi-disease Image Dataset). No es una generación de texto ni un modelo de lenguaje: su interfaz es exclusivamente de imagen a logits/probabilidades, con una entrada `images` y dos salidas, `multilabel:logits` y `multilabel:probs`.

El modelo se distribuye como un modelo gestionado (`hosted`) dentro del ecosistema propio de la librería `tysirai`, y se carga mediante `tysirai.load("hf://tysirai/UrFound-RFMiD@v1")`. Se apoya en el artículo UrFound (Yu et al., MICCAI 2024), que propone modelos fundacionales de retina mediante modelado enmascarado guiado por conocimiento; los pesos originales proceden del repositorio de ese trabajo.

Su relevancia es acotada pero clara: ofrece una cabecera de clasificación multilabel evaluada sobre el split de test de RFMiD con un AUROC medio declarado de 91,89, publicada bajo licencia MIT y con resultados trazables a un tablero público de TysirAI. El repositorio es muy reciente (creado el 23 de diciembre de 2026), con 71 descargas y 0 likes, lo que indica un artefacto nuevo y poco validado por la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo fundacional de retina UrFound con cabecera de clasificación multilabel; la arquitectura interna no se detalla en la información disponible) |
| Parametros totales | No disponible (el recuento de parámetros de la plataforma no está verificado; no se infiere a partir de él) |
| Parametros activos | No aplica (no se declara arquitectura MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de imagen; no hay campo de idiomas informado) |
| Licencia | MIT (código y pesos); datos de entrenamiento: varios conjuntos públicos del artículo FLAIR y RFMiD bajo CC-BY-4.0 |
| Formato de pesos | Safetensors |
| Tarea | Clasificación de imagen multilabel en el ámbito médico (`medical/classification/multilabel`) |
| Entrada / salida | `images` (imagen) -> `multilabel:logits` (Tensor B×K), `multilabel:probs` (Tensor B×K, opcional) |
| Libreria | `tysirai` (modelo `hosted`) |
| Version | v1 |
| Tamano del repo | 0.0 GB declarado por la plataforma |

## Arquitectura y entrenamiento

La información disponible indica que el modelo deriva de UrFound, presentado en el artículo *UrFound: Towards Universal Retinal Foundation Models via Knowledge-Guided Masked Modeling* (Yu et al., MICCAI 2024). Esa familia de modelos fundamentales de retina se entrena con modelado enmascarado guiado por conocimiento, una variante del preentrenamiento auto-supervisado de tipo masked image modeling orientada a imágenes de fondo de ojo. Los pesos originales citados son `urfound_mm.pth`, del repositorio del autor del artículo.

El artefacto publicado por TysirAI añade una interfaz de clasificación multilabel ajustada sobre RFMiD, con la que se emiten K logits y sus probabilidades correspondientes por imagen y por etiqueta. Los datos de entrenamiento declarados combinan varios conjuntos públicos del artículo FLAIR para el preentrenamiento y RFMiD (licencia CC-BY-4.0) para la clasificación final. No se detallan en la información disponible el número de tokens o épocas, el tamaño del conjunto de entrenamiento, la resolución de entrada, la composición exacta del dataset ni si se aplicó RLHF, DPO o alguna técnica equivalente; en un modelo de clasificación de imagen no se espera este último tipo de ajuste. Tampoco se describe ninguna innovación técnica adicional específica de esta versión.

## Capacidades

- Clasificación multilabel de imágenes de fondo de ojo, con salidas de logits y probabilidades por etiqueta.
- Detección simultánea de múltiples hallazgos retinianos sobre una misma imagen (el modelo declara 29 métricas AUROC por etiqueta).
- Inferencia por lotes (`Tensor(B, K)`), apta para procesar conjuntos de imágenes.
- Transferencia desde un modelo fundacional de retina preentrenado con modelado enmascarado guiado por conocimiento.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión general de dominio abierto, tool calling, capacidades de agente ni modo de razonamiento explícito.
- No se informan capacidades multilingües ni de otro tipo; la entrada es únicamente imagen.

## Casos de uso

- Cribado automatizado de retinopatía diabética en estudios de fondo de ojo: el modelo emite probabilidades multiclase por etiqueta y, según los datos declarados, alcanza un AUROC específico de 97,99 en retinopatía diabética (etiqueta `dr`), lo que lo hace utilizable como primera capa de triaje.
- Triaje oftalmológico en atención primaria: con una sola pasada de inferencia por imagen se obtienen K probabilidades simultáneas, lo que permite priorizar pacientes con varias patologías potenciales en lugar de aplicar un clasificador binario por enfermedad.
- Segunda lectura en revisión de retinografía: integrado como verificación cruzada frente a la lectura del especialista, aprovechando etiquetas con AUROC alto declarado (retinosis pigmentaria 100,0; miopía 99,81; hemorragia retiniana 99,87).
- Sistemas de alerta temprana para maculopatía y degeneración macular: las etiquetas `armd` (98,27) y `mh` (97,93) presentan AUROC declarados altos, por lo que el modelo puede emplearse en pipelines de marcado de casos prioritarios.
- Procesamiento por lotes de biobancos de imágenes: la interfaz vectorizada `images` -> `Tensor(B, K)` permite clasificar cohortes completas de retinografías para etiquetado previo a estudios epidemiológicos.
- Documentación asistida y generación de informes estructurados: las probabilidades por etiqueta sirven como entrada a sistemas posteriores (no probabilísticos) que rellenen campos de informes clínicos, manteniendo al modelo como componente de percepción.
- Automatización de control de calidad de conjuntos de datos médicos: el modelo puede actuar como filtro para detectar imágenes cuyo patrón de probabilidades contradice las etiquetas declaradas en el dataset.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (todos marcados como no verificados), sobre el split de test de RFMiD (`tysirai/RFMiD-Cls`, revisión v1). Las métricas son AUROC por etiqueta y AUROC medio.

| Metrica | Valor |
|---|---|
| AUROC medio | 91,89 |
| AUROC dr (retinopatía diabética) | 97,99 |
| AUROC armd | 98,27 |
| AUROC mh | 97,93 |
| AUROC dn | 90,73 |
| AUROC mya | 99,81 |
| AUROC brvo | 93,88 |
| AUROC tsln | 95,79 |
| AUROC erm | 91,15 |
| AUROC ls | 96,09 |
| AUROC ms | 91,31 |
| AUROC csr | 98,45 |
| AUROC odc | 83,54 |
| AUROC crvo | 96,90 |
| AUROC tv | 80,56 |
| AUROC ah | 98,17 |
| AUROC odp | 88,85 |
| AUROC ode | 96,87 |
| AUROC st | 51,33 |
| AUROC aion | 90,53 |
| AUROC pt | 97,64 |
| AUROC rt | 99,75 |
| AUROC rs | 99,87 |
| AUROC crs | 98,18 |
| AUROC edn | 99,17 |
| AUROC rpec | 88,29 |
| AUROC mhl | 75,41 |
| AUROC rp | 100,00 |
| AUROC other | 76,51 |

Fuente declarada: tablero `tysirai/Retina-RFMiD-Leaderboard-results`, revisión `2026.1`, ejecución `b81df6c93fc2e7ec`. No se han publicado en la información disponible comparaciones con otros modelos ni métricas distintas de AUROC.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. La información proporcionada no especifica arquitectura ni número de parámetros, y la plataforma advierte de que el recuento de parámetros sin verificar no debe usarse para inferir el tamaño de los pesos ni la VRAM.
- GPU recomendadas: no disponible por la misma razón.
- Compatibilidad con GPU de consumo: no determinable con los datos disponibles; no debe asumirse.
- Opciones de despliegue: el modelo está pensado para la librería `tysirai` (`tysirai.load("hf://tysirai/UrFound-RFMiD@v1")`), marcado como `hosted`. En la información disponible no se documenta compatibilidad con vLLM, llama.cpp, Ollama, TGI ni con servidores de inferencia estándar, dado que el artefacto es un clasificador de imagen.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye referencias a modelos comparables de la misma categoría (clasificadores multilabel sobre RFMiD ni variantes de UrFound con resultados publicados). El propio UrFound original se cita como origen de los pesos, pero sin datos de rendimiento que permitan una comparación numérica.

| Modelo | Parametros | Contexto | Rendimiento en RFMiD | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/UrFound-RFMiD v1 | No disponible | No disponible | AUROC medio 91,89 (declarado, no verificado) | MIT | Hugging Face (repo safetensors, 71 descargas) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Los resultados de AUROC son declarados por el autor y están marcados como `verified: false` en el `model-index`; no se ha acreditado una reproducción independiente.
- El rendimiento es muy desigual por etiqueta: el AUROC declarado cae a 51,33 en `st`, 75,41 en `mhl`, 76,51 en `other` y 80,56 en `tv`. La media de 91,89 puede ocultar clases con comportamiento cercano al azar, especialmente en etiquetas poco frecuentes.
- Sesgos conocidos: no se documentan análisis de sesgo demográfico, por edad, sexo ni procedencia poblacional de las imágenes de fondo de ojo, lo que es crítico en aplicaciones clínicas.
- Riesgo de alucinación: no es aplicable en el sentido de generación de texto, pero sí hay riesgo de falsos positivos y falsos negativos en la clasificación; el modelo no aporte justificación ni localización de las lesiones, solo logits por etiqueta.
- Restricciones de licencia: el código y los pesos se liberan bajo MIT, pero los datos de entrenamiento tienen condiciones propias (conjuntos públicos de FLAIR y RFMiD bajo CC-BY-4.0). Deben revisarse las obligaciones de atribución de los datos de RFMiD antes de un uso derivado.
- No es un dispositivo médico ni está declarado como tal: no consta validación regulatoria, ensayo clínico ni aprobación sanitaria. Cualquier uso clínico directo requiere validación local adicional.
- El repositorio es muy reciente (creado el 23/12/2026), con 71 descargas y 0 likes; no hay evidencia de uso en producción ni informes de terceros.
- La información sobre arquitectura, resolución de entrada, preprocesado exigido y calibración de probabilidades está ausente, lo que dificulta su integración fiable en pipelines existentes.
- No hay soporte documentado para despliegue fuera del entorno `tysirai`, lo que puede limitar la portabilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/UrFound-RFMiD
- Tablero de resultados de referencia: https://huggingface.co/datasets/tysirai/Retina-RFMiD-Leaderboard-results/tree/2026.1
- Conjunto de evaluación: https://huggingface.co/datasets/tysirai/RFMiD-Cls
- Articulo original (Yu et al., UrFound, MICCAI 2024): no disponible como URL directa en la información proporcionada
- Codigo original de UrFound: https://github.com/yukkai/UrFound
- Pesos originales de UrFound: https://huggingface.co/yyyyk/UrFound/resolve/44c2700f9225518259cc18d1e3246478f20af8d0/urfound_mm.pth
