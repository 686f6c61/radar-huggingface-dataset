# Wuzbak/uos_bridge_expert

## Resumen

`Wuzbak/uos_bridge_expert` es un artefacto publicado en Hugging Face que, segun su propia model card, no contiene pesos entrenados, sino la definicion en texto de un agente del ecosistema AxiomZero. El autor lo describe como un "PsiCat domain expert" especializado en el puente entre UOS y AZ-KERNEL: el contrato de interfaz entre ambos, la adyacencia del anillo de direcciones de bobinado (winding-address ring adjacency) y la comprobacion cruzada que mantiene ese contrato consistente.

El repositorio incluye dos ficheros declarados: `agent.jsonc`, con la definicion tal cual la ejecuta el sistema fuente, y `MANIFEST.json`, con su hash SHA-256 para verificar que la copia publicada coincide con la que se ejecuto. La libreria asociada es `axiomzero-agent`, un runtime propio del proyecto, y la licencia es `defensive-public-commons` (etiquetada como `other` en Hugging Face).

Su relevancia es limitada fuera del proyecto AxiomZero: no es un modelo de lenguaje evaluable con benchmarks, no declara arquitectura ni parametros, y el repositorio registra 0 descargas y 0 likes en el momento de la consulta. Se documenta aqui como ficha de catalogo para dejar constancia de que el artefacto es una definicion de agente y no un modelo de pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el artefacto es una definicion de agente en texto, no un modelo con pesos) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | `defensive-public-commons` (campo `license: other`, `license_name: defensive-public-commons`) |
| Formato de pesos | No disponible; el repositorio contiene `agent.jsonc` y `MANIFEST.json` |

## Arquitectura y entrenamiento

No hay arquitectura de red neuronal que describir. Segun la model card, los agentes de AxiomZero son "charters": el artefacto que los define es el texto de su definicion, y por eso es ese texto lo que se versiona en el repositorio. El fichero `agent.jsonc` contiene la definicion literal extraida de la fuente que la ejecuta, y `MANIFEST.json` almacena su SHA-256 para permitir comprobar la integridad de la copia publicada frente a la copia que se ejecuto.

No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset, ni sobre tecnicas de ajuste como RLHF o DPO. Tampoco se documentan innovaciones tecnicas de inferencia (decodificacion especulativa, atencion lineal u otras). El modelo subyacente que ejecuta el agente, si existe, no se identifica en la informacion disponible.

## Capacidades

- Definicion de un agente de dominio ("PsiCat domain expert") para el puente entre UOS y AZ-KERNEL.
- Cobertura declarada del contrato de interfaz entre UOS y AZ-KERNEL.
- Cobertura declarada de la adyacencia del anillo de direcciones de bobinado (winding-address ring adjacency).
- Comprobacion cruzada (cross-check) para mantener la consistencia del contrato.
- Versionado verificable mediante hash SHA-256 del fichero de definicion.
- No se declaran capacidades de generacion de texto, codigo, matematicas, vision, tool calling, agentes multi-paso ni multilingues mas alla de lo anterior.

## Casos de uso

- Auditoria de integridad de definiciones de agente: el par `agent.jsonc` + `MANIFEST.json` permite verificar que la definicion publicada coincide bit a bit con la que se ejecuto en produccion, comparando el SHA-256.
- Replicacion del entorno AxiomZero: un tercero puede reconstruir el agente a partir de la definicion textual y ejecutarlo en el runtime `axiomzero-agent`.
- Documentacion de contratos de interfaz: la definicion actua como especificacion legible del contrato UOS / AZ-KERNEL, util para revisiones entre equipos.
- Validacion de adyacencia en el anillo de direcciones de bobinado: el agente esta declarado como experto en esa comprobacion, por lo que se usaria para consultas sobre vecindad de direcciones en ese esquema.
- Comprobacion cruzada de contratos en pipelines internos: el agente puede integrarse en el flujo de AxiomZero para detectar divergencias entre la definicion y el comportamiento esperado del puente.
- Referencia de licenciamiento: el repositorio sirve como punto de consulta de los terminos `defensive-public-commons` aplicados a un artefacto concreto del proyecto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio no contiene pesos.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el runtime declarado es la libreria `axiomzero-agent`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- El despliegue publico referenciado por el autor es un sitio web (https://axiomzerospc.org) con un Space gemelo en Hugging Face (https://huggingface.co/spaces/Wuzbak/axiomzero-webspace).

## Comparativa con modelos similares

No disponible. El artefacto no es un modelo de pesos y no se han identificado alternativas comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo entrenado: no contiene pesos, por lo que no puede evaluarse con benchmarks estandar ni compararse en parametros o contexto.
- La model card no documenta el modelo base que ejecuta el agente, si lo hay; sin ese dato no es posible estimar calidad, sesgos ni limites de contexto.
- No se declaran idiomas soportados; la definicion esta redactada en ingles.
- La licencia `defensive-public-commons` se registra como `other` en Hugging Face; no se detallan en la informacion disponible los terminos exactos de uso comercial, por lo que deben consultarse antes de cualquier despliegue productivo.
- El repositorio presenta 0 descargas y 0 likes, y no hay pipeline declarado; se trata de un artefacto sin validacion externa observable.
- La fecha de creacion registrada (2026-12-24) es posterior a la fecha habitual de consulta; conviene verificar la procedencia del repositorio antes de reutilizarlo.
- Riesgo de alucinacion y sesgos conocidos: no disponible, al no existir informacion sobre el modelo subyacente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Wuzbak/uos_bridge_expert
- Space gemelo: https://huggingface.co/spaces/Wuzbak/axiomzero-webspace
- Sitio del proyecto: https://axiomzerospc.org
