# Wuzbak/functional_qa_expert

## Resumen

`Wuzbak/functional_qa_expert` no es un modelo de lenguaje con pesos entrenados, sino la definición declarativa de un agente del sistema AxiomZero, publicada por el usuario Wuzbak en Hugging Face el 24 de diciembre de 2026. El repositorio contiene únicamente dos ficheros: `agent.jsonc`, con la definición del agente tal y como la ejecuta el sistema de origen, y `MANIFEST.json`, con su hash SHA-256 para verificar la integridad de la copia publicada.

El agente se describe como un "PsiCat concern expert" centrado en corrección funcional: su cometido es recorrer todas las páginas de una aplicación comprobando que cada botón completa su flujo, que cada lista tiene estados de carga y de vacío, y que cada petición de datos gestiona los fallos de forma controlada. Se presenta como el brazo de QA funcional de un enjambre de agentes ("swarm") dentro del ecosistema AxiomZero.

Es relevante para desarrolladores que trabajen con arquitecturas de agentes basadas en definiciones textuales versionadas en lugar de pesos, y como ejemplo de publicación de agentes como artefactos auditables. No hay información pública sobre arquitectura de red neuronal, tamaño de parámetros ni ventana de contexto, porque el artefacto no es un modelo neuronal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (definicion declarativa de agente, no pesos neuronales) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | defensive-public-commons (`license: other`) |
| Formato de pesos | `agent.jsonc` (definicion) y `MANIFEST.json` (SHA-256); sin safetensors ni GGUF |

## Arquitectura y entrenamiento

El artefacto no sigue una arquitectura de transformer, MoE, SSM ni híbrida: es una "charter" o definición de agente en texto JSONC, versionada como el elemento que determina su comportamiento. La model card indica explícitamente que se trata de "an agent's definition, not trained weights", de modo que no existe proceso de entrenamiento, dataset, tokens de preentrenamiento, RLHF ni DPO asociados al repositorio.

La librería declarada es `axiomzero-agent`, con etiquetas `axiomzero`, `agent` y `braid`. La definición se ejecuta en la infraestructura de AxiomZero (sitio web `axiomzerospc.org` y su gemelo en Hugging Face Spaces `Wuzbak/axiomzero-webspace`). No se detalla en la información disponible qué modelo subyacente ejecuta el agente ni qué mecanismo de orquestación lo coordina con el resto del enjambre.

## Capacidades

- Inspección funcional de páginas web: verificación de que cada botón completa su flujo hasta el final.
- Comprobación de estados de interfaz: presencia de estados de carga y de vacío en listados.
- Verificación de manejo de errores en peticiones de datos: comprobar que cada "data fetch" gestiona el fallo con elegancia.
- Ejecución como miembro de un enjambre de agentes (brazo de QA funcional).
- Definición auditable mediante hash SHA-256 en `MANIFEST.json`.
- No se documentan capacidades de generación de texto libre, código, matemáticas, visión, audio, tool calling genérico ni multilingüismo.

## Casos de uso

- Auditoría de formularios y flujos de conversión: el agente recorre cada página y comprueba que los botones de envío completan su flujo, detectando callejones sin salida antes de un despliegue.
- Revisión de listados dinámicos: valida que toda lista con carga asíncrona muestra un estado de carga y un estado de vacío cuando la petición devuelve cero elementos.
- Pruebas de resiliencia ante fallos de API: simula o detecta peticiones fallidas y comprueba que la interfaz muestra un error controlado en lugar de romperse.
- Integración en un pipeline de QA de enjambre: se ejecuta como brazo especializado junto a otros agentes AxiomZero para cubrir la dimensión de corrección funcional.
- Verificación de integridad de artefactos de agente: el `MANIFEST.json` permite demostrar que la copia publicada en Hugging Face coincide con la que se ejecutó en producción.
- Versionado y trazabilidad de agentes: al ser la definición textual el artefacto versionado, permite revisiones en control de versiones y comparación de diferencias entre versiones del agente.
- Despliegue en Hugging Face Spaces: el gemelo `Wuzbak/axiomzero-webspace` permite ejecutar el agente en el entorno alojado de Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el artefacto no contiene pesos y no se especifica el modelo subyacente que lo ejecuta.
- GPU recomendadas: no disponible.
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: el ecosistema propietario AxiomZero (`axiomzero-agent`), con instancia web en `axiomzerospc.org` y gemelo en Hugging Face Spaces `Wuzbak/axiomzero-webspace`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Aspecto | functional_qa_expert | Agentes de QA basados en LLM (genericos) | Frameworks de testing E2E (Playwright, Cypress) |
|---|---|---|---|
| Naturaleza | Definicion declarativa de agente | Pesos de LLM + prompts | Codigo de pruebas determinista |
| Parametros | no disponible | Millones a cientos de miles de millones | No aplica |
| Contexto | no disponible | Variable segun modelo | No aplica |
| Licencia | defensive-public-commons | Variable | MIT / Apache-2.0 (tipicamente) |
| Disponibilidad | Repositorio HF con definicion y manifiesto | Amplia | Amplia |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene pesos: no es un modelo ejecutable por sí mismo fuera del ecosistema AxiomZero.
- La licencia `defensive-public-commons` es una licencia personalizada (`license: other`); no se detallan en la información disponible las condiciones exactas para uso comercial, por lo que debe revisarse el texto completo de la licencia antes de utilizarlo en producción.
- No se especifican idiomas soportados ni ámbito geográfico; la etiqueta `region:us` aparece en los metadatos de Hugging Face.
- El agente está especializado exclusivamente en corrección funcional de interfaces; no cubre rendimiento, seguridad, accesibilidad ni pruebas visuales.
- Riesgo de alucinación: no evaluable, al no conocerse el modelo subyacente que ejecuta la definición.
- Dependencia de la infraestructura AxiomZero: el comportamiento real depende de la plataforma de ejecución, no solo del fichero `agent.jsonc`.
- Repositorio sin descargas ni "likes" en el momento de la consulta; no hay evidencia pública de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Wuzbak/functional_qa_expert
- Gemelo en Hugging Face Spaces: https://huggingface.co/spaces/Wuzbak/axiomzero-webspace
- Sitio del proyecto: https://axiomzerospc.org
