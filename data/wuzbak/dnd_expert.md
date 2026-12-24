# Wuzbak/dnd_expert

## Resumen

`Wuzbak/dnd_expert` no es un modelo de lenguaje con pesos entrenados, sino la definicion de un agente de la plataforma AxiomZero. El autor lo describe explicitamente como "an agent's definition, not trained weights": el artefacto versionado es el texto de la definicion del agente, no un fichero de parametros. Se trata, por tanto, de un charter de agente cuyo dominio es una plataforma de campanas de Dungeons & Dragons.

El agente cubre el rol de experto de dominio en la plataforma de campanas: pantallas de Dungeon Master, jugador y modo solo, rastreador de combate, compendio SRD, uniones mediante codigo de invitacion, hechizos, objetos, subclases y monstruos homebrew, tiempos muertos y la funcionalidad conocida como Chronicle. El repositorio contiene unicamente `agent.jsonc` (la definicion literal) y `MANIFEST.json` (su hash SHA-256 para verificar integridad).

Su relevancia es acotada y de caracter meta-tecnico: no aporta capacidades nuevas de inferencia, sino que documenta el formato de definicion de agentes de AxiomZero (libreria `axiomzero-agent`, etiquetas `axiomzero`, `agent` y `braid`). Cualquier evaluacion de rendimiento o de calidad de generacion debe remitirse al modelo subyacente que ejecute la plataforma, que no se especifica en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (definicion de agente; no hay arquitectura de red neuronal declarada) |
| Parametros totales | no disponible (sin pesos entrenados) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | defensive-public-commons (campo `license: other`) |
| Formato de pesos | no disponible; el artefacto es `agent.jsonc` mas un `MANIFEST.json` con SHA-256 |

## Arquitectura y entrenamiento

No hay arquitectura de modelo que describir. El autor indica que los agentes de AxiomZero son "charters": el artefacto que los define es el texto de la configuracion (`agent.jsonc`), y ese es el contenido que se versiona. El repositorio incluye tambien `MANIFEST.json` con el SHA-256 del fichero, de modo que la copia publicada pueda demostrarse contra la copia que se ejecuto en produccion.

No se declara ningun proceso de entrenamiento, dataset, numero de tokens ni etapa de ajuste (RLHF, DPO u otra). Tampoco se describe innovacion tecnica alguna (decodificacion especulativa, atencion lineal, mezcla de expertos). La libreria asociada es `axiomzero-agent`, que no viene acompanada de documentacion en la informacion proporcionada.

## Capacidades

- Definicion de un agente de dominio centrado en una plataforma de campanas de Dungeons & Dragons.
- Cobertura declarada de: panel de Dungeon Master, panel de jugador, panel de modo solo, rastreador de combate, compendio SRD, uniones por codigo de invitacion, hechizos, objetos, subclases y monstruos homebrew, tiempos muertos y la Chronicle.
- Verificabilidad de la definicion mediante hash SHA-256 publicado en `MANIFEST.json`.
- Capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, audio, tool calling o uso de etiquetas think: no disponibles, porque no se distribuyen pesos ni se documenta el modelo subyacente.
- Idiomas: no disponible.

## Casos de uso

- Despliegue del agente en la plataforma AxiomZero: el charter se copia tal cual desde el repositorio y se ejecuta en la plataforma (`axiomzerospc.org`) o en su gemelo en Hugging Face Spaces (`Wuzbak/axiomzero-webspace`), sin ninguna tarea de carga de pesos.
- Auditar la definicion de un agente en produccion: `MANIFEST.json` permite comprobar, con un `sha256sum`, que el `agent.jsonc` publicado coincide byte a byte con el que se ejecuto realmente.
- Gestion de combate asistida: el agente esta declarado como experto en el rastreador de combate, por lo que puede atender consultas de orden de turnos, iniciativa y estado durante una partida.
- Consulta y ampliacion de contenido SRD y homebrew: el agente cubre el compendio SRD asi como hechizos, objetos, subclases y monstruos homebrew, lo que lo hace adecuado como interfaz de consulta de reglas para el Dungeon Master.
- Incorporacion de jugadores a campanas: las uniones por codigo de invitacion son parte explicita de su ambito, por lo que el agente sirve para guiar el flujo de entrada de nuevos participantes.
- Gestion de tiempos muertos y registro narrativo: su cobertura de downtime y de la Chronicle permite asistir en el seguimiento de actividades entre sesiones y en el mantenimiento del historial de la campana.
- Referencia de formato para autores de agentes: el par `agent.jsonc` mas `MANIFEST.json` ejemplifica la convencion de versionado de charters de la libreria `axiomzero-agent`, util para crear otros agentes con el mismo esquema.
- Evaluacion de reproducibilidad en entornos air-gapped: la verificacion por hash permite demostrar integridad sin depender de un servicio externo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no contiene pesos ni informa del modelo subyacente, de modo que MMLU, HumanEval, GSM8K y similares no son aplicables a este artefacto.

## Requisitos de hardware

- VRAM para inferencia: no aplica al artefacto distribuido; no contiene pesos. La VRAM requerida sera la del modelo que ejecute la plataforma AxiomZero, dato no disponible.
- GPU recomendadas: no disponible.
- Uso en GPU de consumo: no aplica mientras no se distribuya un modelo subyvencente; el artefacto es texto plano.
- Opciones de despliegue: la documentacion apunta a la plataforma `axiomzerospc.org` y al Space gemelo `Wuzbak/axiomzero-webspace`; soporte de vLLM, llama.cpp, Ollama o TGI no disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Aspecto | Wuzbak/dnd_expert | Alternativas comparables |
|---|---|---|
| Tipo de artefacto | Definicion de agente (`agent.jsonc`) | no disponible |
| Parametros | sin pesos | no disponible |
| Contexto | no disponible | no disponible |
| Licencia | defensive-public-commons | no disponible |
| Disponibilidad | repositorio Hugging Face con 0 descargas y 0 likes en la fecha de consulta | no disponible |

No se dispone de modelos comparables de la misma categoria (charters de agente de AxiomZero) en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo: no puede ejecutarse con vLLM, llama.cpp ni Ollama. Quien espere un repositorio de pesos quedara decepcionado.
- Toda la calidad de generacion, el riesgo de alucinacion y los sesgos dependen del modelo subyacente de la plataforma, que no se documenta aqui.
- La licencia es `defensive-public-commons` (campo `license: other`); no se proporcionan los terminos completos, por lo que el uso comercial no puede darse por permitido sin leer el texto de la licencia.
- No se declaran idiomas soportados; no puede asumirse espanol ni multilingue.
- El ambito funcional es intrinsecamente reducido: exclusivamente la plataforma de campanas de D&D descrita en el charter.
- El repositorio indica 0 descargas y 0 likes y no hay pipeline declarado, por lo que no hay senales de validacion por parte de la comunidad.
- No se documenta la version del esquema `agent.jsonc` ni su compatibilidad con versiones futuras de la libreria `axiomzero-agent`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Wuzbak/dnd_expert
- Plataforma de ejecucion: https://axiomzerospc.org
- Space gemelo: https://huggingface.co/spaces/Wuzbak/axiomzero-webspace
