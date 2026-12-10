# OneScience-Group/MVGNN-PPIS

## Resumen

MVGNN-PPIS es un modelo de predicción de sitios de interacción proteína-proteína (PPIS) desarrollado por WW-AILab y distribuido a través de la organización OneScience-Group. No es un modelo de lenguaje generativo, sino una red neuronal de grafos de múltiples vistas que, a partir de características precalculadas de secuencia y estructura proteica, predice la probabilidad de que cada residuo de aminoácido forme parte de una interfaz de interacción entre dos proteínas.

El modelo combina representaciones de residuos obtenidas con ProtT5, características de estructura secundaria calculadas con DSSP y estructuras tridimensionales predichas por AlphaFold3. Sobre estas entradas construye dos vistas complementarias: una de adyacencia secuencial para capturar relaciones locales en la cadena y otra de vecindad espacial K-NN basada en centroides de átomos de cadena lateral. Módulos de convolución de grafo y de graph Transformer extraen información local y global respectivamente.

Es relevante para el ámbito de la biología computacional porque elimina la dependencia de estructuras experimentales: al apoyarse en estructuras predichas por AlphaFold3, permite aplicar la predicción de interfaces a proteínas sin estructura resuelta experimentalmente. El repositorio ocupa 2,7 GB e incluye cinco checkpoints de un ensemble de validación cruzada de cinco particiones sobre el conjunto PRO-Test60.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal de grafos de múltiples vistas (GCN + graph Transformer) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada a nivel de residuo, longitud variable según proteína) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | en |
| Licencia | unknown |
| Formato de pesos | checkpoints PyTorch (.ckpt, cinco pliegues) |
| Dimensión de características de nodo | 1038 (ProtT5 + DSSP) |
| Entradas requeridas | `_X.tensor`, `_adj.tensor`, `_node_feature.tensor`, `_mask.tensor`, `_label.tensor` por proteína |
| Framework | PyTorch (compatible con DTK/HIP para DCU) |
| Ensemble | 5 checkpoints (fold0 a fold4) |
| Tamaño del repositorio | 2,7 GB |

## Arquitectura y entrenamiento

MVGNN-PPIS emplea una arquitectura de grafo de múltiples vistas. Cada residuo se representa con un vector de 1038 dimensiones que fusiona embeddings de ProtT5 con características de estructura secundaria DSSP. Sobre el grafo de residuos se construyen dos topologías: una matriz de adyacencia secuencial que refleja la vecindad en la cadena polipeptídica y un grafo espacial K-NN calculado a partir de las coordenadas de los centroides de los átomos de cadena lateral de la estructura predicha por AlphaFold3. El modelo aplica convoluciones de grafo para la información local y un graph Transformer para la información global, combinando ambas vistas.

El entrenamiento sigue un esquema de validación cruzada de cinco particiones, del que resultan los cinco checkpoints que se usan en ensemble en inferencia. La model card menciona transfer learning como parte del enfoque metodológico, aunque no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de refinamiento posteriores. El artículo asociado (doi:10.1016/j.ijbiomac.2025.140096) es la referencia para los detalles completos de entrenamiento.

Un aspecto técnico destacable es que la inferencia no requiere ejecutar ProtT5, AlphaFold3 ni DSSP en tiempo de ejecución: el repositorio incluye las características precalculadas para el conjunto de evaluación, lo que simplifica el despliegue a una simple carga de tensores y paso por la red.

## Capacidades

- Predicción a nivel de residuo de la probabilidad de pertenecer a un sitio de interacción proteína-proteína.
- Modelado conjunto de relaciones secuenciales locales y de vecindad espacial tridimensional mediante múltiples vistas de grafo.
- Ensemble de cinco checkpoints para predicción más robusta.
- Cálculo de métricas de evaluación: AUC, AUPRC, MCC, Accuracy, Precision, Recall y F1 sobre conjuntos etiquetados.
- Reproducción del benchmark PRO-Test60 con los datos y características publicados.
- Ejecución validada en entornos DCU con DTK/HIP además de GPU CUDA estándar.
- No soporta tool calling, function calling, agentes ni razonamiento multi-step: es un modelo predictivo específico de dominio, no un modelo generativo.
- Capacidades multilingües no aplicables; el modelo opera sobre secuencias de aminoácidos, no sobre texto.

## Casos de uso

- Predicción de sitios de interacción proteína-proteína: dado un par de proteínas con características precalculadas, el modelo devuelve una probabilidad por residuo que permite localizar la interfaz de unión; es el uso principal y para el que fue entrenado.
- Reproducción del benchmark PRO-Test60: permite validar la implementación cargando los cinco checkpoints y las características publicadas, útil para investigadores que quieran verificar los resultados del artículo antes de adoptar el modelo.
- Cribado de sitios funcionales: ordenar residuos candidatos por probabilidad predicha de interacción para priorizar experimentos de mutagénesis dirigida o validación experimental.
- Análisis de estructuras predichas por AlphaFold3: al aceptar estructuras modeladas en lugar de experimentales, permite estudiar interfaces en proteínas sin estructura resuelta por cristalografía o criomicroscopía.
- Validación de infraestructura DCU: el repositorio incluye instrucciones para ejecutar la inferencia sobre hardware DCU con DTK/HIP, lo que permite validar pipelines de cómputo acelerado en entornos no NVIDIA.
- Integración en pipelines de biología estructural: el script de inferencia acepta rutas personalizadas y parámetros de ejecución, lo que facilita encadenarlo con herramientas de generación de características propias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que el modelo calcula AUC, AUPRC, MCC, Accuracy, Precision, Recall y F1 sobre conjuntos etiquetados, pero no incluye los valores numéricos obtenidos. Para cifras concretas debe consultarse el artículo asociado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el consumo depende de la longitud de la proteína, el tamaño de lote y el número de procesos trabajadores, según la model card.
- GPU recomendadas: no se especifican modelos concretos; el repositorio menciona compatibilidad con GPU CUDA y con DCU mediante DTK/HIP.
- Cabe en GPU de consumo: no disponible como dato confirmado; dado que se trata de una red de grafos a nivel de residuo y no de un LLM, el uso de memoria debería ser moderado, pero no se aporta una cifra verificable.
- Opciones de despliegue: script propio `scripts/inference.py` con PyTorch; entorno OneCode en línea; instalación manual vía `onescience[bio-dcu]`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; dependen de la longitud de las proteínas y de la configuración de paralelismo.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (predicción de sitios de interacción proteína-proteína) ni datos de rendimiento que permitan establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Licencia marcada como "unknown": no hay garantía explícita de uso comercial; es imprescindible contactar con los autores antes de cualquier despliegue en producción.
- El modelo depende de características precalculadas con ProtT5, DSSP y AlphaFold3; para proteínas nuevas es necesario generar esos tensores con los pipelines correspondientes, que no se incluyen en el repositorio.
- La precisión hereda los errores de las estructuras predichas por AlphaFold3: interfaces en regiones de baja confianza estructural pueden producir predicciones poco fiables.
- Es un modelo específico de dominio con salida a nivel de residuo; no genera texto ni mantiene conversaciones, por lo que no debe evaluarse con criterios de LLM.
- No se documentan sesgos del dataset de entrenamiento ni la composición del mismo, lo que dificulta evaluar su generalización a familias proteicas poco representadas.
- Riesgo de falsos positivos y negativos en residuos de interfaz; los resultados deben tratarse como priorización para validación experimental, no como evidencia definitiva.
- El idioma declarado es inglés y la documentación está en ese idioma; no hay soporte multilingüe.
- Solo se valida oficialmente sobre PRO-Test60; el rendimiento en otros conjuntos no está documentado en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OneScience-Group/MVGNN-PPIS
- Artículo: https://doi.org/10.1016/j.ijbiomac.2025.140096
- Entorno OneCode para AI4S: https://web-2069360198568017922-iaaj.ksai.scnet.cn:58043/home
