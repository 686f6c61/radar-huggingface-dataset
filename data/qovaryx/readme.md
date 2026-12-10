# Qovaryx/README

## Resumen

Qovaryx es un archivo de investigación exploratoria publicado en Hugging Face por el usuario Qovaryx (J.E. Herizon LLC, que opera como JE Horizon). No se trata de un modelo único, sino de una colección de artefactos de investigación: modelos base inicializados aleatoriamente (50M, 350M, 1B y 3B), una familia de checkpoints de 50M denominada "Sovereign" orientada a tareas estrechas de clasificación y procesamiento de documentos, y checkpoints de investigación de visión-lenguaje derivados de Qwen3.5 (VFAi-X y VPA/Franken-B). El repositorio principal es una model card agregadora (README) que describe el ecosistema, no los pesos de un modelo concreto.

El problema que aborda el proyecto es el procesamiento local y compacto de documentos y la clasificación de contexto de mercado, con un enfoque explícito en transparencia metodológica: el autor documenta intervalos de confianza exactos (Clopper-Pearson) en lugar de presentar métricas infladas. Es relevante ahora por su postura metodológica: advierte que la precisión en clasificación no equivale a señal de trading, y separa claramente el producto comercial (un rebalanceador de ETF determinista y basado en reglas, Qovaryx 3.1.22.0) de los artefactos de IA archivados.

No se dispone de información sobre arquitectura, número de parámetros por checkpoint, longitud de contexto, licencia ni idiomas en la información proporcionada. Los modelos base de 50M, 350M, 1B y 3B se describen como inicializados aleatoriamente (n = 0 evaluaciones de tarea), por lo que requieren entrenamiento antes de realizar cualquier tarea.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | familias de 50M, 350M, 1B y 3B (según nombres de repositorio); por checkpoint concreto, no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (la model card menciona un cargador personalizado `bleeding_edge` no incluido) |

## Arquitectura y entrenamiento

No se proporciona información sobre la arquitectura interna (transformer, MoE, SSM o híbrida) de ninguno de los checkpoints. Los modelos base de las familias 50M, 350M, 1B y 3B se describen explícitamente como "random-initialized starting points" con n = 0 evaluaciones de tarea, es decir, pesos sin entrenamiento de tarea que requieren entrenamiento posterior. La familia "Sovereign" de 50M corresponde a checkpoints de investigación evaluados sobre fixtures internos pequeños (n entre 30 y 60) y una porción de 250 filas de BEIR en el caso de Q-RAG.

Los checkpoints VFAi-X y VPA/Franken-B se describen como derivados de pesos fundacionales de terceros (Qwen3.5) para visión-lenguaje. No se detallan volúmenes de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO. El autor indica que los checkpoints Q-* de 50M requieren un cargador personalizado `bleeding_edge` cuyo código fuente no se distribuye con los pesos.

## Capacidades

- Generación y clasificación de texto en tareas estrechas: los checkpoints Q-* de 50M están orientados a extracción de hojas de cálculo (Q-SheetExtract), generación de código Python (Q-Coder), triaje (Q-Triage), citación de documentos (Q-DocCite), facturación (Q-Invoice), tool calling (Q-ToolCall), reuniones (Q-Meeting), citación financiera (Q-FinCite) y seguridad de comandos (Q-CmdSafe).
- Recuperación aumentada (Q-RAG): evaluación sobre una porción de BEIR (nfcorpus + scifact).
- Clasificación de contexto de mercado: Q-Macro, Q-Pattern, Q-Regime, Q-Volatility y Q-Veto, clasificadores internos no publicados.
- Visión-lenguaje: VFAi-X y VPA/Franken-B, derivados de Qwen3.5, para investigación archivada sobre opciones.
- Soporte de tool calling: mencionado a través del checkpoint Q-ToolCall, aunque sin detalles de esquema ni formato.
- Capacidades multilingües: no disponible.
- Modo de razonamiento extendido, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Extracción de datos de hojas de cálculo: el checkpoint Q-SheetExtract-50M-Sovereign está diseñado para convertir texto de hojas de cálculo en JSON estructurado, adecuado para pipelines de ingestión documental donde el esquema es fijo y acotado.
- Triaje de tickets o documentos: Q-Triage-50M-Sovereign puede clasificar entradas en categorías predefinidas dentro de flujos de atención al cliente o gestión documental, siempre que el esquema coincida con el fixture de entrenamiento.
- Generación de fragmentos de código Python acotados: Q-Coder-50M-Sovereign está orientado a snippets cortos en Python; útil como componente de autocompletado en entornos controlados, no como generador de código en producción general.
- Recuperación de documentos: Q-RAG-50M-Sovereign puede emplearse como componente de ranking o recuperación en un pipeline RAG local, con la advertencia de que rinde por debajo de bge-small-en-v1.5 y e5-small-v2 en la misma porción de BEIR.
- Validación de comandos: Q-CmdSafe-50M-Sovereign puede usarse como filtro de seguridad para comandos en herramientas de automatización, verificando entradas contra patrones conocidos.
- Citación y trazabilidad documental: Q-DocCite y Q-FinCite están orientados a tareas de citación en documentos y contextos financieros, útiles en flujos de verificación de fuentes.
- Investigación sobre modelos compactos: las bases de 50M a 3B sirven como puntos de partida para experimentos de entrenamiento desde cero en entornos con recursos limitados.

## Benchmarks y rendimiento

Los datos publicados corresponden a fixtures internos pequeños y una porción de BEIR, con intervalos de confianza exactos de Clopper-Pearson al 95 %:

| Checkpoint | Fixture y metrica | Aciertos / n | Puntuacion | IC 95 % exacto |
|---|---|---|---|---|
| Q-RAG-50M-Sovereign | `holdout_eval.json` (exact_match) | 30 / 30 | 1.000 | [0.884, 1.000] |
| Q-RAG-50M-Sovereign | `benchmark_beir.json` (nfcorpus + scifact) | 224 / 250 | 0.896 (~167,9 ms/fila) | [0.851, 0.931] |
| Q-SheetExtract-50M-Sovereign | `release.json` (json_content) | 37 / 37 | 1.000 | [0.905, 1.000] |
| Q-Coder-50M-Sovereign | `release.json` (exact_match) | 53 / 53 | 1.000 | [0.933, 1.000] |
| Q-Triage, Q-DocCite, Q-Invoice, Q-ToolCall, Q-Meeting, Q-FinCite, Q-CmdSafe | `release.json` (metrica de tarea) | 60 / 60 cada uno | 1.000 | [0.940, 1.000] |

En la porción de BEIR, Q-RAG-50M-Sovereign queda por detrás de bge-small-en-v1.5 (accuracy_oracle = 0,932 a 37,6 ms) y e5-small-v2 (accuracy_oracle = 0,920 a 36,8 ms) en la misma porción. El autor advierte que los valores `ci_lower: 1.0` registrados en los ficheros originales son un artefacto de bootstrap con varianza cero y no deben citarse como cota inferior. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma específica; por el tamaño nominal de las familias (50M a 3B), los checkpoints de 50M serían ejecutables en CPU y GPU de gama baja, y los de 3B en GPUs de consumo con cuantización, pero no se confirman formatos ni cuantizaciones.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: probablemente los checkpoints de 50M en cualquier GPU moderna e incluso en CPU; los de 3B en GPUs de consumo con cuantización, sin datos confirmados.
- Opciones de despliegue: los checkpoints Q-* requieren un cargador personalizado `bleeding_edge` no incluido; no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: solo se reporta ~167,9 ms/fila en la porción de BEIR para Q-RAG-50M-Sovereign; el resto no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (BEIR, misma porcion) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Q-RAG-50M-Sovereign | 50M | no disponible | accuracy_oracle 0,896 (~167,9 ms/fila) | no disponible | Hugging Face, requiere cargador custom |
| bge-small-en-v1.5 | no disponible | no disponible | accuracy_oracle 0,932 (37,6 ms/fila) | no disponible | público |
| e5-small-v2 | no disponible | no disponible | accuracy_oracle 0,920 (36,8 ms/fila) | no disponible | público |

Para el resto de familias (bases de 50M a 3B, VFAi-X, VPA) no se dispone de comparativas publicadas en la información proporcionada.

## Limitaciones y advertencias

- Los modelos base de 50M, 350M, 1B y 3B están inicializados aleatoriamente y no realizan ninguna tarea sin entrenamiento previo.
- Las evaluaciones se basan en fixtures internos muy pequeños (n entre 30 y 60) y no generalizan a esquemas o documentos arbitrarios; los intervalos de confianza son amplios.
- Los valores `ci_lower: 1.0` de los ficheros originales son un artefacto estadístico y no deben citarse como cota inferior de confianza.
- La precisión en clasificación no constituye una señal de trading ni implica valor esperado positivo tras comisiones, impuestos y spreads; el propio autor lo advierte de forma explícita.
- Los clasificadores de contexto de mercado (Q-Macro, Q-Pattern, Q-Regime, Q-Volatility, Q-Veto) no están publicados.
- Los checkpoints Q-* requieren un cargador personalizado `bleeding_edge` cuyo código fuente no se distribuye, lo que limita la reproducibilidad y el despliegue.
- Licencia no disponible: no se puede confirmar el uso comercial.
- Idiomas soportados no disponibles; los fixtures parecen en inglés.
- Los checkpoints de visión-lenguaje derivan de pesos de terceros (Qwen3.5) y están archivados sin uso en producto.
- El producto comercial (Qovaryx 3.1.22.0) no ejecuta ninguno de los pesos publicados en Hugging Face.

## Enlaces

- Repositorio principal: https://huggingface.co/Qovaryx/README
- Space Pool Forge: https://huggingface.co/spaces/Qovaryx/poolforge
- Base 50M: https://huggingface.co/tjarvis91/qovaryx-50m-scratch-base
- Base 350M: https://huggingface.co/tjarvis91/qovaryx-350m-scratch-base
- Base 1B: https://huggingface.co/tjarvis91/qovaryx-1b-scratch-base
- Base 3B: https://huggingface.co/tjarvis91/qovaryx-3b-scratch-base
- Q-RAG-50M-Sovereign: https://huggingface.co/tjarvis91/Q-RAG-50M-Sovereign
- VFAi-X 3.5 9B options: https://huggingface.co/tjarvis91/vfai-x-3.5-9b-options
- VPA / Franken-B: https://huggingface.co/tjarvis91/vfaix-vpa-options-trader
- Q-Office-Suite runtime: https://huggingface.co/Qovaryx/q-office-suite-runtime
- Producto Qovaryx (Microsoft Store): https://jehorizon.com/qovaryx/
- Metodología ETF: https://jehorizon.com/qovaryx/methodology/
- Umbral de preparación para trading: https://jehorizon.com/research/trading-readiness-bar/
- Registro de autoridad: https://jehorizon.com/status/
- Notas de investigación en GitHub: https://github.com/thron-j/qovaryx-ai-research
- Resumen legible por máquina: https://jehorizon.com/llms.txt
- Pool Forge: https://jehorizon.com/poolforge/
- Discord: https://discord.gg/PtuHZDv5ju
- Soporte: support@jehorizon.com
