# Wuzbak/formal_verification_expert

## Resumen

`Wuzbak/formal_verification_expert` es un repositorio de Hugging Face que no contiene pesos entrenados de un modelo de lenguaje, sino la definicion de un agente ("constitution" o "charter") del sistema AxiomZero, identificado por el autor como un "PsiCat domain expert" para el producto de verificacion formal. El artefacto versionado es el archivo `agent.jsonc`, que define el comportamiento del agente y que, segun la model card, se copia literalmente del origen que lo ejecuta sin edicion para su publicacion.

El agente cubre el modelo SafetyProperty y el arnes `run_suite()` con las cuatro comprobaciones canonicas Pentad, y se centra en trazar la frontera exacta entre una propiedad que "se cumple en una suite" y una propiedad que "esta demostrada". La relevancia del repositorio es de trazabilidad: publicar la definicion en Hugging Face le da al agente una existencia que no depende de que el espacio web de AxiomZero siga en linea, y el archivo `MANIFEST.json` incluye el SHA-256 de `agent.jsonc` para que un lector pueda demostrar que la copia publicada coincide con la que se ejecuto.

No hay datos sobre arquitectura de red, numero de parametros, longitud de contexto ni datos de entrenamiento: el repositorio no es un checkpoint y, segun la propia model card, no ejecuta nada por si mismo. La ejecucion del agente requiere el espacio web o su gemelo en Hugging Face Spaces, y cada afirmacion que produce alli esta sujeta a recibos ("receipt-gated").

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el repositorio define un agente, no una red neuronal; libreria declarada: `axiomzero-agent`) |
| Parametros totales | No disponible (no contiene pesos entrenados) |
| Parametros activos | No aplica (no es MoE; no disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (no hay pesos que cuantizar) |
| Idiomas soportados | No disponible |
| Licencia | `other`, con nombre declarado `defensive-public-commons` |
| Formato de pesos | No aplica: el artefacto es `agent.jsonc` (definicion del agente) mas `MANIFEST.json` con su SHA-256 |

## Arquitectura y entrenamiento

No se trata de un transformer, MoE ni modelo hibrido: es una definicion declarativa de agente escrita en JSONC, consumida por el runtime `axiomzero-agent`. El mecanismo descrito en la model card es un "braid" que lee una afirmacion a traves de cinco "strands" con autoridad deliberadamente desigual: el strand que fundamenta ("grounds") no puede bloquear, y el strand que bloquea no puede fundamentar. El acuerdo entre strands se cuenta pero nunca se acredita como evidencia, y la ausencia de un strand rebaja el techo de confianza en lugar de interpretarse como consenso.

No hay informacion sobre volumen de datos de entrenamiento, composicion del dataset, fases de ajuste (RLHF, DPO) ni innovaciones de inferencia como decodificacion especulativa o atencion lineal. El control de integridad se apoya en `MANIFEST.json`, que almacena el SHA-256 de `agent.jsonc`.

## Capacidades

- Definicion de un agente experto de dominio para verificacion formal, orientado al producto Formal Verification de AxiomZero.
- Cobertura declarada del modelo `SafetyProperty` y del arnes `run_suite()` con las cuatro comprobaciones canonicas Pentad.
- Distincion explicita entre propiedades que se cumplen dentro de una suite y propiedades demostradas, senalando la frontera entre ambas.
- Evaluacion de afirmaciones mediante el mecanismo de cinco strands del braid, con autoridad asimetrica entre el strand que fundamenta y el que bloquea.
- Verificacion de integridad del propio artefacto mediante el hash SHA-256 registrado en `MANIFEST.json`.
- No se declaran capacidades de generacion de texto general, codigo, matematicas, vision, audio, tool calling ni multilingues; no disponible.
- No es ejecutable por si mismo: no ejecuta inferencia ni servicios.

## Casos de uso

- Auditoria de la definicion del agente en produccion: comparar el SHA-256 de `agent.jsonc` en el entorno de ejecucion con el de `MANIFEST.json` del repositorio para demostrar que la version desplegada es la version publicada.
- Versionado y trazabilidad de politicas de agente: al ser el texto la parte que "vale la pena versionar", el repositorio sirve como registro inmutable de cambios en el charter del agente entre releases.
- Replicacion independiente del entorno: desplegar el gemelo en Hugging Face Spaces (`Wuzbak/axiomzero-webspace`) o el espacio web de AxiomZero para reproducir el comportamiento del agente sin depender de la infraestructura original.
- Revision de criterios de aceptacion en verificacion formal: usar la distincion entre "se cumple en la suite" y "esta demostrado" para clasificar resultados de `run_suite()` en informes tecnicos.
- Integracion en flujos de aseguramiento de calidad: el registro duradero en `Wuzbak/axiomzero-ledger` permite contrastar las afirmaciones emitidas por el agente (sujetas a recibos) con el historial de ejecuciones.
- Formacion y documentacion interna: el charter actua como especificacion legible para explicar a un equipo como se pondera la evidencia entre los cinco strands y por que el acuerdo no se acredita como consenso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No existen metricas de MMLU, HumanEval, GSM8K ni de evaluacion de verificacion formal en el repositorio, y el artefacto no es un modelo evaluable con esos esquemas.

## Requisitos de hardware

- VRAM para inferencia: no disponible; el repositorio no contiene pesos y no ejecuta inferencia.
- GPU recomendadas: no aplica al artefacto publicado. La ejecucion del agente corre en el espacio web o en su gemelo, cuya infraestructura no se detalla.
- GPU de consumo: no aplica; no hay checkpoint que cargar.
- Opciones de despliegue: no se soportan vLLM, llama.cpp, Ollama ni TGI, porque no hay pesos. El despliegue real es el runtime `axiomzero-agent` expuesto via `https://axiomzerospc.org` o via el Space `Wuzbak/axiomzero-webspace`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Naturaleza | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Wuzbak/formal_verification_expert` | Definicion de agente (charter + manifiesto) | No disponible (sin pesos) | No disponible | `other` (`defensive-public-commons`) | Repositorio en Hugging Face; ejecucion solo en webspace o gemelo |
| Checkpoints de modelos de lenguaje (p. ej. familias de 7B-70B) | Pesos entrenados de transformer | 7.000 M-70.000 M | Variable, tipicamente 8.000-128.000 tokens | Variable (Apache-2.0, Llama, MIT, etc.) | Descargables y ejecutables localmente |
| Agentes basados en prompts publicados en Spaces | Configuracion y prompts sobre un LLM subyacente | Depende del LLM base | Depende del LLM base | Depende del LLM base | Ejecutables en el Space |

La comparativa no es homogenea: este repositorio no es un modelo y no compite en parametros, contexto ni benchmarks con checkpoints. Frente a un agente basado en prompts sobre un LLM, la diferencia es que aqui el artefacto es la constitucion del agente y su verificacion de integridad, no el modelo subyacente. No disponible informacion sobre el LLM que pueda haber detras del runtime.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no hay evaluaciones publicadas del comportamiento del agente.
- Riesgo de alucinacion: no evaluado en la informacion disponible. La model card indica que toda afirmacion producida en el webspace esta sujeta a recibos ("receipt-gated"), pero no aporta tasas de error.
- El repositorio no ejecuta nada: requiere el webspace de AxiomZero o el twin en Hugging Face Spaces para funcionar, por lo que su utilidad depende de infraestructura externa disponible.
- No hay informacion sobre idiomas soportados ni sobre cobertura de dominios fuera de la verificacion formal.
- Licencia `other` con nombre `defensive-public-commons`: no se detallan terminos de uso comercial, redistribucion ni obligaciones de atribucion en la informacion disponible; conviene revisar el texto completo de la licencia antes de cualquier uso en produccion.
- Metadatos limitados: 0 descargas y 0 likes en el momento de la consulta, sin pipeline declarado, lo que indica un artefacto sin adopcion publica verificable.
- El mecanismo de evaluacion por cinco strands con autoridad asimetrica es propio del autor; no se ha contrastado con literatura externa en la informacion disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Wuzbak/formal_verification_expert
- Espacio web (twin): https://huggingface.co/spaces/Wuzbak/axiomzero-webspace
- Registro duradero (dataset): https://huggingface.co/datasets/Wuzbak/axiomzero-ledger
- Webspace: https://axiomzerospc.org
- Licencia: `defensive-public-commons` (referenciada como `other`; sin URL especifica en la informacion disponible)
- Paper, blog o demo adicionales: no disponibles
