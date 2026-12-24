# Wuzbak/claim_benchmark_expert

## Resumen

Wuzbak/claim_benchmark_expert es, segun la propia model card del autor, la definicion de un agente y no un conjunto de pesos entrenados. El artefacto versionado es un charter textual (un fichero `agent.jsonc`) que describe el comportamiento de un agente llamado PsiCat, especializado en el dominio del Claim Benchmark y del Frontier Tracker dentro del ecosistema AxiomZero. El modelo lo publica el usuario Wuzbak en Hugging Face con la libreria personalizada `axiomzero-agent`.

El agente resuelve una tarea muy concreta: evaluar como se puntua una afirmacion (claim) por su encuadre o framing en el navegador, describir que mide un conjunto de referencia de doce casos y explicar como el registro de frontera (frontier register) clasifica una afirmacion por niveles y detecta contradicciones entre afirmaciones. No es un modelo de proposito general: no se documentan capacidades de generacion de texto libre, codigo, matematicas ni vision.

Su relevancia ahora es metodologica mas que de rendimiento. El repositorio ilustra un patron de publicacion en el que el objeto distribuido es la definicion en texto del agente (con un `MANIFEST.json` que incluye su hash SHA-256 para verificar integridad frente a la copia que se ejecuto), en lugar de pesos binarios. Para un desarrollador o investigador que evalue modelos, esto implica que no hay nada que cargar con transformers, vLLM o llama.cpp: se trata de un charter que debe interpretarse por el runtime `axiomzero-agent`. La informacion disponible no incluye datos de arquitectura, tamano ni contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo neuronal con pesos; es una definicion textual de agente, fichero `agent.jsonc`) |
| Parametros totales | no disponible (no aplica: sin pesos) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (no hay pesos que cuantizar) |
| Idiomas soportados | no disponibles |
| Licencia | other, `defensive-public-commons` (licencia no estandar, no OSI) |
| Formato de pesos | no disponible; artefactos publicados: `agent.jsonc` y `MANIFEST.json` (SHA-256) |
| Libreria / runtime | `axiomzero-agent` |
| Fecha de creacion | 2026-12-24 |
| Ultima actualizacion | 2026-12-24 |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

No hay arquitectura de red neuronal documentada ni proceso de entrenamiento. El repositorio no contiene pesos, checkpoints ni configuracion de modelo, sino dos ficheros: `agent.jsonc`, que la model card describe como la definicion del agente copiada literalmente (verbatim) de la fuente que lo ejecuta, y `MANIFEST.json`, que contiene su SHA-256 para poder demostrar que la copia publicada coincide con la copia que se ejecuto.

El agente se presenta como un expert de dominio PsiCat para dos componentes de AxiomZero: el Claim Benchmark (puntuacion de afirmaciones segun su framing en el navegador y un conjunto de referencia de doce casos) y el Frontier Tracker (clasificacion por niveles en un registro de frontera y deteccion de contradicciones entre afirmaciones). No se documentan datos de entrenamiento, numero de tokens, composicion del dataset, ni fases de RLHF, DPO o similares, porque el artefacto no es un modelo entrenado.

## Capacidades

- Evaluacion de afirmaciones por su encuadre (framing) en el navegador, segun el dominio descrito en el charter.
- Explicacion del conjunto de referencia de doce casos del Claim Benchmark y de que mide cada caso.
- Clasificacion de afirmaciones por niveles (tiers) en el registro de frontera del Frontier Tracker.
- Deteccion de contradicciones entre afirmaciones.
- Integracion hasta en un total de tres etiquetas de soporte indicadas por el autor: `axiomzero`, `agent`, `braid`, MAS la etiqueta `axiomzero-agent` como libreria. (No se documentan tool calling, razonamiento multi-paso generico, agentes generales, capacidades multilingues, vision, audio ni modo de razonamiento: no disponible.)

## Casos de uso

- Auditoria de un Claim Benchmark: usar el charter como especificacion de referencia para revisar como se puntua una afirmacion por su framing en el navegador, y contrastar que la implementacion del evaluador respeta esa definicion.
- Verificacion de integridad de un despliegue: descargar `agent.jsonc` y `MANIFEST.json` y comparar el SHA-256 declarado con el del fichero que ejecuta el runtime `axiomzero-agent` en produccion, para demostrar que la copia que corre es la publicada.
- Clasificacion de afirmaciones por niveles: consultar el charter para determinar que tier asigna el Frontier Tracker a una afirmacion concreta y por que.
- Deteccion de contradicciones: usar el charter como guia para identificar pares de afirmaciones inconsistentes entre si dentro de un conjunto de registros de frontera.
- Documentacion reproducible de un agente: empleado como ejemplo de patron de publicacion en el que el artefacto versionado es la definicion textual y no los pesos, util para equipos que quieran versionar charters de agentes con hashes verificables.
- Investigacion sobre evaluacion de afirmaciones: referencia de metodologia de grading de claims por framing y de registro por tiers, aplicable al diseno de propios benchmarks de evaluacion de texto factual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el artefacto no contiene pesos, por lo que no tiene requisito de VRAM propio.
- GPU recomendadas: no disponible. El charter se ejecuta sobre el runtime `axiomzero-agent`, cuyos requisitos de hardware no se documentan en la informacion disponible.
- Cabe en GPU consumer: no aplica al artefacto en si, al no ser un modelo de pesos.
- Opciones de despliegue: el runtime declarado es `axiomzero-agent` (libreria de Hugging Face); no se indican opciones vLLM, llama.cpp, Ollama ni TGI, que no aplican a un charter textual. La model card indica como entornos de ejecucion https://axiomzerospc.org y el Space twin https://huggingface.co/spaces/Wuzbak/axiomzero-webspace.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La categoria es la de definiciones de agentes empaquetadas como charters en la libreria `axiomzero-agent`, y no se dispone de datos sobre modelos comparables de la misma categoria en la informacion proporcionada. Las alternativas tipicas de modelos de texto (tamano, contexto, benchmarks) no son aplicables a este artefacto al no tratarse de un modelo de pesos.

## Limitaciones y advertencias

- No es un modelo entrenado: no contiene pesos, checkpoint ni configuracion, por lo que no se puede cargar con transformers, vLLM, llama.cpp, Ollama ni TGI.
- Depende del runtime `axiomzero-agent` y de la plataforma AxiomZero (axiomzerospc.org); no se documenta que exista independencia del autor.
- Requiere interpretar el charter `agent.jsonc` con un runtime compatible; un LLM generico no ejecutara las definiciones sin adaptar el formato.
- Licencia no estandar `defensive-public-commons` (campo `license: other`): no es una licencia OSI reconocida y las restricciones concretas para uso comercial no estan descritas en la informacion disponible. Antes de uso en produccion, revisar los terminos completos.
-Repo con 0 descargas y 0 likes en el momento de la consulta; sin evidencia publica de uso, pruebas ni evaluacion independiente.
- No se documentan sesgos, riesgo de alucinacion, cobertura linguistica ni limitaciones de contexto (no disponibles).
- El autor advierte explicitamente de que lo versionado es el texto del charter, no los pesos: si el runtime que lo ejecuta incorpora un LLM subyacente no documentado, el comportamiento real puede diferir de lo que el charter describe.
- La model card no especifica version, changelog ni pruebas de regresion, por lo que no hay garantia de estabilidad entre versiones del charter.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/Wuzbak/claim_benchmark_expert
- Space twin: https://huggingface.co/spaces/Wuzbak/axiomzero-webspace
- Plataforma de ejecucion: https://axiomzerospc.org
- Ficheros del repo: `agent.jsonc` y `MANIFEST.json` (disponibles en https://huggingface.co/Wuzbak/claim_benchmark_expert/tree/main)
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada.
