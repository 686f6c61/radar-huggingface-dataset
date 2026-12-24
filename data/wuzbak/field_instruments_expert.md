# Wuzbak/field_instruments_expert

## Resumen

`Wuzbak/field_instruments_expert` es un artefacto de definicion de agente publicado por el usuario Wuzbak dentro del ecosistema AxiomZero, no un conjunto de pesos entrenados. La model card lo declara explicitamente: "an agent's definition, not trained weights". El repositorio contiene un fichero `agent.jsonc` con la definicion del agente y un `MANIFEST.json` con su hash SHA-256 para verificar que la copia publicada coincide con la que se ejecuto.

El agente se presenta como un experto de dominio PsiCat para superficies de campo y sensores: los quince canales en vivo y once herramientas de campo del dispositivo Pentacorder, el modem acustico y el digitizador de coma flotante de 32 bits del Field Observatory, junto con lock-in, espectro y una "warp-factor lane". La libreria declarada es `axiomzero-agent` y la licencia es `defensive-public-commons`, registrada en Hugging Face como `license: other`.

Su relevancia es acotada: no hay pesos, no hay benchmarks ni pipeline declarado, y las descargas y likes son cero en el momento de la consulta. Resulta util unicamente para quien opere el stack AxiomZero o quiera inspeccionar como se versiona una definicion de agente basada en texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (artefacto de definicion de agente; no se publican pesos ni arquitectura de red) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | defensive-public-commons (Hugging Face: `license: other`) |
| Formato de pesos | no disponible; el repositorio contiene `agent.jsonc` y `MANIFEST.json` |

## Arquitectura y entrenamiento

No se describe ninguna arquitectura de red neuronal en la informacion disponible. Segun la model card, los agentes de AxiomZero son "charters": el artefacto que los define es el texto de la definicion, y por eso es lo que se versiona. El fichero `agent.jsonc` se incluye "verbatim from the source that runs it", es decir, copiado literalmente del codigo fuente que lo ejecuta, y `MANIFEST.json` almacena su SHA-256 para demostrar integridad entre la copia publicada y la que se ejecuto.

No hay informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset, ni sobre fases de ajuste como RLHF o DPO. Tampoco se documentan innovaciones tecnicas de inferencia (decodificacion especulativa, atencion lineal u otras). La etiqueta `braid` aparece en los tags del repositorio, pero no se explica su significado en la informacion proporcionada.

## Capacidades

- Definicion de un agente experto de dominio PsiCat orientado a superficies de campo y sensores.
- Cobertura declarada de quince canales en vivo y once herramientas de campo del dispositivo Pentacorder.
- Cobertura declarada del modem acustico.
- Cobertura declarada del digitizador de coma flotante de 32 bits del Field Observatory, incluyendo lock-in y espectro.
- Referencia a una "warp-factor lane" dentro del Field Observatory, sin mas detalle disponible.
- Versionado reproducible mediante hash SHA-256 del fichero de definicion.
- No se documentan capacidades de generacion de texto, codigo, matematicas, vision, tool calling, agentes multi-paso ni multilingues en la informacion disponible.

## Casos de uso

- Integracion en el stack AxiomZero: el agente se carga como definicion en la libreria `axiomzero-agent` y se ejecuta en el entorno del proyecto, de modo que el fichero versionado es la fuente de verdad del comportamiento del experto.
- Auditoria de integridad de despliegues: comparando el SHA-256 de `agent.jsonc` en el repositorio con el del `MANIFEST.json` local se puede comprobar que el agente que corre en produccion es exactamente el publicado.
- Control de instrumentacion de campo: la definicion cubre los quince canales en vivo y las once herramientas de campo del Pentacorder, por lo que sirve como interfaz declarativa para orquestar esas operaciones.
- Operacion de comunicaciones acusticas: el agente declara conocimiento del modem acustico, lo que lo hace adecuado como capa de definicion para tareas de enlace en entornos donde ese es el canal disponible.
- Adquisicion y analisis de senal: la cobertura del digitizador de 32 bits, lock-in y espectro del Field Observatory permite usar el agente como definicion de referencia para flujos de medida y procesado de senal.
- Control de versiones de comportamiento en investigacion: al tratarse de texto versionado, permite revisar cambios de comportamiento entre revisiones mediante diff del `agent.jsonc`, algo que no es posible con pesos opacos.
- Reproducibilidad de experimentos: el par `agent.jsonc` + `MANIFEST.json` permite reconstruir exactamente la configuracion de agente usada en una campana de medidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio no publica pesos, solo el fichero de definicion `agent.jsonc` y el manifiesto de integridad.
- GPU recomendadas: no disponible.
- Ejecucion en GPU de consumo: no aplica a este artefacto, que no incluye pesos.
- Opciones de despliegue: la libreria declarada es `axiomzero-agent`; el entorno de ejecucion indicado es https://axiomzerospc.org, con una copia gemela en el Space https://huggingface.co/spaces/Wuzbak/axiomzero-webspace. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria; el artefacto es una definicion de agente en texto y no un modelo con pesos, por lo que la comparacion en parametros, contexto y rendimiento no es aplicable con los datos disponibles.

## Limitaciones y advertencias

- No es un modelo entrenado: no contiene pesos, por lo que no puede ejecutarse por si mismo ni evaluarse con benchmarks estandar.
- Sin datos de idiomas, contexto, cuantizacion ni arquitectura; cualquier estimacion de recursos o rendimiento seria especulativa.
- Licencia `defensive-public-commons` registrada como `license: other`: las condiciones exactas de uso comercial no se detallan en la informacion disponible y deben consultarse en el texto completo de la licencia antes de cualquier despliegue en produccion.
- El agente esta acoplado a un dominio y a un stack concretos (Pentacorder, modem acustico, Field Observatory, libreria `axiomzero-agent`); fuera de ese entorno su utilidad no esta documentada.
- Riesgo de alucinacion y sesgos: no evaluables con la informacion disponible al no existir pesos ni resultados de evaluacion publicados.
- El repositorio no registra descargas ni likes en el momento de la consulta, y no hay pipeline declarado; no hay evidencia publica de uso en produccion.
- Terminos como "warp-factor lane" aparecen sin definicion tecnica en la model card, lo que dificulta interpretar su alcance real.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Wuzbak/field_instruments_expert
- Space gemelo: https://huggingface.co/spaces/Wuzbak/axiomzero-webspace
- Sitio del proyecto: https://axiomzerospc.org
