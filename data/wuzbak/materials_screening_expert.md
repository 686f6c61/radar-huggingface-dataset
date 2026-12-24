# Wuzbak/materials_screening_expert

## Resumen

`materials_screening_expert` es un artefacto publicado por el usuario Wuzbak bajo el paraguas del proyecto AxiomZero. No se trata de un modelo de lenguaje con pesos entrenados, sino de la definición de un agente ("charter") en formato de texto versionado, que se ejecuta en el runtime propietario `axiomzero-agent`. Su propósito declarado es actuar como experto de dominio PsiCat para un motor de cribado de materiales, encargado de preseleccionar y clasificar candidatos mediante la divergencia de acoplamiento de Froehlich.

El repositorio incluye únicamente dos ficheros: `agent.jsonc` (la definición del agente tal como se ejecuta en origen) y `MANIFEST.json` (su hash SHA-256 para verificación de integridad). La relevancia de este artefacto es limitada fuera del ecosistema AxiomZero: no contiene parámetros, no expone arquitectura de red neuronal, no declara idiomas ni ventana de contexto, y no publica benchmarks ni datos de entrenamiento. Cualquier evaluación técnica debe tratar este repositorio como una definición de agente, no como un modelo descargable con pesos.

La licencia es `defensive-public-commons` (etiquetada como `other` en la model card), una licencia no estándar cuyos términos no aparecen detallados en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (agente definido por charter de texto, no por pesos) |
| Parámetros totales | no disponible (no hay pesos entrenados) |
| Parámetros activos | no aplica |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | defensive-public-commons (etiqueta `other`) |
| Formato de pesos | no aplica; se distribuye `agent.jsonc` y `MANIFEST.json` |

## Arquitectura y entrenamiento

El artefacto no describe una arquitectura de red neuronal ni un proceso de entrenamiento. Según la model card, los agentes de AxiomZero son "charters": la definición textual es el artefacto versionado, y el comportamiento del agente se determina por ese texto ejecutado dentro del runtime `axiomzero-agent`. No se especifica qué modelo base, en caso de existir, sustenta la inferencia, ni qué datos, número de tokens, composición de dataset o técnicas de alineación (RLHF, DPO) se han empleado.

La única innovación técnica mencionada de forma explícita es el criterio de cribado: divergencia de acoplamiento de Froehlich para ordenar candidatos de materiales, junto con una advertencia declarada sobre "los límites de clasificar un material a partir de una divergencia calculada por separado". No se detalla el algoritmo, la métrica concreta ni la implementación.

## Capacidades

- Cribado y clasificación de candidatos de materiales mediante divergencia de acoplamiento de Froehlich (según la descripción del charter).
- Razonamiento de dominio restringido al ámbito de cribado de materiales.
- Ejecución dentro del runtime `axiomzero-agent` con el formato `agent.jsonc`.
- Verificación de integridad del artefacto mediante SHA-256 en `MANIFEST.json`.
- No se declara soporte de tool calling, function calling, agentes multi-paso, capacidades multilingües, visión, audio ni modo de razonamiento extendido.
- No se declara generación de texto general, código ni matemáticas fuera del dominio declarado.

## Casos de uso

- Preselección de candidatos en pipelines de descubrimiento de materiales: el agente ordena una lista de compuestos según la divergencia de acoplamiento de Froehlich, reduciendo el número de candidatos que pasan a simulación o experimento.
- Auditoría de reproducibilidad de agentes: al publicar `agent.jsonc` junto a su SHA-256 en `MANIFEST.json`, un equipo puede verificar que la definición ejecutada coincide bit a bit con la versión archivada.
- Documentación de políticas de cribado: el charter sirve como especificación legible del criterio de ranking aplicado en un motor de cribado, útil para revisión por pares o cumplimiento interno.
- Integración en el ecosistema AxiomZero: el agente está pensado para ejecutarse en el runtime `axiomzero-agent` y consumirse desde la web del proyecto o desde su Space gemelo.
- Evaluación de límites metodológicos: la propia definición advierte sobre los límites de clasificar un material a partir de una divergencia calculada aislada, lo que permite usar el charter como referencia para discutir cuándo un ranking automático es insuficiente.
- Referencia para diseño de agentes basados en charter: equipos que quieran versionar definiciones de agente en lugar de pesos pueden tomar este repositorio como ejemplo de estructura (`agent.jsonc` + `MANIFEST.json`).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no hay pesos que cargar; el consumo depende del runtime `axiomzero-agent` y del modelo subyacente, que no se especifica).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: ejecución en el runtime `axiomzero-agent`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. El artefacto no es un modelo de lenguaje con pesos comparables; no se identifican alternativas equivalentes en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo entrenado: no contiene pesos, por lo que no puede ejecutarse con herramientas estándar de inferencia (transformers, llama.cpp, vLLM).
- Dependencia total del runtime `axiomzero-agent`, cuya disponibilidad, documentación y soporte no se detallan.
- La licencia `defensive-public-commons` no está desarrollada en la información disponible; antes de cualquier uso comercial o redistribución debe revisarse el texto completo de la licencia.
- El dominio de aplicación está acotado al cribado de materiales; no hay evidencia de capacidades generales de lenguaje, código o razonamiento fuera de ese ámbito.
- La propia model card advierte de los límites de clasificar un material a partir de una divergencia calculada por separado; el ranking resultante no debe interpretarse como una validación experimental.
- No se declaran idiomas soportados, sesgos conocidos ni tasas de alucinación.
- Repositorio sin descargas ni likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Wuzbak/materials_screening_expert
- Space gemelo: https://huggingface.co/spaces/Wuzbak/axiomzero-webspace
- Sitio del proyecto: https://axiomzerospc.org
