# omko-ai/Nemotron-Labs-Cascade-3-30B-A3B-AppleSilicon-48GB-MLX

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B es un modelo de chat de tipo MoE (mixture-of-experts) híbrido con capas Mamba-2, atención y mezcla de expertos, desarrollado por NVIDIA y orientado a codificación agéntica y uso de herramientas. Esta ficha cubre la build cuantizada en MLX publicada por omko-ai para ejecutarse en Macs con Apple silicon y 48 GB de memoria unificada mediante el runtime oMLX.

La build ocupa 27,9 GB en disco, mantiene pesos en memoria durante la inferencia y conserva el contexto nativo de 262.144 tokens, sin soporte de MTP ni de visión. En una Mac mini con Apple M5 Pro (48 GB) genera 46 tokens por segundo en oMLX, según datos del autor.

Es relevante ahora porque demuestra que un modelo MoE híbrido de 30B totales con contexto de 256K puede ejecutarse íntegramente en un equipo de consumo Apple silicon, algo que antes requería GPU de centro de datos. La build reporta una deriva mínima respecto al BF16 original (KLD medio de 0,006 y 97,6 % de coincidencia en el token siguiente sobre 316.291 tokens evaluados).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba-2 / MoE / attention (nemotron_h) |
| Parametros totales | 30B (indicado en el nombre del modelo) |
| Parametros activos | 3B (indicado en el nombre del modelo, MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | 8-bit (MLX); build GGUF del mismo autor: 9,7 a 19,2 GB |
| Idiomas soportados | no disponible |
| Licencia | Omko Open Model License (OOML) v1.0; modelo base: OpenMDW 1.1 |
| Formato de pesos | MLX safetensors (27,9 GB en disco) |

## Arquitectura y entrenamiento

El modelo base NVIDIA Nemotron-Labs-Cascade-3-30B-A3B es un MoE híbrido que combina capas Mamba-2, capas de atención y mezcla de expertos. El tipo de modelo declarado en los tags es `nemotron_h`, con soporte de código personalizado (`custom_code`). El autor no publica en la model card datos sobre número de tokens de entrenamiento, composición del dataset ni métodos de alineación (RLHF/DPO).

Respecto a la cuantización, la build de omko-ai se generó bajo la receta "Omko Fit v1" y utiliza 8-bit en MLX. El autor documento la fidelidad frente al BF16 original mediante KLD medio (0,006) y coincidencia del token más probable (97,6 %), evaluados sobre 316.291 tokens generados a partir de 200 prompts de datasets públicos de chat, código, uso de herramientas, matemáticas y multilingüe. Los tests se realizaron en GPU a partir de copias BF16 exactas de los pesos. No se describe el uso de decodificación especulativa ni de MTP, y la build indica explícitamente "no MTP".

## Capacidades

- Generación de texto conversacional de un solo turno o multi-turno.
- Uso de herramientas y function calling, con el modelo base orientado a agentic coding.
- Razonamiento agéntico multi-paso y encadenado.
- Generación y edición de código para escenarios de desarrollo asistido.
- Resolución de problemas matemáticos básicos y de razonamiento (datasets de evaluación incluyen matemáticas).
- Capacidades multilingües: la evaluación de cuantización incluye prompts multilingües, pero la model card no detalla la lista de idiomas soportados.
- Contexto largo de hasta 262.144 tokens.
- Solo entrada de texto: sin visión ni audio ("Input: Text only", "no vision").

## Casos de uso

- Autocompletado y edición de código en local: el modelo está orientado a codificación y puede integrarse detrás de un servidor compatible con OpenAI en `http://localhost:8000/v1` para usar en IDE o scripts de desarrollo sin salir del Mac.
- Agentes de uso de herramientas: el soporte de function calling y el contexto de 262.144 tokens permiten gestionar interacciones agénticas prolongadas con memoria de estado y llamadas a APIs locales.
- Atención al cliente en local: un servidor oMLX local puede responder conversaciones multi-turno en entornos donde los datos no deben salir del equipo, con un throughput de 46 tok/s en M5 Pro.
- Análisis de documentos largos: con 262.144 tokens de contexto, el modelo puede procesar expedientes, código fuente completo o informes extensos en una sola pasada.
- Razonamiento matemático y resolución de problemas: la model card cita datasets de matemáticas en evaluación, y el modelo puede aplicarse a la resolución paso a paso de problemas numéricos.
- Procesamiento multilingüe: los datos de evaluación incluyen prompts multilingües, por lo que la build es adecuada para tareas de generación de texto en varios idiomas (lista exacta no disponible).
- Prototipado y desarrollo en Mac sin GPU dedicada: al caber en 48 GB de memoria unificada, es una opción para pruebas de agentes y pipelines antes de escalar a GPUs de centro de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (no hay MMLU, HumanEval, GSM8K ni similares). Los únicos datos de rendimiento son métricas de fidelidad de cuantización y throughput.

| Metrica | Valor | Contexto |
|---|---|---|
| Tamano en disco | 27,92 GB | Build MLX 48GB |
| Mean KLD | 0,006 | vs. BF16 original, 316.291 tokens |
| Coincidencia top token | 97,6 % | vs. BF16 original |
| Throughput | 46 tok/s | Mac mini M5 Pro (48 GB), oMLX |

## Requisitos de hardware

- Memoria unificada: 48 GB en Apple silicon; los 27,9 GB de pesos permanecen en memoria.
- GPU recomendadas: Mac con Apple silicon de 48 GB o más (probado en Mac mini con M5 Pro). No es compatible con GPU NVIDIA ni AMD dado el formato MLX.
- Consumer GPU: sí, en Apple silicon de gama alta (M5 Pro con 48 GB en adelante). No cabe en GPU consumer NVIDIA con 24 GB en esta build.
- Despliegue: oMLX 0.8.7 o superior, macOS 15 o superior; el servidor expone API compatible con OpenAI en `http://localhost:8000/v1` y puede lanzarse con `omlx-cli serve --port 8000`.
- Alternativa GGUF del mismo autor para llama.cpp en cualquier GPU o CPU, con tamaños de 9,7 a 19,2 GB.
- Latencia y throughput: 46 tokens por segundo en Mac mini M5 Pro (48 GB) con oMLX; latencia no publicada.
- Parámetros de muestreo recomendados por el autor: temperature 1,0, top-p 0,95, sin top-k.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formatos / plataforma |
|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B MLX 48GB (esta build) | 30B totales / 3B activos | 262.144 | OOML v1.0 | MLX, Apple silicon 48GB, oMLX |
| Nemotron-Labs-Cascade-3-30B-A3B GGUF (omko-ai) | 30B totales / 3B activos | 262.144 | OOML v1.0 | GGUF, 9,7 a 19,2 GB, llama.cpp |
| nvidia/Nemotron-Labs-Cascade-3-30B-A3B (base) | 30B totales / 3B activos | 262.144 | OpenMDW 1.1 | Original NVIDIA, texto |

No se dispone de datos de rendimiento comparativo con otras familias (p. ej. Qwen, Llama) en la información proporcionada; no disponible.

## Limitaciones y advertencias

- Alucinación: al ser un modelo generativo sin benchmarks publicados, el riesgo de alucinación no está cuantificado.
- Idiomas: la model card no detalla la lista de idiomas soportados; no se garantiza cobertura multilingüe amplia.
- Restricciones de licencia: la build se distribuye bajo OOML v1.0 (licencia propia de Omko) y el modelo base bajo OpenMDW 1.1; revisar ambos textos antes de uso comercial. Las condiciones de redistribución y uso comercial deben verificarse en LICENSE y NOTICE.
- Plataforma: esta build concreta solo funciona en Apple silicon con oMLX; no es portable a CUDA.
- Memoria: 27,9 GB de pesos más el contexto de 262.144 tokens pueden hacer necesario reducir la ventana de contexto efectiva en equipos de 48 GB compartidos con el sistema operativo.
- Capacidades limitadas: sin visión ni MTP; solo entrada de texto.
- Licencia marcada como "other" en el Hub, con nombre OOML; no es una licencia OSI estándar, lo que puede complicar auditorías legales en producción.
- Dependencia del runtime: requiere oMLX 0.8.7 o superior y macOS 15 o superior; versiones candidatas (rc) no recomendadas según el autor.

## Enlaces

- Repositorio Hugging Face de la build: https://huggingface.co/omko-ai/Nemotron-Labs-Cascade-3-30B-A3B-AppleSilicon-48GB-MLX
- Modelo base NVIDIA: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Build GGUF de omko-ai: https://huggingface.co/omko-ai/Nemotron-Labs-Cascade-3-30B-A3B-llama_cpp-GGUF
- Runtime oMLX: https://github.com/jundot/omlx
- Descarga oMLX 0.8.7 para macOS 26/27: https://github.com/jundot/omlx/releases/download/v0.8.7/oMLX-0.8.7-macos26-27.dmg
- Descarga oMLX 0.8.7 para macOS 15: https://github.com/jundot/omlx/releases/download/v0.8.7/oMLX-0.8.7-macos15-sequoia.dmg
- Documentación de uv: https://docs.astral.sh/uv/
- Receta Omko Fit v1 y changelog: https://huggingface.co/spaces/omko-ai/README/blob/main/README.md#changelog
- Autor de la build: https://huggingface.co/omko-ai
- Web de Omko: https://omko.ai
- NVIDIA en Hugging Face: https://huggingface.co/nvidia
