# Serveurperso/Hy4.1-flash-GGUF

## Resumen

Hy4.1-flash es un modelo multimodal (texto e imagen) de tipo Mixture of Experts (MoE) desarrollado por Tencent, con 220.000 millones de parámetros totales y 12.000 millones activos por token. Esta ficha cubre la colección de cuantizaciones GGUF publicada por el usuario Serveurperso bajo el identificador `Serveurperso/Hy4.1-flash-GGUF`, pensada para su ejecución en llama.cpp y compatible con la mayoría de servidores de inferencia que consumen este formato.

La publicación es relevante por su estrategia de cuantización en dos niveles: por un lado, el uso de una matriz de importancia (imatrix) combinada con la técnica gguf-refine, que reoptimiza el redondeo de los pesos de los expertos enrutados para minimizar la divergencia respecto al modelo original en BF16; por otro, la separación de la tabla Engram (una tabla de búsqueda por token) del resto de pesos, de modo que esa parte puede residir en RAM del sistema o en SSD y solo el resto necesita memoria rápida de GPU. El modelo base ocupa una posición destacada en Agent Arena (a la altura de Gemini 3.8 Flash, Claude Haiku 5.5 y Grok 4.7 según la model card, con un coste medio de 0,06 dólares por tarea frente a 0,57 dólares del modelo mediano).

El repositorio, de 2.446,8 GB en total, ofrece cuantizaciones desde Q2 hasta Q8_0, con variantes de tamaño y calidad para adaptarse a distintos presupuestos de VRAM/RAM. La cuantización más grande que cabe en una GPU de 96 GB es IQ4_XS_XL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) multimodal texto-imagen; detalles de capas no disponibles |
| Parametros totales | 220.000 millones (220B) |
| Parametros activos | 12.000 millones (12B) por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K_XL, Q5_K_XL, Q5_K_L, Q4_K_XL, Q4_K_L, IQ4_XS_XL, Q3_K_XL, Q3_K_L, IQ3_XXS_XXL, IQ3_XXS_XL, Q2_K_XL, Q2_K_L (cuantización con imatrix y gguf-refine en los expertos enrutados para Q2 a Q5) |
| Idiomas soportados | no disponible |
| Licencia | tencent-hy-license (otra, no estándar) |
| Formato de pesos | GGUF (llama.cpp), cuantizaciones con tabla Engram separable en RAM/SSD |

## Arquitectura y entrenamiento

El modelo base sigue una arquitectura Mixture of Experts con 220B parámetros totales y 12B activos, capaz de procesar tanto texto como imágenes (pipeline `image-text-to-text`). La model card no detalla el número de capas, el esquema de enrutamiento de expertos ni la ventana de contexto, por lo que esos extremos quedan como no disponibles.

La colección GGUF añade dos innovaciones técnicas relevantes. Primero, la tabla Engram: una tabla de búsqueda por token que constituye una fracción importante del tamaño de cada archivo y que puede mantenerse en RAM del sistema o incluso en SSD, de forma que solo el resto de pesos (los que realmente requieren ancho de banda de memoria) deben estar en VRAM. Segundo, el uso de `gguf-refine` sobre los expertos enrutados: sobre la matriz de importancia, se recalcula el redondeo de los pesos de cada experto para que la salida del experto cuantizado se acerque lo máximo posible a la del modelo original en BF16, manteniendo los mismos tipos y tamaños y sin romper la compatibilidad con llama.cpp. La model card no indica la composición del dataset de entrenamiento del modelo base, ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional y razonamiento de varios pasos, con modo de razonamiento de esfuerzo alto (`high`) que la model card menciona en el contexto de Agent Arena.
- Comprensión de imágenes en entrada (entrada imagen-texto), según el pipeline declarado.
- Soporte de agentes y uso de herramientas: las citas de la model card mencionan sesiones de agente y llamadas a herramientas (`tool calls`) en el corpus de evaluación.
- Generación y análisis de código (C++, Python) y comandos de shell, según el corpus de validación de cuantización.
- Matemáticas: aparece en el conjunto de evaluación de chat (`code and math`).
- Capacidades multilingües: no disponibles como dato verificado; el corpus de calibración y evaluación de las cuantizaciones es en inglés técnico.
- Cuantizaciones con la tabla Engram separada, lo que permite distribuir la carga entre GPU, RAM y SSD.

## Casos de uso

- Ejecución local de un modelo de agentes de gran tamaño: con variantes como IQ4_XS_XL (86,9 GB de pesos + 67,3 GB de Engram) es viable sobre una estación de trabajo con GPU de 96 GB y suficiente RAM para la tabla Engram, manteniendo calidad razonable (KLD medio en documentos 0,265; acuerdo de token superior 89,8 %).
- Servidores de inferencia con llama.cpp en producción: los GGUF estándar son consumibles directamente por `llama.cpp` y por servidores compatibles (endpoints compatibles según los metadatos), lo que permite desplegar el modelo detrás de una API local o interna.
- Evaluación rápida de modelos MoE a gran escala por parte de investigadores: la separación VRAM/Engram permite probar el modelo en equipos modestos (Q2_K_L con 59,8 GB de pesos) y decidir antes de invertir en infraestructura.
- Aplicaciones de agente con uso de herramientas: la combinación de reasoning de alto esfuerzo, tool calling y pesos GGUF distribuibles entre GPU y RAM encaja en pipelines de automatización (ej. ejecución de tareas con código y comandos de shell).
- Procesamiento de capturas de pantalla y documentos con imágenes: el pipeline `image-text-to-text` habilita flujos de extracción de información desde imágenes en entornos sin acceso a soluciones en la nube.
- Validación de calidad de cuantizaciones en entornos de I+D: el repo incluye `kld_data/` con el corpus y los registros de divergencia KL, útil para reproducir y comparar cuantizaciones sobre texto técnico y chat retenido.
- Sintonización de despliegue en SSD: al poder residir la tabla Engram (hasta 67,3 GB) en SSD, se pueden construir estaciones con poca RAM y GPU limitada que mantengan el modelo operativo, a costa de latencia en el acceso a la tabla.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card incluye, eso sí, métricas de calidad de las cuantizaciones frente al modelo en BF16 (divergencia KL media, mediana y acuerdo de token superior) medidas sobre dos corpus: 56 archivos Markdown de documentación técnica (fragmentos de 4.096 tokens) y chat retenido (conversaciones, sesiones de agente, tool calls, código y matemáticas, 32 fragmentos de 4.096 tokens). Los valores están en la tabla de archivos de la model card del repositorio.

## Requisitos de hardware

- La VRAM necesaria corresponde al tamaño de los "weights" (excluyendo la tabla Engram), que puede residir en RAM o SSD. Según la tabla del repositorio: Q8_0 requiere 165,5 GB; Q5_K_XL, 116,7 GB; Q4_K_XL, 97,8 GB; IQ4_XS_XL, 86,9 GB; Q3_K_XL, 76,5 GB; IQ3_XXS_XL, 64,9 GB; Q2_K_XL, 59,8 GB.
- La tabla Engram ocupa 67,3 GB en Q8_0 (o 43,6 GB en Q5_0 en las variantes con acabado _L), aunque puede mantenerse en RAM del sistema o en SSD.
- GPU recomendadas: según la model card, la cuantización más grande que cabe en una GPU de 96 GB es IQ4_XS_XL; para Q4_K_XL (97,8 GB de pesos) se necesita equipo por encima de 96 GB; en ningún caso cabe en GPUs de consumo (24 GB o menos) manteniendo la cuantización mínima publicada con calidad aceptable.
- Opciones de despliegue: llama.cpp y derivados; los metadatos del repo indican compatibilidad con endpoints (`endpoints_compatible`). No se mencionan vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad GGUF |
|---|---|---|---|---|---|
| Hy4.1-flash (Tencent) | 220B | 12B | no disponible | tencent-hy-license | Sí (esta colección) |
| Gemini 3.8 Flash | no disponible | no disponible | no disponible | propietaria | no aplica (API) |
| Claude Haiku 5.5 | no disponible | no disponible | no disponible | propietaria | no aplica (API) |
| Grok 4.7 | no disponible | no disponible | no disponible | propietaria | no aplica (API) |

La model card sitúa a Hy4.1-flash en Agent Arena junto a Gemini 3.8 Flash, Claude Haiku 5.5 y Grok 4.7, con un coste de 0,06 dólares por tarea frente a 0,57 dólares del modelo mediano. No se dispone de datos de parámetros, contexto ni licencia de esos modelos en la información proporcionada, por lo que la comparativa queda limitada a la referencia de la model card.

## Limitaciones y advertencias

- Licencia `tencent-hy-license`, con enlace a `https://huggingface.co/tencent/Hy4.1-flash/blob/main/LICENSE`; al ser una licencia "other" no estándar, debe revisarse antes de cualquier uso comercial.
- El tamaño del repositorio (2.446,8 GB) implica un coste de almacenamiento y descarga muy elevado; los despliegues deben seleccionar una única cuantización, no el repositorio completo.
- El ajuste en VRAM depende de separar correctamente la tabla Engram; si la tabla acaba en VRAM por error, los requisitos de memoria se disparan (hasta 67,3 GB adicionales).
- Las cuantizaciones Q2 y Q3 muestran divergencias KL significativamente mayores (Q2_K_XL: 0,568 en documentos; Q3_K_L: 0,367) y menor acuerdo de token (83,6 % en Q2_K_XL), por lo que puede esperarse degradación perceptible en razonamiento, código y matemáticas.
- Los datos de calidad son del autor del repo GGUF y no han sido validados de forma independiente.
- Los idiomas soportados no están documentados; el corpus de calibración y evaluación es íntegramente en inglés técnico, lo que deja la evaluación multilingüe sin cobertura.
- El rendimiento mostrado en Agent Arena corresponde al modelo original en esfuerzo de razonamiento alto y en BF16, no a las cuantizaciones publicadas aquí.
- Riesgo de alucinación: no se documentan tasas de alucinación ni evaluaciones de seguridad; como en cualquier modelo generativo, se recomienda verificación humana en aplicaciones críticas.
- No se conocen detalles de sesgos ni de datos de entrenamiento, por lo que no es posible evaluar sesgos específicos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Serveurperso/Hy4.1-flash-GGUF
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Licencia del modelo base: https://huggingface.co/tencent/Hy4.1-flash/blob/main/LICENSE
- Repositorio gguf-refine: https://github.com/AesSedai/gguf-refine
- Agent Arena (puntuación de Hy4.1-flash): https://arena.ai/leaderboard/agent/models/hy4.1-flash-high-pi5c
- Datos de evaluación de cuantización (KLD): https://huggingface.co/Serveurperso/Hy4.1-flash-GGUF/tree/main/kld_data
- Cuantización Q5_K_XL (archivo): https://huggingface.co/Serveurperso/Hy4.1-flash-GGUF/blob/main/Hy4.1-flash-220B-A12B-v1.0-Q5_K_XL.gguf
- Cuantización IQ4_XS_XL (archivo): https://huggingface.co/Serveurperso/Hy4.1-flash-GGUF/blob/main/Hy4.1-flash-220B-A12B-v1.0-IQ4_XS_XL.gguf
- Carpeta Q8_0: https://huggingface.co/Serveurperso/Hy4.1-flash-GGUF/tree/main/Q8_0
- Carpeta Q6_K_XL: https://huggingface.co/Serveurperso/Hy4.1-flash-GGUF/tree/main/Q6_K_XL
