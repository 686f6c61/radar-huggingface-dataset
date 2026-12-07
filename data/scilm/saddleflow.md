# SciLM/SaddleFlow

## Resumen

SaddleFlow es un modelo generativo de flujo (flow matching) desarrollado por SciLM, diseñado específicamente para predecir estados de transición y puntos de silla en superficies de energía potencial de sistemas químicos y de ciencia de materiales. No es un modelo de lenguaje: se trata de un modelo de difusión/flujo condicionado sobre estructuras atómicas que resuelve un problema clásico y computacionalmente costoso en química computacional, como es la localización de estados de transición sin necesidad de búsquedas iterativas costosas tipo NEB (nudged elastic band).

El modelo se distribuye en formato safetensors con aproximadamente 1.397 millones de parámetros (1,4 B), lo que lo sitúa en un rango de tamaño manejable para inferencia en GPU de gama alta consumer. Su arquitectura se apoya en el paradigma UMA (Universal Model for Atoms, por sus siglas en inglés, aunque la información disponible no detalla su implementación interna) combinado con flow matching, una técnica de generación continua que aprende un campo de velocidad que transporta una distribución base (ruido) hacia la distribución objetivo de estructuras de silla.

La relevancia del modelo reside en su aplicación a la química y la ciencia de materiales: la identificación de estados de transición es fundamental para entender mecanismos de reacción, cinética y estabilidad de materiales. SaddleFlow se presenta como una alternativa generativa uncondicional (tag `saddleflow-unconditional`), lo que sugiere que puede muestrear puntos de silla sin condicionamiento explícito sobre reactivos y productos, una capacidad poco común en la literatura. El acceso está restringido (gated) bajo la licencia fair-chemistry-license-v1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flow matching sobre representaciones atómicas (UMA), modelo generativo uncondicional |
| Parametros totales | 1.397.189.958 (≈1,4 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo sobre estructuras atómicas, no texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de química/materiales, no de lenguaje) |
| Licencia | fair-chemistry-license-v1 (acceso restringido, gated) |
| Formato de pesos | safetensors |
| Libreria | saddleflow |
| Tamano del repo | 11,2 GB |
| Dataset de entrenamiento | SciLM/MaterialsSaddles |
| Pipeline | other |

## Arquitectura y entrenamiento

SaddleFlow emplea flow matching, una familia de modelos generativos continuos que aprenden un campo de velocidad para transportar una distribución simple (habitualmente gaussiana) hacia una distribución compleja de datos. En este caso, la distribución objetivo son las geometrías de estados de transición (puntos de silla de primer orden) en superficies de energía potencial de sistemas de materiales y química. El modelo se etiqueta como `saddleflow-unconditional`, lo que indica que el muestreo no requiere condicionamiento sobre reactivos o productos, sino que genera directamente candidatos a estado de transición.

La arquitectura se apoya en UMA (representación universal de átomos) según los tags del repositorio, aunque la información proporcionada no detalla el número de capas, el mecanismo de atención ni la composición exacta del dataset `SciLM/MaterialsSaddles` (número de estructuras, diversidad de elementos, niveles de teoría). No se dispone de información sobre si se aplicó RLHF, DPO u otras técnicas de alineación, algo esperable en un modelo de este dominio. Tampoco se documentan innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de geometrías de estados de transición (puntos de silla) en superficies de energía potencial de sistemas químicos y de materiales.
- Muestreo uncondicional: genera candidatos a estado de transición sin requerir reactivos y productos como entrada.
- Modelado generativo continuo mediante flow matching sobre representaciones atómicas.
- Aplicable a problemas de mecanismos de reacción y cinética química.
- Orientado a ciencia de materiales (tag `materials-science`) y química (tag `chemistry`).
- No soporta tool calling, function calling ni razonamiento multi-paso en el sentido de los LLM.
- No dispone de capacidades multilingües, de visión ni de audio.
- No se documenta un modo de razonamiento explícito (thinking mode) ni etiquetas think.

## Casos de uso

- Descubrimiento de mecanismos de reacción: el modelo genera candidatos a estado de transición que el investigador puede refinar con métodos DFT, acelerando la exploración de rutas de reacción frente a búsquedas NEB manuales.
- Catálisis heterogénea: para identificar puntos de silla en la difusión de adsorbatos sobre superficies, SaddleFlow propone geometrías iniciales que reducen el coste de optimización posterior.
- Cinética química y cálculo de barreras: los estados de transición generados sirven como punto de partida para calcular energías de activación con métodos de alto nivel, útil en modelado de reactores.
- Estabilidad de materiales y transiciones de fase: el muestreo de puntos de silla permite explorar caminos de transformación estructural entre fases o configuraciones metaestables.
- Generación de datasets de entrenamiento: los candidatos generados pueden filtrarse y validarse para ampliar bases de datos de estados de transición, alimentando modelos posteriores.
- Exploración de paisajes de energía complejos: en sistemas con múltiples canales de reacción, el muestreo uncondicional permite generar diversos puntos de silla sin sesgo hacia una ruta concreta.
- Investigación metodológica en flow matching aplicado a química: el modelo sirve como referencia para comparar enfoques generativos frente a métodos deterministas de localización de sillas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 1,4 B de parámetros en safetensors, los pesos en precisión nativa (probablemente fp32 o bf16) ocupan entre 2,8 GB (bf16) y 5,6 GB (fp32); el repo de 11,2 GB sugiere pesos en fp32 o múltiples checkpoints.
- GPU recomendadas: una RTX 4090 (24 GB) o A100/H100 son suficientes para inferencia; probablemente también una RTX 3090 o 4080.
- Cabe en GPU consumer: sí, en tarjetas con al menos 8-12 GB de VRAM asumiendo fp16/bf16.
- Opciones de despliegue: la librería `saddleflow` es el vehículo natural; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica a modelos de estructuras atómicas).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Dominio | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SaddleFlow (SciLM) | ≈1,4 B | Química/materiales | Flow matching uncondicional | fair-chemistry-license-v1 (gated) | Hugging Face (restringido) |
| Modelos UMA base | No disponible | Química/materiales | Representación atómica universal | No disponible | No disponible |
| Métodos NEB/DFT | No aplica | Química computacional | Búsqueda determinista | Según software | Amplia |

No se dispone de datos de benchmarks ni de modelos generativos comparables documentados en la información proporcionada para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Acceso restringido: requiere aceptar las condiciones de la licencia fair-chemistry-license-v1 en Hugging Face; no es de uso libre sin aceptación.
- Licencia "other": es necesario revisar los términos exactos para uso comercial, que pueden estar limitados o requerir condiciones específicas.
- Modelo de dominio específico: no es un LLM ni un modelo multimodal; no debe evaluarse con métricas de lenguaje.
- Riesgo de geometrías no físicas: al ser un modelo generativo uncondicional, los candidatos generados pueden no corresponder a puntos de silla reales y requieren validación (frecuencias imaginarias, optimización DFT).
- Sesgos derivados del dataset `SciLM/MaterialsSaddles`: la cobertura de elementos, tipos de enlace y clases de materiales no se documenta, por lo que puede haber sesgo hacia los sistemas representados.
- Sin información sobre calibración, incertidumbre ni robustez fuera de distribución.
- Documentación limitada: no se detallan hiperparámetros, composición del dataset ni protocolos de evaluación, lo que dificulta la reproducibilidad.
- Sin garantías de rendimiento en producción sin validación experimental o computacional adicional.

## Enlaces

- Hugging Face: https://huggingface.co/SciLM/SaddleFlow
- Dataset de entrenamiento: https://huggingface.co/datasets/SciLM/MaterialsSaddles
- Licencia fair-chemistry-license-v1: referencia en la model card del repositorio de Hugging Face (no se proporciona URL directa en la información disponible).
