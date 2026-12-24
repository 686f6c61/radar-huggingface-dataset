# Wuzbak/receipt_verifier

## Resumen

`receipt_verifier` es un agente publicado por Wuzbak bajo el framework AxiomZero, identificado en Hugging Face con el ID `Wuzbak/receipt_verifier`. A diferencia de un modelo convencional, el repositorio no contiene pesos entrenados sino una definicion de agente (un charter) materializada en un fichero `agent.jsonc` acompanado de un `MANIFEST.json` con su SHA-256. La tarea declarada consiste en recalcular cadenas de recibos enlazadas por hash e informar de la fila exacta en la que la cadena se rompe, no solo de que existe una rotura. El identificador interno del slot es `Z74[68]`.

Su relevancia no reside en una arquitectura neuronal, ya que no la hay en el repositorio, sino en el enfoque de versionado: el artefacto que define el comportamiento del agente se publica textualmente y se puede verificar criptograficamente contra la copia que se ejecuto. Esto encaja con casos de auditoria, trazabilidad de registros y verificacion de integridad de cadenas de recibos en produccion.

La ficha se limita a lo que el repositorio expone; no hay datos sobre modelo subyacente, tamano, contexto, idiomas ni benchmarks. Cualquier evaluacion tecnica en profundidad requiere consultar el proyecto AxiomZero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (agente basado en definicion textual, sin pesos entrenados en el repositorio) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (no hay pesos que cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | defensive-public-commons (declarada como `other` en la model card) |
| Formato de pesos | no aplica; el repositorio contiene `agent.jsonc` y `MANIFEST.json` |

## Arquitectura y entrenamiento

El repositorio corresponde al framework `axiomzero-agent` (etiquetas `axiomzero`, `agent`, `braid`). Segun la model card, un agente de AxiomZero es un charter: lo que lo define es el texto de la definicion, que es lo que se versiona. El contenido del repositorio se reduce a dos ficheros: `agent.jsonc`, con la definicion copiada literalmente del codigo fuente que ejecuta el agente, y `MANIFEST.json`, con el hash SHA-256 que permite demostrar que la copia alojada en Hugging Face coincide con la que se ejecuto realmente.

No hay datos sobre datos de entrenamiento, direccion de ajuste (RLHF, DPO o similares) ni innovaciones de arquitectura neuronal. La unica "arquitectura" observable es procedural: recalculo de una cadena de recibos enlazados por hash y localizacion de la primera fila inconsistente.

## Capacidades

- Verificacion de cadenas de recibos enlazados por hash, recalculando los enlaces y devolviendo la fila exacta donde se rompe la cadena.
- Reporte accionable: no solo indica que la verificacion falla, sino donde.
- Emparejamiento con un manifest SHA-256 para demostrar integridad del propio agente.
- Ejecucion dentro del entorno AxiomZero (sitio `axiomzerospc.org` y su twin en Hugging Face Spaces).
- Capacidades de generacion de texto, codigo, matematicas, vision, audio, tool calling o razonamiento multi-paso: no disponibles ni documentadas en el repositorio.
- Multilingue: no disponible.

## Casos de uso

- Auditoria de cadenas de recibos de transacciones: el agente recalcula los hashes enlazados de una secuencia de registros y localiza la primera fila inconsistente, lo que facilita identificar manipulaciones o corrupciones sin revisar manualmente todo el historial.
- Trazabilidad en pipelines financieros internos: cuando los recibos enlazados por hash provienen de un sistema de pagos o contabilidad, el agente puede ejecutarse como paso de verificacion antes de cerrar un lote y reportar la fila afectada al operador.
- Verificacion forense de logs con encadenamiento por hash: tras un incidente, permite reconstruir la cadena de eventos y senalar el punto exacto de rotura para acotar el alcance de la revision.
- Integracion en flujos de compliance o auditoria: el fichero `agent.jsonc` versionado y el `MANIFEST.json` con SHA-256 permiten demostrar que la verificacion ejecutada coincide con la version aprobada.
- Entornos CI/CD de verificacion de artefactos: el agente puede invocarse como paso de validacion para comprobar que una cadena de recibos emitida por un servicio se mantiene consistente entre compilaciones.
- Prototipado de agentes en el framework AxiomZero: sirve como ejemplo reproducible de un charter de agente con su manifest de integridad, util como plantilla para otros agentes del mismo libro.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no disponible; no hay pesos en el repositorio.
- GPU recomendadas: no disponibles; el agente no declara requisitos de GPU.
- Ejecucion en GPU de consumo: no aplica segun la informacion disponible.
- Despliegue: el repositorio apunta a https://axiomzerospc.org y a su twin en Hugging Face Spaces (https://huggingface.co/spaces/Wuzbak/axiomzero-webspace). No se documentan opciones vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. El artefacto no es un modelo neuronal con parametros y no se identifican en la informacion proporcionada alternativas comparables dentro de la misma categoria de agentes de verificacion de cadenas de recibos.

## Limitaciones y advertencias

- El repositorio no contiene pesos ni model card con especificaciones numericas: tamano, contexto, idiomas y rendimiento son desconocidos.
- La licencia es `defensive-public-commons`; no hay informacion en la model card sobre permisos de uso comercial, condiciones de redistribucion o patentes. Conviene revisar el texto completo de la licencia antes de uso en produccion.
- El agente solo cubre la tarea declarada (recalculo de cadenas de recibos enlazados por hash); no se documenta ninguna otra capacidad.
- Depende de una biblioteca especifica (`axiomzero-agent`) y del ecosistema AxiomZero, lo que limita su portabilidad frente a implementaciones independientes.
- Fiabilidad del `MANIFEST.json`: la comprobacion contra el hash SHA-256 solo es tan fiable como el origen del manifest; no se documenta un esquema de firma adicional.
- No hay evidencia de evaluacion independiente ni de casos de uso en produccion reportados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Wuzbak/receipt_verifier
- Sitio AxiomZero: https://axiomzerospc.org
- Space twin: https://huggingface.co/spaces/Wuzbak/axiomzero-webspace
- Licencia `defensive-public-commons`: no se proporciona URL en la informacion disponible.
