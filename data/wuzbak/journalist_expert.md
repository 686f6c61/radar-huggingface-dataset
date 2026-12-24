# Wuzbak/journalist_expert

## Resumen
`Wuzbak/journalist_expert` es un repositorio publicado por el usuario Wuzbak en Hugging Face que no contiene pesos entrenados, sino la definición declarativa de un agente denominado PsiCat, orientado a superficies de investigación periodística dentro del ecosistema AxiomZero (espacio de trabajo AXIOM Journalist, PsiCat Publications, registro de fuentes fiables, registro de contradicciones, guía de derechos y mesas de cómic y publicación).

El artefacto principal es `agent.jsonc`, copiado literalmente de la fuente que ejecuta el agente, acompañado de un `MANIFEST.json` con su SHA-256 para verificar que la copia publicada coincide con la que se ejecutó. La librería declarada es `axiomzero-agent`, un runtime propio del autor, y la licencia es `defensive-public-commons` (etiquetada como `other`).

Es relevante únicamente como registro versionado de una constitución de agente: el propio autor indica que el repositorio no ejecuta nada y que la ejecución depende del webspace `axiomzerospc.org` o de su gemelo en Hugging Face Spaces. No hay información sobre arquitectura de red neuronal, tamaño de parámetros ni ventana de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (no es un modelo de pesos: es una definición de agente en JSONC) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | defensive-public-commons (etiquetada como `other`) |
| Formato de pesos | No disponible (`agent.jsonc` y `MANIFEST.json`; sin safetensors ni GGUF) |

## Arquitectura y entrenamiento
No hay arquitectura de red neuronal ni proceso de entrenamiento documentado. El repositorio contiene una definición de agente escrita en JSONC que describe su rol como experto de dominio PsiCat para las superficies de investigación del ecosistema AxiomZero. Según la model card, el mecanismo de razonamiento del agente es un "braid" de cinco hebras con autoridad deliberadamente desigual: la hebra que fundamenta no puede bloquear y la hebra que bloquea no puede fundamentar; los acuerdos entre hebras se cuentan pero no se acreditan como evidencia, y la ausencia de una hebra rebaja el techo de confianza en lugar de interpretarse como consenso.

El autor no publica datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO, porque el artefacto no es un checkpoint. Tampoco se documenta decodificación especulativa, atención lineal ni otras innovaciones de inferencia. La única garantía técnica declarada es la integridad del texto mediante el hash SHA-256 en `MANIFEST.json`.

## Capacidades
- Definición declarativa de un agente de dominio periodístico (PsiCat) orientado a tareas de investigación.
- Cobertura declarada de superficies: AXIOM Journalist, PsiCat Publications, registro de fuentes fiables, registro de contradicciones, guía de derechos y mesas de cómic y publicación.
- Mecanismo de evaluación de afirmaciones mediante cinco hebras con autoridad asimétrica.
- Producción de "recibos" (receipt-gated claims): cada afirmación emitida en el entorno de ejecución queda condicionada a una prueba.
- No se documenta soporte de tool calling, function calling, razonamiento multi-paso autónomo, capacidades multilingües, visión, audio ni modo de pensamiento.
- El repositorio no ejecuta el agente; no hay inferencia local posible a partir de estos archivos.

## Casos de uso
- Versionado de constituciones de agente: el repositorio sirve para fijar y auditar la definición exacta del agente mediante el hash SHA-256, de modo que cambios de comportamiento puedan rastrearse a cambios de texto.
- Archivo independiente de la disponibilidad del servicio: si `axiomzerospc.org` deja de estar operativo, la definición del agente sigue siendo recuperable desde Hugging Face.
- Verificación de integridad en auditorías: un tercero puede recalcular el SHA-256 de `agent.jsonc` y compararlo con `MANIFEST.json` para comprobar que la copia publicada es la que se ejecutó.
- Revisión de políticas editoriales: el texto del agente puede inspeccionarse para evaluar cómo trata fuentes, contradicciones y derechos antes de desplegarlo.
- Referencia para investigación sobre trazabilidad de afirmaciones: el esquema de cinco hebras con autoridad asimétrica y afirmaciones condicionadas a recibo es un objeto de estudio documentado en texto plano.
- Replicación en el gemelo de Spaces: el agente puede ejecutarse a través de `https://huggingface.co/spaces/Wuzbak/axiomzero-webspace`, que actúa como entorno alternativo al webspace principal.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM para inferencia: no disponible; el repositorio no contiene pesos y no ejecuta inferencia.
- GPU recomendadas: no disponible; no se requiere GPU para leer o verificar los archivos publicados.
- Ejecución en GPU de consumo: no aplica al repositorio; la ejecución del agente depende del webspace `axiomzerospc.org` o del Space gemelo, cuyos requisitos no se documentan.
- Opciones de despliegue: no se declara compatibilidad con vLLM, llama.cpp, Ollama ni TGI; la librería indicada es `axiomzero-agent`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (definiciones de agente en texto plano con licencia `defensive-public-commons` y runtime `axiomzero-agent`).

## Limitaciones y advertencias
- El repositorio es un registro, no un servicio: no ejecuta el agente y no produce salidas por sí mismo.
- Sin pesos ni arquitectura publicada, no es posible evaluar calidad, sesgos o alucinación del comportamiento del agente a partir de este repositorio.
- La ejecución real depende de infraestructura externa (webspace o Space gemelo); si esa infraestructura cambia, el comportamiento puede diferir del texto versionado.
- La licencia `defensive-public-commons` está etiquetada como `other` y no se detallan en la información disponible los términos de uso comercial, redistribución o modificación.
- No se declaran idiomas soportados; la model card está en inglés y no hay información sobre cobertura multilingüe.
- Las afirmaciones del agente en su entorno de ejecución están condicionadas a recibo; fuera de ese entorno no hay garantía de trazabilidad.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin señales de adopción ni validación externa.

## Enlaces
- Hugging Face: https://huggingface.co/Wuzbak/journalist_expert
- Webspace del proyecto: https://axiomzerospc.org
- Gemelo en Spaces: https://huggingface.co/spaces/Wuzbak/axiomzero-webspace
- Registro duradero (dataset): https://huggingface.co/datasets/Wuzbak/axiomzero-ledger
