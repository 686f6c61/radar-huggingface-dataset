# SZLHOLDINGS/szl-kernels

## Resumen

`SZLHOLDINGS/szl-kernels` no es un modelo de lenguaje: es un repositorio de tipo "kernel/code card" publicado por SZLHOLDINGS bajo el paraguas de su sistema de gobernanza `szl-card/v1`. La propia model card declara explícitamente que el repositorio no contiene pesos ("Weights: none", "This repo has no weights. Nothing to load"), y lo clasifica como una tarjeta de procedencia y gobernanza para un conjunto de kernels, no como un transformer entrenado. El pipeline declarado en el Hub es `text-generation`, pero la librería indicada es `kernels` y el tag `not-a-transformers-config` confirma que no es una configuración de transformers al uso.

Su relevancia no es de capacidad de modelado, sino de infraestructura de trazabilidad: propone un esquema de "evidence lattice" (LICENSE, BASE, TRAIN, EVAL, SIGNED, HELD-OUT, STD BENCH, GITHUB) con estados PRESENT, UNKNOWN, GAP o NOT_RUN, y una cadena de recibos (`UnifiedReceiptChain` con SHA3-256, agnóstica a la operación y transversal a kernels). El repositorio incluye un `RESURRECTION_RECEIPT.json` sin firmar y referencias a un commit anclado del repositorio GitHub `szl-holdings/szl-govsign`.

El tamaño del repositorio es de 0,0 GB, lo que es coherente con la ausencia de pesos. La licencia declarada es Apache 2.0 y el idioma no está especificado. Cualquier evaluación de capacidades (razonamiento, código, matemáticas, visión) es imposible con la información disponible, y la propia tarjeta marca todos los benchmarks estándar como NOT RUN.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo neuronal; repositorio de kernels/gobernanza) |
| Parametros totales | no disponible (sin pesos; "Weights: none") |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (no hay pesos que cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (no contiene pesos; solo artefactos JSON/SVG/GIF y recibos) |

## Arquitectura y entrenamiento

No hay arquitectura de red neuronal que describir. El repositorio se organiza en torno a un sistema de tarjetas denominado `szl-card/v1` (estilo visual "holo-v2", fechado 2026-11-26) que documenta el estado de evidencia de un conjunto de kernels. Los componentes técnicos declarados son: un `UnifiedReceiptChain` basado en SHA3-256, agnóstico a la operación y transversal a kernels; un bloque de gobernanza `szl-governance` con veredicto ADVISORY y una "Conjecture 1 (open)" sobre unicidad no demostrada; y un "evidence lattice" que clasifica cada tipo de evidencia en PRESENT, UNKNOWN, GAP o NOT_RUN.

No se ha publicado información sobre datos de entrenamiento, número de tokens, composición del dataset, RLHF, DPO ni ninguna innovación de modelado (atención lineal, decodificación especulativa, etc.). La sección de entrenamiento del lattice figura como TRAIN: UNKNOWN y EVAL: UNKNOWN, y la firma criptográfica como SIGNED: GAP. Los benchmarks estándar (MMLU-Pro, GPQA-Diamond, GSM8K, MATH-500, IFEval, BBH, ARC-C, TruthfulQA, SimpleQA, AbstentionBench) están todos marcados como NOT RUN, y la tarjeta indica que se planifican como "baseline item Y1" en un plan de entrenamiento pendiente de aprobación.

## Capacidades

- No se declara ninguna capacidad de generación de texto, razonamiento, código, matemáticas o visión.
- No hay soporte documentado de tool calling ni function calling.
- No hay soporte documentado de agentes ni razonamiento multi-paso.
- No hay capacidades multilingües declaradas.
- No hay modo "thinking", visión ni audio.
- La única "capacidad" funcional descrita es la de gobernanza y procedencia: registro de evidencia, cadena de recibos SHA3-256 y verificación de commits anclados (PINNED_COMMIT) entre `szl-govsign` y `szl-kernels`.
- El campo `honest_blocked` de la gobernanza declara la política "a failed check stays failed — never faked green", es decir, un check fallido permanece fallido y no se maquilla como superado.

## Casos de uso

- Auditoría de procedencia de kernels: el repositorio puede usarse como plantilla para registrar qué evidencia existe (licencia, base, evaluación, firma) de un conjunto de kernels de cómputo, con estados explícitos y sin ambigüedad.
- Verificación de integridad en pipelines de CI: la cadena `UnifiedReceiptChain` con SHA3-256 permite anclar el hash de artefactos y detectar modificaciones no registradas entre revisiones.
- Trazabilidad de commits en proyectos de gobernanza: el esquema de PINNED_COMMIT entre `szl-govsign` y `szl-kernels` sirve para documentar qué revisión exacta de código respalda una tarjeta publicada.
- Plantilla de "evidence lattice" para equipos de ML: el formato de columnas (LICENSE, BASE, TRAIN, EVAL, SIGNED, HELD-OUT, STD BENCH, GITHUB) puede reutilizarse para tarjetas de modelos reales que quieran declarar honestamente qué evidencia falta.
- Documentación de estado de benchmarks: la tabla con estados NOT RUN y la nota sobre intervalos de confianza Wilson para muestras pequeñas (n=5, n=6) es un ejemplo de reporte que evita sobreinterpretar resultados.
- Registro de nombres alternativos: el campo `quechua_name` ("Rumi kernels", estado proposed en el registro Chakana) documenta un esquema de nombres secundarios sin alterar el repo id del Hub.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La propia tarjeta marca todos los benchmarks estándar como NOT RUN:

| Benchmark / suite | Resultado | IC 95% (Wilson) | Procedencia del recibo |
|---|---|---|---|
| MMLU-Pro | NOT RUN | n/a | none |
| GPQA-Diamond | NOT RUN | n/a | none |
| GSM8K | NOT RUN | n/a | none |
| MATH-500 | NOT RUN | n/a | none |
| IFEval | NOT RUN | n/a | none |
| BBH | NOT RUN | n/a | none |
| ARC-C | NOT RUN | n/a | none |
| TruthfulQA | NOT RUN | n/a | none |
| SimpleQA | NOT RUN | n/a | none |
| AbstentionBench | NOT RUN | n/a | none |

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el repositorio no contiene pesos ("Weights: none", "This repo has no weights. Nothing to load").
- GPU recomendadas: no aplica.
- Compatibilidad con GPU de consumo: no aplica.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no aplica; la librería declarada es `kernels`, no un runtime de inferencia.
- Latencia y throughput: no disponibles.
- Espacio en disco: el repositorio ocupa 0,0 GB según el Hub.

## Comparativa con modelos similares

No disponible. No se conocen modelos comparables en la información proporcionada, y el propio repositorio se describe como "kernel/code card" sin pesos, por lo que no es comparable con modelos de lenguaje en parámetros, contexto ni rendimiento. La única referencia comparativa interna es la afirmación "Kernel/code cards: only kernel card with a verified szl-holdings commit pin", que no constituye una comparativa de capacidades.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona, no escribe código y no puede usarse para inferencia de ningún tipo.
- La sección de pesos está vacía; cualquier intento de cargarlo con transformers, vLLM o llama.cpp fallará.
- El pipeline del Hub figura como `text-generation`, lo que puede inducir a error a herramientas que lo descubran por pipeline; el tag `not-a-transformers-config` lo desmiente.
- El estado de evidencia es mayoritariamente incompleto: TRAIN: UNKNOWN, EVAL: UNKNOWN, SIGNED: GAP, HELD-OUT: UNKNOWN, STD BENCH: NOT_RUN.
- El recibo `RESURRECTION_RECEIPT.json` está sin firmar (SIGNED: GAP), por lo que su autenticidad no está criptográficamente verificada.
- El veredicto de gobernanza es ADVISORY y la "Conjecture 1" sobre unicidad está abierta y no demostrada; no debe tratarse como garantía formal.
- Las lecturas de energía son suministradas por el llamador ("Caller-supplied readings; None when not supplied") y las afirmaciones MEASURED requieren evidencia de medidor revisada; no hay medidor verificado en este repositorio.
- La licencia Apache 2.0 se aplica a los artefactos del repositorio, pero al no haber pesos ni código de modelo, el uso comercial relevante sería el de los propios ficheros de gobernanza y plantillas.
- El nombre quechua "Rumi kernels" es solo de visualización y está en estado proposed en el registro Chakana; el nombre real del modelo es el repo id.
- La fecha de creación (2026-11-26) y la referencia a un commit `d65310efa418` deben tratarse como metadatos del Hub, no como validación de contenido.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SZLHOLDINGS/szl-kernels
- Árbol del repositorio en la revisión citada: https://huggingface.co/SZLHOLDINGS/szl-kernels/tree/d65310efa418342399afebfc003b8d7a4aaa47e3
- Recibo sin firmar: https://huggingface.co/SZLHOLDINGS/szl-kernels/blob/d65310efa418342399afebfc003b8d7a4aaa47e3/RESURRECTION_RECEIPT.json
- DOI declarado en los tags: 10.5281/zenodo.19944926
- Repositorio GitHub de origen (referenciado en la tarjeta): `szl-holdings/szl-govsign`, commit anclado `7bff004d1234`
- Space propuesto (referenciado de forma truncada en la tarjeta): `SZLHOLDINGS/szl-model-infe`
