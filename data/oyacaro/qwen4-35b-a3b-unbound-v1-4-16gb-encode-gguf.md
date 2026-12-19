# oyacaro/Qwen4-35B-A3B-Unbound-v1.4-16GB-EnCode-GGUF

## Resumen

Qwen4-35B-A3B-Unbound-v1.4-16GB-EnCode-GGUF es una cuantización dinámica de 2 bits de un modelo MoE (Mixture of Experts) de 35.000 millones de parámetros totales, derivada de la versión sin censura Qwen4-35B-A3B-Unbound v1.4, publicada por el usuario oyacaro. El objetivo es permitir la inferencia local de un modelo de 35B en equipos Apple Silicon con 16 GB de memoria unificada, manteniendo los 256 expertos intactos y un contexto de 128K tokens.

La ficha destaca por combinar una cuantización mixta agresiva (expertos enrutados en IQ2_XS/IQ2_XXS, atención y capas GDN en Q5_K/Q6_K/Q8_0) con un drafter especulativo DFlash2 entrenado específicamente sobre los logits de esta cuantización, lo que permite alcanzar velocidades de decodificación de 25 a 37 tok/s sostenidos en un M1 Pro de 16 GB. El modelo está orientado a generación de código, razonamiento con modo thinking y uso de herramientas, con licencia Apache-2.0.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts) con capas GDN, hyper-connections y tabla Engram externa |
| Parametros totales | 35.037.607.040 (~35B) |
| Parametros activos | ~3B (según el sufijo A3B; no se detalla en la información disponible) |
| Longitud de contexto | 128K tokens |
| Tipos de cuantizacion | Dinámica mixta 2-bit: IQ2_XS/IQ2_XXS en expertos enrutados, Q5_K/Q6_K/Q8_0 en atención, GDN, expertos compartidos, hyper-connections, embeddings y output head; Engram en IQ4_NL |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer MoE de 35B parámetros totales con aproximadamente 3B activos, afinado por nokeep bajo el nombre Qwen4-35B-A3B-Unbound v1.4. Sobre esa base, oyacaro ha construido una cuantización GGUF dinámica de 2 bits (10,26 GiB en disco, 9,76 GiB en GPU) calibrada con una importance matrix propia (EnCode) sobre 300 fragmentos (153K tokens) de prosa en inglés, Python, Rust, TypeScript, Bash y trazas de tool-calling, disjunta de los conjuntos de evaluación.

La innovación principal es el layout de precisión mixta: los tensores de hyper-connection se cuantizan a Q6_K, lo que libera ~380 MiB para subir los expertos compartidos a Q6_K y la atención/GDN a Q5_K/Q6_K/Q8_0, mientras que los 40 tensores `ffn_down_exps` enrutados quedan en IQ2_XS (con L0=IQ2_S y L39=IQ3_S) y `ffn_gate`/`ffn_up` en IQ2_XXS. La tabla Engram externa (IQ4_NL, 10,73 GiB) se carga de forma perezosa desde SSD mediante `--ple --lazy-mode on`. Además, se entrena un drafter especulativo DFlash2 (`attn_mix`, Q4_0, 222,8 MiB) sobre 5,80M tokens de inglés/código/CLI contra los logits Top-64+tail exactos de esta cuantización, con ponderación D-PACE y entrenamiento acoplado de CandidateSelector. Se acompaña de un PR de atención dispersa para Metal en llama.cpp.

## Capacidades

- Generación de texto en inglés con modo thinking (razonamiento extendido).
- Generación de código (Python, Rust, TypeScript, Bash) y trazas de CLI.
- Razonamiento matemático (se reporta pico de 60,9 tok/s en tareas de matemáticas).
- Tool calling / function calling (evaluado en Tool-Eval-Bench Hard).
- Razonamiento multi-paso y uso en agentes.
- Decodificación especulativa mediante el drafter DFlash2 incluido.
- Contexto largo de hasta 128K tokens (sostenido hasta 116K sin OOM según el autor).
- Modelo "uncensored": el autor reporta 0/12 rechazos y 0 fugas de CJK en sus pruebas.
- Solo inglés: no se declara soporte multilingüe.

## Casos de uso

- Asistente de código local en Mac de 16 GB: el modelo puede generar y revisar código Python, Rust, TypeScript o Bash con contexto de hasta 128K tokens, aprovechando la cuantización 2-bit para caber en memoria unificada y el drafter DFlash2 para mantener 25-37 tok/s.
- Agente CLI con tool calling: las trazas de CLI y tool-calling forman parte del imatrix y del entrenamiento del drafter, por lo que el modelo es adecuado para agentes que ejecutan comandos y encadenan llamadas a herramientas en local.
- Razonamiento con modo thinking en portátil: para tareas de matemáticas o análisis multi-paso, el modo high-thinking alcanza 39,8 tok/s de media y picos de 60,9 tok/s en un M1 Pro de 16 GB.
- Procesamiento de documentos largos: con 128K de contexto y decodificación sostenida hasta 116K, sirve para resumir o consultar repositorios y documentos extensos sin salir del equipo.
- Evaluación e investigación de cuantizaciones: el repo incluye imatrix, drafter y hashes SHA-256, lo que facilita reproducir y comparar el impacto de la cuantización 2-bit frente a BF16 (retención del 96,1% en HumanEval según el autor).
- Despliegue en entornos con restricciones de memoria: al cargar la tabla Engram desde SSD de forma perezosa, permite servir el modelo en máquinas con 16 GB de RAM unificada donde un BF16 de 70 GB sería inviable.
- Generación de código en pipelines locales sin conectividad: al ser Apache-2.0 y ejecutarse con llama.cpp, puede integrarse en flujos de CI/CD o estaciones de trabajo aisladas.

## Benchmarks y rendimiento

Datos publicados por el autor ejecutando la cuantización en `llama-server`:

| Benchmark | 70 GB Stock BF16 | 70 GB Unbound v1.4 BF16 | 16GB-EnCode (10,26 GiB) | Retención vs Unbound BF16 |
|---|---:|---:|---:|---:|
| Wiki KLD (menor es mejor, PPL=7,798) | 0,000 | 0,000 | 0,3038 (77,5% top-1) | - |
| Code KLD (menor es mejor, PPL=2,828) | 0,000 | 0,000 | 0,3728 (86,0% top-1) | - |
| MMLU-300 (think off, seed 42) | 72,0% (216/300) | 81,3% (244/300) | 74,0% (222/300) | 91,0% (supera al Stock BF16) |
| HumanEval (164, evalplus, low) | 95,7% (157/164) | 94,5% (155/164) | 90,9% (según texto de la model card) | 96,1% |
| Tool-Eval-Bench Hard | no disponible | no disponible | 86,7% (según texto de la model card) | 94,5% |

Rendimiento en Apple M1 Pro de 16 GB: 37,0 tok/s de media, 39,8 tok/s en high-thinking, pico de 60,9 tok/s en matemáticas, prefill de 200-245 tok/s y decodificación sostenida de 25-37 tok/s hasta 116K de contexto, sin OOM.

## Requisitos de hardware

- VRAM/memoria unificada: 9,76 GiB en GPU para el GGUF principal; la tabla Engram (10,73 GiB) se carga desde SSD de forma perezosa con `--ple --lazy-mode on`.
- Equipo objetivo declarado: Apple Silicon con 16 GB (probado en M1 Pro).
- GPU recomendadas: no se especifican GPUs NVIDIA/AMD en la información disponible; el soporte destacado es Metal en Apple Silicon (con el PR de atención dispersa para llama.cpp).
- Cabe en GPU de consumo: sí, en Mac de 16 GB; no hay datos para GPUs de consumo NVIDIA.
- Opciones de despliegue: llama.cpp / llama-server, con drafter DFlash2 para decodificación especulativa; el repo indica compatibilidad con endpoints.
- Latencia y throughput: 200-245 tok/s de prefill y 25-37 tok/s de decode sostenido en M1 Pro de 16 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound v1.4 BF16 (70 GB) | ~35B (MoE) | 128K | MMLU-300 81,3%; HumanEval 94,5% | Apache-2.0 | Hugging Face (nokeepai) |
| Qwen4-35B-A3B Stock BF16 (70 GB) | ~35B (MoE) | 128K | MMLU-300 72,0%; HumanEval 95,7% | Apache-2.0 | Hugging Face (Qwen) |
| Qwen4-35B-A3B-Unbound-v1.4-16GB-EnCode GGUF (esta ficha) | ~35B (MoE, 2-bit) | 128K | MMLU-300 74,0%; HumanEval 90,9%; Tool-Eval-Bench Hard 86,7% | Apache-2.0 | Hugging Face (oyacaro) |

No se dispone de comparativas con otras cuantizaciones 2-bit de modelos equivalentes en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés: no se declara soporte para castellano ni otros idiomas; el autor reporta 0 fugas de CJK, pero no hay evaluación multilingüe.
- Cuantización 2-bit agresiva: la KLD frente a BF16 es de 0,3038 (Wiki) y 0,3728 (Code), lo que implica degradación medible respecto al modelo completo; la retención en HumanEval es del 96,1%.
- Modelo "uncensored": al eliminar mecanismos de rechazo, puede producir contenido inapropiado o no filtrar solicitudes sensibles; requiere controles adicionales en producción.
- Riesgo de alucinación: no se han publicado evaluaciones específicas de factualidad; el modo thinking puede aumentar la latencia y el consumo de tokens.
- Dependencia de hardware: el rendimiento reportado (37 tok/s) corresponde a Apple Silicon con Metal y al PR de atención dispersa; en otras plataformas el rendimiento puede variar y no está documentado.
- Carga perezosa de Engram: requiere SSD con espacio libre suficiente (10,73 GiB adicionales) y el flag `--ple --lazy-mode on`; sin él, el modelo no funciona correctamente.
- Licencia Apache-2.0: permite uso comercial, pero el modelo base y la tabla Engram provienen de terceros (nokeepai, Qwen) y deben respetarse sus condiciones.
- Fecha de creación del repo: 2026-12-15; el ecosistema de llama.cpp y los PRs asociados pueden cambiar y romper la compatibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/oyacaro/Qwen4-35B-A3B-Unbound-v1.4-16GB-EnCode-GGUF
- Modelo base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Repo GGUF upstream: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-GGUF
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- PR de atención dispersa Metal en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/34806
