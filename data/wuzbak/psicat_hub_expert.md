# Wuzbak/psicat_hub_expert

## Resumen

`Wuzbak/psicat_hub_expert` es un repositorio de Hugging Face que no contiene pesos entrenados de un modelo de lenguaje, sino la definicion declarativa de un agente del ecosistema AxiomZero. El artefacto principal es un fichero `agent.jsonc` copiado literalmente de la fuente que lo ejecuta, acompanado de un `MANIFEST.json` con su hash SHA-256 para verificacion de integridad. Lo publica el usuario Wuzbak y la libreria asociada es `axiomzero-agent`.

El agente se describe como un experto de dominio de PsiCat Hub, el espacio de un companero de IA que cubre gobernanza, estado de promocion, gimnasio de entrenamiento, propuestas de consejo y memoria. Su proposito declarado es ayudar a los usuarios a comprender las capacidades de PsiCat y su modelo de gobernanza.

La relevancia de esta ficha es acotada: no hay arquitectura de red neuronal, numero de parametros, ventana de contexto ni datos de entrenamiento asociados. El repositorio funciona como registro versionado y verificable de una "constitucion" de agente, no como un modelo descargable ni ejecutable por si mismo. El propio autor indica que el repositorio no ejecuta nada y que para ejecutar el agente hace falta el webspace o su gemelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (definicion declarativa de agente en `agent.jsonc`; no se describen pesos ni red) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | `defensive-public-commons` (la model card la declara bajo `license: other`) |
| Formato de pesos | no disponible (el artefacto es texto JSONC y un manifiesto JSON; no hay safetensors ni GGUF) |

## Arquitectura y entrenamiento

No se publica ninguna arquitectura de modelo neuronal, volumen de datos de entrenamiento, composicion del dataset ni proceso de ajuste (RLHF, DPO o similar). El repositorio contiene dos ficheros descritos por el autor: `agent.jsonc`, con la definicion del propio agente copiada sin editar desde la fuente que lo ejecuta, y `MANIFEST.json`, que incluye el SHA-256 de ese fichero para que un lector pueda comprobar que la copia publicada coincide con la que se ejecuto.

La innovacion tecnica que el autor si documenta es el esquema de "braid" de AxiomZero: una lectura de afirmaciones mediante cinco hebras con autoridad deliberadamente desigual, de modo que la hebra que fundamenta no puede bloquear y la que bloquea no puede fundamentar. El acuerdo entre hebras se cuenta pero no se acredita, y la ausencia de una hebra reduce el techo en lugar de interpretarse como consenso. Los tags del repositorio incluyen `axiomzero`, `agent`, `braid`, `unitary-manifold` y `axiomzero-agent`.

## Capacidades

- Razonamiento asistido sobre el dominio PsiCat Hub: gobernanza, estado de promocion, gimnasio de entrenamiento, propuestas de consejo y memoria.
- Verificacion de integridad del propio artefacto mediante el SHA-256 de `MANIFEST.json`.
- Versionado de la definicion del agente como texto legible y auditable.
- Evaluacion de afirmaciones bajo el esquema de cinco hebras descrito en la model card.
- No se documentan capacidades de generacion de codigo, matematicas, vision, audio, tool calling ni multilinguismo.
- No se documenta modo de razonamiento (etiquetas think) ni agentes de multiples pasos mas alla de la propia descripcion como "agent".

## Casos de uso

- Auditoria de la definicion de un agente: un revisor puede descargar `agent.jsonc` y comprobar con el SHA-256 de `MANIFEST.json` que la copia coincide con la version que se ejecuto, lo que permite trazabilidad en revisiones de gobernanza.
- Preservacion durable de la constitucion del agente: el autor senala que publicar el texto le da existencia independiente de que el webspace de AxiomZero siga en linea; util para archivar configuraciones de agentes en produccion.
- Revision de politicas de gobernanza de PsiCat: el contenido del agente esta enfocado en explicar el modelo de gobernanza, el estado de promocion y las propuestas de consejo, por lo que sirve como referencia documental para discutir esas reglas.
- Integracion en un pipeline de versionado de agentes basado en Git: cambios en `agent.jsonc` pueden revisarse con pull requests y comparar manifiestos entre versiones.
- Analisis comparativo de esquemas de evaluacion de afirmaciones: el modelo de "cinco hebras" con autoridad desigual puede usarse como caso de estudio frente a esquemas de consenso por mayoria.
- Referencia para desarrolladores que constru yen sobre AxiomZero: `agent.jsonc` muestra el formato de definicion esperado por la libreria `axiomzero-agent`, aunque no haya documentacion adicional en el repositorio.
- Test de reproducibilidad de sistemas de agentes: un tercero puede intentar reproducir el comportamiento declarado en el webspace o en el gemelo y contrastarlo con la definicion publicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: no disponible; no hay pesos que cargar.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no aplicable, el repositorio no contiene un modelo ejecutable.
- Despliegue: el autor indica que el repositorio no ejecuta nada. La ejecucion requiere el webspace en `https://axiomzerospc.org` o el gemelo en `https://huggingface.co/spaces/Wuzbak/axiomzero-webspace`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Almacenamiento necesario: minimo, limitado al texto de `agent.jsonc`, `MANIFEST.json` y el README.

## Comparativa con modelos similares

| Aspecto | `Wuzbak/psicat_hub_expert` | Modelos LLM open source comparables |
|---|---|---|
| Naturaleza del artefacto | Definicion de agente en texto (`agent.jsonc`) | Pesos entrenados en safetensors/GGUF |
| Parametros | no disponible | No aplica la comparacion directa |
| Contexto | no disponible | No aplica la comparacion directa |
| Rendimiento medido | No publicado | Requiere benchmarks propios |
| Licencia | `defensive-public-commons` | Habitualmente Apache-2.0, MIT o permisivas |
| Ejecucion autonoma | No; requiere webspace o gemelo | Si, en local o servidor |
| Disponibilidad | Publico en Hugging Face, 0 descargas y 0 likes | Publico en Hugging Face |

No se identifican en la informacion proporcionada modelos de la misma categoria (repositorios de definiciones de agentes con esquema de evaluacion propio) para una comparacion cuantitativa.

## Limitaciones y advertencias

- El repositorio no contiene pesos: no es posible ejecutar inferencia desde el mismo, y el autor lo declara explicitamente.
- La licencia se etiqueta como `other` con nombre `defensive-public-commons`. No se detallan sus terminos en la informacion disponible, por lo que el uso comercial debe verificarse en el texto completo de la licencia antes de cualquier despliegue.
- No se declaran idiomas soportados ni pipeline de inferencia, lo que impide valorar cobertura multilingue.
- No hay resultados de benchmarks ni evaluaciones independientes; cualquier afirmacion sobre calidad es verificable solo a traves del webspace o el gemelo.
- El estado del repositorio (0 descargas, 0 likes, creado y actualizado el 2026-12-24) indica ausencia de validacion por parte de la comunidad.
- La descripcion del agente remite a un dominio muy especifico (PsiCat Hub), por lo que su utilidad fuera de ese contexto es limitada.
- Al no existir modelo subyacente documentado, no se puede evaluar riesgo de alucinacion, sesgos ni seguridad del sistema que ejecuta las definiciones.
- El autor advierte de que toda afirmacion producida en el webspace o el gemelo esta "receipt-gated", un mecanismo de control que no se describe en detalle en la informacion disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Wuzbak/psicat_hub_expert
- Webspace de AxiomZero: https://axiomzerospc.org
- Gemelo divergente (Space): https://huggingface.co/spaces/Wuzbak/axiomzero-webspace
- Registro durable (dataset): https://huggingface.co/datasets/Wuzbak/axiomzero-ledger
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada.
