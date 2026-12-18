# yyrgzn/Swift-Qwen4-35B-A3B-FP8-ninfer-v3

## Resumen

Swift-Qwen4-35B-A3B-FP8-ninfer-v3 es un artefacto de inferencia empaquetado en formato `.ninfer` (v3) para el motor NInfer, generado por el usuario yyrgzn a partir del checkpoint BF16 de ukisai/Swift-Qwen4-35B-A3B, un finetune orientado a razonamiento eficiente del modelo Qwen4-35B-A3B de Qwen. El artefacto no es un modelo nuevo: es una conversión BF16 a FP8 en un solo paso, con las proyecciones de texto y los expertos MoE almacenados en FP8 E4M3 con escalado por fila y ejecutados de forma nativa sobre tensor cores sm_89 (RTX 4090 y tarjetas equivalentes), mientras que el resto de componentes permanece en BF16 sin pérdida.

La arquitectura subyacente es `Qwen4ExpForCausalLM` (`qwen4_moe`): 40 capas que alternan 3 capas de atención lineal Gated DeltaNet con 1 capa de atención dispersa, 256 expertos enrutados de anchura 512 con selección top-8 más un experto compartido, embedding n-gram con hash (PLE), un bloque MTP de 2B y una torre de visión. El contexto nativo es de 1.048.576 tokens. El finetune de UkisAI reporta mejoras sobre el modelo base en eficiencia de razonamiento y precisión en tareas de terminal, código y matemáticas.

Su relevancia radica en que permite desplegar un MoE de 35B en GPU consumer sm_89 con cuantización FP8 nativa, reduciendo el tamaño del artefacto a 34,84 GiB y manteniendo la fidelidad del checkpoint original, con una receta de conversión idéntica a la del artefacto oficial `Qwen4-35B-A3B-FP8-bf16src`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4ExpForCausalLM (`qwen4_moe`): 40 capas, 3 Gated DeltaNet + 1 sparse attention por bloque, MoE con 256 expertos enrutados (top-8) + 1 experto compartido, bloque MTP de 2B, torre de visión |
| Parametros totales | 35B (según nomenclatura del modelo base) |
| Parametros activos | A3B (aproximadamente 3B activos) |
| Longitud de contexto | 1.048.576 tokens (nativo) |
| Tipos de cuantizacion | FP8 E4M3 con escalado por fila (361 objetos), BF16 (864 objetos), FP32 (60 objetos), GGUF Q8_0 (4 objetos), Q8 g32 fp16 (1 objeto) |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | `.ninfer` v3 (formato propietario del motor NInfer) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea un diseño híbrido que combina capas de atención lineal Gated DeltaNet con capas de atención dispersa en una proporción de 3 a 1, lo que reduce el coste computacional frente a un transformer denso estándar. El componente MoE tiene 256 expertos enrutados de anchura 512 con selección top-8 y un experto compartido, con hidden size de 2048. Incluye además un embedding n-gram con hash (PLE), un bloque MTP (Multi-Token Prediction) de 2B para decodificación especulativa y una torre de visión.

El finetune Swift-Qwen4-35B-A3B de UkisAI está orientado a razonamiento eficiente: según sus evaluaciones, reduce aproximadamente un 54,2% los tokens de pensamiento (mediana) en Terminal-Bench 2.1 con una mejora de +7,0 pp en precisión (70,11% a ~77,12%), +7,1 pp en LiveCodeBench, +1,3 pp en AIME 2026 y +1,2 pp en DeepSWE v1.1. No se dispone de información detallada sobre el dataset de entrenamiento, el número de tokens utilizados ni si se aplicaron técnicas de RLHF o DPO en el finetune.

La conversión a `.ninfer` v3 se realizó en CPU (Python 3.11.18, torch 2.15.0+cpu) en aproximadamente 45 minutos, usando la receta `qwen3_8_flash_next_q8` con el override `qw4fp8ovr.py`, idéntico al empleado en el artefacto oficial. Las proyecciones de texto (201 objetos) y los expertos MoE (160 objetos) se almacenan en FP8 E4M3 con política de activación AllowA8; el resto permanece en BF16, FP32 o Q8 según el componente. El token embedding usa Q8 g32 fp16 porque el kernel de gather FP8 no tiene ruta para hidden 2048.

## Capacidades

- Generación de texto y razonamiento multi-paso con modo de pensamiento (etiquetas think), optimizado para reducir tokens de razonamiento.
- Generación de código y resolución de problemas matemáticos (LiveCodeBench, AIME 2026, DeepSWE v1.1).
- Capacidades de visión gracias a la torre de visión incluida en el artefacto.
- Soporte multilingüe limitado a inglés y chino.
- Decodificación especulativa mediante el bloque MTP de 2B incluido en el artefacto (sin componente drafter DFlash2).
- Ejecución nativa de expertos MoE en FP8 sobre tensor cores sm_89, con fallback a16/int8.
- Residencia de expertos en host o disco (PR #830 de ninfer-all), lo que permite gestionar memoria en GPU con VRAM limitada.
- No se dispone de información sobre soporte de tool calling o function calling en la documentación proporcionada.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo gracias a su ventana nativa de 1.048.576 tokens, manteniendo coherencia en hilos extensos sin truncamiento.
- Generación de código en producción: el finetune reporta mejoras de +7,1 pp en LiveCodeBench y +1,2 pp en DeepSWE v1.1, lo que lo hace adecuado para asistentes de código integrados en pipelines de CI/CD.
- Razonamiento matemático y resolución de problemas: con +1,3 pp en AIME 2026 y un modo de pensamiento que reduce tokens de razonamiento, es útil en entornos donde el coste por consulta importa.
- Agentes autónomos en terminal: la mejora de +7,0 pp en Terminal-Bench 2.1 con reducción del 54,2% en tokens de pensamiento lo hace viable para agentes que ejecutan comandos y tareas de sistema.
- Procesamiento de documentos largos con visión: la combinación de contexto de 1M tokens y torre de visión permite analizar documentos extensos con imágenes integradas.
- Despliegue en estaciones de trabajo con RTX 4090: la cuantización FP8 nativa en sm_89 y la residencia de expertos en host o disco permiten ejecutar un MoE de 35B en GPU consumer.
- Investigación sobre eficiencia de razonamiento: el modelo sirve como referencia para estudiar la reducción de tokens de pensamiento sin pérdida de precisión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks completos del artefacto `.ninfer` en la información disponible. Los datos reportados por el autor del finetune base (UkisAI) son:

| Benchmark | Base (Qwen4-35B-A3B) | Swift-Qwen4-35B-A3B | Delta |
|---|---|---|---|
| Terminal-Bench 2.1 (precisión) | 70,11% | ~77,12% | +7,0 pp |
| Terminal-Bench 2.1 (tokens de pensamiento, mediana) | referencia | ~54,2% menos | -54,2% |
| LiveCodeBench | no disponible | no disponible | +7,1 pp |
| AIME 2026 | no disponible | no disponible | +1,3 pp |
| DeepSWE v1.1 | no disponible | no disponible | +1,2 pp |

La conversión BF16 a FP8 en un solo paso se validó contra la ruta de dos pasos (checkpoint FP8 oficial, decodificación y recuantización): MATH-500 (100 problemas difíciles) 87% = 87%, C-Eval (60 problemas) 93,3% = 93,3%, sin discrepancias verdaderas.

## Requisitos de hardware

- VRAM estimada para inferencia: el artefacto ocupa 34,84 GiB en disco; en GPU, los objetos FP8 (361) y BF16 (864) se cargan según la ruta de ejecución. Con residencia de expertos en host o disco (PR #830), la VRAM necesaria en GPU puede reducirse significativamente respecto a la carga completa.
- GPU recomendadas: tarjetas con tensor cores sm_89 (RTX 4090, L40S) para ejecución nativa de FP8; también compatible con A100/H100 mediante el fallback a16/int8.
- Cabe en GPU consumer: sí, en RTX 4090 (24 GB) con residencia parcial de expertos en host o disco; la carga completa de 34,84 GiB no cabe en una sola RTX 4090.
- Opciones de despliegue: motor NInfer (ninfer-all, builds disponibles en releases de GitHub, con PR #827 y #830 fusionados el 2026-12-15). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-FP8-ninfer-v3 | 35B (3B activos) | 1.048.576 | Apache-2.0 | `.ninfer` v3 | Finetune de razonamiento eficiente, FP8 sm_89 |
| Qwen4-35B-A3B (base) | 35B (3B activos) | 1.048.576 | Apache-2.0 | BF16 | Modelo base oficial de Qwen |
| Qwen4-35B-A3B-FP8-bf16src | 35B (3B activos) | 1.048.576 | Apache-2.0 | `.ninfer` v3 | Artefacto oficial FP8, misma receta de conversión |
| Swift-Qwen4-35B-A3B (BF16) | 35B (3B activos) | 1.048.576 | Apache-2.0 | BF16 | Finetune de UkisAI, checkpoint fuente |

No se dispone de datos de benchmarks comparativos entre estos modelos más allá de los deltas reportados por UkisAI frente al base.

## Limitaciones y advertencias

- El artefacto está ligado al motor NInfer (`.ninfer` v3) y no es directamente utilizable en vLLM, llama.cpp, Ollama o TGI sin conversión adicional.
- La tabla n-gram del PLE no forma parte del artefacto; debe proporcionarse en tiempo de ejecución.
- El token embedding usa Q8 g32 fp16 en lugar de FP8 porque el kernel de gather FP8 no soporta hidden 2048; esto introduce una cuantización distinta en esa capa.
- Los expertos del bloque MTP se almacenan en GGUF Q8_0, no en FP8, al estar fuera de la ruta crítica.
- Idiomas soportados limitados a inglés y chino; no se garantiza rendimiento en castellano.
- Riesgo de alucinación inherente a modelos de razonamiento; el modo de pensamiento reducido podría aumentar errores en tareas que requieren cadenas de razonamiento largas.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base es gated en Hugging Face, lo que puede imponer condiciones adicionales de acceso.
- El artefacto tiene solo 10 descargas y 0 likes; no hay evidencia comunitaria de validación en producción.
- No se dispone de información sobre sesgos conocidos ni sobre el dataset de entrenamiento del finetune.

## Enlaces

- Hugging Face: https://huggingface.co/yyrgzn/Swift-Qwen4-35B-A3B-FP8-ninfer-v3
- Modelo base (finetune): https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Evaluaciones del finetune: https://github.com/UkisAI/Swift-Qwen4-35B-A3B-evals
- Motor NInfer: https://github.com/iamwavecut/ninfer-all
- PR #827 (expertos FP8 nativos + fallback a16/int8): https://github.com/iamwavecut/ninfer-all/pull/827
- PR #830 (residencia de expertos en host/disco): https://github.com/iamwavecut/ninfer-all/pull/830
- Releases de NInfer: https://github.com/iamwavecut/ninfer-all/releases
