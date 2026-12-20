# RationAI/tissue-classification-h-optimus-0

## Resumen

`RationAI/tissue-classification-h-optimus-0` es una cabeza de clasificación lineal (linear probe) que etiqueta teselas de imágenes histopatológicas H&E en una de siete clases de tejido: nervio, sangre, tejido conectivo, grasa, epitelio, músculo y "otros". El modelo lo desarrolla RationAI (Universidad Masaryk) y opera sobre los embeddings congelados de 1536 dimensiones del codificador de visión `bioptimus/H-optimus-0`, por lo que no se distribuye un modelo completo de extremo a extremo: el repositorio contiene únicamente la capa lineal (7 × 1536 pesos más sesgo, unos 43 KB en `safetensors`).

Su relevancia práctica reside en que permite segmentar mapas de tejido en imágenes de portaobjetos completas (whole-slide images) con un coste de entrenamiento mínimo, reutilizando un codificador fundacional de patología ya preentrenado. La cabeza se entrenó sobre aproximadamente 1,57 millones de teselas de 138 portaobjetos H&E procedentes de cuatro fuentes (TCGA, Instituto de Oncología Masaryk, Hospital Universitario de Brno y Universidad Médica de Graz) y alcanza un macro-F1 de 0,896 en un conjunto de test retenido de 35 portaobjetos, en empate estadístico con el mismo protocolo aplicado sobre Virchow2 (0,893).

Es un componente especializado para investigación en patología computacional, no un modelo de propósito general: requiere acceso a H-optimus-0 para calcular los embeddings y está marcado explícitamente como "solo uso en investigación, no para diagnóstico clínico".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador lineal (linear probe) sobre embeddings congelados de H-optimus-0 (ViT); librería `timm` |
| Parametros totales | 10.759 en la cabeza (7 × 1536 pesos + 7 sesgos); el codificador H-optimus-0 se distribuye por separado |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión; entrada de 224 × 224 px RGB) |
| Tipos de cuantizacion | No disponible en la información proporcionada; la model card usa fp16 autocast en GPU para el codificador y fp32 para la capa lineal |
| Idiomas soportados | No disponible (no es un modelo de lenguaje; las etiquetas de clase están en inglés) |
| Licencia | MIT (la cabeza); H-optimus-0 se licencia aparte por Bioptimus bajo Apache-2.0 |
| Formato de pesos | `safetensors` |

## Arquitectura y entrenamiento

La cabeza es una única capa lineal que proyecta el vector CLS de 1536 dimensiones de H-optimus-0 a 7 logits de clase. El codificador permanece congelado: no hay fine-tuning del transformer de visión, solo entrenamiento de la proyección final. El preprocesado usa teselas RGB de 224 × 224 px con un paso (stride) de 112 px, es decir, 50 % de solapamiento, leídas del nivel de pirámide más cercano a 0,5 µm/px sin remuestreo, y normalización con media (0,707223, 0,578729, 0,703617) y desviación típica (0,211883, 0,230117, 0,177517).

El entrenamiento se realizó con L-BFGS a lote completo y entropía cruzada ponderada por clase, con un weight decay de 1e-3 seleccionado mediante validación cruzada agrupada de 5 pliegues (macro-F1 medio de validación 0,876). Las etiquetas derivan de anotaciones poligonales: una tesela recibe una clase cuando la anotación cubre suficiente superficie, con umbrales por clase (tejido conectivo 0,4; grasa 0,6; epitelio 0,2; músculo 0,5; otros 0,5; nervio y sangre cualquier solapamiento) y un requisito adicional de al menos un 20 % de tejido en la tesela. El conjunto de entrenamiento abarca unos 20 órganos y escáneres de Aperio, Zeiss y otros fabricantes.

## Capacidades

- Clasificación de teselas histopatológicas H&E en 7 clases: Nerve, Blood, Connective-Tissue, Fat, Epithelium, Muscle y Other.
- Generación de mapas de clase a nivel de portaobjetos completo cuando se combina con el pipeline de la CLI del repositorio de GitHub (máscara de tejido, teselado, embeddings, cabeza y mapas de clase).
- Evaluación contra anotaciones GeoJSON mediante el mismo repositorio.
- Extracción de embeddings de 1536 dimensiones (proporcionada por H-optimus-0, no por esta cabeza).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión general ni audio: es un clasificador de imagen de dominio específico.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Análisis de portaobjetos completos en investigación oncológica: el pipeline tesela la WSI, calcula embeddings con H-optimus-0 y aplica esta cabeza para producir mapas de tejido que cuantifican la proporción de epitelio, estroma o grasa en cada sección.
- Control de calidad de cohortes histológicas: detectar automáticamente teselas sin tejido útil o con artefactos, clasificándolas como "Other", antes de alimentar modelos aguas abajo.
- Enriquecimiento de datasets para entrenamiento: etiquetar millones de teselas de archivos TCGA y de hospitales con un coste de cómputo reducido (solo inferencia del codificador más una multiplicación de matrices de 1536 × 7).
- Segmentación de regiones de interés para patólogos: generar mapas de clase superpuestos sobre la WSI que permitan localizar rápidamente áreas de epitelio o músculo en secciones de gran tamaño.
- Evaluación comparativa de codificadores fundacionales: la cabeza sirve como sonda reproducible para comparar H-optimus-0 frente a Virchow2 con el mismo protocolo, como demuestra la propia model card.
- Filtrado previo en pipelines de diagnóstico asistido (en fase de investigación): reducir el número de teselas que llegan a un modelo posterior más costoso descartando las clases irrelevantes para la tarea.
- Docencia y validación metodológica: ejemplo completo y ligero de linear probing sobre un modelo fundacional de patología, con CLI y métricas reproducibles.

## Benchmarks y rendimiento

Conjunto de test retenido de 35 portaobjetos (TCGA 20, Hospital Universitario de Brno 6, Instituto de Oncología Masaryk 5, Universidad Médica de Graz 4), con partición agrupada. Métricas sobre teselas anotadas; Virchow2 se incluye como referencia con la misma sonda, teselas, etiquetas y protocolo.

| Metrica | H-optimus-0 (esta cabeza) | Virchow2 |
|---|---|---|
| Macro F1 | 0,896 | 0,893 |
| Exactitud media por portaobjeto | 0,946 | 0,950 |
| Exactitud mediana por portaobjeto | 0,981 | 0,979 |
| Peor exactitud por portaobjeto | 0,598 | 0,617 |

F1 por clase:

| Clase | H-optimus-0 | Virchow2 |
|---|---|---|
| Nerve | 0,918 | 0,916 |
| Blood | 0,949 | 0,972 |
| Connective-Tissue | 0,805 | 0,746 |
| Fat | 0,939 | 0,949 |
| Epithelium | 0,747 | 0,759 |
| Muscle | 0,930 | 0,927 |
| Other | 0,985 | 0,980 |

La diferencia media emparejada de exactitud por portaobjeto (H-optimus-0 − Virchow2) es de −0,005, con intervalo de confianza bootstrap del 95 % de [−0,022, +0,010]: ambos modelos están estadísticamente empatados.

## Requisitos de hardware

- La cabeza en sí ocupa unos 43 KB y puede ejecutarse en CPU sin problema; el coste real está en el codificador H-optimus-0.
- El ejemplo de la model card ejecuta H-optimus-0 en GPU con `torch.autocast` en fp16; no se especifica VRAM exacta en la información disponible.
- GPU recomendadas: no disponibles en la información proporcionada; por el tamaño típico de un ViT base de patología, cabría esperar ejecución cómoda en GPU de consumo con suficiente VRAM, pero el dato no está confirmado en la model card.
- Opciones de despliegue: `timm` con `hf-hub:bioptimus/H-optimus-0` y carga de la cabeza con `safetensors`; el repositorio de GitHub incluye una CLI (`python -m inference predict`) para el pipeline completo de WSI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / entrada | Rendimiento (macro F1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| RationAI/tissue-classification-h-optimus-0 | Cabeza lineal sobre H-optimus-0 | 10.759 (cabeza) | Teselas 224 × 224 px | 0,896 | MIT (cabeza); Apache-2.0 (H-optimus-0) | Hugging Face + GitHub |
| Sonda lineal equivalente sobre Virchow2 | Cabeza lineal sobre Virchow2 | No disponible | Teselas 224 × 224 px | 0,893 | No disponible | No disponible como repositorio propio |
| H-optimus-0 (codificador base) | ViT fundacional de patología | No disponible en la información | Teselas 224 × 224 px, embedding de 1536 d | No aplica (es el codificador) | Apache-2.0 | Hugging Face (`bioptimus/H-optimus-0`) |

## Limitaciones y advertencias

- Solo uso en investigación: la model card indica explícitamente "Not for clinical diagnosis"; no debe emplearse en decisiones clínicas sin validación regulatoria.
- Cobertura limitada de órganos y laboratorios: los datos de entrenamiento provienen de 138 portaobjetos de cuatro fuentes y unos 20 órganos; el modelo no se ha validado en cohortes externas.
- Solo conoce 7 clases: cualquier otro tejido se asigna a "Other" o a la clase más cercana, lo que puede introducir errores sistemáticos en tejidos no representados.
- Clases con rendimiento más bajo: Epithelium (F1 0,747) y Connective-Tissue (F1 0,805) son las más débiles; la peor exactitud por portaobjeto cae a 0,598, lo que indica variabilidad entre diapositivas.
- Dependencia externa: el repositorio no es autónomo; sin acceso a H-optimus-0 no se pueden calcular los embeddings y la cabeza es inutilizable.
- Licencias diferenciadas: la cabeza es MIT, pero H-optimus-0 se licencia por separado bajo Apache-2.0; hay que cumplir ambas al desplegar.
- Riesgo de alucinación no aplica en el sentido de modelos generativos, pero sí existe riesgo de clasificación errónea en teselas ambiguas o con artefactos de tinción y escaneo.

## Enlaces

- Hugging Face: https://huggingface.co/RationAI/tissue-classification-h-optimus-0
- Codificador base H-optimus-0: https://huggingface.co/bioptimus/H-optimus-0
- Repositorio GitHub (rama de la cabeza): https://github.com/RationAI/tissue-classification/tree/h-optimus-0-head-v1
- Repositorio GitHub (raíz): https://github.com/RationAI/tissue-classification
