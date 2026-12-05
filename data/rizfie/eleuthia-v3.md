# RizFie/Eleuthia-v3

## Resumen

Eleuthia-v3 es un modelo de clasificación de proteínas derivado de ESM-2 (35M parámetros) mediante fine-tuning supervisado. Lo desarrolla Mohamad Hariz Rafie bin Abd Rahim como proyecto de fin de grado en la Universiti Teknologi MARA (UiTM), y su tarea concreta es clasificar sustituciones de un solo aminoácido (variantes missense) en 12 genes relacionados con cáncer como patogénicas o benignas.

El modelo parte de `facebook/esm2_t12_35M_UR50D` (12 capas, 35M parámetros) y añade una cabeza de clasificación binaria sobre el token inicial. La entrada es un par de segmentos: primero el par de letras wild-type/mutante, y después una ventana de hasta 500 residuos de la proteína mutante centrada en la mutación. Esta formulación explícita de la sustitución es la principal diferencia respecto a versiones anteriores del mismo autor.

Es relevante como ejemplo de aplicación de modelos de lenguaje de proteínas a la predicción de efectos de variantes con un coste computacional mínimo: el modelo entero ocupa menos de 1 GB y se entrenó en una única T4 de Google Colab. El autor lo describe explícitamente como prototipo de investigación y no como herramienta clínica.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer ESM-2 (12 capas) con cabeza de clasificación binaria sobre el primer token |
| Parámetros totales | 33.501.375 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 505 tokens de entrada (segmento 2 de hasta 500 residuos + tokens especiales) |
| Tipos de cuantización | No disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | No aplica (entrada de secuencias de aminoácidos, no texto natural) |
| Licencia | MIT |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

La arquitectura es un ESM-2 de 12 capas y 35M parámetros, un transformer encoder entrenado originalmente por Meta sobre secuencias de proteínas. Sobre la representación del token `<cls>` se añade una cabeza lineal de dos salidas (benigno/patogénico). El modelo recibe dos segmentos: el par de aminoácidos wild-type y mutante como primer segmento, y una ventana de hasta 500 residuos de la proteína mutante como segundo segmento. La ventana se calcula con la regla documentada: `start = max(0, min(pos0 - 250, L - 500))`, de modo que en proteínas de 500 residuos o más la mutación queda centrada salvo cerca del extremo C-terminal.

Los datos provienen del endpoint de variación de la Proteins API de EMBL-EBI (anotaciones ClinVar) con secuencias de UniProt. De 11.454 filas crudas (8.230 patogénicas, 3.224 benignas) se obtuvieron 8.340 filas limpias (5.208 patogénicas, 3.132 benignas) tras eliminar codones de parada y símbolos no estándar, variantes repetidas con etiquetas inconsistentes y filas donde la letra wild-type no coincidía con la secuencia de UniProt. El split final es de 5.298 filas de entrenamiento (6.612 tras oversampling de benignas), 935 de validación y 2.107 de test. El entrenamiento usó learning rate 1e-5 con schedule coseno, batch size 8, hasta 15 épocas con early stopping (paciencia 3) sobre macro F1, weight decay 0.01, precisión fp16, focal loss (alpha 0.25, gamma 2.0) y semilla 42, en una NVIDIA T4 de Google Colab. La mejor época fue la 3 (checkpoint-2481).

## Capacidades

- Clasificación binaria de variantes missense en 12 genes: TP53, BRCA1, BRCA2, EGFR, APC, PTEN, RB1, MLH1, MSH2, KRAS, PIK3CA y CDH1.
- Predicción de patogenicidad con probabilidad calibrada vía softmax (umbral de decisión en 0.5).
- Manejo explícito del cambio de aminoácido: el par wild-type/mutante se pasa como primer segmento, sin que el modelo tenga que localizarlo en la secuencia.
- Procesamiento de ventanas de hasta 500 residuos, suficiente para la mayoría de proteínas humanas relevantes en estos genes.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni generación de texto: es un clasificador, no un modelo generativo.

## Casos de uso

- Triaje de variantes en investigación genómica: dado un VCF anotado con variantes missense en los 12 genes cubiertos, el modelo asigna una probabilidad de patogenicidad que puede priorizar qué variantes revisar manualmente en un pipeline de anotación.
- Filtrado previo en estudios de asociación: en cohortes con cientos de variantes de significado incierto en BRCA1/BRCA2, el modelo puede ordenar candidatas para validación experimental, reduciendo el espacio de búsqueda.
- Enriquecimiento de bases de datos internas: integrado como paso de anotación en un pipeline bioinformático, añade una columna de probabilidad de patogenicidad a variantes ya anotadas por VEP o SnpEff.
- Docencia y prototipado en bioinformática: al ocupar menos de 1 GB y ejecutarse en CPU, sirve como ejemplo reproducible de fine-tuning de ESM-2 para cursos y proyectos de fin de grado.
- Comparación de versiones de modelos: el autor publica métricas de v1, v2 y v3 sobre el mismo test, lo que permite usar el modelo como referencia en estudios de ablación sobre formulación de entrada.
- Investigación sobre sesgos en datos ClinVar: el control sin sustituciones extremas del modelo permite analizar hasta qué punto las predicciones dependen de tipos de sustitución sobrerrepresentados en la base de datos.
- Análisis exploratorio de variantes en KRAS o PIK3CA: para variantes missense en oncogenes, el modelo da una señal rápida que puede contrastarse con predictores como AlphaMissense o EVE.

## Benchmarks y rendimiento

Resultados sobre las mismas 2.107 filas de test (1.318 patogénicas, 789 benignas):

| Modelo | Accuracy | Balanced accuracy | Macro F1 | MCC | AUC |
|---|---|---|---|---|---|
| Eleuthia-v1 | 0.7119 | 0.7112 | 0.7021 | 0.4115 | 0.7827 |
| Eleuthia-v2 | 0.7029 | 0.6758 | 0.6781 | 0.3572 | 0.7437 |
| Eleuthia-v3 | 0.8657 | 0.8593 | 0.8574 | 0.7150 | 0.9307 |
| Baseline clase mayoritaria | 0.6255 | no disponible | no disponible | no disponible | no disponible |

Control sobre 1.485 filas sin sustituciones extremas (tipos de sustitución con al menos 30 filas de entrenamiento y al menos 95% en una clase):

| Modelo | Accuracy (todas) | AUC (todas) | Accuracy (sin extremas) | AUC (sin extremas) |
|---|---|---|---|---|
| Eleuthia-v1 | 0.7119 | 0.7827 | 0.7286 | 0.7749 |
| Eleuthia-v2 | 0.7029 | 0.7437 | 0.6896 | 0.7626 |
| Eleuthia-v3 | 0.8657 | 0.9307 | 0.8175 | 0.8902 |
| Lookup de sustitución | 0.7935 | 0.8805 | 0.7131 | 0.7886 |

No se han publicado resultados en benchmarks estándar de proteínas (ProteinGym, FLIP, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: menos de 200 MB en fp32 para los 33,5M de parámetros; en fp16 alrededor de 70 MB. La ventana de 505 tokens es la principal fuente de consumo de memoria de activaciones.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; el autor entrenó en una NVIDIA T4. Para inferencia, una RTX 3060 o superior es más que suficiente.
- Cabe en cualquier GPU de consumo e incluso en CPU: la inferencia de un lote de una variante tarda del orden de decenas de milisegundos en CPU moderna.
- Opciones de despliegue: transformers (PyTorch) directamente, o exportación a ONNX Runtime para inferencia en CPU. No hay pesos GGUF publicados, pero la conversión a llama.cpp no aplica porque no es un modelo generativo.
- Throughput: no disponible en la información proporcionada. Por el tamaño del modelo, se espera un throughput alto en batching, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Eleuthia-v3 | 33,5M | 505 tokens | Clasificación binaria de patogenicidad en 12 genes | MIT | Hugging Face |
| ESM-2 35M base | 35M | 1.024 tokens | Modelo de lenguaje de proteínas (representaciones) | MIT | Hugging Face |
| AlphaMissense | No disponible en la información | No disponible | Predicción de patogenicidad a escala de proteoma | No comercial | Código y pesos con restricciones |
| EVE | No disponible en la información | No disponible | Predicción de variantes por modelos generativos | No disponible | No disponible |

La comparación con AlphaMissense y EVE es cualitativa: Eleuthia-v3 está restringido a 12 genes y a su dataset de entrenamiento, mientras que los otros cubren el proteoma humano. No se dispone de métricas comparables en la información proporcionada.

## Limitaciones y advertencias

- Prototipo de investigación: el autor indica explícitamente que no es una herramienta clínica y no debe usarse para decisiones diagnósticas o terapéuticas.
- Cobertura restringida a 12 genes; una variante en cualquier otro gen queda fuera del dominio de entrenamiento.
- El dataset de entrenamiento tiene un desequilibrio de clases (5.208 patogénicas frente a 3.132 benignas) que se compensó con oversampling; las probabilidades pueden estar sesgadas hacia la clase patogénica.
- Riesgo de aprender atajos por tipo de sustitución: el control sin sustituciones extremas muestra una caída de accuracy de 0.8657 a 0.8175 y de AUC de 0.9307 a 0.8902, lo que indica dependencia parcial de patrones sobrerrepresentados en ClinVar.
- Excluye variantes de significado incierto y etiquetas "likely", por lo que no está calibrado para ese rango de incertidumbre clínica.
- Solo acepta los 20 aminoácidos estándar; codones de parada, selenocisteína y modificaciones no están soportados.
- La ventana de 500 residuos puede dejar fuera contexto relevante en proteínas largas (BRCA1 tiene 1.863 residuos, BRCA2 3.418), lo que limita la información disponible para la predicción.
- El dataset está en un repositorio privado, lo que dificulta la reproducción exacta de los resultados.
- Licencia MIT permite uso comercial, pero la naturaleza de prototipo y la ausencia de validación clínica desaconsejan cualquier aplicación en producción sanitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RizFie/Eleuthia-v3
- Modelo base ESM-2 35M: https://huggingface.co/facebook/esm2_t12_35M_UR50D
- Proteins API de EMBL-EBI (endpoint de variación): https://www.ebi.ac.uk/proteins/api/variation
- UniProt: https://www.uniprot.org
- ClinVar: https://www.ncbi.nlm.nih.gov/clinvar/
