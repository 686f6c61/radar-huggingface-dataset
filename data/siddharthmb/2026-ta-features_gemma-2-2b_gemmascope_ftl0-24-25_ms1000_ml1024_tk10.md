# siddharthmb/2026.TA.features_gemma-2-2b_gemmascope_ftL0-24-25_ms1000_ml1024_tk10

## Resumen

Este repositorio no contiene un modelo de lenguaje generativo, sino una caché empaquetada de características (feature cache) producida por la herramienta `circuit-tracer`. Se trata de un artefacto de interpretabilidad: almacena las activaciones de características extraídas de transcoders y adaptadores aplicados sobre el modelo base `gemma-2-2b_gemmascope_width_16k_average_l0_76`, un conjunto de transcoders GemmaScope de anchura 16k y L0 medio de 76 entrenados sobre Gemma 2 2B. El autor es el usuario de Hugging Face `siddharthmb`.

El propósito del artefacto es servir como fuente de datos para la construcción de grafos de atribución (attribution graphs), una técnica de interpretabilidad mecanicista que traza qué características intermedias contribuyen a una predicción concreta. Los grafos leen este repositorio como un escaneo de características, y el visor asociado transmite los ejemplos de un nodo al hacer clic sobre él, leyendo los ficheros `features/index.json.gz` y `features/layer_N.bin`.

El paquete cubre 871.014 tokens en total, repartidos entre 391.794 tokens de dominio conversacional (derivados de LMSYS-Chat-1M) y 479.220 tokens de texto web (muestra de FineWeb). Su relevancia es acotada: interesa a investigadores que trabajan en interpretabilidad de Gemma 2 2B con transcoders, no a desarrolladores que buscan un modelo para inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo generativo; caché de características de transcoders sobre Gemma 2 2B (transformer decoder-only en el base) |
| Parametros totales | No disponible (el modelo base Gemma 2 2B tiene 2,6 mil millones, dato externo al repo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (artefacto de activaciones, no pesos cuantizables) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | No disponible; el repo contiene ficheros binarios de características (`features/layer_N.bin`) e índice comprimido (`features/index.json.gz`) |
| Tamano del repositorio | 2,6 GB |
| Modelo base | `gemma-2-2b_gemmascope_width_16k_average_l0_76` |
| Libreria | `circuit-tracer` |
| Tokens procesados | 871.014 (chat: 391.794; fineweb: 479.220) |
| Estado | Completo |

## Arquitectura y entrenamiento

El artefacto no entrena un modelo: recoge activaciones de un conjunto de transcoders GemmaScope de anchura 16k y L0 medio de 76, aplicados sobre Gemma 2 2B. Los transcoders son autoencoders dispersos que aproximan la salida de una capa del transformer a partir de sus activaciones, de modo que cada dimensión latente actúa como una característica interpretable. El nombre del repositorio indica además adaptadores de transcoder (`transcoder-adapters`) y un rango de capas de trabajo entre L0 y L24-25, con parámetros de recolección `ms1000_ml1024_tk10`.

La recolección se ejecutó mediante `analysis.features.collect`, que empaqueta las características en un almacén indexado por identificadores de Cantor (`cantor_pair(layer, idx)`), lo que permite recuperar una característica concreta sin cargar el visor. Los datos de entrada son dos conjuntos: una partición de LMSYS-Chat-1M orientada a conversación y una muestra de un millón de documentos de FineWeb para texto web. No se documentan pasos de RLHF, DPO ni ajuste fino supervisado, porque no es un modelo entrenado para generar.

## Capacidades

- Extracción y almacenamiento de características de transcoder para el modelo base Gemma 2 2B.
- Soporte de grafos de atribución mediante `analysis.attribution.graphs.build_graphs`, con rutas separadas para características de adaptadores (`--feature_data_path`) y características base de GemmaScope (`--base_feature_data_path`).
- Servicio de visor interactivo (`analysis.attribution.serve`) que transmite ejemplos de un nodo seleccionado bajo demanda.
- Recuperación programática de una característica individual por identificador de Cantor.
- Panel de exploración de la colección completa a partir de `feature_metadata.json`, el almacén empaquetado y los ficheros auxiliares de histogramas y anotaciones.
- Cobertura de dos dominios de texto: conversacional y web.
- No ofrece generación de texto, razonamiento, código, matemáticas, visión, tool calling ni capacidades multilingües propias.

## Casos de uso

- Análisis de circuitos en Gemma 2 2B: construir grafos de atribución sobre prompts concretos para identificar qué características intermedias influyen en la predicción, usando este repo como fuente de escaneo de características.
- Exploración interactiva de características: levantar el visor y revisar los ejemplos que activan cada característica, útil para etiquetar manualmente dimensiones latentes de los transcoders.
- Investigación en interpretabilidad comparada: contrastar características de adaptadores frente a características base de GemmaScope sobre los mismos inputs, gracias a las dos rutas de carga previstas.
- Auditoría de dominios: analizar diferencias de activación entre el subconjunto conversacional (391.794 tokens) y el subconjunto web (479.220 tokens) para estudiar cómo cambia la representación según el registro del texto.
- Docencia y reproducción de experimentos: el paquete completo y su configuración (`feature_collection_config.json`) permiten reproducir el pipeline de recolección y servir como ejemplo de uso de `circuit-tracer`.
- Base para anotaciones posteriores: los ficheros auxiliares de histogramas y anotaciones facilitan integrar las características en estudios de monosemanticidad o en la construcción de conjuntos etiquetados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 2,6 GB en disco; se recomienda ese espacio libre como mínimo para la descarga y algo más para el índice descomprimido y cachés temporales.
- Para construir grafos de atribución es necesario cargar además el modelo base Gemma 2 2B y los transcoders GemmaScope, lo que añade varios GB de pesos en memoria.
- VRAM estimada para inferencia: no disponible (no es un modelo de inferencia; el consumo depende del modelo base y del tamaño de los grafos construidos).
- GPU recomendadas: no disponible en la información proporcionada; el trabajo con Gemma 2 2B y transcoders de anchura 16k es viable en GPUs de gama alta de consumo, pero no se documenta una recomendación oficial.
- Opciones de despliegue: el flujo previsto es el propio ecosistema `circuit-tracer` (`analysis.features.collect`, `analysis.attribution.graphs.build_graphs`, `analysis.attribution.serve` y `analysis.features.dashboard`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada artefactos comparables de cachés de características para Gemma 2 2B con los que establecer una comparación de parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- No es un modelo utilizable para generación: cualquier intento de usarlo como LLM fallará, ya que contiene activaciones empaquetadas, no pesos.
- La licencia no está declarada en el repositorio, lo que impide determinar condiciones de uso comercial; además, el modelo base Gemma 2 está sujeto a los términos de Google, que deben revisarse por separado.
- Cobertura limitada a 871.014 tokens y a dos dominios (chat y web); las características pueden no generalizar a otros registros, idiomas o tareas.
- El rango de capas y los hiperparámetros de recolección (`ms1000_ml1024_tk10`) condicionan qué características están representadas; no cubre necesariamente todas las capas del modelo base.
- Dependencia fuerte de la librería `circuit-tracer` y de rutas y módulos internos (`analysis.*`, `helpers.ids`), con riesgo de rotura si cambia la API.
- El visor requiere acceso a un directorio de colección en el clúster, lo que limita la reproducibilidad fuera de ese entorno.
- Sin descargas ni interacciones registradas, no hay validación comunitaria de la calidad del empaquetado.
- No debe interpretarse ninguna característica como explicación causal sin validación experimental adicional.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/siddharthmb/2026.TA.features_gemma-2-2b_gemmascope_ftL0-24-25_ms1000_ml1024_tk10
- Modelo base referenciado: https://huggingface.co/gemma-2-2b_gemmascope_width_16k_average_l0_76
- Dataset de conversación: https://huggingface.co/datasets/siddharthmb/2026.transcoder-adapters.lmsys-chat-1m-splits
- Dataset de texto web: https://huggingface.co/datasets/science-of-finetuning/fineweb-1m-sample
- Configuración de la recolección: `feature_collection_config.json` (incluido en el repositorio)
