# speediedan/prompt-analysis

## Resumen

`speediedan/prompt-analysis` es un repositorio de componentes del ecosistema interpretune, no un modelo de lenguaje en sentido estricto. Lo publica el usuario speediedan bajo licencia Apache 2.0 y su proposito declarado es el analisis de prompts de forma libre, sin dataset asociado y sin cabezal de tarea (task head). Se trata, por tanto, de un conjunto de configuraciones y modulos auxiliares para interpretabilidad mecanica, orientado a inspeccionar representaciones internas de modelos como Gemma 2, Gemma 3 y Llama 3.

El repositorio no contiene pesos de un modelo fundacional: contiene manifiestos (`it_component.yaml`), configuraciones que referencian modelos externos (por ejemplo `prompt_analysis.gemma2.circuit_tracer` o `prompt_analysis.llama3.nnsight`) y modulos de ayuda en Python para atribucion de atencion, analisis de atribucion y analisis de grafos. Su relevancia radica en que estandariza como empaquetar y resolver componentes de interpretabilidad dentro de interpretune, un framework emergente para estudiar circuitos y atribuciones en LLMs.

No se dispone de informacion sobre arquitectura propia, numero de parametros ni longitud de contexto, porque el objeto publicado no es un modelo entrenado sino una libreria de analisis que opera sobre modelos de terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio de componentes interpretune, no un modelo) |
| Parametros totales | no disponible |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (manifiestos YAML y modulos Python; no se publican pesos) |

## Arquitectura y entrenamiento

El repositorio sigue el esquema de manifiestos de interpretune (manifest schema v1) con dos tipos de componente declarados: `module` y `helpers`. La resolucion es "manifest-first": el consumidor descarga primero `it_component.yaml` y despues solo la configuracion concreta que necesita, lo que reduce el trafico y permite seleccionar entre variantes como `capital_states.gemma2.circuit_tracer`, `prompt_analysis.gemma3.circuit_tracer+nnsight.neuronpedia` o `prompt_analysis.llama3.nnsight`.

Las configuraciones apuntan a modelos de terceros (Gemma 2, Gemma 3, Llama 3) y a tecnicas de interpretabilidad como circuit tracing y NNsight, con integracion opcional con Neuronpedia. No hay informacion sobre datos de entrenamiento, numero de tokens, RLHF ni innovaciones de arquitectura propias, ya que el repositorio no entrena modelos. Los modulos auxiliares (`attention_attribution_helpers`, `attribution_analysis_helpers`, `graph_analysis_helpers`) implementan utilidades de analisis que se cargan dinamicamente mediante `interpretune.hub.load_helpers`, lo que exige activar la opcion `IT_TRUST_REMOTE_CODE` porque se ejecuta codigo remoto.

## Capacidades

- Analisis de prompts de forma libre sin necesidad de dataset ni cabezal de tarea supervisado.
- Extraccion de estados de capital (capital states) sobre modelos Gemma 2 y Gemma 3 mediante circuit tracing.
- Integracion con NNsight para inspeccion de activaciones y atribuciones.
- Integracion opcional con Neuronpedia para visualizacion o consulta de caracteristicas.
- Soporte para Llama 3 en la configuracion `prompt_analysis.llama3.nnsight`.
- Modulos de ayuda para atribucion de atencion, analisis de atribucion y analisis de grafos.
- Carga selectiva de configuraciones mediante manifiesto, sin descargar todo el repositorio.
- No se declaran capacidades de generacion de texto, codigo, vision, tool calling ni agentes, porque el componente no es un modelo generativo.

## Casos de uso

- Auditoria de prompts en pipelines de interpretabilidad: un investigador puede aplicar `prompt_analysis.gemma2.circuit_tracer` sobre prompts libres para inspeccionar que circuitos se activan, sin construir un dataset etiquetado.
- Estudio de atribucion de atencion: usando `attention_attribution_helpers` se pueden calcular que cabezas de atencion contribuyen a una prediccion concreta en Gemma o Llama 3.
- Analisis de grafos de circuitos: `graph_analysis_helpers` permite construir y recorrer grafos de componentes identificados por circuit tracing para localizar subcircuitos relevantes.
- Comparativa entre modelos: las configuraciones para Gemma 2, Gemma 3 y Llama 3 permiten ejecutar el mismo analisis sobre distintos modelos y contrastar resultados.
- Integracion con Neuronpedia: la configuracion `prompt_analysis.gemma3.circuit_tracer+nnsight.neuronpedia` facilita enlazar caracteristicas detectadas con el catalogo de Neuronpedia para interpretacion asistida.
- Reproducibilidad de experimentos: al fijar manifiestos y configuraciones versionadas, un equipo puede replicar analisis de prompts en entornos distintos con `interpretune.hub.pull`.
- Validacion de modulos auxiliares: los tests incluidos (`test_attention_attribution_helpers.py`, `test_attribution_analysis_helpers.py`, `test_graph_analysis_helpers.py`) sirven como referencia para integrar los helpers en proyectos propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del modelo subyacente sobre el que se ejecute el analisis (Gemma 2, Gemma 3 o Llama 3), no del repositorio en si.
- GPU recomendadas: no disponible en la informacion proporcionada; en la practica vendran determinadas por el modelo objetivo y por NNsight.
- Cabe en consumer GPU: no disponible; depende del modelo analizado y de si se usa cuantizacion.
- Opciones de despliegue: el repositorio se consume via `interpretune.hub.pull` y `interpretune.hub.load_helpers`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada repositorios comparables de la misma categoria (componentes interpretune para analisis de prompts).

## Limitaciones y advertencias

- El repositorio no es un modelo de lenguaje: no genera texto ni puede usarse como sustituto de un LLM.
- La carga de helpers ejecuta codigo remoto del repositorio, por lo que requiere activar `IT_TRUST_REMOTE_CODE`; esto implica un riesgo de seguridad si no se confia en el origen.
- La resolucion manifest-first asume que el consumidor respeta el manifiesto; el propio README advierte de que cualquier archivo fuera del allowlist del manifiesto y de `extra_files` ha llegado "out of band" y no debe considerarse parte del componente.
- No se declaran idiomas soportados ni datos de sesgo o alucinacion, porque el componente no produce texto.
- Las configuraciones dependen de modelos externos (Gemma 2, Gemma 3, Llama 3) cuyas licencias y condiciones de uso son independientes de la licencia Apache 2.0 de este repositorio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere un componente muy reciente o poco validado por la comunidad.
- No hay informacion sobre mantenimiento, versionado de los modelos referenciados ni compatibilidad con versiones futuras de interpretune.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/speediedan/prompt-analysis
- Proyecto interpretune: https://github.com/interpretune/interpretune
