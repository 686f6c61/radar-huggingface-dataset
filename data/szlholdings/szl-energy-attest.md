# SZLHOLDINGS/szl-energy-attest

## Resumen

SZLHOLDINGS/szl-energy-attest es un repositorio alojado en Hugging Face por la organizacion SZLHOLDINGS que, segun la propia model card, no contiene un modelo entrenado ni pesos publicados. Se trata de un repositorio de tooling interno del "estate" de SZL Holdings, con 10 ficheros de documentacion y configuracion y un tamano total de 0.0 GB, auditado el 6 de diciembre de 2026 mediante el proceso LAP105 y marcado como "card-only" en la auditoria del 21 de diciembre de 2026.

El problema que resuelve no es de inferencia: forma parte de la gobernanza de activos internos del estate, con trazabilidad de procedencia ("measured truth doctrine") y un indice de activos en el dataset SZLHOLDINGS/commander-bridge. Su relevancia practica para desarrolladores e investigadores es minima: no es un modelo desplegable, y la propia documentacion advierte que llamar a `from_pretrained` fallara porque faltan los ficheros de pesos.

No se dispone de informacion sobre arquitectura, parametros, contexto ni datos de entrenamiento, ya que no existe artefacto de modelo en el repositorio. A efectos de evaluacion, debe tratarse como un placeholder documental, no como un modelo candidato.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio no contiene pesos de modelo) |
| Parametros totales | no disponible |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (no hay ficheros de pesos; 10 ficheros de documentacion y configuracion segun la auditoria) |

## Arquitectura y entrenamiento

No hay arquitectura publicada. La auditoria recursiva del arbol del repositorio (2026-12-06) no encontro ningun fichero de pesos, y la model card lo describe explicitamente como "ESTATE TOOLING REPOSITORY (operational files, not a trainable model)". Tampoco se documentan datos de entrenamiento, numero de tokens, composicion del dataset ni fases de alineacion (RLHF/DPO u otras).

La unica informacion estructural disponible es de gobernanza: el repositorio esta indexado en SZLHOLDINGS/commander-bridge, su repositorio fuente es github.com/szl-holdings/szl-energy-attest y su contenido se limita a documentacion y configuracion. Las etiquetas incluyen `szl-estate`, `estate`, `tooling`, `szl-kind:card-only` y `szl-audit:2026-12-21`.

## Capacidades

- No ofrece capacidades de generacion de texto, razonamiento, codigo ni matematicas: no contiene pesos.
- No hay soporte documentado de tool calling ni function calling.
- No hay soporte documentado de agentes ni de razonamiento multi-paso.
- No se documentan capacidades multilingues.
- No se documentan capacidades especiales (modo de pensamiento, vision, audio).
- La unica funcionalidad verificable es servir de registro documental y de procedencia dentro del estate de SZLHOLDINGS.

## Casos de uso

- Inventario y trazabilidad de activos internos: el repositorio se usaria como registro de un componente del estate, consultable junto al indice SZLHOLDINGS/commander-bridge, porque la model card actua como autoridad documental.
- Auditoria de procedencia: permite verificar mediante las etiquetas de auditoria (`szl-audit:2026-12-21`) cuando se reviso el activo y que no contiene artefactos binarios.
- Documentacion de estado de publicacion: sirve para comunicar a consumidores del ecosistema Hugging Face que no hay pesos y que `from_pretrained` fallara, evitando intentos de despliegue.
- Control de calidad de repositorios: puede usarse como ejemplo de plantilla de tarjeta "card-only" con aviso explicito de ausencia de pesos.
- Seguimiento de cambios documentales: con fecha de creacion 2026-11-26 y actualizacion 2026-12-25, el historial del repo permite auditar la evolucion de la documentacion interna.
- Enrutamiento a artefactos reales: la propia tarjeta remite a repositorios hermanos de la organizacion, por lo que este repo funcionaria como punto de entrada para localizar las publicaciones reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no contiene artefacto de modelo, por lo que no existen medidas de calidad, latencia ni throughput que reportar.

## Requisitos de hardware

- VRAM para inferencia: no aplica; no existen pesos que cargar.
- GPU recomendadas: no aplica.
- Compatibilidad con GPU de consumo: no aplica.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): ninguna, porque no hay ficheros de pesos; `from_pretrained` esta documentado como fallo garantizado.
- Latencia y throughput: no disponibles.
- Requisito real de recursos: practicamente nulo; solo almacenamiento para documentacion y configuracion (tamano de repo 0.0 GB).

## Comparativa con modelos similares

| Caracteristica | SZLHOLDINGS/szl-energy-attest | Modelos en la misma organizacion (repos hermanos) | Modelos reales del mismo rango de licencia Apache 2.0 |
|---|---|---|---|
| Parametros | no disponible (sin pesos) | no disponibles en la informacion proporcionada | no disponible (no se especifican candidatos concretos) |
| Contexto | no disponible | no disponible | no disponible |
| Rendimiento | no disponible | no disponible | no disponible |
| Licencia | Apache 2.0 | no disponible | Apache 2.0 en muchos casos |
| Disponibilidad de pesos | No (card-only) | Desconocida; la tarjeta invita a revisar repositorios hermanos | Si |

No se dispone de datos suficientes para construir una comparativa tecnica con alternativas concretas. La diferencia sustantiva con cualquier modelo desplegable es que aqui no hay artefactos servibles.

## Limitaciones y advertencias

- No contiene pesos: cualquier integracion que intente cargar el modelo fallara. La propia model card lo califica como placeholder "card-only" (nota LAP281).
- No debe citarse como un modelo ejecutable; la documentacion remite al indice de familia para encontrar artefactos reales.
- Ausencia total de especificaciones tecnicas: sin arquitectura, parametros, contexto, idiomas ni datos de entrenamiento.
- Metadatos incompletos en Hugging Face: `pipeline` no disponible, idiomas no disponibles, 0 descargas y 0 likes en el momento de la consulta.
- La licencia declarada es Apache 2.0, pero al no haber pesos no hay restricciones practicas de uso comercial asociadas a un artefacto inexistente; cualquier uso deberia verificar primero los repositorios hermanos y su licencia concreta.
- Riesgo de confusion en pipelines automatizados que descubran repositorios por etiquetas: el tag `szl-estate` puede mezclar repositorios de tooling con posibles modelos reales.
- La auditoria indica 0 descargas "esperado y no defectuoso" para repositorios internos, lo que confirma que el activo no esta pensado para uso externo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SZLHOLDINGS/szl-energy-attest
- Repositorio fuente en GitHub: https://github.com/szl-holdings/szl-energy-attest
- Organizacion en GitHub: https://github.com/szl-holdings
- Indice del estate (dataset): https://huggingface.co/datasets/SZLHOLDINGS/commander-bridge
- Auditoria referenciada en la model card: SZLHOLDINGS/wave-logs, ruta mesh/2026-12-06/ouroboros/lap105-model-audit/ (no se proporciona URL directa)
