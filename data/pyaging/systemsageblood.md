# pyaging/systemsageblood

## Resumen

Systemsageblood es el componente de sistema sanguíneo de Systems Age, un reloj epigenético de envejecimiento construido sobre datos de metilación de ADN en sangre completa. Lo desarrolla el equipo de Sehgal, Markov, Qin y colaboradores, y se distribuye empaquetado para la librería pyaging por el autor pyaging. No es un modelo de lenguaje: es un modelo predictivo estadístico que estima una edad biológica específica del sistema hematológico a partir de perfiles de metilación, devuelta en una escala asimilable a años.

El modelo resuelve un problema concreto en biología del envejecimiento: los relojes epigenéticos clásicos ofrecen una única estimación global de edad biológica, mientras que Systems Age descompone esa señal en 11 sistemas fisiológicos. Este componente aísla la contribución del sistema sanguíneo, lo que permite estudiar heterogeneidad del envejecimiento entre tejidos y órganos. Su relevancia actual radica en que la publicación asociada apareció en Nature Aging en 2025 y el modelo está integrado en el catálogo de relojes de pyaging, lo que facilita su uso reproducible en investigación.

Técnicamente, el modelo combina análisis de componentes principales (PCA) sobre biomarcadores del sistema sanguíneo con una regresión elastic net entrenada contra mortalidad. El repositorio ocupa 8,1 GB, coherente con los datos y artefactos asociados a un pipeline de metilación de alta dimensionalidad (arrays de metilación con cientos de miles de CpGs). La licencia declarada en Hugging Face es MIT, pero la model card restringe explícitamente los pesos a uso de investigación bajo los términos de los autores originales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | PCA + regresión elastic net |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de secuencia) |
| Tipos de cuantización | no disponible (no aplica a este tipo de modelo) |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | MIT en el repositorio; pesos restringidos a uso de investigación según los términos de los autores |
| Formato de pesos | no disponible (artefactos compatibles con la librería pyaging) |

## Arquitectura y entrenamiento

El modelo sigue un pipeline en dos etapas. Primero aplica un análisis de componentes principales sobre biomarcadores del sistema sanguíneo derivados de datos de metilación de ADN, reduciendo la dimensionalidad del perfil epigenético a un conjunto manejable de componentes. Después ajusta una regresión elastic net sobre esos componentes con la mortalidad como señal de entrenamiento, y transforma la predicción resultante a una escala interpretable como edad. Esta combinación de PCA más regularización L1/L2 es habitual en relojes epigenéticos porque maneja bien la colinealidad extrema entre CpGs y selecciona un subconjunto estable de predictores.

Los datos de entrenamiento son perfiles de metilación de sangre completa de Homo sapiens, según la model card. No se especifican en la información disponible el número exacto de muestras, la composición del dataset ni los detalles del procedimiento de validación. Tampoco se documentan aquí innovaciones adicionales como decodificación especulativa o mecanismos de atención, que no aplican a este tipo de modelo estadístico.

## Capacidades

- Predicción de edad biológica específica del sistema sanguíneo a partir de datos de metilación de ADN en sangre completa.
- Salida en una escala asimilable a años, comparativa con la edad cronológica.
- Integración directa con el ecosistema pyaging mediante la función `pya.pred.predict_age(adata, ["systemsageblood"])`.
- Forma parte de un marco más amplio (Systems Age) que cuantifica heterogeneidad del envejecimiento en 11 sistemas fisiológicos.
- Diseñado para datos de arrays de metilación humanos; no soporta otras especies ni otros tejidos según la información disponible.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, por su naturaleza de modelo predictivo tabular.

## Casos de uso

- Estudios de envejecimiento hematológico: estimar la edad biológica del sistema sanguíneo en cohortes con datos de metilación para analizar si el sistema inmune envejece más rápido o más lento que la edad cronológica.
- Investigación en heterogeneidad del envejecimiento: comparar la puntuación de este componente con los otros 10 sistemas de Systems Age para identificar patrones de envejecimiento acelerado específicos de tejido.
- Análisis de mortalidad y supervivencia: usar la predicción como covariable en modelos de riesgo, dado que el elastic net se entrenó contra mortalidad y la puntuación captura señal asociada a desenlaces clínicos.
- Reproducibilidad en pipelines bioinformáticos: al estar empaquetado en pyaging, permite reejecutar análisis de metilación con una interfaz estandarizada y versionada, reduciendo errores de implementación manual.
- Estudios de intervención y estilo de vida: evaluar cambios en la edad biológica sanguínea antes y después de intervenciones en cohortes longitudinales con muestras de sangre.
- Farmacogenómica y ensayos clínicos: estratificar participantes según su edad biológica hematológica para analizar respuestas diferenciales a tratamientos que afectan al sistema inmune.
- Docencia y formación en epigenética computacional: servir como ejemplo didáctico de reloj epigenético con pipeline PCA más elastic net dentro de un catálogo abierto de relojes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Inferencia sobre CPU: el modelo es una regresión elastic net con proyección PCA, por lo que la predicción en sí es ligera y no requiere GPU.
- El cuello de botella es el preprocesado de datos de metilación (normalización de arrays, selección de CpGs), que puede requerir decenas de GB de RAM según el tamaño de la cohorte.
- El repositorio ocupa 8,1 GB, por lo que conviene disponer de espacio en disco suficiente para descargar los artefactos.
- GPU no necesaria para la predicción; opcional para acelerar el procesamiento de matrices de metilación en cohortes grandes.
- Despliegue mediante la librería pyaging en Python; no aplican servidores de inferencia tipo vLLM, TGI u Ollama, orientados a modelos de lenguaje.
- Latencia y throughput no disponibles; en la práctica dominados por el preprocesado de los datos de entrada más que por el modelo.

## Comparativa con modelos similares

| Modelo | Tipo | Predictor | Tejido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| systemsageblood | PCA + elastic net | Edad biológica del sistema sanguíneo | Sangre completa | MIT en repo; pesos solo investigación | Hugging Face / pyaging |
| Relojes epigenéticos clásicos (p. ej. Horvath, Hannum) | Regresión regularizada sobre CpGs | Edad biológica global | Múltiples tejidos | Variable según implementación | Implementaciones en pyaging y otras librerías |
| Otros componentes de Systems Age | PCA + elastic net | Edad biológica por sistema fisiológico | Según sistema | Pesos solo investigación | Hugging Face / pyaging |

La comparación cuantitativa con alternativas concretas no está disponible en la información proporcionada. La diferencia conceptual principal frente a los relojes clásicos es la especificidad de sistema: systemsageblood no estima una edad biológica global, sino la del sistema hematológico, lo que permite análisis de heterogeneidad que los relojes globales no ofrecen.

## Limitaciones y advertencias

- Restricción de uso: la model card indica que los pesos quedan limitados a uso de investigación bajo los términos de los autores originales; la licencia MIT del repositorio no relicencia los pesos. Verificar los términos antes de cualquier uso comercial.
- Aplicable únicamente a Homo sapiens y a sangre completa; no se documenta validez en otros tejidos u otras especies.
- Requiere datos de metilación de ADN procesados con el pipeline esperado por pyaging; entradas mal normalizadas o plataformas distintas pueden degradar la predicción.
- No se documentan en la información disponible métricas de calibración, intervalos de confianza ni análisis de sesgo por edad, sexo o ancestría.
- Riesgo de interpretación clínica indebida: es una herramienta de investigación, no un dispositivo médico ni un test diagnóstico validado.
- El entrenamiento contra mortalidad puede introducir correlaciones con factores de riesgo y comorbilidades que no reflejan exclusivamente envejecimiento del sistema sanguíneo.
- Sin datos publicados de benchmarks en la información disponible, no es posible comparar su rendimiento numérico con relojes alternativos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pyaging/systemsageblood
- Catálogo de relojes de pyaging: https://pyaging.readthedocs.io
- Publicación: Sehgal, R., Markov, Y., Qin, C., et al. (2025). Systems Age: a single blood methylation test to quantify aging heterogeneity across 11 physiological systems. Nature Aging, 5, 1880–1896.
- DOI del paper: https://doi.org/10.1038/s43587-025-00958-3
