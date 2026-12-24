# Wuzbak/calorimetry_expert

## Resumen

Wuzbak/calorimetry_expert es un artefacto publicado en Hugging Face que no contiene pesos entrenados, sino la definicion en texto de un agente de dominio ("charter") del proyecto AxiomZero. El agente se presenta como un "PsiCat domain expert" para una "Calorimetry Console", un generador de hojas de ejecucion y rastreador del coeficiente de rendimiento (COP) evaluado frente a una puerta pre-registrada de 1,01. El repositorio incluye el fichero `agent.jsonc` con la definicion literal y `MANIFEST.json` con su SHA-256 para verificar que la copia publicada coincide con la que se ejecuto.

El proyecto se apoya en la libreria `axiomzero-agent` y lleva las etiquetas `axiomzero`, `axiomzero-agent`, `agent` y `braid`. La relevancia de este tipo de publicaciones radica en que versiona la definicion del agente en lugar de sus pesos, de modo que el comportamiento queda auditable por diffs de texto y hashes, aunque no existe ningun modelo subyacente identificado en la informacion disponible.

La licencia declarada es `defensive-public-commons` (etiqueta `license: other`), los idiomas no estan disponibles y el repositorio registra 0 descargas y 0 likes en el momento de la consulta. No se ha identificado pipeline, tamano ni ventana de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (agente definido en texto, no pesos) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | defensive-public-commons (`license: other`) |
| Formato de pesos | no hay pesos; artefacto en `agent.jsonc` y `MANIFEST.json` (SHA-256) |

## Arquitectura y entrenamiento

No se trata de un transformer ni de un modelo neuronal especificado: es una charta de agente escrita en JSON con comentarios (`agent.jsonc`), presumiblemente consumida por el runtime `axiomzero-agent`. No hay informacion sobre tokens de entrenamiento, composicion de datos, RLHF, DPO ni innovaciones de arquitectura, porque no existe entrenamiento asociado declarado.

El unico elemento de verificabilidad documentado es `MANIFEST.json`, que contiene el SHA-256 del fichero de definicion para demostrar que la copia alojada en Hugging Face coincide con la que se ejecuta en produccion. El dominio declarado es el analisis calorimetrico: generacion de hojas de ejecucion y seguimiento de un coeficiente de rendimiento contra una puerta pre-registrada de 1,01, incluyendo explicitamente lo que un valor de COP puede y no puede demostrar.

## Capacidades

- Definicion de rol de experto de dominio en calorimetria y analisis de COP.
- Generacion de hojas de ejecucion ("run-sheet") asociadas a la Calorimetry Console.
- Seguimiento de un COP frente a una puerta pre-registrada de 1,01.
- Delimitacion epistemica declarada: el agente distingue lo que una cifra de COP puede demostrar de lo que no.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: declarado en el proyecto (etiqueta `agent`), sin detalles tecnicos publicados.
- Capacidades multilingues: no disponibles.
- Modo thinking, vision, audio: no disponibles.

## Casos de uso

- Generacion de hojas de ejecucion calorimetricas: el agente produce el plan de medidas y la hoja de registro de una prueba, con los campos y pasos coherentes con la consola definida.
- Trazabilidad de resultados frente a una puerta pre-registrada: el agente compara el COP observado con el umbral 1,01 y documenta si se supera o no, sin reinterpretar el criterio a posteriori.
- Auditoria de afirmaciones sobre COP: el agente puede explicar que una cifra de COP concreta no implica eficiencia global ni validez experimental, evitando sobreinterpretaciones en informes.
- Documentacion de protocolos experimentales: sirve como plantilla versionada para registrar parametros y resultados en pruebas de laboratorio reproducibles.
- Verificacion de integridad de artefactos: mediante `MANIFEST.json` y su SHA-256 se puede comprobar que la definicion del agente en uso coincide con la publicada.
- Revision tecnica en repositorios de agentes: al ser texto versionado, permite revisar cambios de comportamiento mediante control de versiones y no mediante evaluaciones de pesos.
- Demostracion publica en el portal del proyecto: el agente se expone en axiomzerospc.org y en el Space gemelo `Wuzbak/axiomzero-webspace`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: no disponible; el artefacto no incluye pesos.
- GPU recomendadas: no disponibles.
- Cabe en GPU de consumo: no disponible por ausencia de pesos.
- Opciones de despliegue: runtime `axiomzero-agent` (libreria declarada en la model card); vLLM, llama.cpp, Ollama y TGI no estan documentados para este artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible: no se han identificado modelos comparables en la informacion proporcionada. Se trata de una definicion de agente, no de un modelo de lenguaje entrenado.

## Limitaciones y advertencias

- No contiene pesos: descargarlo del hub no permite ejecutar un modelo; requiere el runtime `axiomzero-agent` y probablemente un LLM base no especificado.
- No se especifica que modelo subyacente ejecuta la definicion, por lo que el rendimiento real depende de ese modelo y no es evaluable con los datos publicados.
- Licencia `defensive-public-commons` (etiqueta `license: other`): las condiciones comerciales exactas no estan disponibles y conviene revisar el texto de la licencia antes de cualquier uso en produccion.
- Repositorio sin adopcion registrada (0 descargas, 0 likes) y creado el 2026-12-24, por lo que no hay evidencia externa de uso.
- Al tratarse de un agente de dominio acotado (calorimetria, COP, umbral 1,01), es previsible un comportamiento pobre fuera de ese ambito.
- Riesgo de alucinacion: no evaluado; al depender de un LLM base no identificado no puede descartarse.
- Idiomas soportados no declarados: el texto de la charta esta en ingles y no hay garantia de comportamiento en castellano.
- No hay documentacion de sesgos ni de evaluaciones de seguridad publicadas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Wuzbak/calorimetry_expert
- Portal del proyecto: https://axiomzerospc.org
- Space gemelo: https://huggingface.co/spaces/Wuzbak/axiomzero-webspace
