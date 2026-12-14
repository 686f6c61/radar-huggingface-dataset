# NTRanch/Ternary-Bonsai-2.5-27B-GGUF

## Resumen

Ternary-Bonsai-2.5-27B-GGUF es un espejo (mirror) sin modificaciones del fichero `Ternary-Bonsai-2.5-27B-Q2_0.gguf` publicado por PrismML en el repositorio `prism-ml/Ternary-Bonsai-2.5-27B-GGUF`. El autor de este repositorio, NTRanch (identificado en la model card como "Nice Thoughts Ranch estate"), se limita a archivar y redistribuir el fichero original con fines de re-descarga, verificando su integridad mediante sha256 contra el hash LFS publicado en el repositorio de origen. No se han introducido cambios en los pesos ni en la configuracion.

El modelo subyacente, segun los metadatos del Hub, cuenta con 26.895.998.464 parametros (aproximadamente 26,9 mil millones) y se distribuye en formato GGUF con una cuantizacion etiquetada como Q2 y asociada al termino "ternary", lo que sugiere pesos de baja precision (probablemente ternarios empaquetados o una cuantizacion de 2 bits). El repositorio ocupa 7,7 GB, un tamano coherente con pesos de muy baja precision para un modelo de ese numero de parametros.

La relevancia de esta ficha es limitada por la escasez de informacion: la model card del mirror no documenta arquitectura, datos de entrenamiento, contexto, idiomas ni benchmarks. Todo lo que se indica a continuacion se deriva de los metadatos disponibles o se marca explicitamente como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 26.895.998.464 (aprox. 26,9 B) |
| Parametros activos | no disponible (no se confirma que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q2 (etiqueta Q2_0; el nombre sugiere pesos ternarios/de 2 bits) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No disponible. La model card del mirror no describe la arquitectura del modelo base (no se especifica si es un transformer denso, un MoE o una arquitectura hibrida), ni el numero de tokens de entrenamiento, ni la composicion del dataset, ni si se aplicaron tecnicas de alineacion como RLHF o DPO. El unico dato estructural cierto es el recuento de parametros (26,9 B) y el formato de distribucion (GGUF con cuantizacion Q2).

La unica innovacion tecnica inferible es el propio esquema de cuantizacion: la denominacion "Ternary" y "Q2_0" apunta a pesos de muy baja precision (2 bits o ternarios), lo que explicaria que un modelo de 26,9 B ocupe solo 7,7 GB en el repositorio. No hay informacion publicada en la documentacion proporcionada sobre el metodo exacto de cuantizacion, el error introducido ni las tecnicas de recuperacion de precision empleadas.

## Capacidades

- Generacion de texto conversacional: la etiqueta `conversational` del Hub indica que el modelo esta orientado a dialogos multi-turno.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` sugiere que el fichero GGUF puede servirse a traves de infraestructura de inferencia compatible con los endpoints del Hub.
- Capacidades de razonamiento, codigo, matematicas o vision: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se declaran idiomas).
- Modo thinking u otras capacidades especiales: no disponible.

## Casos de uso

- Archivo y re-descarga de pesos: el proposito declarado del repositorio es servir como espejo de respaldo del fichero original de PrismML, util si el repositorio upstream deja de estar disponible o para verificar integridad mediante sha256.
- Despliegue en hardware con VRAM limitada: con 7,7 GB de pesos, el modelo puede caber en GPUs de consumo con 8-12 GB de VRAM mediante llama.cpp u Ollama, aunque la calidad derivada de la cuantizacion Q2 no esta documentada.
- Experimentacion con cuantizacion extrema: investigadores interesados en evaluar el impacto de pesos ternarios/de 2 bits en un modelo de 26,9 B pueden usar este fichero como punto de partida para medir degradacion frente a versiones de mayor precision.
- Pruebas de inferencia local con llama.cpp: al ser un GGUF estandar, puede cargarse en llama.cpp para validar compatibilidad y rendimiento en CPU o GPU.
- Evaluacion comparativa de esquemas de compresion: util para comparar el equilibrio tamano/calidad de Q2 frente a otras cuantizaciones del mismo modelo base, si estan disponibles.
- Integracion en pipelines conversacionales de bajo coste: por su reducido tamano en disco y su etiqueta conversacional, podria probarse en prototipos de chatbot, siempre con validacion previa de calidad dada la falta de benchmarks.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8-10 GB para cargar los pesos de 7,7 GB mas el overhead de contexto y cache KV; el valor exacto depende de la longitud de contexto, que no se conoce.
- GPU recomendadas: no hay recomendaciones publicadas. Por tamano, cabria en RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090, A100 y H100.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas con 8 GB o mas, aunque la cuantizacion Q2 implica una perdida de calidad no cuantificada.
- Opciones de despliegue: llama.cpp, Ollama y cualquier runtime compatible con GGUF; la etiqueta `endpoints_compatible` sugiere soporte en endpoints del Hub.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ternary-Bonsai-2.5-27B (este mirror) | 26,9 B | no disponible | GGUF Q2 | Apache 2.0 | Hugging Face (mirror) |
| prism-ml/Ternary-Bonsai-2.5-27B-GGUF (upstream) | 26,9 B | no disponible | GGUF (varias) | Apache 2.0 | Hugging Face |
| Alternativas de ~27 B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion suficiente para comparar con modelos alternativos de la misma categoria en terminos de rendimiento o contexto.

## Limitaciones y advertencias

- La cuantizacion Q2/ternaria degrada la calidad de forma significativa en la mayoria de esquemas conocidos; no hay datos publicados que cuantifiquen esa perdida en este modelo.
- No hay informacion sobre sesgos, datos de entrenamiento ni evaluaciones de seguridad, por lo que el riesgo de sesgo y de alucinacion no puede acotarse.
- Se desconoce la longitud de contexto y los idiomas soportados, lo que impide garantizar su comportamiento en conversaciones largas o en castellano.
- La licencia Apache 2.0 permite uso comercial segun los terminos de la model card upstream, pero el mirror no aporta garantias adicionales sobre el modelo original.
- Este repositorio es un espejo sin soporte del autor original; cualquier problema de calidad o compatibilidad debe contrastarse con el repositorio de PrismML.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria disponible.

## Enlaces

- Mirror en Hugging Face: https://huggingface.co/NTRanch/Ternary-Bonsai-2.5-27B-GGUF
- Repositorio upstream: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF
