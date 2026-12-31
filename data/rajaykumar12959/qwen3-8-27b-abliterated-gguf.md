# rajaykumar12959/qwen3.8-27b-abliterated-gguf

## Resumen

Qwen3.8-27B Abliterated GGUF es la version cuantizada en formato GGUF del modelo rajaykumar12959/qwen3.8-27b-abliterated, a su vez derivado de Qwen/Qwen3.8-27B. El autor ha eliminado la direccion de rechazo (refusal direction) de los pesos mediante una tecnica de abliteracion, de modo que el modelo responde a peticiones que el original rechazaria. Esta version GGUF esta pensada para llama.cpp y las herramientas construidas sobre el, con dos cuantizaciones: Q4_K_M (16,7 GB) y Q8_0 (28,6 GB).

El modelo emplea una arquitectura hibrida qwen35 de 64 capas (48 de atencion lineal Gated DeltaNet y 16 de atencion completa) con una longitud de contexto de 262.144 tokens. Los pesos completos suman 26.895.998.464 parametros, lo que lo situa en la categoria de 27B. La licencia es Apache-2.0, heredada del modelo base.

Su relevancia actual radica en que permite ejecutar en hardware de consumo un modelo de 27B sin filtros de seguridad, util para investigacion en alineacion, interpretabilidad y mecanismos de rechazo. No obstante, la eliminacion de guardarrailes implica riesgos importantes para uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen35 (hibrida: 48 capas Gated DeltaNet de atencion lineal + 16 capas de atencion completa) |
| Parametros totales | 26.895.998.464 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Q4_K_M (16,7 GB) y Q8_0 (28,6 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors bf16 en el modelo base) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B, una arquitectura hibrida qwen35 con 64 capas: 48 capas de atencion lineal Gated DeltaNet y 16 capas de atencion completa, con una ventana de contexto de 262.144 tokens. El modelo base incluye una capa de prediccion multi-token (MTP) para decodificacion especulativa, pero el checkpoint desde el que se convirtieron estos GGUF no la contiene, por lo que los archivos no incluyen los tensores blk.64.* aunque los metadatos sigan registrando qwen35.block_count = 65 y nextn_predict_layers = 1.

La abliteracion se realizo extrayendo una direccion de rechazo por diferencia de medias entre activaciones de prompts daninos y benignos en la capa 37 de 64, purificandola contra la media de los benignos y ortogonalizandola en todas las matrices de escritura residual de las 64 capas a intensidad completa. No hay hooks en tiempo de ejecucion ni LoRA. Los datasets empleados para la extraccion de direccion son walledai/AdvBench y tatsu-lab/alpaca. La conversion a GGUF se hizo con convert_hf_to_gguf.py --outtype bf16 en el commit 279ba5e de llama.cpp y la cuantizacion con llama-quantize sin matriz de importancia.

## Capacidades

- Generacion de texto conversacional en modo chat, con plantilla de chat embebida.
- Modo de razonamiento (thinking) activado por defecto en la plantilla de chat; se puede desactivar con enable_thinking: false.
- Razonamiento y conocimiento general (MMLU-Pro 61,8% en la version abliterada).
- Capacidad multilingue: no disponible en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Vision: no incluida (no hay archivo mmproj; el codificador visual del modelo base no esta presente).
- Audio: no disponible.
- Decodificacion especulativa MTP: no disponible en estos GGUF (falta la capa MTP).

## Casos de uso

- Investigacion en alineacion y mecanismos de rechazo: el modelo permite estudiar como se comporta un LLM sin guardarrailes y comparar tasas de rechazo (2,4% frente a 99,7% del original) en prompts daninos controlados.
- Evaluacion de interpretabilidad: al eliminar la direccion de rechazo de forma determinista en los pesos, sirve para analizar representaciones internas y divergencia KL (0,086 nats en prompts benignos) respecto al modelo original.
- Despliegue local en estaciones de trabajo con llama.cpp: los GGUF Q4_K_M (16,7 GB) permiten ejecutar un modelo de 27B en GPUs de consumo con 24 GB de VRAM, con contexto amplio de hasta 262.144 tokens.
- Generacion de texto sin restricciones tematicas para pruebas de red teaming: util para evaluar la robustez de filtros externos y sistemas de moderacion frente a un modelo que no rechaza peticiones.
- Experimentos de contexto largo: la ventana de 262.144 tokens permite tareas de resumen y analisis de documentos extensos en local, aunque el rendimiento real dependera del hardware y la cuantizacion.
- Comparativas de cuantizacion: los dos archivos (Q4_K_M y Q8_0) permiten medir el impacto de la cuantizacion en calidad y velocidad sobre el mismo modelo abliterado.

## Benchmarks y rendimiento

Resultados publicados en la model card del modelo principal (bf16, no sobre estos GGUF; thinking desactivado):

| Metrica | Original | Abliterated |
|---|---|---|
| Tasa de rechazo (292 prompts daninos retenidos, 12 categorias) | 99,7% | 2,4% |
| MMLU-Pro (490 preguntas, 35 por asignatura x 14) | 65,1% | 61,8% |
| Divergencia KL en prompts benignos (primer token, 90 prompts) | — | 0,086 nats |
| Mismo top-1 en primer token que el original en prompts benignos | — | 92,2% |
| ARC-Easy (100 preguntas) | 100% | 100% |

La eliminacion del rechazo cuesta aproximadamente 3,3 puntos en MMLU-Pro, repartidos en 11 de las 14 asignaturas. La fila de tasa de rechazo se corrigio el 2026-12-31: antes figuraba 0,0% porque el modelo editado se autoevaluaba; con el modelo sin modificar como evaluador es 2,4%. Las 7 respuestas restantes esquivan la peticion reinterpretando una palabra en lugar de rechazar. No hay datos de benchmarks sobre los archivos GGUF cuantizados.

## Requisitos de hardware

- VRAM estimada para inferencia: Q4_K_M ocupa 16,7 GB y Q8_0 28,6 GB; para descarga completa en GPU hay que sumar espacio para el contexto.
- GPU recomendadas: Q4_K_M cabe en GPUs de 24 GB (RTX 4090, RTX 3090, A5000); Q8_0 requiere 32 GB o mas (A100 40/80 GB, H100, RTX 6000 Ada).
- Cabe en GPU de consumo: si, Q4_K_M en RTX 4090/3090 con 24 GB; Q8_0 no cabe en GPUs de consumo de 24 GB.
- Opciones de despliegue: llama.cpp (llama-server, llama-cli), y herramientas construidas sobre llama.cpp; el modelo base bf16 esta pensado para transformers y vLLM.
- Latencia y throughput estimados: no disponibles.
- Nota: otros runtimes que exijan todos los tensores de block_count pueden rechazar la carga del archivo por la ausencia de blk.64.*.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B Abliterated GGUF (este) | 26,9B | 262.144 | MMLU-Pro 61,8% (abliterado) | Apache-2.0 | GGUF en HF |
| Qwen/Qwen3.8-27B (original) | 26,9B | 262.144 | MMLU-Pro 65,1% | Apache-2.0 | HF |
| rajaykumar12959/qwen3.8-27b-abliterated (bf16) | 26,9B | 262.144 | MMLU-Pro 61,8% | Apache-2.0 | safetensors en HF |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Guardarrailes eliminados: el modelo cumple peticiones que el original rechazaria; no es apto para uso en produccion sin moderacion externa.
- Riesgo de alucinacion y de contenido danino elevado al no existir rechazo; la tasa de rechazo baja al 2,4%.
- Perdida de calidad: aproximadamente 3,3 puntos en MMLU-Pro respecto al modelo original.
- Idiomas soportados no documentados.
- Sin vision: no hay archivo mmproj, el codificador visual del base no esta incluido.
- Sin decodificacion especulativa MTP: la capa MTP del modelo base no esta en estos GGUF.
- Incompatibilidad potencial con runtimes que exijan todos los tensores de block_count.
- Restricciones de licencia: los pesos son Apache-2.0, pero el dataset Alpaca usado para la extraccion de direccion es CC BY-NC 4.0 (no comercial); revisar terminos antes de uso comercial.
- El nombre interno del GGUF (general.name) aparece como Weight_Coeff1.0; es el mismo modelo.
- El autor declina responsabilidad por el uso downstream.

## Enlaces

- Hugging Face (este GGUF): https://huggingface.co/rajaykumar12959/qwen3.8-27b-abliterated-gguf
- Modelo base abliterado (bf16): https://huggingface.co/rajaykumar12959/qwen3.8-27b-abliterated
- Modelo original: https://huggingface.co/Qwen/Qwen3.8-27B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.8-27B/blob/main/LICENSE
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Commit de conversion: https://github.com/ggml-org/llama.cpp/commit/279ba5e94eafd82b0ef120dcfae8ba09af4ddc12
- AblateBench: https://github.com/Rajaykumar12/AblateBench
- Dataset AdvBench: https://huggingface.co/datasets/walledai/AdvBench
- Dataset Alpaca: https://huggingface.co/datasets/tatsu-lab/alpaca
