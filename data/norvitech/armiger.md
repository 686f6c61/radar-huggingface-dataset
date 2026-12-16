# NorviTech/armiger

## Resumen

Armiger es un clasificador de texto en formato ONNX cuantizado a INT8, desarrollado por NorviTech, disenado especificamente para clasificar metadatos de BitTorrent y DHT. El modelo se distribuye como un unico fichero `armiger.int8.onnx` de 8,2 MB (7,85 MiB en disco) y forma parte de la familia de releases v5.0.0 (Foundry Gen-5). Su proposito es identificar y clasificar el contenido de nombres de ficheros y metadatos de torrents (por ejemplo, titulos de peliculas, series, software, etc.) sin necesidad de GPU ni APIs de pago.

El modelo esta pensado para inferencia en CPU con dependencias minimas: NumPy y ONNX Runtime. La model card menciona una version ampliada denominada Armiger Ultra v5.0.0, con 30,2 MB de pesos activos distribuidos en 18 ficheros, que incluye un featurizer en Rust, geometria de arbol de directorios de 40 dimensiones, indexacion `mmap` MIDX0003, cascada Static-INT8 calibrada, especialista Stage-2.5 hard-slice, Audio P(x) v4.5 y AniDB-35K Anime Gate, con un consumo de 119,0 MiB en configuracion de 4 etapas dentro de un contenedor de 512 MB y 1 vCPU.

La relevancia de Armiger radica en su enfoque especializado: no es un modelo generativo de proposito general, sino un clasificador de metadatos optimizado para entornos de recursos muy limitados, con soporte multilingue declarado para nueve idiomas (en, ja, fr, de, es, it, ru, ko, zh) y licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (clasificador ONNX; la model card menciona "ArmigerStandaloneONNX" y una arquitectura "Foundry Gen-5" en la version Ultra, sin detallar capas) |
| Parametros totales | No disponible (el fichero ONNX INT8 ocupa 8,2 MB; no se indica el numero de parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 (Static-INT8 calibrada en la version Ultra) |
| Idiomas soportados | en, ja, fr, de, es, it, ru, ko, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (fichero unico `armiger.int8.onnx`) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo (tipo de red, numero de capas, dimensiones de embeddings ni mecanismo de atencion). La model card describe el componente de software como `ArmigerStandaloneONNX`, un clasificador que requiere unicamente NumPy y ONNX Runtime. La version Ultra de la familia Foundry Gen-5 incorpora un featurizer en Rust sin dependencias, geometria de arbol de directorios de 40 dimensiones, indexacion `mmap` MIDX0003, una cascada Static-INT8 calibrada, un especialista Stage-2.5 hard-slice, un modulo de Audio P(x) v4.5 y un AniDB-35K Anime Gate. No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO.

La innovacion tecnica destacable es la optimizacion para inferencia en CPU con cuantizacion INT8 estatica calibrada, que permite ejecutar el modelo completo en un contenedor de 512 MB y 1 vCPU con una paridad declarada de 0,0 entre lotes de tamano 1 y 32 (B1-vs-B32).

## Capacidades

- Clasificacion de texto especializada en metadatos de BitTorrent y DHT: identifica el tipo de contenido a partir de nombres de ficheros y metadatos asociados.
- Clasificacion de medios (media-classification): etiquetado de contenido multimedia a partir de nombres de fichero.
- Clasificacion de metadatos (metadata-classification): categorizacion de entradas de metadatos.
- Soporte multilingue declarado para nueve idiomas: ingles, japones, frances, aleman, espanol, italiano, ruso, coreano y chino.
- Inferencia en CPU sin GPU ni API de pago, con dependencias minimas (NumPy y ONNX Runtime).
- La version Ultra anade un modulo de audio P(x) v4.5 y un filtro especifico para anime (AniDB-35K Anime Gate).
- No se menciona soporte de tool calling, function calling, agentes, razonamiento multi-paso ni generacion de texto.

## Casos de uso

- Clasificacion de torrents en indices y trackers: el modelo recibe el nombre del fichero y el tamano (como muestra el ejemplo de la model card: `{"name": "Tears.of.Steel.2012.1080p.BluRay.x264-OPEN", "size": 2400000000}`) y devuelve una categoria de contenido, lo que permite etiquetar automaticamente entradas en un indice sin intervencion manual.
- Filtrado y moderacion de contenido en plataformas P2P: al clasificar metadatos de torrents, el modelo puede alimentar pipelines de moderacion que detecten categorias no deseadas antes de indexar o mostrar resultados.
- Enriquecimiento de catalogos de medios: integrado en un pipeline de ingestion, el clasificador asigna etiquetas de genero o tipo de contenido a ficheros multimedia, facilitando la busqueda y organizacion en bibliotecas locales.
- Analisis de trafico DHT en investigacion de redes: el modelo puede clasificar los metadatos anunciados en la red DHT para estudios de caracterizacion del trafico P2P, con la ventaja de ejecutarse en CPU en entornos de recursos limitados.
- Despliegue en dispositivos de borde o contenedores ligeros: con un fichero ONNX de 8,2 MB y dependencias minimas, el modelo cabe en contenedores de 512 MB y 1 vCPU, lo que lo hace adecuado para servicios de clasificacion en entornos con restricciones de memoria y sin GPU.
- Clasificacion multilingue de metadatos: gracias al soporte declarado de nueve idiomas, el modelo puede procesar nombres de fichero y metadatos en distintos idiomas dentro de un mismo pipeline, sin necesidad de modelos separados por idioma.
- Preprocesado para sistemas de recomendacion de contenido: las etiquetas generadas por el clasificador pueden alimentar un motor de recomendacion que agrupe torrents o ficheros por categoria y tipo de medio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card menciona metricas de sistema (consumo de 119,0 MiB en configuracion de 4 etapas y 119,4 MiB en 6 etapas dentro de 512 MB y 1 vCPU, con paridad 0,0 entre B1 y B32), pero no incluye tablas de precision, recall, F1 ni comparaciones numericas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo esta disenado para inferencia en CPU con ONNX Runtime.
- GPU recomendadas: no disponibles; el modelo no requiere GPU.
- Cabe en consumer GPU: no aplica (no requiere GPU).
- Opciones de despliegue: ONNX Runtime con Python (dependencias: NumPy y ONNX Runtime). La model card no menciona vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un clasificador ONNX de este tipo.
- Latencia y throughput estimados: no disponibles. La model card indica que el modelo completo de la familia Ultra se ejecuta dentro de un contenedor de 512 MB y 1 vCPU, con paridad 0,0 entre lotes de tamano 1 y 32, pero no proporciona cifras de latencia ni throughput en milisegundos o peticiones por segundo.
- Tamano en disco: 8,2 MB (7,85 MiB) para el fichero `armiger.int8.onnx`; 30,2 MB de pesos activos en 18 ficheros para la version Ultra.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la informacion proporcionada. Armiger es un clasificador especializado en metadatos de BitTorrent y DHT con despliegue ONNX INT8 en CPU, una categoria para la que no se han identificado alternativas directas en los datos disponibles.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NorviTech/armiger | No disponible | No disponible | No disponible | Apache-2.0 | Hugging Face (ONNX) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se han documentado sesgos especificos en la informacion disponible. Al tratarse de un clasificador entrenado sobre metadatos de BitTorrent, puede heredar sesgos presentes en los datos de entrenamiento (por ejemplo, en la categorizacion de contenido).
- Riesgo de alucinacion: no aplica en el mismo sentido que en modelos generativos, pero el clasificador puede producir etiquetas incorrectas cuando los nombres de fichero son ambiguos, ofuscados o incompletos.
- Limitaciones de contexto o idioma: no se especifica la longitud de contexto; el soporte multilingue se declara para nueve idiomas, pero no se detalla el rendimiento por idioma.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificacion y distribucion con atribucion y aviso de licencia. No se indican restricciones adicionales.
- Caveats para produccion: la model card no documenta metricas de precision ni de calibracion del clasificador; la version principal distribuida en este repositorio es el fichero ONNX unico, mientras que las capacidades avanzadas (audio, anime gate, featurizer Rust) pertenecen a la version Ultra en un repositorio separado. El modelo depende de ficheros auxiliares (`vocab.json`, `calibration.json`) que deben descargarse junto al ONNX.
- La fecha de creacion del repositorio (2026-10-18) y la de actualizacion (2026-12-15) son posteriores a la fecha actual en algunos contextos; conviene verificar la vigencia de los enlaces y versiones.

## Enlaces

- Hugging Face (modelo principal): https://huggingface.co/NorviTech/armiger
- Hugging Face (version Ultra): https://huggingface.co/NorviTech/armiger-ultra
- Repositorio de software Armiger: https://github.com/spencernorton/armiger
- Pagina de modelos de NorviTech: https://norvitech.com/ai-models/#armiger
- Grafico de evolucion de sistemas: https://huggingface.co/NorviTech/armiger/resolve/main/assets/chart1_v500_systems_pareto.png
- Grafico de precision, seguridad y MMGL: https://huggingface.co/NorviTech/armiger/resolve/main/assets/chart2_v500_accuracy_safety_mmgl.png
