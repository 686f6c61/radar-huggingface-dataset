# Omundu/colministral3-8b-v1

## Resumen

ColMinistral3 8B v1 es un modelo de recuperación visual de documentos (visual document retrieval) desarrollado por Omundu en colaboración con Antemeta y Hewlett Packard Enterprise. Se construye sobre Ministral-3-8B-Instruct-2512 de Mistral AI y sigue la estirpe ColPali: en lugar de extraer texto, analizar el layout o generar descripciones, el modelo procesa directamente la imagen de la página y la convierte en una representación multi-vector mediante late interaction (MaxSim). Esto permite buscar en gráficos, tablas, escaneos y diapositivas sin ningún paso intermedio de OCR o parsing.

El modelo tiene 8.382.466.368 parámetros reales según los pesos en safetensors (8.500 millones de parámetros de lenguaje más 400 millones del codificador visual, según la model card). Cada página se representa con aproximadamente 1.157 vectores de 320 dimensiones (máximo 1.572), lo que ocupa unos 0,74 MB por página en bf16. Una consulta de texto se convierte en un vector por token y las páginas se ordenan por late interaction.

Su relevancia actual radica en que combina un rendimiento puntero en los benchmarks ViDoRe (91,40 en v1, 63,06 en v2 y 59,41 en v3 con nDCG@5) con soporte multilingüe para inglés, francés, alemán, español, italiano y portugués, y con un formato de índice compacto que abarata el despliegue de sistemas de búsqueda documental a gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (ColPali: modelo de lenguaje Ministral-3-8B + torre de visión), late interaction (MaxSim) |
| Parametros totales | 8.382.466.368 (8.500 M de lenguaje + 400 M de visión segun model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | en, fr, de, es, it, pt |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers, requiere trust_remote_code=True) |

## Arquitectura y entrenamiento

ColMinistral3 8B v1 parte de Ministral-3-8B-Instruct-2512 y aplica adaptadores DoRA sobre el modelo de lenguaje, además de reentrenar la torre de visión. El resultado es un codificador ColPali que proyecta cada página-imagen en un conjunto de vectores de 320 dimensiones (hasta 1.572 por página) y cada consulta de texto en un vector por token; la relevancia se calcula con late interaction mediante MaxSim entre los vectores de consulta y de página. Esta arquitectura elimina por completo la necesidad de extracción de texto, análisis de layout o generación de captions.

Los adaptadores DoRA están fusionados en los pesos publicados (layout estándar de transformers, cargable con `AutoModel`), aunque las puntuaciones de la model card se midieron con los adaptadores sin fusionar (revisión `d0752676`). El entrenamiento cubre documentos multilingües y se evalúa con el protocolo MTEB 2.3.2 sobre NVIDIA H100 en bf16. La model card no detalla el número de tokens de entrenamiento ni la composición exacta del dataset, más allá de indicar que ciertas tareas de la colección JinaVDR (idiomas y tipos de documento ausentes) se reservaron como control fuera de distribución.

## Capacidades

- Recuperación visual de documentos: indexa páginas como imágenes y las ordena frente a consultas de texto mediante late interaction.
- Búsqueda directa en gráficos, tablas, escaneos, diapositivas y formularios sin OCR ni parsing de layout.
- Representación multi-vector compacta: unos 1.157 vectores de 320 dimensiones por página (máximo 1.572), aproximadamente 0,74 MB por página en bf16.
- Multilingüe en seis idiomas: inglés, francés, alemán, español, italiano y portugués, tanto en documentos como en consultas.
- Generalización a idiomas y escrituras no vistos en entrenamiento (árabe, hindi, japonés, chino, ruso) y a tipos de documento no vistos (periódicos históricos, recetas médicas, mapas, capturas de tuits).
- Extracción de características (feature-extraction) y uso con sentence-transformers.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.

## Casos de uso

- Búsqueda documental empresarial: indexar contratos, informes y presentaciones como imágenes y permitir consultas en lenguaje natural en seis idiomas, sin pipeline de OCR que se rompa con maquetaciones complejas.
- Recuperación sobre tablas financieras: el modelo obtiene 97,66 en TabFQuAD (tablas en francés) y 60,84 en EconomicsReports, por lo que es adecuado para localizar cifras en estados financieros escaneados.
- Atención al cliente con base documental: construir un RAG visual sobre manuales y fichas de producto donde el usuario pregunta en español o italiano y el sistema recupera la página exacta del PDF.
- Digitalización de archivos históricos: los controles fuera de distribución (62,17 en tipos de documento no vistos) muestran capacidad para periódicos antiguos y escaneos, útil en bibliotecas y hemerotecas.
- Búsqueda en documentación científica y técnica: 75,39 en la tarea ComputerScience y 65,73 en Energy de ViDoRe v3 permiten recuperar figuras y tablas de artículos y patentes.
- Compliance y auditoría documental: indexar formularios y prescripciones médicas (63,89 en Pharmaceuticals) para localizar evidencias por similitud visual, con un índice de 0,74 MB por página que abarata el almacenamiento.
- Despliegue multilingüe en la UE: cubre los principales idiomas europeos con puntuaciones homogéneas en ViDoRe v3 (entre 58,64 y 60,25), lo que simplifica una única infraestructura de búsqueda.

## Benchmarks y rendimiento

Resultados medidos con MTEB 2.3.2, benchmarks completos, NVIDIA H100, bf16; nDCG@5 × 100 (ViDoRe v3 en la card usa nDCG@5 en la tabla principal y nDCG@10 en la ejecución oficial MTEB 2.28.2 sobre las 8 tareas públicas).

| Benchmark (nDCG@5) | ColMinistral3 8B v1 | ColMinistral3 3B v1 |
|---|---:|---:|
| ViDoRe v1 (10 tareas) | 91,40 | 90,70 |
| ViDoRe v2 (4 tareas, 4 idiomas) | 63,06 | 64,40 |
| ViDoRe v3 (8 tareas, 6 idiomas) | 59,41 | 57,38 |
| Control A: idiomas/escrituras no vistos (9 tareas) | 73,32 | 72,49 |
| Control B: tipos de documento no vistos (10 tareas) | 62,17 | 63,53 |

Ejecución oficial MTEB 2.28.2 con pesos fusionados: ViDoRe v1 91,45; ViDoRe v2 63,00; ViDoRe v3 61,77 (nDCG@10).

Por idioma en ViDoRe v3: inglés 60,25; francés 59,80; alemán 59,05; español 59,58; italiano 59,16; portugués 58,64. En ViDoRe v2: inglés 62,39; francés 59,08; alemán 60,51; español 59,57.

## Requisitos de hardware

- VRAM estimada para inferencia: no publicada; con 8.382 millones de parámetros, en bf16 los pesos ocupan unos 16,8 GB, por lo que se necesitan al menos 20-24 GB de VRAM para inferencia cómoda con overhead de activaciones y la torre de visión.
- GPU recomendadas: NVIDIA H100 (entorno de evaluación oficial), A100 40/80 GB; una RTX 4090 de 24 GB puede ser suficiente en bf16 con batch pequeño.
- Cabe en GPU de consumo: previsiblemente en RTX 4090 (24 GB) y RTX 3090 (24 GB); en GPUs de 16 GB requeriría cuantización, cuyos formatos no están documentados.
- Opciones de despliegue: transformers con `trust_remote_code=True` (modelo y processor incluidos en el repositorio); compatible con sentence-transformers; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el coste dominante es la codificación de páginas, y cada página genera unos 1.157 vectores de 320 dimensiones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ViDoRe v1 | ViDoRe v2 | ViDoRe v3 | Licencia |
|---|---|---:|---:|---:|---:|---|
| ColMinistral3 8B v1 | 8,9 B (8,5 B LM + 0,4 B visión) | no disponible | 91,40 | 63,06 | 59,41 | no disponible |
| ColMinistral3 3B v1 | 3,9 B | no disponible | 90,70 | 64,40 | 57,38 | no disponible |
| Otros modelos ColPali/ColQwen | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación con modelos de la familia ColPali o ColQwen de otros autores debe hacerse contra el leaderboard MTEB (ViDoRe v1, v2 y v3); la model card advierte que puntuaciones obtenidas en otro entorno de evaluación pueden diferir hasta en un punto por benchmark.

## Limitaciones y advertencias

- No es un modelo generativo: solo produce embeddings para recuperación; no responde preguntas ni genera texto.
- Licencia no disponible: no se puede confirmar el uso comercial; es imprescindible verificar los términos antes de producción.
- Riesgo de degradación en idiomas y escrituras no entrenados: el control A muestra 23,31 en documentos gubernamentales en hindi, muy por debajo del resto.
- Rendimiento desigual por tarea: 46,23 en FinanceFr y 46,17 en Physics (ViDoRe v3), frente a 75,39 en ComputerScience.
- El modelo 3B supera al 8B en ViDoRe v2 (64,40 frente a 63,06) y en tipos de documento no vistos (63,53 frente a 62,17), con 2,3 veces menos parámetros.
- Discrepancia entre pesos fusionados y sin fusionar: las puntuaciones de la card se midieron con adaptadores sin fusionar; la ejecución MTEB oficial con pesos fusionados da valores ligeramente distintos.
- Dependencia de `trust_remote_code=True`: implica ejecutar código personalizado del repositorio, con el riesgo de seguridad asociado.
- Longitud de contexto y esquema de cuantización no documentados, lo que complica la planificación de memoria en producción.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de recuperación errónea: el modelo puede ordenar páginas irrelevantes como relevantes en dominios alejados del entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Omundu/colministral3-8b-v1
- Modelo hermano ColMinistral3 3B v1: https://huggingface.co/Omundu/colministral3-3b-v1
- Modelo base Ministral-3-8B-Instruct-2512: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512
- Leaderboard MTEB (ViDoRe v1, v2, v3): https://huggingface.co/spaces/mteb/leaderboard
