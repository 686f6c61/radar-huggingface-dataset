# Wuzbak/um_arts_expert

## Resumen

`um_arts_expert` es un artefacto publicado por el usuario Wuzbak bajo la librería `axiomzero-agent`, que no es un modelo de lenguaje con pesos entrenados, sino una "charter": la definición textual y versionada de un agente del ecosistema AxiomZero. Según la propia model card, el artefacto que define al agente es el texto de su configuración (`agent.jsonc`), no un conjunto de parámetros, y se acompaña de un `MANIFEST.json` con su hash SHA-256 para poder verificar que la copia publicada coincide con la que se ejecutó.

El agente corresponde al "Producto 26 (UM-ARTS)", descrito como un banco de pruebas de regresión con enfoque en evidencias ("evidence-first regression rig"): ejecución supervisada, recibos inmutables y una reanudación que se niega a continuar una ejecución cuyo registro no coincide. La model card subraya que explica qué prueba un recibo y qué no prueba.

Su relevancia radica en que ejemplifica un patrón de publicación de agentes basado en definiciones declarativas verificables en lugar de pesos, algo poco habitual en Hugging Face. No hay información sobre arquitectura de red, tamaño de parámetros, contexto, idiomas ni datos de entrenamiento, porque el artefacto no es un modelo entrenado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (artefacto de definición de agente, no un modelo de red neuronal) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | `other` / `defensive-public-commons` |
| Formato de pesos | no disponible (ficheros `agent.jsonc` y `MANIFEST.json`) |

## Arquitectura y entrenamiento

No se trata de un transformer, MoE ni SSM: el repositorio contiene la definición de un agente en formato JSONC (`agent.jsonc`) junto con un manifiesto de integridad (`MANIFEST.json`) que almacena su SHA-256. La model card indica explícitamente que el artefacto versionado es el texto de la definición, no unos pesos entrenados, y que la copia publicada puede contrastarse contra la copia que se ejecutó mediante ese hash.

No hay información sobre datos de entrenamiento, número de tokens, composición del dataset, RLHF, DPO ni innovaciones técnicas de inferencia (decodificación especulativa, atención lineal, etc.). La única característica técnica descrita es funcional: ejecución supervisada con recibos inmutables y control de reanudación que rechaza continuar una ejecución si el registro no coincide con el esperado.

## Capacidades

- Definición declarativa de un agente del ecosistema AxiomZero, versionada como texto.
- Verificación de integridad mediante SHA-256 en `MANIFEST.json`.
- Ejecución supervisada con generación de recibos inmutables (según la descripción del producto).
- Reanudación condicionada: el agente se niega a continuar una ejecución cuyo registro no coincide.
- Trazabilidad de evidencias: distingue qué prueba un recibo y qué no.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes multi-paso: parcialmente descrito (ejecución supervisada y reanudación), sin detalles técnicos.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Auditoría de ejecuciones de agentes: usar el `MANIFEST.json` para comprobar que la definición que se ejecutó en producción coincide byte a byte con la publicada, gracias al hash SHA-256 incluido.
- Reproducibilidad de pipelines de agentes: versionar la charter (`agent.jsonc`) junto al código para poder reconstruir exactamente el comportamiento de un agente en una fecha dada.
- Control de reanudación en trabajos largos: aplicar la regla de "no continuar si el registro no coincide" para evitar reanudar ejecuciones con estado inconsistente o manipulado.
- Registro de evidencias en flujos supervisados: generar recibos inmutables que documenten qué se ejecutó y con qué definición, útil en entornos con requisitos de trazabilidad.
- Integración en el sitio AxiomZero: desplegar la charter en el espacio web `axiomzero-webspace` o en `axiomzerospc.org` como definición de referencia del agente UM-ARTS.
- Formación y documentación interna: usar la propia charter como documentación operativa del agente, ya que la model card afirma que el texto es el artefacto que lo define.
- Comparación de versiones de agentes: diff entre dos `agent.jsonc` y sus manifiestos para detectar cambios de comportamiento entre releases.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el artefacto no contiene pesos; el consumo dependerá del runtime `axiomzero-agent` y del modelo que el agente invoque, si lo hubiera).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: runtime `axiomzero-agent` (librería declarada en la model card); despliegue web en `https://axiomzerospc.org` y en el Space `https://huggingface.co/spaces/Wuzbak/axiomzero-webspace`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (charters de agentes versionadas como texto en lugar de pesos entrenados).

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, código ni razonamiento por sí mismo; es una definición de agente.
- No hay información sobre sesgos, alucinación, idiomas o contexto porque no aplica a un artefacto sin pesos.
- La licencia es `other` con nombre `defensive-public-commons`; no se detallan en la información disponible los términos exactos para uso comercial, por lo que debe revisarse el texto completo de la licencia antes de cualquier despliegue.
- El repositorio registra 0 descargas y 0 likes, y fue creado y actualizado en la misma fecha (2026-12-24), lo que indica ausencia de validación comunitaria.
- La fecha de creación indicada (2026-12-24) es posterior a la fecha actual habitual de consulta; conviene verificar la consistencia de los metadatos.
- Depende del runtime propietario `axiomzero-agent` y del ecosistema AxiomZero; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- La model card no incluye pipeline, idiomas ni detalles de ejecución; la evaluación en producción requiere inspeccionar `agent.jsonc` directamente.

## Enlaces

- Hugging Face: https://huggingface.co/Wuzbak/um_arts_expert
- Space gemelo: https://huggingface.co/spaces/Wuzbak/axiomzero-webspace
- Sitio del proyecto: https://axiomzerospc.org
