# SZLHOLDINGS/szl-verified-frontier

## Resumen

szl-verified-frontier es un repositorio de Hugging Face publicado por la organizacion SZLHOLDINGS que actua como puntero o espejo hacia un repositorio de GitHub (`szl-holdings/szl-verified-frontier`). Segun la propia model card, se trata de un "stub" de descubrimiento y alineacion correspondiente a una "SZL estate alignment pass C", y el repositorio de GitHub sigue siendo la fuente de verdad. No se ha subido ningun peso al repositorio de Hugging Face.

Por tanto, no se trata de un modelo de IA entrenado y distribuible, sino de un marcador de posicion. No hay informacion sobre arquitectura, tamano de parametros, longitud de contexto, datos de entrenamiento ni capacidades. El repositorio no registra descargas ni interacciones y fue creado y actualizado en la misma fecha (2026-12-14T07:11:49Z), lo que es coherente con un stub recien publicado.

La relevancia de esta ficha es, por tanto, limitada: sirve para documentar que el identificador existe, que no contiene artefactos utilizables y que cualquier evaluacion tecnica requeriria acudir al repositorio de GitHub referenciado, del que no se dispone de contenido en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (no se han subido pesos) |

## Arquitectura y entrenamiento

No disponible. La model card no describe arquitectura, datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de alineacion como RLHF o DPO. El unico dato tecnico es que el repositorio de Hugging Face no contiene pesos ("No weights uploaded") y que su funcion es la de puntero a un repositorio de GitHub.

No se puede confirmar si el repositorio de GitHub referenciado contiene un modelo, un pipeline de evaluacion, artefactos de configuracion o documentacion de proceso. Cualquier afirmacion sobre arquitectura o entrenamiento seria especulativa.

## Capacidades

- No se documenta ninguna capacidad de generacion de texto, razonamiento, codigo, matematicas o vision.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingues.
- No se documentan capacidades especiales (modo thinking, vision, audio u otras).
- El repositorio no contiene pesos, por lo que no es ejecutable como modelo.

## Casos de uso

- Inventario de repositorios corporativos: usar el identificador para rastrear la existencia del stub dentro de una organizacion y enlazar al repositorio de GitHub como fuente de verdad.
- Verificacion de procedencia: comprobar que un artefacto citado en documentacion interna corresponde a un puntero y no a un modelo con pesos, evitando descargas fallidas en pipelines automatizados.
- Automatizacion de auditoria: incluir el repositorio en scripts que detecten stubs de Hugging Face (sin pesos, sin licencia, sin pipeline) para excluirlos de catalogos de modelos desplegables.
- Documentacion de arquitectura interna: referenciar el identificador en diagramas de gobernanza como ejemplo de separacion entre repositorio de codigo (GitHub) y espejo de descubrimiento (Hugging Face).
- Control de cadena de suministro: marcar el repositorio como no apto para inclusion en registros de modelos de produccion hasta que se publique licencia y artefactos verificables.
- Formacion interna: utilizarlo como caso de ejemplo de model card minima que no cumple los requisitos para evaluacion tecnica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible, al no existir pesos.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no aplicable, no hay artefactos que cargar.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no aplicable; ninguno de estos runners puede servir el repositorio porque no contiene pesos ni configuracion de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se conocen modelos comparables porque no hay informacion sobre la tarea, el tamano ni la arquitectura del artefacto referenciado. La unica comparacion posible es de tipo estructural: repositorios stub frente a repositorios con pesos, y en ese caso la diferencia es que este no permite inferencia.

| Criterio | szl-verified-frontier | Modelo con pesos publicados (referencia generica) |
|---|---|---|
| Contiene pesos | No | Si |
| Licencia declarada | No disponible | Habitualmente declarada |
| Ejecutable en vLLM/llama.cpp | No | Si |
| Fuente de verdad | Repositorio de GitHub externo | Repositorio de Hugging Face |

## Limitaciones y advertencias

- El repositorio no contiene pesos ni configuracion de modelo; no es utilizable para inferencia.
- No se declara licencia, lo que impide determinar si el contenido del repositorio de GitHub asociado permite uso comercial.
- No se declaran idiomas soportados ni pipeline, por lo que no se puede clasificar la tarea del artefacto.
- La model card remite a un repositorio de GitHub externo como fuente de verdad; la informacion en Hugging Face puede quedar desactualizada respecto a aquel.
- No hay descargas ni likes registrados, senal de que el repositorio no ha sido validado por la comunidad.
- Riesgo de confusion en catalogos automatizados: un pipeline que seleccione modelos por identificador podria intentar cargar este repositorio y fallar.
- No se dispone de informacion sobre sesgos, alucinacion o comportamiento en produccion porque no hay modelo evaluable.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/SZLHOLDINGS/szl-verified-frontier
- Repositorio de GitHub referenciado en la model card: https://github.com/szl-holdings/szl-verified-frontier
- No se han encontrado en la informacion proporcionada papers, blogs, demos ni otros enlaces relevantes.
