# spatkar94/OncoBERT

## Resumen

OncoBERT es un modelo de representación de perfiles de mutaciones somáticas desarrollado por spatkar94 (autor individual, con colaboradores académicos citados en el preprint). No es un modelo de lenguaje: es un codificador tipo Set Transformer que transforma el estado mutacional de 200 genes en un vector de 128 dimensiones por muestra, más logits de reconstrucción por gen. Resuelve el problema de obtener representaciones densas y transferibles de datos genómicos oncológicos dispersos, donde cada paciente solo presenta alteraciones en una fracción pequeña de genes.

El modelo se entrena de forma auto-supervisada sobre el subconjunto curado shared-200 de AACR Project GENIE v20, con 127.061 muestras de 115.984 pacientes y un split disjunto por paciente. La arquitectura es deliberadamente compacta: 4.771.075 parámetros en FP32, ocho capas Transformer, ocho cabezas de atención, anchura oculta de 128 y feed-forward de 2.048, sin embeddings posicionales (el orden de genes es fijo y la identidad se codifica por embedding aprendido).

Es relevante ahora porque propone una alternativa ligera y reproducible a los enfoques de foundation models genómicos de gran escala, con pesos abiertos bajo Apache 2.0, vocabulario de genes explícito y flujos de reproducibilidad publicados. Su utilidad principal es la extracción de características para modelos downstream (clasificación de tipo tumoral, supervivencia, retrieval entre pacientes), no la generación de texto ni la predicción clínica directa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Set Transformer (encoder sin embeddings posicionales, con token CLS aprendido) |
| Parametros totales | 4.771.075 (FP32) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 200 genes por muestra (vocabulario fijo shared-200) |
| Tipos de cuantizacion | no disponible (checkpoint publicado en FP32) |
| Idiomas soportados | no aplica (entrada numérica de estados génicos, no texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carga mediante loader PyTorch personalizado incluido en el repo) |

## Arquitectura y entrenamiento

Cada gen se representa como la suma de un embedding de identidad génica aprendido y un embedding de estado aprendido (tres estados: wild type, mutado sin asignación de pérdida de función y mutado con pérdida de función). El encoder apila ocho capas Transformer con ocho cabezas, hidden width 128, feed-forward 2.048 y dropout 0.1, e incorpora un token CLS aprendido. No usa embeddings posicionales, lo que es coherente con un conjunto de genes de orden fijo y sin estructura secuencial. La salida son logits de estado por gen `[batch, 200, 3]` y un embedding CLS `[batch, 128]`.

El preentrenamiento es de tipo masked modeling: en cada muestra se enmascaran 30 de los 200 estados génicos de forma uniforme, se conservan las identidades de los genes y se minimiza entropía cruzada no ponderada solo sobre las entradas enmascaradas. Los datos provienen del subconjunto shared-200 de AACR Project GENIE v20 con anotaciones LoGoFunc v2 (con precedencia de llamadas exactas LoGoFunc y reglas para frameshift, nonsense, splice-site y translation-start-site). Las alteraciones de número de copias se excluyeron. El split es disjunto por paciente: 101.774 muestras de entrenamiento (92.854 pacientes), 12.708 de validación (11.624 pacientes) y 12.579 de test (11.506 pacientes). Se usó semilla 42, batch 64, AdamW con learning rate y weight decay de 1e-4, y el checkpoint liberado corresponde a la época 60 seleccionada por mínima pérdida de reconstrucción en validación. No se menciona RLHF ni DPO, algo esperable en un modelo de representación y no generativo.

## Capacidades

- Extracción de características: genera embeddings de muestra de 128 dimensiones y logits de estado génico por gen.
- Reconstrucción de estados enmascarados: predice el estado de genes no observados a partir del contexto mutacional del resto del panel.
- Representación de perfiles de mutaciones somáticas con tres estados y tratamiento explícito de pérdida de función.
- Agregación a nivel de paciente: permite promediar embeddings CLS no enmascarados entre muestras elegibles de un mismo paciente.
- Soporte de máscara booleana para genes no perfilados o ausentes (no se codifican como wild type).
- Retrieval entre muestras y clasificación downstream mediante probes congelados (resultados reportados en clases tumorales GENIE y TCGA).
- No soporta tool calling, function calling, agentes, generación de texto, visión, audio ni capacidades multilingües: la entrada y la salida son tensores numéricos.

## Casos de uso

- Clasificación de tipo tumoral a partir de perfiles mutacionales: se congelan los embeddings CLS de 128 dimensiones y se entrena una regresión logística o un MLP ligero encima; los benchmarks del autor reportan top-1 retrieval del 25,1% en 87 clases GENIE y del 36,9% en 33 clases TCGA con validación agrupada por paciente.
- Modelado de supervivencia retrospectivo: los embeddings pueden alimentar modelos de Cox específicos de cohorte, como los publicados en los benchmarks GENIE y MSK-CHORD del repositorio del proyecto.
- Búsqueda de pacientes similares (patient matching): el espacio de 128 dimensiones permite retrieval por similitud coseno para identificar cohortes con patrones mutacionales comparables en estudios observacionales.
- Preentrenamiento como inicialización para modelos downstream: al ser un checkpoint pequeño (4,7 M de parámetros), sirve como encoder base en pipelines de investigación que necesitan una representación compacta antes de ajustar tareas específicas.
- Imputación exploratoria de estados génicos: los logits de reconstrucción permiten estimar el estado probable de genes no perfilados, útil en controles de calidad y análisis de cobertura de paneles.
- Benchmarking de metodologías de representación genómica: el vocabulario exacto, el split disjunto por paciente y las métricas fijas lo convierten en una línea base reproducible para comparar nuevos encoders.
- Análisis de asociación gen-tumor en estudios de agregación: los embeddings por muestra y por paciente facilitan análisis de clustering no supervisado sobre grandes cohortes públicas.

## Benchmarks y rendimiento

Resultados reportados por el autor en el split de test de GENIE, sobre 377.370 entradas enmascaradas fijas:

| Metrica | Valor |
|---|---:|
| Three-state macro AUPRC | 0,4781 |
| Per-gene WT-vs-mutated macro AUPRC | 0,1973 |
| Three-state balanced accuracy | 39,57% |
| Three-state top-1 accuracy | 97,29% |
| Masked reconstruction cross-entropy | 0,1134 |
| Average precision WT | 0,9930 |
| Average precision mutado sin LOF | 0,1628 |
| Average precision LOF | 0,2785 |

Resultados downstream con probes congelados:

| Tarea | Metrica | Valor |
|---|---|---:|
| GENIE, 87 clases amplias de cáncer | Top-1 retrieval a nivel de muestra | 25,1% |
| TCGA, 33 clases amplias de cáncer | Top-1 retrieval a nivel de muestra (5-fold, agrupado por paciente) | 36,9% |

Advertencia de interpretación: el wild type representa el 97,16% de las entradas enmascaradas del test, por lo que la accuracy top-1 del 97,29% está dominada por la clase mayoritaria y no refleja el rendimiento en estados mutados. Las métricas de balanced accuracy (39,57%) y de average precision por clase son las informativas para mutaciones raras. No se han publicado comparaciones directas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en FP32 para los 4,77 M de parámetros, más el overhead de activaciones y del vocabulario de genes; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; una RTX 3060, RTX 4090, T4 o incluso CPU son suficientes. No requiere A100 ni H100.
- Cabe en GPU consumer: sí, en todas las gamas actuales, y también en CPU para inferencia por lotes moderados.
- Opciones de despliegue: el repositorio incluye un loader PyTorch personalizado (`inference.load_model`) y un `requirements.txt`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera un throughput alto en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada. La model card no incluye comparaciones con otros encoders de mutaciones somáticas ni con foundation models genómicos. Como referencia estructural, las alternativas habituales en esta categoría serían encoders de variantes o de expresión génica de mayor tamaño, pero no se aportan parámetros, contexto ni licencias de esos modelos en la documentación disponible, por lo que no se presenta tabla comparativa.

## Limitaciones y advertencias

- El vocabulario está restringido a 200 genes: cualquier alteración fuera de ese panel se ignora por completo.
- No codifica alteraciones de número de copias ni detalles a nivel de variante (solo tres estados agregados por gen).
- Los genes no perfilados o ausentes no pueden codificarse como wild type; deben enmascararse, lo que condiciona la comparabilidad entre muestras con distinta cobertura.
- El rendimiento en estados mutados es bajo en términos absolutos: balanced accuracy del 39,57% y AUPRC de 0,1973 en la tarea binaria WT-vs-mutado.
- La accuracy top-1 del 97,29% está inflada por el desbalance extremo (97,16% de wild type) y no debe citarse como rendimiento global.
- El rendimiento de transferencia puede variar según tipo de cáncer, plataforma de secuenciación, institución y pipeline de anotación de variantes.
- Uso previsto exclusivamente de investigación: diagnóstico clínico, selección de tratamiento y predicción de resultados individuales quedan fuera del alcance declarado por el autor.
- Licencia Apache 2.0 permite uso comercial, pero el modelo no está validado para decisiones clínicas; cualquier uso en producción sanitaria requeriría validación regulatoria independiente.
- Riesgo de alucinación en sentido estricto no aplica (no genera texto), pero sí existe riesgo de reconstrucciones erróneas de estados génicos, especialmente en genes raros o con baja cobertura.
- El modelo tiene pocas descargas (29) y ningún like en el momento de la consulta, lo que limita la evidencia de uso independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/spatkar94/OncoBERT
- Repositorio del proyecto y flujos de reproducibilidad: https://github.com/spatkar94/OncoBERT
- Benchmarks GENIE y MSK-CHORD: https://github.com/spatkar94/OncoBERT/tree/main/benchmarks/genie_chord_os
- Benchmarks TCGA: https://github.com/spatkar94/OncoBERT/tree/main/benchmarks/tcga
- Anotaciones LoGoFunc v2: https://zenodo.org/records/13835271
- AACR Project GENIE: https://aacrprojectgenie.org/
- Preprint (bioRxiv, 2026): https://doi.org/10.64898/2026.02.18.706658
