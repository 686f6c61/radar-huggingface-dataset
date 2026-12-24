# Wuzbak/blackmagic_expert

## Resumen

`blackmagic_expert` es un artefacto publicado por el usuario Wuzbak en Hugging Face bajo la biblioteca `axiomzero-agent`. No se trata de un modelo con pesos entrenados, sino de lo que el autor denomina "charter": una definición textual de agente versionada en el repositorio. En este caso, la definición describe un agente de dominio PsiCat orientado al ecosistema Blackmagic, que abarca la cámara Pocket Cinema Camera 6K G2, la grabadora de audio Zoom H6studio y los programas DaVinci Resolve, Fairlight y Fusion.

El repositorio se limita a dos ficheros, `agent.jsonc` (la definición del agente tal y como se ejecuta) y `MANIFEST.json` (con su hash SHA-256 para verificar la correspondencia entre la copia publicada y la copia en ejecución). La ficha resulta relevante porque ejemplifica un patrón emergente de publicación de agentes como configuración versionada en lugar de pesos, aunque no ofrece información sobre arquitectura, tamaño, contexto o rendimiento.

La licencia declarada es `defensive-public-commons`, etiquetada como `other`. No se han publicado parámetros totales, longitud de contexto, tipos de cuantización ni idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (no son pesos entrenados; el artefacto es la definición textual del agente en `agent.jsonc`) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | defensive-public-commons (campo `license: other`) |
| Formato de pesos | No aplica: el repositorio contiene `agent.jsonc` y `MANIFEST.json` en lugar de safetensors o GGUF |

## Arquitectura y entrenamiento

No se trata de una red neuronal publicada, sino de una definición de agente. La model card declara explícitamente que el artefacto no son pesos entrenados, sino un "charter": el texto que determina el comportamiento del agente y que, por tanto, es lo que se versiona. La biblioteca asociada es `axiomzero-agent` y las etiquetas incluyen `axiomzero`, `agent`, `braid` y `axiomzero-agent`.

La definición describe un agente experto de dominio PsiCat para el campo Blackmagic, con un currículo etiquetado por versión de software, calculadoras de producción deterministas y un corpus legible sin señal. No se especifican detalles sobre el modelo base, los datos de entrenamiento, el número de tokens ni técnicas como RLHF o DPO, porque la información proporcionada no los incluye.

## Capacidades

- Definición de agente de dominio específica para hardware y software Blackmagic: Pocket Cinema Camera 6K G2, Zoom H6studio, DaVinci Resolve, Fairlight y Fusion.
- Currículo etiquetado por versión de software según la model card.
- Calculadoras de producción deterministas integradas como parte de la definición.
- Corpus diseñado para ser legible sin conexión ("reads with no signal").
- Etiqueta genérica de `agent` y `axiomzero-agent`, que sugiere uso como agente, aunque no se detallan mecánicas concretas de tool calling o razonamiento multi-paso.
- Soporte de idiomas, multimodalidad, visión, audio o modo thinking: no disponible.

## Casos de uso

- Asistencia en producción de vídeo Blackmagic: un operador de cámara puede consultar ajustes y flujos de trabajo de la Pocket Cinema Camera 6K G2 dentro de un asistente versionado, lo que permite reproducir la misma configuración entre equipos.
- Soporte en grabación de audio: el agente cubre la Zoom H6studio y los flujos de Fairlight, de modo que el equipo de sonido puede resolver ajustes de grabación y edición sin consultar manuales dispares.
- Cálculos de producción: las calculadoras deterministas descritas permiten obtener resultados repetibles (tiempos, espacios, ajustes de medios) sin depender de la estimación libre de un modelo generativo.
- Operación sin conectividad: el corpus legible sin señal se presta a uso en plató, set exterior o rodaje donde no hay red, con la definición del agente disponible localmente.
- Control de versiones de flujos de trabajo: al estar la definición en `agent.jsonc` y su hash en `MANIFEST.json`, los estudios pueden auditar qué versión exacta del agente se usó en una producción concreta.
- Referencia de implementación para otros agentes AxiomZero: el patrón de publicar charters con manifiesto SHA-256 sirve de plantilla para equipos que quieran versionar agentes de dominio propio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No disponibles en los datos proporcionados, porque el repositorio no distribuye pesos ni indica el modelo base del agente.
- Al ser una definición textual en `agent.jsonc`, la inferencia dependerá del entorno de ejecución de `axiomzero-agent` (servicio en `axiomzerospc.org` o twin en Hugging Face Spaces `Wuzbak/axiomzero-webspace`), cuyos requisitos no se especifican.
- No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- No se publican latencias ni throughput.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría ni datos de rendimiento del propio artefacto.

## Limitaciones y advertencias

- No es un modelo con pesos: no puede descargarse y ejecutarse como un LLM convencional; su utilidad depende del runtime `axiomzero-agent`.
- La licencia `defensive-public-commons` está registrada como `other`; no se detallan en la información disponible las condiciones para uso comercial, redistribución ni obras derivadas, por lo que conviene revisar el texto completo de la licencia antes de integrarlo en producción.
- Dominio muy acotado (hardware y software Blackmagic y Zoom); fuera de ese ámbito no hay garantía de utilidad.
- No se indica el modelo base que ejecuta la definición, de modo que el riesgo de alucinación, los sesgos y el comportamiento lingüístico no son evaluables a partir de esta ficha.
- El currículo está etiquetado por versión de software: los conocimientos pueden quedar obsoletos si Blackmagic actualiza DaVinci Resolve, Fairlight o Fusion sin actualizar el charter.
- El repositorio tiene 0 descargas y 0 likes y se creó el 24 de diciembre de 2026; no hay evidencia pública de uso ni de validación por terceros.
- La integridad del artefacto depende de comprobar los SHA-256 de `MANIFEST.json` antes de confiar en `agent.jsonc`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Wuzbak/blackmagic_expert
- Twin en Hugging Face Spaces: https://huggingface.co/spaces/Wuzbak/axiomzero-webspace
- Sitio del proyecto: https://axiomzerospc.org
