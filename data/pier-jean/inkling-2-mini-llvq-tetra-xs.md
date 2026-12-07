# Pier-Jean/Inkling-2-Mini-LLVQ-Tetra-XS

## Resumen

Inkling 2 Mini LLVQ_Tetra_XS es una versión cuantizada a baja precisión del modelo Inkling 2 Mini de Thinking Machines, un transformer de tipo mixture of experts (MoE) con 26.400 millones de parámetros totales. La cuantización la firma Pier-Jean y emplea LLVQ (Leech Lattice Vector Quantization), un método de cuantización vectorial sobre la retícula de Leech que comprime los pesos a 2,38 bits por parámetro. El resultado es un archivo de 7,75 GB frente a los 18,89 GB del modelo nativo en texto, lo que reduce el peso en disco un 59 % aproximadamente.

El interés de esta ficha está en la técnica más que en el modelo base: los 3.072 expertos del MoE se almacenan como códigos de retícula de 48 bits por bloque de 24 pesos, y un único kernel CUDA decodifica y multiplica los pesos sobre la marcha sin materializarlos nunca en precisión completa. Es una de las primeras aplicaciones publicadas de cuantización vectorial sub-3 bits a un MoE de este tamaño, con un runtime propio escrito en Rust y compatible con la API de OpenAI y con Ollama.

Se trata de una preview: solo texto, sin torre de visión, sin cabecera de predicción multi-token y sin evaluación completa a través del motor de inferencia. La información disponible sobre el modelo base (arquitectura interna, datos de entrenamiento, benchmarks) es limitada, y la model card se centra en el proceso de cuantización y en las mediciones de fidelidad frente al modelo nativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture of experts (MoE), modelo base Inkling 2 Mini |
| Parametros totales | 26.070 millones (texto) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | LLVQ Tetra, cuantización vectorial sobre retícula de Leech, 2,38 bits por parámetro; tablas de entrada y salida en 4 bits con grupos de 64 |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0, sujeta además a la Model Acceptable Use Policy de Thinking Machines |
| Formato de pesos | safetensors para el modelo fuera de los expertos; tar con códigos de retícula para atención y expertos; JSON de índice (llvq-files.json) |
| Expertos | 3.072 (128 por capa, 24 capas) |
| Tamano de descarga | 7,75 GB (frente a 18,89 GB del nativo en texto) |
| Runtime | llvq-tetra v0.1.4 o superior, Rust + CUDA |
| Compatibilidad | API OpenAI, Ollama |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 26.400 millones de parámetros con 24 capas y 128 expertos por capa (3.072 en total). No se dispone de información sobre el número de parámetros activos por token, la composición del dataset de entrenamiento, el número de tokens vistos ni si hubo etapas de RLHF o DPO. La model card del modelo base no está incluida en la información proporcionada.

La innovación de esta versión es el esquema de cuantización LLVQ: en lugar de escalar por bloques (como GPTQ o AWQ), los pesos se agrupan en bloques de 24 y se codifican como un punto de la retícula de Leech, lo que ocupa 48 bits por bloque. Los códigos se obtienen mediante una búsqueda ponderada por la matriz de Hessiana sobre texto de calibración, no mediante entrenamiento. El runtime decodifica los códigos en un kernel CUDA fusionado que multiplica directamente sobre los pesos comprimidos. Las matrices de atención se decodifican una sola vez al cargar y se redondean a 16 bits, paso que no se aplicó en la medición de fidelidad reportada. No se entrenó ningún componente.

## Capacidades

- Generación de texto en inglés.
- Razonamiento y conversación multi-turno (heredados del modelo base, sin evaluación específica en esta versión).
- Tool calling y function calling, según los tags del repositorio y la compatibilidad declarada con la API de OpenAI.
- Compatibilidad con flujos de agentes a través de la interfaz OpenAI-compatible del runtime llvq.
- Inferencia local en GPU de consumo de la generación RTX 40 o superior, y en Apple Silicon vía el runtime.
- No incluye visión: la torre visual está ausente en esta preview.
- No incluye cabecera de predicción multi-token.
- No soporta otros idiomas distintos del inglés de forma declarada.

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU de consumo: con 7,75 GB de descarga y unos 7.756 MiB de VRAM tras la carga en una L4, cabe en tarjetas de 12 GB o más, lo que permite ejecutar un MoE de 26.000 millones en hardware de gama alta de consumo.
- Prototipado de agentes con tool calling: el runtime expone una API compatible con OpenAI, de modo que frameworks como LangChain o LlamaIndex pueden apuntar al endpoint local sin cambios de código.
- Evaluación de técnicas de cuantización extrema: investigadores que estudien cuantización vectorial sub-3 bits pueden reproducir el pipeline LLVQ y comparar la fidelidad (88,17 % de acuerdo top-1) frente al modelo nativo.
- Servicio de texto en entornos con restricciones de memoria: útil cuando el presupuesto de VRAM o de disco impide cargar los 18,89 GB del modelo nativo, aceptando una pérdida de fidelidad medible.
- Integración en pipelines de CI/CD para pruebas de generación de texto: el binario `llvq` se instala con un script y no requiere compilación ni toolkit CUDA, lo que simplifica su inclusión en imágenes de contenedor.
- Experimentación en Apple Silicon: el runtime reportó 29 tok/s en un M3 Max, lo que habilita pruebas de concepto en portátiles sin GPU NVIDIA.
- Investigación sobre retículas y decodificación en el kernel: el código de llvq-tetra es abierto y sirve como referencia para implementar decodificación fusionada de pesos comprimidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card indica explícitamente que el modelo no se evaluó a través del motor y que no hay GSM8K ni perplejidad para esta talla. Los únicos datos medidos son de fidelidad y velocidad:

| Metrica | LLVQ_XXS | LLVQ_XS | LLVQ_S | Nativo (texto) |
|---|---|---|---|---|
| Tamano de descarga | 7,14 GB | 7,75 GB | 8,15 GB | 18,89 GB |
| Bits por parametro | 2,19 | 2,38 | 2,50 | 5,80 |
| Acuerdo top-1 con el nativo | 86,93 % | 88,17 % | 88,66 % | 100 % |

Mediciones de velocidad de LLVQ_XS:

| Entorno | Metrica | Valor |
|---|---|---|
| NVIDIA L4 (build de desarrollo) | VRAM tras carga | 7.756 MiB |
| NVIDIA L4 (build de desarrollo) | Decodificacion | 36,0 tok/s |
| Apple M3 Max (release v0.1.4) | Descarga desde el Hub | 225 s |
| Apple M3 Max (release v0.1.4) | Decodificacion | 29 tok/s |

El acuerdo top-1 se midió el 2026-12-05 sobre WikiText-2 test, 8 ventanas de 2.048 tokens y 16.376 posiciones, en un forward de referencia en float32 fuera del motor.

## Requisitos de hardware

- VRAM estimada: unos 7.756 MiB tras la carga en una NVIDIA L4 según la medición del build de desarrollo; la model card advierte que esta talla ocupa la misma VRAM que LLVQ_S, solo reduce el tamaño de descarga.
- GPU recomendadas: NVIDIA RTX 40 o superior con driver 550 o superior. Una L4 (24 GB) es suficiente. Cualquier tarjeta con 12 GB o más de VRAM debería poder alojarlo, aunque no se han publicado mediciones en esas tarjetas.
- GPU de consumo: sí, en la generación RTX 40 en adelante; también en Apple Silicon (M3 Max medido a 29 tok/s).
- Despliegue: runtime propio `llvq` (Rust + CUDA), instalable con un script sin compilación ni toolkit CUDA. Compatible con la API de OpenAI y con Ollama. No se menciona soporte para vLLM, llama.cpp ni TGI.
- Latencia y throughput: 36,0 tok/s en L4 y 29 tok/s en M3 Max, en una única ejecución cada uno.
- CPU: no probado; la model card indica que no se ejecutó en CPU.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo base ni de alternativas comparables en la información proporcionada, por lo que la comparación se limita a características estructurales y de empaquetado.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Inkling 2 Mini LLVQ_Tetra_XS | 26,07 B (MoE) | no disponible | Apache 2.0 + AUP | safetensors + tar de códigos | 2,38 bits/param, 7,75 GB, runtime propio |
| Inkling 2 Mini (nativo, texto) | 26,07 B (MoE) | no disponible | Apache 2.0 + AUP | safetensors | 18,89 GB, referencia de fidelidad |
| LLVQ_S (misma familia) | 26,07 B (MoE) | no disponible | Apache 2.0 + AUP | safetensors + tar de códigos | 2,50 bits/param, 8,15 GB, 88,66 % top-1 |
| LLVQ_XXS (misma familia) | 26,07 B (MoE) | no disponible | Apache 2.0 + AUP | safetensors + tar de códigos | 2,19 bits/param, 7,14 GB, 86,93 % top-1 |

No se dispone de información sobre modelos comparables de otros autores en la misma categoría (MoE de unos 26.000 millones cuantizado a 2 bits).

## Limitaciones y advertencias

- Es una preview: no incluye torre de visión ni cabecera de predicción multi-token.
- Solo inglés; no se declara soporte multilingüe.
- No se ha evaluado a través del motor de inferencia: no hay GSM8K ni perplejidad, y el acuerdo top-1 se midió sin el paso de decodificación y redondeo a 16 bits de las matrices de atención que aplica el motor.
- La fidelidad es del 88,17 % de acuerdo top-1 frente al nativo, lo que implica un 11,83 % de discrepancias en la predicción del siguiente token; el impacto en tareas de razonamiento o tool calling no está medido.
- No se ejecutó en CPU.
- Ocupa la misma VRAM que LLVQ_S: la reducción es solo de descarga.
- No hubo ningún release oficial que sirviera esta talla en NVIDIA; la medición en L4 es de un build de desarrollo.
- Riesgo de alucinación y sesgos: no evaluados en esta versión; se heredan los del modelo base, sobre el que no se aporta información.
- La licencia Apache 2.0 se complementa con la Model Acceptable Use Policy de Thinking Machines, que cubre cualquier versión modificada y debe leerse antes de usar o servir los pesos.
- El runtime requiere Linux y driver 550 o superior; no hay soporte declarado para Windows.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Pier-Jean/Inkling-2-Mini-LLVQ-Tetra-XS
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Talla LLVQ_S (referencia de evaluación): https://huggingface.co/Pier-Jean/Inkling-2-Mini-LLVQ-Tetra-S
- Talla LLVQ_XXS: https://huggingface.co/Pier-Jean/Inkling-2-Mini-LLVQ-Tetra-XXS
- Codigo y runtime: https://github.com/pjmalandrino/llvq-tetra
- Paper del metodo LLVQ: https://arxiv.org/abs/2603.11021
- Paper del formato Tetra: https://arxiv.org/abs/2609.35465
- Politica de uso aceptable: https://thinkingmachines.ai/model-acceptable-use-policy/
