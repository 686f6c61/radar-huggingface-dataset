# Xylolabs/Qwen3-4B-Mobilint-ARIES

## Resumen

Qwen3-4B-Mobilint-ARIES es un paquete cuantizado en formato `.mxqpack` del modelo Qwen/Qwen3-4B, empaquetado por Xylolabs Inc. (Jiyong Youn) para ejecutarse sobre la NPU Mobilint ARIES (MLA100). No es un modelo entrenado desde cero: se trata de una conversión del checkpoint oficial de Qwen3-4B (commit `1cfa9a7208`) compilada con `aries-open-compiler` y destinada al runtime `aries-open-runtime`, de modo que el modelo pueda correr íntegramente en hardware NPU en lugar de GPU.

El bundle contiene un único fichero `qwen3_4b_w8a8_4core.mxqpack` de 4,85 GB con cuantización W8A8, que ocupa 3.874 MiB de DRAM en la NPU. Según las mediciones del autor sobre una tarjeta MLA100 PCIe 4.0 x8, el modelo mantiene una fidelidad alta frente a BF16 (KL 0,0341, top-1 del 89,50 % en 2.048 tokens de WikiText-2) y alcanza 11,72 tok/s en generación con 23,29 W de consumo, lo que equivale a 1,987 J/tok.

Su relevancia es acotada pero específica: es una de las pocas conversiones publicadas de un modelo Qwen3 de 4B para aceleradores NPU no-GPU, con métricas de calidad, latencia y consumo publicadas de forma reproducible. Resulta útil para quien despliegue inferencia en hardware MLA100 o quiera evaluar el ecosistema ARIES; no es un modelo de propósito general para GPU convencional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen/Qwen3-4B); no disponible el detalle de capas y dimensiones en la informacion proporcionada |
| Parametros totales | No disponible de forma explicita; el modelo base es Qwen3-4B (aproximadamente 4.000 millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | W8A8 (pesos y activaciones de 8 bits), empaquetado en `.mxqpack` |
| Idiomas soportados | Ingles (en), coreano (ko) y multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | `.mxqpack` (bundle propietario del runtime ARIES); no se distribuyen safetensors ni GGUF |
| Tamano del bundle | 4,85 GB en disco; 3.874 MiB de DRAM en NPU |
| Modelo base | Qwen/Qwen3-4B (commit `1cfa9a7208`) |
| Relacion con el base | Cuantizado |
| Libreria | `mobilint` |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen/Qwen3-4B, un transformer denso de la familia Qwen3. La model card de este paquete no documenta detalles de arquitectura, número de tokens de entrenamiento, composición del dataset ni si el modelo base empleó RLHF o DPO; toda esa información corresponde al modelo original de Qwen y no se reproduce aquí.

La innovación técnica de este paquete no está en el entrenamiento, sino en la cadena de compilación y cuantización: el checkpoint BF16 se convierte a W8A8 y se compila con `aries-open-compiler` (commit `277c94f`) para el runtime `aries-open-runtime` (commit `3713242`) sobre el driver `aries-open-driver` (commit `a1bfa28`). El bundle resultante contiene kernels precompilados para la NPU MLA100 y se ejecuta sobre el dispositivo `/dev/aries0`. La cuantización W8A8 se midió frente a BF16 en 2.048 tokens de WikiText-2, obteniendo una divergencia KL de 0,0341 y una coincidencia top-1 del 89,50 %, además de 8/8 aciertos en una prueba de preguntas y respuestas.

## Capacidades

- Generación de texto en inglés, coreano y multilingüe, heredada de Qwen3-4B.
- Razonamiento y matemáticas: capacidades propias del modelo base Qwen3; no se publican evaluaciones específicas en este paquete.
- Generación de código: capacidad heredada del modelo base; no hay benchmarks de código en la información disponible.
- Modo de razonamiento con etiquetas think: el modelo base Qwen3 lo soporta; la model card de este paquete no lo menciona explícitamente.
- Ejecución en modo chat mediante la opción `--chat` de `aries-rt pack-llm`.
- Inferencia íntegra en NPU MLA100 con decodificación greedy (`tg128`).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni multimodalidad en la información proporcionada.

## Casos de uso

- Despliegue en hardware NPU MLA100: el caso principal. El bundle está compilado para la NPU ARIES y se ejecuta con `aries-rt` sobre `/dev/aries0`, sin necesidad de GPU. Es adecuado cuando el objetivo es inferencia de bajo consumo (23,29 W medidos) en lugar de máximo throughput.
- Evaluación comparativa de cuantización: el paquete publica métricas de fidelidad frente a BF16 (KL 0,0341, top-1 89,50 %) y de eficiencia energética (1,987 J/tok), lo que permite comparar la cuantización W8A8 con otras alternativas sobre el mismo modelo base.
- Asistente conversacional en inglés y coreano: el modelo base Qwen3-4B cubre ambos idiomas y el pipeline es text-generation; con `--chat` y un prompt de sistema se puede montar un asistente multi-turno local.
- Pruebas de integración del stack ARIES: los commits fijados de compilador, runtime y driver permiten reproducir exactamente el entorno de ejecución, útil para validar versiones del driver o del runtime.
- Generación de texto en entornos con restricción térmica o de potencia: con 23,29 W y 1,987 J/tok medidos, encaja en equipos donde una GPU dedicada no es viable por consumo o espacio.
- Prototipado de aplicaciones de texto en coreano: al ser uno de los pocos bundles NPU con coreano declarado, sirve para validar pipelines de texto en ese idioma sobre MLA100.
- Benchmarking de NPU frente a GPU: el repositorio `npu-benchmarks` del autor recoge datos comparativos entre NPU, lo que permite usar este bundle como punto de referencia en estudios de rendimiento.

## Benchmarks y rendimiento

Las únicas métricas publicadas son las del autor, medidas sobre una tarjeta MLA100 PCIe 4.0 x8 con firmware 1.2.8, CPU AMD Ryzen 5 9600X, placa AMD B850, 64 GB DDR5-5200, Ubuntu 26.04.1 LTS, grupo local de 4 núcleos y decodificación greedy `tg128`.

| Metrica | Valor |
|---|---|
| Precision | W8A8 |
| Tamano del fichero | 4,85 GB |
| DRAM en NPU | 3.874 MiB |
| Divergencia KL frente a BF16 | 0,0341 |
| Coincidencia top-1 | 89,50 % |
| Prueba QA | 8/8 |
| Prefill `pp51` | 3.724 ms |
| Generacion `tg128` | 11,72 tok/s |
| Ocupacion NPU | 89,6 % |
| Consumo | 23,29 W |
| Energia por token | 1,987 J/tok |
| SHA-256 (prefijo) | `c2abeb9930f9` |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las métricas de calidad se limitan a la evaluación de cuantización sobre 2.048 tokens de WikiText-2 y a una prueba de QA de 8 preguntas.

## Requisitos de hardware

- Hardware objetivo: NPU Mobilint MLA100 en ranura PCIe 4.0 x8, con firmware 1.2.8 y dispositivo `/dev/aries0`.
- DRAM en NPU: 3.874 MiB para el bundle W8A8 de 4 núcleos.
- Almacenamiento: 4,85 GB para el fichero `.mxqpack`.
- GPU: no aplica; el bundle está compilado para NPU y no se distribuyen pesos en safetensors ni GGUF para ejecución en GPU.
- Consumer GPU: no disponible; no hay formato alternativo para tarjetas gráficas de consumo.
- Entorno de ejecución: `aries-open-driver`, `aries-open-runtime` (commit >= 3713242) y `aries-open-compiler` (commit 277c94f); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Host de referencia del autor: AMD Ryzen 5 9600X (6C/12T), AMD B850, 64 GB DDR5-5200, Ubuntu 26.04.1 LTS, grupo local de 4 núcleos.
- Latencia y throughput medidos: 3.724 ms de prefill (`pp51`) y 11,72 tok/s en generación (`tg128`), con 89,6 % de ocupación de NPU.
- Consumo medido: 23,29 W y 1,987 J/tok.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Qwen3-4B-Mobilint-ARIES | Aprox. 4.000 millones (base Qwen3-4B) | No disponible | W8A8 en `.mxqpack` | Apache 2.0 | NPU Mobilint MLA100 |
| Qwen/Qwen3-4B (original) | Aprox. 4.000 millones | No disponible en esta ficha | BF16 en safetensors | Apache 2.0 | GPU o CPU |
| Otras conversiones cuantizadas de Qwen3-4B (GGUF, AWQ, GPTQ) | Aprox. 4.000 millones | No disponible | GGUF, AWQ, GPTQ | Apache 2.0 | GPU o CPU |

La comparativa relevante es con el modelo base Qwen/Qwen3-4B: el bundle ARIES conserva la licencia Apache 2.0 y el pipeline de text-generation, pero restringe la ejecución a la NPU MLA100 y sustituye los pesos BF16 por un único artefacto W8A8 compilado. Frente a conversiones GGUF o AWQ del mismo modelo base, la diferencia principal es el hardware: aquellas apuntan a GPU o CPU, mientras que esta apunta a NPU. No se dispone de datos de benchmarks comparativos entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Hardware propietario: el bundle solo se ejecuta en NPU Mobilint MLA100 con el driver y el runtime ARIES; no hay pesos en safetensors ni GGUF para GPU o CPU.
- Fidelidad de la cuantización: la evaluación frente a BF16 se limita a 2.048 tokens de WikiText-2 (KL 0,0341, top-1 89,50 %) y a una prueba de QA de 8 preguntas; no hay evaluación en tareas complejas de razonamiento o código.
- Sin benchmarks estándar: no se publican resultados de MMLU, HumanEval, GSM8K ni similares.
- Idiomas: la model card declara inglés, coreano y multilingüe, pero no se aportan evaluaciones por idioma; el comportamiento en castellano no está verificado.
- Riesgo de alucinación: no se documenta ninguna mitigación específica más allá de las del modelo base Qwen3-4B.
- Sesgos: no se documentan sesgos conocidos en la información proporcionada.
- Contexto: la longitud de contexto no se indica en la model card de este paquete; debe consultarse la del modelo base Qwen/Qwen3-4B.
- Licencia: Apache 2.0, heredada del modelo base; el uso comercial está permitido siempre que se respeten las condiciones de la licencia y el fichero NOTICE del autor.
- Marcas: Mobilint y ARIES son marcas de Mobilint, Inc.; el proyecto es independiente y no está afiliado ni respaldado por Mobilint.
- Reproducibilidad: el bundle depende de commits concretos de compilador, runtime y driver, y de la versión de firmware 1.2.8; cambios de versión pueden invalidar la ejecución.
- Rendimiento modesto: 11,72 tok/s en generación con 4 núcleos es bajo para aplicaciones interactivas de alta demanda.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Mobilint-ARIES
- Modelo base Qwen/Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B/tree/1cfa9a7208912126459214e8b04321603b3df60c
- Runtime ARIES: https://github.com/XylolabsInc/aries-open-runtime
- Compilador ARIES: https://github.com/XylolabsInc/aries-open-compiler
- Datos comparativos entre NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de referencia del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: `BENCHMARKS.md` dentro del repositorio del modelo en Hugging Face
- Aviso legal: `NOTICE` dentro del repositorio del modelo en Hugging Face
