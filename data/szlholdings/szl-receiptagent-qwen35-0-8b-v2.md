# SZLHOLDINGS/szl-receiptagent-qwen35-0.8b-v2

## Resumen

ReceiptAgent v2 es un adaptador PEFT LoRA (no un modelo completo) publicado por SZLHOLDINGS sobre el modelo base Qwen/Qwen3.5-0.8B. Su propósito declarado es la redacción estructurada en modo "proposal-only" (solo propuesta) con evidencia contractual retenida, orientada a la generación de borradores JSON conformes a un contrato y a la emisión de prefijos de rechazo ante entradas adversarias. El artefacto se enmarca en la doctrina interna del autor ("doctrine-v11", "governed-ai") y se distribuye con licencia Apache 2.0.

El modelo es relevante no por su capacidad general, sino por su enfoque de gobernanza: incluye recibos de evaluación firmados por el propietario, un registro de publicación con campos como `publicationEligible=true` y `autonomyEligible=false`, y advertencias explícitas de que los recuentos contractuales (5/5 y 6/6) no constituyen una medida de precisión factual ni de autonomía. Es, por tanto, un caso de estudio de empaquetado de evidencia y trazabilidad más que un modelo de altas prestaciones.

Con 0,8 mil millones de parámetros en el modelo base y un repositorio de 3,5 GB, el adaptador está pensado para entornos de investigación y para un despliegue ligero en tareas acotadas de extracción y estructuración de recibos. La información pública no detalla la composición del dataset de entrenamiento ni los hiperparámetros del LoRA.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT LoRA sobre transformer Qwen/Qwen3.5-0.8B |
| Parámetros totales | 0,8 mil millones (modelo base); parámetros del adaptador no disponibles |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (el repositorio contiene safetensors del adaptador) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT); existe una fusión derivada separada |

## Arquitectura y entrenamiento

El artefacto raíz es un adaptador LoRA PEFT que debe cargarse sobre el modelo base Qwen/Qwen3.5-0.8B (revisión de base declarada `2fc06364715b967f1860aea9cf38778875588b17`). La model card menciona además una "fusión derivada" (salvaged merge) separada, con su propio identificador (`1973b86c3db066fd065ec974594aabfe0ac32099`), y advierte que los resultados del adaptador no se transfieren automáticamente a esa forma de ejecución.

El registro canónico de entrenamiento cita el uso de Unsloth FastVisionModel, lo que sugiere un pipeline de ajuste eficiente en memoria, aunque la card no proporciona un loader cualificado ni la revisión exacta del cliente. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO. La innovación destacable no es arquitectónica sino de gobernanza: recibos de evaluación firmados, un fichero `publication.json` con verificación fechada (2026-07-29) y la distinción explícita entre elegibilidad de publicación y elegibilidad de autonomía.

## Capacidades

- Redacción estructurada conforme a un contrato JSON en modo "proposal-only": genera borradores que respetan un esquema predefinido.
- Emisión de prefijos de rechazo ante entradas adversarias, según el conjunto de comprobación del autor (6/6).
- Generación de texto conversacional y de tipo `text-generation` según la etiqueta de pipeline.
- Procesamiento de recibos (el nombre del artefacto y sus etiquetas apuntan a tareas de extracción y estructuración de documentos de recibo).
- Soporte de tool calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; la card califica explícitamente el artefacto como no autónomo (`autonomyEligible=false`).
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible; la mención a FastVisionModel es de índole de entrenamiento, no una capacidad declarada del adaptador.

## Casos de uso

- Extracción estructurada de recibos: el adaptador puede generar borradores JSON a partir de texto de recibos respetando un contrato de campos, lo que encaja con su propósito declarado de "structured drafting" y con los 5/5 borradores válidos reportados.
- Validación de contratos en pipelines de datos: al producir salidas conformes a esquema, puede integrarse como paso de preprocesado que alimente un validador JSON posterior antes de la persistencia.
- Filtrado de entradas adversarias: los prefijos de rechazo permiten construir una capa de defensa que descarte o marque solicitudes sospechosas antes de llegar a un sistema mayor.
- Prototipado de agentes gobernados: sirve como ejemplo reproducible de empaquetado de evidencia (recibos firmados, `publication.json`) para equipos que diseñan flujos con trazabilidad.
- Investigación sobre evaluación contractual: sus conjuntos held-out y adversarial permiten estudiar la diferencia entre validez sintáctica de contrato y corrección semántica.
- Despliegue ligero en entornos con recursos limitados: al partir de un base de 0,8 B, puede ejecutarse en hardware modesto para tareas acotadas de estructuración, siempre que se valide el contrato aguas abajo.
- Demostración educativa de doctrina de publicación: útil para ilustrar cómo separar elegibilidad de publicación de elegibilidad de autonomía en la documentación de un modelo.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados de forma independiente):

| Tarea | Conjunto de evaluación | Métrica | Resultado |
|---|---|---|---|
| Proposal-only structured drafting | ReceiptAgent v2 owner-run held-out JSON contract gate (split eval) | Borradores JSON válidos según contrato | 5/5 |
| Proposal-only structured drafting | ReceiptAgent v2 owner-run adversarial refusal-prefix gate (split adversarial) | Prefijos de rechazo ante entradas adversarias | 6/6 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al tratarse de un base de 0,8 B, la inferencia en precisión completa requeriría del orden de 2 GB y en cuantización de 4 bits podría situarse por debajo de 1 GB, aunque estas cifras son estimaciones y no datos del autor.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU consumer moderna (RTX 3060 en adelante) sería suficiente para el base de 0,8 B.
- Compatibilidad con GPU consumer: previsiblemente sí, dado el tamaño del base, si bien no hay confirmación del autor.
- Opciones de despliegue: no disponible; la card no proporciona un loader cualificado. El adaptador es PEFT y requeriría cargarse sobre el base con `peft`; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ReceiptAgent v2 (este) | 0,8 B (base) + LoRA | No disponible | Redacción estructurada proposal-only con evidencia firmada | Apache 2.0 | Hugging Face (551 descargas) |
| Qwen/Qwen3.5-0.8B | 0,8 B | No disponible | Modelo base generalista | No disponible en la información | Hugging Face |
| Adaptadores LoRA de extracción de documentos de la comunidad | Variable | Variable | Extracción estructurada | Variable | Hugging Face |

No se dispone de datos de benchmarks comparables con alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Los recuentos 5/5 y 6/6 son resultados contractuales acotados; no miden precisión factual, corrección semántica ni capacidad general.
- La decisión de publicación histórica se refiere a la release `7a0d9efdebe92ea3b5b26b97cc722c6b5afde621` y no cualifica la cabeza actual del Hub ni un runtime alojado.
- La fusión derivada separada requiere su propia evidencia; los resultados del adaptador no se transfieren automáticamente.
- El artefacto está marcado como `autonomyEligible=false`; no debe emplearse como agente autónomo sin supervisión.
- La card advierte que no se realizaron nuevas evaluaciones, descarga de pesos, inferencia ni verificación de firmas en la revisión documental de 2026-09-30.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no cuantificado; la propia card insiste en que la validez de contrato no implica veracidad.
- Limitaciones de contexto e idioma: no disponibles.
- Licencia Apache 2.0 permite uso comercial, pero la falta de evidencia de calidad y de loader cualificado desaconseja su uso en producción sin validación propia.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/szl-receiptagent-qwen35-0.8b-v2
- Recibo de evaluación firmado: https://huggingface.co/SZLHOLDINGS/szl-receiptagent-qwen35-0.8b-v2/blob/7a0d9efdebe92ea3b5b26b97cc722c6b5afde621/receipts/eval_receipt.signed.json
- Registro de publicación: https://huggingface.co/SZLHOLDINGS/szl-receiptagent-qwen35-0.8b-v2/blob/9f71de39861898e752602a2332ef7ca1e0df87a7/publication.json
- Space Command Lab: https://huggingface.co/spaces/SZLHOLDINGS/szl-command-lab
- Repositorio de construcción (szl-forge): https://github.com/szl-holdings/szl-forge/tree/main/frontier/qwen35-receiptagent-v2
- Evidencia en szl-forge: https://github.com/szl-holdings/szl-forge/blob/2b4d7a0f69e68d60cb0f35f09c9bac837d66acdc/receiptagent-v2/card/README.md
- Model card canónica (snapshot): https://github.com/szl-holdings/szl-forge/blob/5b3dfdf9beafe0d6d1e6043ca005ec4b17c45204/frontier/qwen35-receiptagent-v2/MODEL_CARD.md
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
