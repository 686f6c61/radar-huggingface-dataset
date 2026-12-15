# Pras13/flymind-clinical

## Resumen

FlyMind clinical es un conjunto de checkpoints de tareas especializadas ("task checkpoints") desarrollados por el usuario Pras13 para la aplicación FlyMind Clinical, un proyecto de investigación que combina modelos de lenguaje de inspiración biológica con tareas de procesamiento de lenguaje clínico. El paquete incluye un backbone denominado FlyFormer (aproximadamente 100 millones de parámetros, entrenado con 300 millones de tokens) junto con cabeceras específicas para codificación ICD-10, clasificación de especialidades médicas y análisis de sentimiento, así como un Transformer de 5 capas como control de tamaño equivalente.

El proyecto se apoya en el conectoma MaleCNS v1.0 de Janelia (Drosophila melanogaster, licencia CC-BY 4.0) para construir un grafo coarse-grained de 64 poblaciones neuronales y 521 proyecciones, y emplea los conjuntos de datos CodiEsp, MTSamples y SST-2 para el ajuste fino. Adicionalmente se distribuyen selectores de halting QIRA-Fly y mapas de transporte por población.

Su relevancia es fundamentalmente investigadora: explora la aplicación de arquitecturas inspiradas en conectomas de insectos a tareas clínicas, con resultados publicados en held-out (ICD micro-F1 de 0,193 para FlyFormer y 0,285 para el Transformer de control en CodiEsp dev). El autor indica explícitamente que es de uso exclusivamente investigador y que no constituye un dispositivo médico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FlyFormer (backbone de inspiración biológica/conectoma) y Transformer-5L de control; cabeceras de tarea ICD, especialidad y sentimiento |
| Parametros totales | Aproximadamente 100 millones (backbone FlyFormer) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | CC-BY 4.0 |
| Formato de pesos | PyTorch (`.pt`) y NumPy (`.npz`) |

## Arquitectura y entrenamiento

El componente principal es FlyFormer, un backbone de aproximadamente 100 millones de parámetros preentrenado con 300 millones de tokens, complementado con cabeceras específicas para tres tareas: codificación ICD-10, clasificación de especialidades médicas y análisis de sentimiento. Como control experimental se incluye un Transformer de 5 capas de tamaño equivalente (`transformer_tasks.pt`) con las mismas cabeceras y datos de entrenamiento, lo que permite comparar el rendimiento del backbone inspirado en conectoma frente a una arquitectura Transformer estándar.

El modelo se apoya en el conectoma MaleCNS v1.0 de Janelia (Drosophila melanogaster, CC-BY 4.0), del que se deriva un grafo coarse-grained con 64 poblaciones neuronales y 521 proyecciones (`popgraph_P64_k8_min5_sub0_v1_real.npz`). Se incluyen además selectores de halting QIRA-Fly para los hops 3, 4 y 6, junto con mapas de transporte por población. Los datos de entrenamiento provienen de CodiEsp (codificación clínica en español), MTSamples (transcripciones médicas) y SST-2 (análisis de sentimiento). No se especifican detalles sobre el uso de RLHF, DPO ni técnicas de decodificación especulativa.

## Capacidades

- Codificación clínica ICD-10 a partir de texto médico (cabecera ICD).
- Clasificación de especialidades médicas.
- Análisis de sentimiento (entrenado con SST-2).
- Procesamiento de lenguaje clínico en el marco de la aplicación FlyMind Clinical.
- Halting adaptativo mediante selectores QIRA-Fly (hops 3, 4 y 6).
- Modelado de dinámicas poblacionales sobre el grafo del conectoma MaleCNS v1.0.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (los datos de CodiEsp son en español, pero no se declara soporte multilingüe).
- Modo de razonamiento extendido, visión o audio: no disponible.

## Casos de uso

- Codificación automática de diagnósticos ICD-10: el modelo puede asignar códigos ICD-10 a informes clínicos en español, aprovechando el ajuste fino sobre CodiEsp; es adecuado como línea base de investigación para comparar enfoques basados en conectoma frente a Transformers estándar.
- Clasificación de especialidades médicas: permite enrutar documentos clínicos hacia la especialidad correspondiente (por ejemplo, cardiología, neurología) con una precisión reportada de 0,797 (FlyFormer) y 0,835 (Transformer de control) en held-out.
- Análisis de sentimiento en textos clínicos o de opinión: la cabecera de sentimiento entrenada con SST-2 puede emplearse para detectar polaridad en notas o comentarios, aunque su validación en dominio clínico no está documentada.
- Investigación en arquitecturas bioinspiradas: el paquete permite reproducir experimentos comparando FlyFormer con el Transformer-5L de control bajo las mismas condiciones de datos y cabeceras.
- Estudio de halting adaptativo: los selectores QIRA-Fly (hops 3, 4 y 6) permiten investigar estrategias de parada temprana y su impacto en latencia y precisión.
- Análisis de dinámicas sobre conectoma: el grafo MaleCNS v1.0 (`popgraph_P64_k8_min5_sub0_v1_real.npz`) y los mapas de transporte por población sirven para simular o analizar propagación de señales en el conectoma de Drosophila.
- Docencia y prototipado en NLP clínico: útil como ejemplo reproducible de pipeline de ajuste fino con datos clínicos en español y métricas micro-F1 publicadas.

## Benchmarks y rendimiento

| Tarea | Conjunto | FlyFormer | Transformer-5L (control) |
|---|---|---|---|
| ICD micro-F1 | CodiEsp dev (held-out) | 0,193 | 0,285 |
| Precisión de especialidad | Held-out (no especificado) | 0,797 | 0,835 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con un backbone de ~100 millones de parámetros, la inferencia en fp32 requeriría aproximadamente 0,4 GB solo para pesos, más overhead de activaciones y cabeceras.
- GPU recomendadas: no disponible; por tamaño, cabría en GPUs consumer (RTX 3060, RTX 4090) y en A100/H100 sin problema.
- Cabe en consumer GPU: sí, previsiblemente en cualquier GPU con al menos 2-4 GB de VRAM, aunque no se documenta.
- Opciones de despliegue: no se especifican (vLLM, llama.cpp, Ollama, TGI no están mencionados); el formato de pesos es PyTorch (`.pt`) y NumPy (`.npz`), por lo que el despliegue requeriría cargar los checkpoints directamente con PyTorch.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ICD micro-F1 (CodiEsp dev) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FlyMind clinical (FlyFormer) | ~100M | No disponible | 0,193 | CC-BY 4.0 | Hugging Face (Pras13/flymind-clinical) |
| FlyMind clinical (Transformer-5L control) | ~100M (equiparable) | No disponible | 0,285 | CC-BY 4.0 | Incluido en el mismo repo |
| Alternativas de NLP clínico en español | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Uso exclusivamente investigador: el autor declara explícitamente "Research use only. This is not a medical device", por lo que no debe emplearse en entornos clínicos reales ni en toma de decisiones médicas.
- Rendimiento bajo en codificación ICD: el micro-F1 de 0,193 (FlyFormer) y 0,285 (Transformer de control) en CodiEsp dev es muy inferior a lo esperable en sistemas de codificación clínica en producción.
- El backbone FlyFormer rinde peor que el Transformer de control en ambas tareas reportadas (ICD y especialidad), lo que sugiere que la arquitectura bioinspirada no aporta ventajas en estos benchmarks.
- Sesgos conocidos: no documentados.
- Riesgo de alucinación: no evaluado en la información disponible.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no están especificados; los datos de entrenamiento incluyen español (CodiEsp) e inglés (MTSamples, SST-2), pero no se declara cobertura multilingüe.
- Restricciones de licencia: CC-BY 4.0 permite uso comercial con atribución, pero la declaración "research use only" del autor debe respetarse como restricción de uso.
- El repositorio tiene 0 descargas y 0 likes, sin pipeline declarado, lo que indica ausencia de validación por parte de la comunidad.
- Tamaño del repo de 0,8 GB, coherente con checkpoints de ~100M de parámetros más artefactos auxiliares.

## Enlaces

- Hugging Face: https://huggingface.co/Pras13/flymind-clinical
- Space de la aplicación: https://huggingface.co/spaces/Pras13/flymind-clinical
- Código fuente: https://github.com/prajak002/Flymind
- Conectoma MaleCNS v1.0 (Janelia, CC-BY 4.0): referencia citada en la model card, sin URL directa proporcionada.
- CodiEsp: conjunto de datos citado en la model card, sin URL directa proporcionada.
- MTSamples: conjunto de datos citado en la model card, sin URL directa proporcionada.
- SST-2: conjunto de datos citado en la model card, sin URL directa proporcionada.
