# Wuzbak/delphi_expert

## Resumen

`Wuzbak/delphi_expert` no es un modelo de lenguaje con pesos entrenados, sino la definicion en texto de un agente perteneciente al entramado AxiomZero, desarrollado por el usuario Wuzbak. El repositorio publica un fichero `agent.jsonc` que actua como "constitucion" del agente (un experto de dominio PsiCat para el denominado DelPhi Oracle) y un `MANIFEST.json` con el hash SHA-256 para verificar la integridad de la copia. La finalidad declarada es dar al agente una existencia versionada e independiente de que el espacio web del proyecto siga en linea.

Por tanto, no hay arquitectura de red neuronal, parametros, ventana de contexto ni pesos en formatos como safetensors o GGUF. El "modelo" es una especificacion de comportamiento que se ejecuta fuera de este repositorio, en el webspace del proyecto o en su gemelo alojado como Space de Hugging Face. La relevancia actual es de tipo documental y de trazabilidad: ilustra una practica emergente de versionar constituciones de agentes en lugar de checkpoints, algo poco habitual en el ecosistema de modelos abiertos.

No se dispone de informacion sobre tamano, contexto, idiomas ni entrenamiento, ya que el autor indica explicitamente que el repositorio es un registro y no un servicio que se ejecute.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo neuronal; es una definicion de agente en `agent.jsonc`) |
| Parametros totales | no disponible (sin pesos entrenados publicados) |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (no hay pesos que cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | defensive-public-commons (campo `license: other`) |
| Formato de pesos | no disponible; artefactos publicados: `agent.jsonc` (definicion) y `MANIFEST.json` (SHA-256) |

## Arquitectura y entrenamiento

No existe arquitectura de red neuronal ni proceso de entrenamiento asociado a este repositorio. El autor describe el artefacto como una "constitucion" o "carta" de agente, no como un checkpoint. El sistema en el que se integra, AxiomZero, emplea un mecanismo denominado "braid" que evalua una afirmacion a traves de cinco "strands" (hebras) con autoridad deliberadamente desigual: la hebra que aporta fundamento no puede bloquear y la que bloquea no puede fundamentar. La coincidencia entre hebras se contabiliza pero no se acredita, y la ausencia de una hebra reduce el techo de confianza en lugar de interpretarse como consenso.

La definicion describe al agente como un experto de dominio PsiCat para el DelPhi Oracle, centrado en "las nueve lecturas" que abarcan el registro mistico y el de gobernanza, en que calcula realmente cada lectura y en la linea honesta entre un instrumento disenado y una prediccion. Todo lo relativo al proceso de generacion, datos de entrenamiento, RLHF o DPO esta fuera del alcance de este recurso y no se documenta.

## Capacidades

- Definicion de un agente de dominio ("PsiCat expert") orientado a interpretar las nueve lecturas del DelPhi Oracle en sus registros mistico y de gobernanza.
- Evaluacion de afirmaciones mediante el mecanismo de cinco hebras con autoridad asimetrica (grounding y bloqueo separados).
- Trazabilidad de integridad: el fichero `agent.jsonc` se copia literalmente de la fuente en ejecucion y se acompana de un `MANIFEST.json` con su SHA-256.
- Produccion de afirmaciones con "receipt-gating" cuando se ejecuta en el webspace, segun indica el autor.
- No hay soporte documentado de tool calling, agentes multi-paso, capacidades multilingues, vision, audio ni modo de razonamiento.

## Casos de uso

- Versionado de constituciones de agentes: el repositorio sirve como registro auditable de la definicion exacta de un agente, con hash verificable, para equipos que necesitan demostrar que version se ejecuto en un momento dado.
- Auditoria de integridad de despliegues: comparando el SHA-256 de `MANIFEST.json` con el fichero en produccion se puede detectar si la definicion activa corresponde a la publicada.
- Archivo independiente de dependencia del proveedor: si el webspace de AxiomZero deja de estar accesible, la definicion del agente sigue disponible para consulta o reejecucion en otro entorno compatible.
- Investigacion sobre gobernanza de agentes: sirve como ejemplo concreto de un patron de "agente como documento" con separacion explicita entre hebras que fundamentan y hebras que bloquean, util para estudios de evaluacion de afirmaciones.
- Reproduccion de un analisis de dominio especifico: desplegando el gemelo en Hugging Face Spaces junto con esta definicion es posible reconstruir el comportamiento del experto PsiCat sobre las nueve lecturas del DelPhi Oracle.
- Referencia documental en publicaciones o informes tecnicos: al ser un artefacto pequeno y autocontenido, se puede citar y archivar como evidencia en trabajos sobre evaluacion de agentes.
- Base para clonar y adaptar el agente: un desarrollador puede copiar `agent.jsonc` como plantilla para crear su propia definicion con las cinco hebras y un dominio distinto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no contiene pesos ni evaluaciones, y el autor advierte que "no se ejecuta": cualquier prueba de rendimiento requeriria el webspace o su gemelo, fuera del alcance de este recurso.

## Requisitos de hardware

- VRAM para inferencia: no disponible; el repositorio no contiene pesos ni un motor de inferencia.
- GPU recomendadas: no aplica; no hay modelo neuronal que ejecutar.
- Ejecucion en GPU de consumo: no procede.
- Opciones de despliegue: no hay soporte de vLLM, llama.cpp, Ollama ni TGI. El autor indica que la ejecucion real requiere el webspace (https://axiomzerospc.org) o el gemelo en Hugging Face Spaces (https://huggingface.co/spaces/Wuzbak/axiomzero-webspace). La libreria declarada es `axiomzero-agent`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Aspecto | Wuzbak/delphi_expert | Alternativa tipo modelo abierto (p. ej. checkpoint de peso abierto) |
|---|---|---|
| Naturaleza del artefacto | Definicion de agente en texto (`agent.jsonc`) | Pesos entrenados (safetensors, GGUF) |
| Parametros | No aplica | Depende del modelo |
| Contexto | No disponible | Depende del modelo |
| Ejecucion local | No; requiere webspace externo | Si, via motores de inferencia |
| Trazabilidad | Hash SHA-256 publicado en `MANIFEST.json` | Hash por fichero, sin "constitucion" textual |
| Licencia | defensive-public-commons (`other`) | Variable |
| Uso comercial | No confirmado en la informacion disponible | Variable |

No se dispone de modelos directamente comparables en la informacion proporcionada, ya que la categoria ("definicion de agente versionada como repositorio") no cuenta con referencias identificadas en la busqueda.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no contiene pesos, por lo que no es posible cargarlo con transformers, llama.cpp ni vLLM.
- El repositorio es un "registro, no un servicio", segun el autor, y no se ejecuta por si mismo; cualquier uso funcional depende del webspace o del gemelo en Spaces.
- Las afirmaciones del agente estan "receipt-gated" solo en el entorno de ejecucion del webspace, no en esta copia.
- La licencia `defensive-public-commons` (etiquetada como `other`) no se detalla en la informacion disponible; no se puede confirmar si permite uso comercial.
- No hay informacion sobre sesgos, riesgo de alucinacion ni comportamiento en produccion, al no existir evaluaciones publicadas.
- El contenido del agente se centra en un dominio muy especifico (registros mistico y de gobernanza del DelPhi Oracle) y no documenta cobertura de idiomas ni de tareas generales.
- Cero descargas y cero likes en el momento de la consulta; el proyecto presenta una huella publica minima y no hay terceros que hayan validado su funcionamiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Wuzbak/delphi_expert
- Gemelo en Hugging Face Spaces: https://huggingface.co/spaces/Wuzbak/axiomzero-webspace
- Registro durable en Hugging Face Datasets: https://huggingface.co/datasets/Wuzbak/axiomzero-ledger
- Webspace de AxiomZero: https://axiomzerospc.org
