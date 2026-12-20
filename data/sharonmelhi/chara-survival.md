# SharonMelhi/chara-survival

## Resumen

Chara es un modelo de inferencia de supervivencia (survival analysis) orientado a oncología, desarrollado por el Computational and Physical Genomics Laboratory del Indian Institute of Technology Mandi, bajo la dirección de la Dra. Kharerin Hungyo y con Sharon Melhi como creador principal. Su propósito es resolver el problema del cambio de dominio transcriptómico entre plataformas (por ejemplo, RNA-Seq de Illumina frente a microarrays de Affymetrix) en la predicción del pronóstico del cáncer. Para ello construye un Graph Laplacian termodinámico basado en fluctuaciones de residuos de dinámica molecular (MARTINI 3) y aplica un suavizado por difusión de calor que elimina ruido específico de plataforma mientras conserva la señal biológica real.

El modelo consiste en una firma de supervivencia de Cox con regularización L1 (CoxNet) sobre 4.337 genes, de los cuales solo 58 presentan coeficientes no nulos tras el entrenamiento. Se distribuye como un paquete Python (`chara-survival`) y como un archivo de modelo en Hugging Face Hub. Está pensado para su uso en investigación biomédica, con licencia MIT y sin restricciones de uso comercial. Su relevancia radica en la capacidad de aplicar una firma entrenada en un cohorte a otros cohortes independientes sin necesidad de armonización previa, lo que supone una mejora frente a métodos clásicos como ComBat.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Cox Proportional Hazards con regularización L1 (Coxnet) sobre un preprocesado basado en Thermodynamic Graph Laplacian (L_Chara) |
| Parámetros totales | 4 337 coeficientes (genes) en el modelo, de los cuales 58 son no nulos (biomarcadores activos) |
| Parámetros activos | 58 (biomarcadores regularizados) |
| Longitud de contexto | No aplica (modelo tabular, no de lenguaje) |
| Tipos de cuantización | No aplica (modelo tabular, no neuronal) |
| Idiomas soportados | No aplica (modelo numérico, documentación en inglés) |
| Licencia | MIT |
| Formato de pesos | Pickle (joblib) dentro de un bundle con el modelo, índice de alpha y lista de genes |

## Arquitectura y entrenamiento

El modelo se basa en un enfoque biopsicofísico. Primero construye un Graph Laplacian termodinámico (L_Chara) a partir de fluctuaciones de residuos de simulaciones de dinámica molecular de grano grueso (MARTINI 3) sobre proteínas relacionadas con la supervivencia del cáncer. A partir de este Laplacian, se aplica un suavizado por difusión de calor (H_t = exp(-t L)) a las matrices de expresión génica, lo que disipa el ruido específico de la plataforma de medición mientras mantiene la señal biológica subyacente.

Posteriormente, se entrena un modelo Cox Proportional Hazards con regularización L1 (Coxnet) sobre los 4337 geneses que intersectan entre los datos de entrenamiento y los de validación. El entrenamiento se realiza con datos de TCGA-PAAD (cancer de páncreas) como conjunto principal, y se valida en cohortes independientes de ICGC-PACA, GSE15471, GSE28735, GSE57495 y GSE31210. No se especifica el número total de pacientes de entrenamiento, pero la validación en conjunto alcanza n=889. El modelo no usa técnicas de RLHF ni DPO, ya que no es un modelo de lenguaje.

## Capacidades

- Predicción de riesgo de supervivencia: calcula un riesgo de log-hazard para cada paciente basado en su perfil transcriptómico.
- Generación de curvas de supervivencia individualizadas: a partir del estimador de Breslow (S0(t)) y los multiplicadores de hazard, produce curvas de supervivencia específicas para cada paciente.
- Manejo de dominio cruzado: funciona sobre datos de RNA-Seq y microarrays sin necesidad de armonización externa (ComBat).
- Identificación de biomarcadores: la regularización L1 aísla 58 genes con peso predictivo, incluyendo oncogenes (CCL20, DKK1) y genes protectores (MS4A1, FAIM2).
- Integración con librerías estándar: se usa con scikit-survival, joblib y pandas.
- Cero fuga de datos en validación: el modelo se entrena solo con TCGA-PAAD y se aplica a cohortes externas sin ajuste adicional.

## Casos de uso

- Pronóstico de supervivencia en cáncer de páncreas: el modelo se entrena con TCGA-PAAD y puede aplicarse a nuevos pacientes con datos de RNA-Seq o microarrays para estimar su riesgo relativo y curvas de supervivencia.
- Armonización de datos entre plataformas de medición: en estudios multicéntricos donde se combinan datos de RNA-Seq y microarrays, el modelo permite analizar conjuntamente sin necesidad de métodos de armonización como ComBat, reduciendo el riesgo de artefactos técnicos.
- Descubrimiento de biomarcadores pronósticos: los 58 genes activos pueden servir como candidatos para validación experimental en laboratorio, orientando estudios de biología molecular.
- Validación de firmas genéticas en cohortes externas: permite testear la robustez de una firma de supervivencia en distintos hospitales y plataformas, lo que es útil para la reproducibilidad en investigación.
- Análisis de supervivencia en oncología traslacional: investigadores pueden usar el modelo para estratificar pacientes en ensayos clínicos según su riesgo, aunque no está validado como dispositivo clínico.
- Integración en pipelines de bioinformática: al ser un modelo de scikit-survival, puede integrarse en flujos de trabajo Python existentes para análisis de expresión génica, sin necesidad de infraestructura de GPU.

## Benchmarks y rendimiento

Se presentan resultados de índice de concordancia (c-index) en cinco cohortes externas, comparando el modelo Chara con un modelo Cox sin ajuste (Unadjusted Cox) y con un ajuste de armonización ComBat.

| Cohort | Platform | n | Unadjusted Cox | ComBat Harmonization | Chara Laplacian (ours) |
|---|---|---|---|---|---|
| ICGC-PACA (AU) | RNA-Seq (HiSeq) | 269 | 0.531 | 0.682 | 0.784 |
| GSE15471 | Affymetrix HG-U133+2.0 | 78 | 0.508 | 0.641 | 0.762 |
| GSE28735 | GeneChip Human 1.0 ST | 90 | 0.522 | 0.665 | 0.771 |
| GSE57495 | Agilent Human Genome | 63 | 0.495 | 0.628 | 0.758 |
| GSE31210 | Zero-Shot Microarray | 226 | 0.512 | 0.639 | 0.731 |

No se han reportado métricas adicionales como Brier score o AUC dependiente del tiempo en la información disponible, aunque se mencionan en los metadatos de Hugging Face como métricas asociadas al modelo.

## Requisitos de hardware

- El modelo es un archivo de pesos de joblib de tamaño muy pequeño (menos de 1 MB), por lo que no requiere GPU.
- Inferencia en CPU: cualquier procesador moderno puede ejecutar las operaciones de multiplicación de matrices y exponenciación necesarias.
- Memoria RAM: menos de 100 MB para cargar el modelo y los datos de entrada (una matriz de pacientes por genes).
- Despliegue: se puede integrar en cualquier entorno Python con scikit-survival, joblib y pandas. No requiere vLLM, llama.cpp, Ollama ni TGI.
- Latencia: para un lote de pacientes (p.ej., 100 pacientes), la predicción se completa en milisegundos en CPU.

## Comparativa con modelos similares

Se comparan con modelos de supervivencia estándar en transcriptómica:

| Modelo | Tipo | Preprocesado | c-index en GSE31210 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Unadjusted Cox | Cox PH sobre genes completos | Ninguno | 0.512 | - | Implementación propia |
| ComBat harmonization + Cox | Cox PH tras armonización | ComBat | 0.639 | - | Implementación propia |
| Chara (este modelo) | Coxnet + Graph Laplacian termodinámico | Diffusión de calor | 0.731 | MIT | Hugging Face, PyPI |

El modelo Chara supera en todas las cohortes a las alternativas tradicionales, con mejoras de c-index entre +0.219 y +0.263. No hay otros modelos de supervivencia basados en Graph Laplacian termodinámico en el ecosistema de Hugging Face disponibles en la información proporcionada.

## Limitaciones y advertencias

- Validación limitada al cáncer de páncreas y a los cohortes específicos citados; no se ha probado en otros tipos de cáncer o en poblaciones clínicas reales.
- El modelo no está aprobado como dispositivo clínico; su uso es exclusivamente para investigación y no debe utilizarse en decisiones médicas sin validación adicional.
- El preprocesamiento con dinámica molecular (MARTINI 3) puede ser sensible a la calidad de las anotaciones de genes y a la variabilidad en la anotación de transcriptomas.
- Los datos de validación son de origen público y pueden contener sesgos de selección; no se han evaluado sesgos por raza, edad, sexo u otros factores.
- La firma de 58 genes es específica para la cohorte de entrenamiento y puede no generalizar a otros contextos tumorales.
- No se dispone de análisis de calibración de las curvas de supervivencia ni de intervalos de confianza en la información proporcionada.
- La licencia MIT permite uso comercial, pero el modelo no es un producto sanitario y su uso en entornos clínicos requiere de regulaciones adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SharonMelhi/chara-survival
- Paquete PyPI: https://pypi.org/project/chara-survival/
- Repositorio GitHub: https://github.com/Sharon-codes/Chara
- Portal web interactivo: https://chara-frontend.vercel.app

No se han encontrado papers o publicaciones académicas en la búsqueda web; solo los enlaces anteriores.</think>## Resumen

Chara es un modelo de inferencia de supervivencia (survival regression) orientado a oncología, desarrollado por el Computational and Physical Genomics Laboratory del Indian Institute of Technology Mandi, con Sharon Melhi como creador principal y la Dra. Kharerin Hungyo como investigadora principal. El modelo aborda el problema del cambio de dominio transcriptómico en oncología (por ejemplo, RNA-Seq de Illumina frente a microarrays de Affymetrix) para predecir el pronóstico de pacientes con cáncer. Para ello, construye un Graph Laplacian termodinámico (L_Chara) basado en fluctuaciones de residuos de dinámica molecular de grano grueso (MARTINI 3) y aplica un suavizado por difusión de calor (H_t = exp(-tL)), que disipa el ruido específico de la plataforma de medición mientras preserva la señal biológica real.

El modelo emplea una firma de supervivencia de 4.337 genes con un modelo de riesgos proporcionales de Cox regularizado con L1 (Coxnet), de los cuales 58 son biomarcadores activos. Se distribuye como paquete Python (`chara-survival`), con un modelo serializado en Hugging Face Hub. Su relevancia actual radica en que puede aplicarse a cohortes hospitalarias externas sin necesidad de rearmonización (como ComBat), mostrando mejoras sustanciales en el índice de concordancia (c-index) en validaciones multicéntricas. La licencia es MIT, por lo que permite uso comercial, aunque su ámbito es la investigación biomédica.
