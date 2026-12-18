# SZLHOLDINGS/szl-infra-bins

## Resumen

`szl-infra-bins` es un repositorio alojado en Hugging Face bajo la organizacion SZLHOLDINGS, etiquetado como `szl-estate`, `estate` y `tooling`. No se trata de un modelo de inteligencia artificial entrenado, sino de un repositorio de ficheros operativos de infraestructura, segun la propia model card, que lo clasifica explicitamente como "ESTATE TOOLING REPOSITORY (operational files, not a trainable model)". La auditoria interna del 6 de diciembre de 2026 confirma que el repositorio contiene 4 ficheros y ningun fichero de pesos de modelo en el arbol recursivo.

Con un tamano de repositorio de 1,9 GB y licencia Apache 2.0, el activo forma parte de la gobernanza interna del "estate" de SZL Holdings, con trazabilidad de procedencia gestionada a traves de su indice de gobernanza y su repositorio en GitHub. No tiene pipeline declarado, no registra descargas ni likes, y no dispone de idiomas declarados.

Su relevancia es limitada fuera del contexto de la organizacion propietaria: no existe arquitectura de red neuronal, parametros, contexto ni capacidad de inferencia asociada. Se documenta aqui para que desarrolladores e investigadores puedan descartarlo rapidamente como modelo candidato.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (repositorio de ficheros operativos, no es un modelo entrenado) |
| Parametros totales | No disponible (la auditoria no encuentra ficheros de pesos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (sin ficheros de pesos en el repositorio) |
| Tamano del repositorio | 1,9 GB |
| Numero de ficheros | 4 |
| Pipeline | No disponible |

## Arquitectura y entrenamiento

No existe arquitectura de modelo. La model card indica que se trata de un repositorio de tooling operativo del estate de SZL Holdings, auditado el 6 de diciembre de 2026 mediante el proceso LAP105 (receipt en `SZLHOLDINGS/wave-logs`, ruta `mesh/2026-12-06/ouroboros/lap105-model-audit/`). La auditoria verifico que no hay ficheros de pesos de modelo en el arbol recursivo.

No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset, RLHF, DPO ni innovaciones tecnicas de inferencia, porque no hay modelo subyacente que entrenar ni evaluar. El contenido del repositorio son ficheros operativos de infraestructura, presumiblemente binarios o artefactos de despliegue, cuyo detalle no se especifica en la informacion disponible.

## Capacidades

- No es un modelo de lenguaje: no genera texto, codigo, matematicas ni razonamiento.
- No soporta tool calling ni function calling en el sentido de un LLM.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues declaradas.
- No dispone de modo thinking, vision, audio ni ninguna capacidad de inferencia.
- Su unica funcion documentada es servir como repositorio de ficheros operativos de tooling dentro del estate de SZL Holdings.

## Casos de uso

- Inventario de infraestructura interna: el repositorio actua como contenedor versionado de ficheros operativos del estate, util para trazabilidad y auditoria interna de SZL Holdings.
- Trazabilidad de procedencia: la model card referencia un recibo de auditoria y un indice de gobernanza, por lo que el activo sirve para documentar el linaje de artefactos internos.
- Referencia de gobernanza: el sello de gobernanza apunta a `SZLHOLDINGS/commander-bridge` y a `github.com/szl-holdings`, lo que permite a auditores internos localizar la fuente de registro.
- Distribucion de tooling entre equipos internos: al estar en Hugging Face con licencia Apache 2.0, los equipos de la organizacion pueden descargar los 1,9 GB de artefactos mediante los mecanismos estandar de descarga de repositorios.
- Archivo historico o canary: la propia card menciona que los repositorios de linaje, tooling, canary e historicos pueden tener cero descargas de forma esperada, por lo que este caso de uso es coherente con su proposito declarado.
- Exclusivamente como referencia negativa en evaluaciones: un investigador que filtre candidatos en Hugging Face puede usar este repositorio como ejemplo de activo que no debe seleccionarse como modelo, dado que la auditoria confirma ausencia de pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al no existir un modelo entrenado ni ficheros de pesos, no hay metricas de MMLU, HumanEval, GSM8K ni de ninguna otra evaluacion aplicable.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica, no hay modelo que ejecutar.
- GPU recomendadas: no aplica.
- Compatibilidad con GPU de consumo: no aplica.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no aplica; el repositorio no contiene pesos en ningun formato de inferencia.
- Latencia y throughput: no disponibles, no aplica.
- Almacenamiento: 1,9 GB para descargar el repositorio completo, segun el tamano reportado por Hugging Face.

## Comparativa con modelos similares

No disponible. No se identifican modelos comparables en la informacion proporcionada, ya que el activo no es un modelo de IA sino un repositorio de tooling interno. Cualquier comparacion con LLM de la misma categoria carece de sentido tecnico.

## Limitaciones y advertencias

- No es un modelo entrenado: la model card lo declara explicitamente como repositorio de tooling operativo, no como modelo entrenable ni inferible.
- Ausencia de pesos: la auditoria recursiva del 6 de diciembre de 2026 no encuentra ficheros de pesos, por lo que no puede cargarse en ningun runtime de inferencia.
- Cero descargas y cero likes: coherente con un artefacto interno, pero indica ausencia de validacion externa.
- Sin idiomas ni pipeline declarados: no hay metadatos que permitan clasificarlo funcionalmente.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion, pero al no haber modelo subyacente la licencia solo cubre los ficheros operativos.
- Dependencia de gobernanza interna: la fuente de registro apunta a infraestructura de SZL Holdings (`commander-bridge`, `github.com/szl-holdings`), por lo que la interpretacion correcta del contenido depende de documentacion interna no disponible publicamente.
- Riesgo de confusion: el nombre y la ubicacion en Hugging Face pueden llevar a error a herramientas de descubrimiento de modelos que lo indexen como candidato; conviene filtrarlo explicitamente.
- Contenido no auditado en detalle: la informacion disponible no describe que contienen los 4 ficheros ni los 1,9 GB, por lo que no se puede garantizar su idoneidad para reutilizacion fuera del estate.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SZLHOLDINGS/szl-infra-bins
- Indice de gobernanza del estate: https://huggingface.co/datasets/SZLHOLDINGS/commander-bridge
- Fuente de registro en GitHub: https://github.com/szl-holdings
