# Wuzbak/licensing_expert

## Resumen

Wuzbak/licensing_expert es un agente de AxiomZero, no un modelo de pesos entrenados. Su definicion vive en un charter de texto versionado (agent.jsonc) que se ejecuta en la plataforma AxiomZero (axiomzerospc.org), con un gemelo en Hugging Face Spaces. El agente actua como experto de dominio en licencias y procedencia: distingue que material esta bajo GPL-3.0-or-later, que es dominio publico o ciencia abierta, donde aplica la Defensive Public Commons y mantiene el registro de auditoria de lo que cada superficie ha declarado.

Es relevante porque ejemplifica un patron de distribucion de agentes basado en charters verificables (con MANIFEST.json y SHA-256) en lugar de checkpoints, lo que permite auditar la definicion exacta que se ejecuto. La licencia es defensive-public-commons, una licencia de tipo "other". No hay datos publicados sobre arquitectura, tamano, contexto ni idiomas: al no tratarse de un modelo de pesos, esos parametros no son aplicables y se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (agente basado en charter de texto; no es un modelo de pesos) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | defensive-public-commons (campo `license: other`) |
| Formato de pesos | no disponible (artefactos: agent.jsonc y MANIFEST.json) |

## Arquitectura y entrenamiento

No se trata de un transformer, MoE ni modelo hibrido con pesos entrenados. Segun la model card, los agentes de AxiomZero son charters: el artefacto que los define es el texto de su definicion, y es ese texto lo que se versiona. El repositorio contiene dos ficheros: agent.jsonc (la definicion literal del agente que se ejecuta) y MANIFEST.json (su SHA-256 para probar que la copia publicada coincide con la que se ejecuto). La libreria declarada es axiomzero-agent.

No hay informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset, RLHF/DPO ni innovaciones tecnicas de inferencia. El agente se ejecuta en la plataforma AxiomZero (axiomzerospc.org) y tiene un gemelo en un Space de Hugging Face (Wuzbak/axiomzero-webspace).

## Capacidades

- Experto de dominio en licencias y procedencia: identifica material bajo GPL-3.0-or-later, dominio publico y ciencia abierta.
- Determina donde aplica la Defensive Public Commons.
- Mantiene un registro de auditoria de lo que cada superficie ha declarado.
- Gestiona los terminos de operador que el espacio publica sobre si mismo.
- Capacidad de agente con etiquetas propias del ecosistema AxiomZero (tag `agent`, `braid`).
- Soporte de tool calling / function calling: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (thinking mode, vision, audio): no disponible.

## Casos de uso

- Auditoria de licencias en pipelines de datos: el agente puede clasificar lotes de material entrante (codigo, datasets, documentos) segun si son GPL-3.0-or-later, dominio publico o ciencia abierta, generando un registro de procedencia por superficie.
- Revision de cumplimiento antes de publicar un release: consultar al agente si los artefactos que se van a distribuir entran en conflicto con la Defensive Public Commons y que terminos de operador aplican.
- Trazabilidad de procedencia en proyectos de investigacion: usar el agente para documentar el origen de cada dataset y mantener el registro de auditoria exigido por revisiones internas.
- Verificacion de integridad de la definicion del agente: comparar el SHA-256 de MANIFEST.json con la copia en ejecucion para demostrar que el charter publicado es el que corre.
- Asistencia a operadores sobre terminos del espacio: el agente responde sobre los terminos que el propio espacio publica, util como capa de consulta para usuarios del servicio.
- Clasificacion de contribuciones en repositorios abiertos: etiquetar PRs o ficheros nuevos segun su regimen de licencia antes de fusionarlos.
- Integracion como agente de referencia en un flujo AxiomZero: desplegar el charter en la plataforma o en el Space gemelo para consultas de licencias dentro de un sistema multiagente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el agente no distribuye pesos; la inferencia la realiza la plataforma AxiomZero).
- GPU recomendadas: no disponible.
- Cabe en consumer GPU: no disponible.
- Opciones de despliegue: ejecucion en la plataforma AxiomZero (axiomzerospc.org) o en el Space gemelo https://huggingface.co/spaces/Wuzbak/axiomzero-webspace; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado modelos comparables en la informacion proporcionada; el artefacto es un charter de agente, no un modelo de lenguaje con pesos, por lo que la comparacion con LLM de parametros y contexto no es homogenea.

## Limitaciones y advertencias

- No es un modelo de pesos: no se puede descargar, cuantizar ni ejecutar localmente con las herramientas habituales (vLLM, llama.cpp, Ollama).
- La ejecucion depende de la plataforma AxiomZero; la disponibilidad del servicio condiciona el uso.
- No hay informacion sobre idiomas soportados, sesgos, riesgo de alucinacion ni evaluaciones de calidad.
- La licencia defensive-public-commons es de tipo "other": hay que revisar sus terminos antes de cualquier uso comercial o redistribucion.
- El repositorio no registra descargas ni likes en la informacion disponible, lo que indica ausencia de validacion comunitaria.
- El campo `pipeline` no esta disponible, por lo que no se puede confirmar la tarea estandar de Hugging Face asociada.
- La fecha de creacion y actualizacion indicada (2026-12-24) debe verificarse en la fuente original.

## Enlaces

- Hugging Face: https://huggingface.co/Wuzbak/licensing_expert
- Space gemelo: https://huggingface.co/spaces/Wuzbak/axiomzero-webspace
- Plataforma AxiomZero: https://axiomzerospc.org
