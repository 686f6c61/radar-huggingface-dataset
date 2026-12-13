# tenet-lab/Tenet-Qwen3.6-16B-A3B-Compact-Terse-Unslop-v4-GGUF

## Resumen
Tenet-Qwen3.6-16B-A3B-Compact-Terse-Unslop-v4 es un modelo derivado de Qwen3.6-35B-A3B, publicado por tenet-lab, que aplica una compactación de mezcla de expertos (MoE) calibrada por activaciones mediante la técnica REAP. El proceso reduce los expertos enrutados de 256 a 112 en las 40 capas del backbone, pasando de 35,95 mil millones de parámetros a 17,37 mil millones (una reducción del 51,69 %), manteniendo 3 mil millones de parámetros activos por token. Se distribuye exclusivamente en formato GGUF para su uso con llama.cpp, Ollama y LM Studio, con cuantizaciones adaptadas (CKA-GGUF) calibradas con una matriz de importancia multidominio.

El modelo está pensado para ejecutarse en GPU de consumo de 12 a 16 GB y en Mac con Apple Silicon de 16 GB, sin necesidad de descargar capas a la CPU por PCIe. Incorpora soporte completo de decodificación especulativa mediante el módulo NextN MTP (blk.40) del modelo base y conserva el proyector de visión multimodal intacto (mmproj-model-f16.gguf). Según el autor, retiene el 96,5 % de la precisión en código y matemáticas del Qwen3.6-35B-A3B original. La licencia es Apache-2.0 y el pipeline declarado es image-text-to-text, por lo que admite entradas de imagen y texto.

La propuesta encaja en el nicho de modelos MoE comprimidos para edge AI y DevSecOps: ofrece capacidades de razonamiento, código y seguridad de aplicaciones en un tamaño que cabe en hardware asequible. La model card incluye además recetas reproducibles (perfil de activaciones REAP, informe de compactación e imatrix) y referencias a publicaciones en Zenodo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (derivada de Qwen3.6-35B-A3B) con módulo NextN MTP para decodificación especulativa y proyector de visión multimodal |
| Parámetros totales | 16.920.781.952 (≈16,92 B); el autor declara 17,37 B tras la compactación |
| Parámetros activos | ≈3 B por token (A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | CKA-Q4_K_M (10,46 GB / 9,74 GiB), CKA-IQ3_M (7,76 GB / 7,23 GiB); routers en F32 y proyecciones shared_expert en Q8_0 |
| Idiomas soportados | en, zh, ru |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); incluye mmproj-model-f16.gguf, imatrix.dat, reap_activation_profile.json y compact_report.json |

## Arquitectura y entrenamiento
El modelo parte de Qwen3.6-35B-A3B, un transformer de mezcla de expertos con 256 expertos enrutados por capa y 40 capas de backbone. La compactación REAP (calibrada por activaciones empíricas sobre 41 bloques) elimina expertos enrutados hasta dejar 112 por capa, lo que reduce los parámetros totales en un 51,69 % manteniendo el número de parámetros activos en torno a 3 B por token. El proceso se complementa con destilación forward-KL desde el profesor Top-64 y con una cuantización CKA-GGUF específica para la tarea, calibrada mediante una imatrix que combina prosa, matemáticas, AST de Python y diffs unificados.

La innovación principal es la combinación de poda de expertos guiada por activaciones reales, destilación para recuperar capacidad y una escalera de cuantización que preserva los routers en F32 y las proyecciones de expertos compartidos en Q8_0 para limitar la degradación. Se conserva el módulo NextN MTP del modelo base, lo que habilita decodificación especulativa en llama.cpp, y el proyector de visión se mantiene sin cambios (F16) para no introducir deriva multimodal. No se detalla en la información disponible el volumen de tokens de entrenamiento ni la composición exacta del dataset de destilación.

## Capacidades
- Generación de texto y razonamiento multi-paso, con soporte de etiquetas think heredado del modelo base.
- Generación y análisis de código, incluyendo Python y parches en formato diff unificado.
- Razonamiento matemático (el autor reporta GSM8K en la model card).
- Capacidades de seguridad de aplicaciones (AppSec) y DevSecOps, según los tags del modelo.
- Visión multimodal: entrada image-text-to-text mediante el proyector mmproj-model-f16.gguf.
- Decodificación especulativa con el módulo NextN MTP para acelerar la inferencia.
- Multilingüe en inglés, chino y ruso.
- Calibración de falsos rechazos ("low-overrefusal", "false-refusal-calibration" según los tags), orientada a reducir negativas innecesarias.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.

## Casos de uso
- Asistente de código en estación de trabajo local: con CKA-Q4_K_M (9,74 GiB) cabe en una GPU de 12-16 GB y permite autocompletado, generación de parches y revisión de diffs sin enviar código a servicios externos.
- Revisión de seguridad de aplicaciones en entornos aislados (air-gapped): los tags de AppSec y DevSecOps y la distribución GGUF permiten ejecutar análisis de código y auditorías sin conexión.
- Despliegue en portátiles y Mac de 16 GB: la variante IQ3_M (7,23 GiB) está pensada para equipos de 10-12 GB de VRAM o Apple Silicon, habilitando asistentes locales de propósito general.
- Automatización de tareas matemáticas y de razonamiento: el rendimiento declarado en GSM8K (91,67 % en 0-shot) lo hace adecuado para resolución de problemas paso a paso con etiquetas think.
- Procesamiento de documentos con imágenes: el pipeline image-text-to-text y el proyector de visión permiten extraer información de capturas, diagramas o formularios escaneados.
- Aceleración de inferencia en producción ligera: el soporte de NextN MTP y la decodificación especulativa reducen la latencia en despliegues con llama.cpp u Ollama.
- Filtrado y calibración de rechazos en asistentes conversacionales: la orientación a bajo exceso de rechazo ayuda en flujos de atención al cliente donde las negativas innecesarias degradan la experiencia.

## Benchmarks y rendimiento

| Benchmark | Métrica | Resultado | Verificado |
|---|---|---|---|
| GSM8K | Accuracy 0-shot (CKA-Q4_K_M) | 91,67 | No |
| HumanEval | Pass@1 (CKA-Q4_K_M) | 91,67 | No |

Los datos proceden del model-index declarado por el autor (Tenet v4 llama.cpp CUDA Benchmark) y no están verificados de forma independiente. No se han publicado en la información disponible resultados comparativos con otros modelos ni mediciones de latencia o throughput.

## Requisitos de hardware
- VRAM estimada: 9,74 GiB para CKA-Q4_K_M y 7,23 GiB para CKA-IQ3_M; el proyector de visión añade 858 MiB si se usa.
- GPU recomendadas: 12-16 GB de VRAM para Q4_K_M (por ejemplo, RTX 4070 Ti, RTX 4080, RTX 4090 con margen amplio); 10-12 GB para IQ3_M.
- Cabe en GPU de consumo: sí, en tarjetas de 12-16 GB; también en Mac con Apple Silicon de 16 GB.
- Despliegue: llama.cpp, Ollama y LM Studio (tags del modelo); compatible con endpoints según los tags.
- Decodificación especulativa: soportada mediante NextN MTP (blk.40) en llama.cpp.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Tenet-Qwen3.6-16B-A3B-Compact-Terse-Unslop-v4 | ≈16,92 B (17,37 B declarados) | ≈3 B | no disponible | Apache-2.0 | GGUF |
| Qwen3.6-35B-A3B (base) | 35,95 B | ≈3 B | no disponible | Apache-2.0 | safetensors y otros |
| Tenet-Qwen4-16B-A3B-Compact-Terse-Unslop-v4 | ≈16 B (según nombre) | ≈3 B | no disponible | Apache-2.0 | GGUF |
| Tenet-Gemma-4-14B-A4B-Compact-Terse-Unslop-v4 | ≈14 B (según nombre) | ≈4 B | no disponible | Apache-2.0 | GGUF |

La comparativa se limita a los datos disponibles en la información proporcionada; no hay resultados de benchmarks comparativos entre estos modelos.

## Limitaciones y advertencias
- Los benchmarks son declarados por el autor y no están verificados de forma independiente; deben tratarse con cautela.
- La poda de expertos puede degradar capacidades no medidas en los benchmarks declarados (solo GSM8K y HumanEval); el autor afirma una retención del 96,5 % en código y matemáticas, pero no cubre otros dominios.
- Idiomas limitados a inglés, chino y ruso; no se declara soporte de español.
- La longitud de contexto no se especifica en la información disponible.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan medidas específicas de mitigación.
- Sesgos conocidos: no disponibles en la información proporcionada.
- La licencia Apache-2.0 permite uso comercial, pero el modelo deriva de Qwen3.6-35B-A3B y conviene verificar las condiciones del modelo base.
- El uso de visión requiere cargar el proyector mmproj-model-f16.gguf, lo que incrementa el consumo de memoria.
- La información de la model card está truncada en la sección de benchmarks; pueden existir datos adicionales no recogidos aquí.

## Enlaces
- Hugging Face: https://huggingface.co/tenet-lab/Tenet-Qwen3.6-16B-A3B-Compact-Terse-Unslop-v4-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Repositorio GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Notebook de Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- Paquete PyPI: https://pypi.org/project/tenet-lab/
- DOI del paper v4: https://doi.org/10.5281/zenodo.24945467
- DOI del informe de sistemas: https://doi.org/10.5281/zenodo.24845085
- Sitio web: https://tenet-lab.org
- Colección HF Tenet v4: https://huggingface.co/collections/tenet-lab/tenet-v4-compact-moe-edge-cka-gguf-and-air-gapped-appsec-6b19215fdd229aa9a132f55c
- Modelo hermano Qwen4-16B-A3B: https://huggingface.co/tenet-lab/Tenet-Qwen4-16B-A3B-Compact-Terse-Unslop-v4-GGUF
- Modelo hermano Gemma-4-14B-A4B: https://huggingface.co/tenet-lab/Tenet-Gemma-4-14B-A4B-Compact-Terse-Unslop-v4-GGUF
- Modelo hermano Gemma-4-E4B: https://huggingface.co/tenet-lab/Tenet-Gemma-4-E4B-Terse-Unslop-v4-GGUF
- Modelo hermano Qwen3.5-4B: https://huggingface.co/tenet-lab/Tenet-Qwen3.5-4B-Terse-Unslop-v4-GGUF
- Acceso anticipado: https://tenet-lab.org/?early=foundry_credits_15&utm_source=hf_card#early-access
