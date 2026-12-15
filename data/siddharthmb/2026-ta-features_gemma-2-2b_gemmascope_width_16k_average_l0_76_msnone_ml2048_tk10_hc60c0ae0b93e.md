# siddharthmb/2026.TA.features_gemma-2-2b_gemmascope_width_16k_average_l0_76_msNone_ml2048_tk10_hc60c0ae0b93e

## Resumen

Este repositorio no contiene un modelo de lenguaje generativo, sino una caché empaquetada de características (*feature cache*) producida por la herramienta `circuit-tracer` mediante el comando `analysis.features.collect`. El artefacto se asocia al modelo base `gemma-2-2b_gemmascope_width_16k_average_l0_76`, un transcoder de GemmaScope de 2.000 millones de parámetros con anchura de 16.000 características y sparsity media L0 de 76, y sirve como material de interpretabilidad mecanicista: permite inspeccionar qué características se activan ante textos concretos y construir grafos de atribución sobre el modelo.

El paquete ocupa 2,4 GB e incluye índices comprimidos (`features/index.json.gz`) y ficheros binarios por capa (`features/layer_N.bin`), con un total de 138.458 tokens procesados: 56.571 del dominio de chat (derivados de `lmsys-chat-1m-splits`) y 81.887 de texto web (procedente de `fineweb-1m-sample`). Su relevancia radica en que permite reproducir análisis de circuitos y atribuciones sin recalcular las activaciones del transcoder, algo útil para investigadores que estudian el comportamiento interno de Gemma 2 2B.

No es un modelo desplegable para inferencia ni para generación de texto: se consume mediante las API de `circuit-tracer` para construir grafos de atribución y explorar características individuales por identificador de Cantor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (caché de características de un transcoder GemmaScope sobre Gemma 2 2B) |
| Parametros totales | No disponible (el transcoder asociado es de anchura 16k, L0 medio 76; el modelo base Gemma 2 2B tiene 2,6B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (configuración `ml2048` sugiere ventana de 2048 tokens en la recolección) |
| Tipos de cuantizacion | No disponible (artefacto binario de características, no pesos de modelo) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | Índice `features/index.json.gz` y ficheros binarios `features/layer_N.bin` (formato `circuit-tracer`) |

## Arquitectura y entrenamiento

El artefacto es una caché de activaciones de características generada por `analysis.features.collect` sobre el transcoder `gemma-2-2b_gemmascope_width_16k_average_l0_76`, un transcoder de GemmaScope entrenado para aproximar las salidas de capas de Gemma 2 2B mediante una representación dispersa de 16.000 características por capa con activación media L0 de 76. La recolección procesó 138.458 tokens repartidos en dos dominios (chat y fineweb), y el resultado se empaqueta en un índice comprimido más ficheros binarios por capa para consulta rápida.

No hay entrenamiento de un modelo nuevo en este repositorio: se trata de un volcado de características que puede actuar como `--feature_data_path` (características del adaptador) o `--base_feature_data_path` (características base de GemmaScope) en `python -m analysis.attribution.graphs.build_graphs`. El visor asociado (`python -m analysis.attribution.serve`) transmite ejemplos de nodos seleccionados desde el índice y los ficheros binarios.

## Capacidades

- Almacenamiento y consulta de características dispersas por capa e índice, accesibles mediante `load_circuit_tracer_feature_from_hub` con identificadores de Cantor.
- Construcción de grafos de atribución sobre el transcoder GemmaScope de Gemma 2 2B.
- Servido de ejemplos por característica a través del visor de `circuit-tracer`.
- Cobertura de dos dominios de texto: conversacional (LMSYS-Chat-1M) y web (FineWeb).
- Integración con el dashboard de colecciones (`analysis.features.dashboard`) para explorar metadatos, histogramas y anotaciones.
- No ofrece generación de texto, tool calling, agentes, visión, audio ni capacidades multilingües propias.

## Casos de uso

- Investigación de interpretabilidad mecanicista: usar la caché como `--feature_data_path` en `build_graphs` para construir grafos de atribución sobre prompts concretos sin recalcular activaciones del transcoder, acelerando experimentos de análisis de circuitos.
- Auditoría de características en dominios específicos: comparar activaciones entre los 56.571 tokens de chat y los 81.887 de FineWeb para estudiar cómo cambia la representación interna entre texto conversacional y texto web.
- Exploración interactiva de características: arrancar el visor con `python -m analysis.attribution.serve` para inspeccionar ejemplos de activación de cada característica por capa e índice.
- Reproducibilidad de experimentos: fijar una instantánea exacta de características (con hash `hc60c0ae0b93e`) para que los grafos de atribución publicados en un paper o informe sean reproducibles.
- Docencia y formación en interpretabilidad: mostrar a estudiantes cómo se estructura una caché de características de un transcoder GemmaScope real y cómo se consulta por identificador de Cantor.
- Desarrollo de herramientas sobre `circuit-tracer`: usar el repositorio como fixture de pruebas para validar lectores de índices, histogramas y sidecars de anotación en pipelines propios.
- Análisis comparativo de transcoders: emplear esta caché como referencia frente a otras configuraciones de anchura o L0 del mismo modelo base Gemma 2 2B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Almacenamiento: 2,4 GB para el repositorio completo (índice comprimido y ficheros binarios por capa).
- VRAM: no disponible; el artefacto es una caché en disco, no pesos de modelo en GPU.
- GPU recomendadas: no aplica para la caché en sí; los grafos de atribución sobre Gemma 2 2B se benefician de GPU con al menos 16 GB de VRAM para cargar el transcoder y el modelo base.
- Cabe en GPU de consumo: la caché sí (disco); la ejecución de grafos de atribución sobre Gemma 2 2B en cuantización FP16 requiere del orden de 6-8 GB de VRAM, por lo que es viable en RTX 3090/4090.
- Opciones de despliegue: no aplica vLLM, llama.cpp, Ollama ni TGI; el consumo se realiza mediante `circuit-tracer` (`analysis.features.collect`, `analysis.attribution.graphs.build_graphs`, `analysis.attribution.serve`, `analysis.features.dashboard`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Aspecto | Este repositorio | Caché de características GemmaScope estándar | Transcoder `gemma-2-2b_gemmascope_width_16k_average_l0_76` |
|---|---|---|---|
| Tipo | Caché de características empaquetada | Caché de características | Transcoder (modelo de interpretabilidad) |
| Modelo base | Gemma 2 2B | Gemma 2 2B | Gemma 2 2B |
| Anchura / L0 | 16k / 76 (heredados) | Variable | 16k / 76 |
| Tokens procesados | 138.458 (chat + fineweb) | Variable | No aplica |
| Licencia | No disponible | Según el repositorio de origen | No disponible en la información |
| Uso principal | Grafos de atribución y visor | Análisis de características | Extracción de características |

No se dispone de datos suficientes para comparar rendimiento numérico con alternativas concretas; la comparativa anterior es estructural.

## Limitaciones y advertencias

- No es un modelo generativo: no debe usarse para inferencia, chat, código ni tareas de NLP estándar.
- La licencia no está declarada en el repositorio; antes de uso comercial o redistribución debe verificarse la licencia del modelo base Gemma 2 y del transcoder GemmaScope asociados.
- La caché cubre únicamente 138.458 tokens de dos dominios (chat y FineWeb); las conclusiones sobre características fuera de esos dominios pueden no ser representativas.
- El nombre del repositorio incluye `ml2048`, lo que sugiere una ventana de recolección de 2048 tokens; contextos más largos no están cubiertos por esta caché.
- Los identificadores de características dependen de la configuración exacta del transcoder (`width_16k`, `average_l0_76`) y del hash `hc60c0ae0b93e`; mezclar cachés de configuraciones distintas produce atribuciones inválidas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria conocida.
- La fecha de creación (2026-08-24) y actualización (2026-10-11) indican un artefacto reciente; puede haber cambios en el formato de `circuit-tracer` que rompan la compatibilidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/siddharthmb/2026.TA.features_gemma-2-2b_gemmascope_width_16k_average_l0_76_msNone_ml2048_tk10_hc60c0ae0b93e
- Modelo base (transcoder GemmaScope): https://huggingface.co/gemma-2-2b_gemmascope_width_16k_average_l0_76
- Dataset de chat: https://huggingface.co/datasets/siddharthmb/2026.transcoder-adapters.lmsys-chat-1m-splits
- Dataset FineWeb: https://huggingface.co/datasets/science-of-finetuning/fineweb-1m-sample
- Configuración de la colección: `feature_collection_config.json` (incluido en el repositorio)
