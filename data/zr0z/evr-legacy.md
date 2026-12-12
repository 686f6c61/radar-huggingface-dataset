# ZR0Z/evr-legacy

## Resumen

EVR Legacy (identificador `ZR0Z/evr-legacy`) es un modelo publicado en Hugging Face por el usuario ZR0Z bajo una licencia propia denominada `evr-custom-attribution-royalty-1.0`. Se distribuye en formato MLX, es decir, orientado a la inferencia sobre Apple Silicon, y emplea un contenedor de pesos propietario con extension `.evrbin` en lugar de los formatos habituales safetensors o GGUF. El repositorio ocupa aproximadamente 2,2 GB y la model card indica un fichero pre-split de 2,0 GB denominado `model.evrbin` en su version `v0.0.1`.

La informacion publica disponible es extremadamente escasa: no se declaran parametros, arquitectura, longitud de contexto, idiomas ni pipeline de Hugging Face. La model card se limita a listar etiquetas y el tamano del artefacto, sin documentar el proceso de entrenamiento ni los datos utilizados. Por tanto, cualquier evaluacion tecnica debe tratarse como preliminar y basada en inferencias a partir del tamano del repositorio y del ecosistema MLX.

Su relevancia actual es limitada y acotada a experimentacion con formatos de pesos alternativos en Apple Silicon. No hay evidencia publica de benchmarks, adopcion comunitaria (0 descargas, 0 likes en el momento de la consulta) ni documentacion que permita recomendarlo para produccion. Se incluye en esta ficha por completitud del catalogo, con las advertencias correspondientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible (artefacto de 2,0 GB, compatible con un modelo de aproximadamente 1-4 mil millones de parametros segun cuantizacion) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (formato propietario `.evrbin`) |
| Idiomas soportados | no disponible |
| Licencia | `evr-custom-attribution-royalty-1.0` (licencia propia con atribucion y regalias) |
| Formato de pesos | `.evrbin` (contenedor propietario EVR), distribuido mediante la libreria MLX |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna del modelo. La unica pista tecnica es el uso de MLX como libreria de despliegue, lo que implica compatibilidad con el framework de arrays de Apple para chips M-series. El formato `.evrbin` es propietario y no esta documentado en la model card, por lo que se desconoce si encapsula pesos en precision completa, cuantizados o con algun esquema de compresion especifico.

Tampoco hay datos sobre el corpus de entrenamiento, el numero de tokens procesados, la composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO. La unica referencia temporal es la version `v0.0.1`, que sugiere un estado muy temprano de desarrollo. No se documentan innovaciones tecnicas como decodificacion especulativa, atencion lineal o arquitecturas hibridas.

## Capacidades

- Generacion de texto: no confirmada por documentacion, aunque es la funcion esperable en un modelo de lenguaje.
- Razonamiento, codigo y matematicas: no disponible.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se declaran idiomas).
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Integracion con el ecosistema MLX para inferencia en Apple Silicon: confirmada por las etiquetas del repositorio.

## Casos de uso

- Experimentacion con formatos de pesos alternativos: el modelo permite probar el contenedor `.evrbin` en entornos MLX, util para investigadores interesados en empaquetado de pesos fuera de safetensors o GGUF.
- Pruebas de concepto en Apple Silicon: al estar empaquetado para MLX, puede ejecutarse en Macs con chip M1/M2/M3/M4 para validar pipelines de inferencia local sin GPU dedicada.
- Evaluacion de licencias propietarias: sirve como caso de estudio de licencias con atribucion y regalias (`evr-custom-attribution-royalty-1.0`) frente a licencias permisivas como Apache 2.0 o MIT.
- Investigacion sobre trazabilidad de artefactos: el fichero pre-split de 2,0 GB permite analizar estrategias de division y carga de pesos en memoria unificada.
- Docencia sobre despliegue en el ecosistema Apple: util como ejemplo practico de integracion con MLX en cursos de ingenieria de IA.
- Auditoria de modelos con documentacion minima: sirve para estudiar los riesgos de adoptar modelos sin model card detallada ni benchmarks publicos.

En todos los casos, el uso en produccion requiere una evaluacion previa propia, dado que no hay evidencia publica de calidad, sesgos o rendimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision. El artefacto de 2,0 GB sugiere que la inferencia cabe en la memoria unificada de un Mac con 8 GB o mas, siempre que el formato `.evrbin` no requiera expansion en runtime.
- GPU recomendadas: al estar orientado a MLX, el hardware objetivo son chips Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra). No se documenta soporte para GPU NVIDIA o AMD.
- Compatibilidad con GPU de consumo: no confirmada fuera del ecosistema Apple.
- Opciones de despliegue: MLX es la unica libreria declarada. No hay evidencia de soporte en vLLM, llama.cpp, Ollama o TGI, dado el formato propietario.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La ausencia de datos sobre parametros, contexto, arquitectura y benchmarks impide establecer una comparacion rigurosa con alternativas de la misma categoria.

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| ZR0Z/evr-legacy | no disponible | no disponible | `evr-custom-attribution-royalty-1.0` | `.evrbin` (MLX) | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Documentacion minima: la model card no describe arquitectura, datos de entrenamiento ni capacidades, lo que impide una evaluacion tecnica rigurosa.
- Sin benchmarks publicos: no hay evidencia de calidad en tareas estandar como MMLU, HumanEval o GSM8K.
- Formato propietario: `.evrbin` no es un estandar abierto, lo que limita la portabilidad y el soporte en herramientas comunitarias.
- Licencia restrictiva: `evr-custom-attribution-royalty-1.0` incluye requisitos de atribucion y regalias cuyo alcance exacto debe revisarse en el fichero `LICENSE` antes de cualquier uso comercial.
- Sin adopcion comunitaria: 0 descargas y 0 likes en el momento de la consulta, lo que reduce la probabilidad de soporte o correcciones por parte de terceros.
- Idiomas no declarados: riesgo de comportamiento deficiente en castellano u otros idiomas no documentados.
- Riesgo de alucinacion: no evaluado; sin benchmarks ni evaluaciones de seguridad publicadas.
- Version `v0.0.1`: estado temprano de desarrollo, con posible inestabilidad en el formato o en la API de carga.
- Sin garantias de mantenimiento: el autor no documenta hoja de ruta ni soporte.

## Enlaces

- Hugging Face: https://huggingface.co/ZR0Z/evr-legacy
