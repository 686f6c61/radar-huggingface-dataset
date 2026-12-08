# Xylolabs/Llama-3.1-8B-Instruct-Tenstorrent-Tensix-BFP8

## Resumen

Llama-3.1-8B-Instruct-Tenstorrent-Tensix-BFP8 es una versión cuantizada del modelo meta-llama/Llama-3.1-8B-Instruct, preparada por Xylolabs para ejecutarse sobre aceleradores Tenstorrent Tensix (NPU). El modelo conserva la arquitectura y los pesos del Llama 3.1 8B Instruct original, pero aplica cuantización en formato de coma flotante por bloques (block-floating-point, BFP) con el objetivo de adaptarse a los formatos nativos de hardware `bfloat8_b` y `bfloat4_b` de la pila tt-metal/ttnn de Tenstorrent.

El problema que resuelve es la falta de pesos optimizados para las NPU de Tenstorrent: la mayoría de los modelos publicados están pensados para GPU (CUDA, ROCm) o CPU, y este repositorio ofrece un empaquetado específico con scripts de verificación (`pack_tensix.py`, `verify_grid.py`) y una configuración de precisión documentada para tt-transformers. Es relevante para quienes despliegan inferencia sobre hardware Tenstorrent y necesitan un modelo de 8B con licencia Llama 3.1 y calidad cercana al original.

El repositorio incluye dos variantes: BFP8 (atención y MLP en `bfloat8_b`, resto en bf16) y BFP4 (MLP gate/up en `bfloat4_b`, atención y MLP down y LM head en `bfloat8_b`, resto en bf16). El modelo tiene 8.030.261.248 parámetros y un tamaño de repo de 31,1 GB (pesos empaquetados de 9,517 GB para BFP8 y 7,146 GB para BFP4).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), cuantización block-floating-point (BFP) |
| Parámetros totales | 8.030.261.248 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (heredada del Llama 3.1 8B Instruct base) |
| Tipos de cuantización | BFP8 (`bfloat8_b`) y BFP4 (`bfloat4_b`), con capas en bf16 |
| Idiomas soportados | en, de, fr, it, pt, hi, es, th |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors (con metadatos de cuantización `quant4.json`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Llama 3.1 8B Instruct de Meta: un transformer decoder-only denso con atención multi-cabeza agrupada (GQA) y 8.030 millones de parámetros. Este repositorio no entrena el modelo desde cero ni aplica un ajuste fino adicional; su aportación es la cuantización post-entrenamiento en formatos BFP compatibles con las NPU Tensix de Tenstorrent. La cuantización se documenta con métricas de divergencia KL respecto a BF16 sobre 16.056 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), tanto en texto plano como con la plantilla de chat.

La innovación técnica principal es el uso de block-floating-point: cada bloque de valores comparte un exponente y los elementos se almacenan en mantisa reducida, lo que encaja con los tipos `bfloat8_b` y `bfloat4_b` de tt-metal. El repositorio incluye la configuración de precisión recomendada para tt-transformers (`precision_cfg` con `ff1_3`, `ff2`, `wqkv`, `wo`, `kv_cache` en bfp8, y `fidelity_cfg` con `hifi2`, `lofi`, `hifi2na`, `hifi2fp16` y `hifi4` según la operación). Requiere tt-metal v0.81.1 y la opción `--use_hf_rope`.

## Capacidades

- Generación de texto conversacional e instructiva, heredada del Llama 3.1 8B Instruct.
- Razonamiento de propósito general y respuesta a instrucciones multi-turno mediante plantilla de chat.
- Generación de código y tareas de matemáticas básicas (capacidades del modelo base).
- Soporte multilingüe en en, de, fr, it, pt, hi, es y th.
- Compatibilidad con tool calling y function calling del modelo base (no se documenta explícitamente en esta ficha de cuantización).
- Ejecución sobre hardware Tenstorrent Tensix mediante ttnn y tt-transformers.
- Verificación de ida y vuelta de pesos empaquetados con `pack_tensix.py` y `verify_grid.py`.

## Casos de uso

- Despliegue de inferencia en NPU Tenstorrent: cargar la carpeta `bfp8/` o `bfp4/` con tt-metal v0.81.1 y tt-transformers para servir un modelo de 8B en hardware Tensix, aprovechando los formatos nativos `bfloat8_b` y `bfloat4_b`.
- Evaluación de calidad de cuantización: usar las métricas de KL publicadas (0,00085 para BFP8 y 0,02282 para BFP4 frente a BF16) para decidir qué variante emplear según la tolerancia a la degradación.
- Prototipado de asistentes conversacionales: emplear la plantilla de chat del Llama 3.1 Instruct para diálogos multi-turno en inglés, español, alemán, francés, italiano, portugués, hindi y tailandés.
- Investigación en hardware alternativo: comparar el rendimiento y la fidelidad de BFP8/BFP4 en Tensix frente a cuantizaciones GGUF o GPTQ en GPU, usando los scripts de verificación incluidos.
- Integración en pipelines de transformers: cargar la variante BFP8 con `AutoModelForCausalLM` en bfloat16 y `device_map="auto"` para pruebas rápidas antes de portar a tt-transformers.
- Validación de empaquetado: ejecutar `pack_tensix.py` y `verify_grid.py` con `--device` para comprobar que los pesos empaquetados coinciden con los originales antes de desplegar en producción.
- Reproducción de benchmarks de cuantización: usar BENCHMARKS.md y las métricas KL para auditar la pérdida de calidad en tareas de generación en inglés y coreano.

## Benchmarks y rendimiento

| Variante | Formatos | Tamaño empaquetado (GB) | KL media frente a BF16 |
|---|---|---|---|
| Xylolabs BFP4 | MLP gate/up `bfloat4_b`; atención, MLP down y LM head `bfloat8_b`; resto bf16 | 7,146 | 0,02282 |
| Xylolabs BFP8 | Atención y MLP `bfloat8_b`; resto bf16 | 9,517 | 0,00085 |

La KL se calcula sobre 16.056 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), en texto plano y con plantilla de chat, con un límite de KL media de 1,5 veces la referencia Q4_K_M. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix, con la pila tt-metal v0.81.1 y tt-transformers.
- VRAM estimada: no aplica en el sentido de GPU; el peso empaquetado es de 9,517 GB (BFP8) y 7,146 GB (BFP4), más overhead de caché y activaciones en DRAM del dispositivo.
- GPU: el repositorio no está pensado para GPU; la carga con `transformers` en bfloat16 requiere memoria equivalente a un modelo de 8B en bf16 (aproximadamente 16 GB de pesos más overhead), por lo que encajaría en GPU de 24 GB o más (RTX 4090, A100, H100).
- Cabe en GPU de consumo: sí, en bf16 en tarjetas de 24 GB; las variantes BFP están orientadas a Tensix, no a CUDA.
- Opciones de despliegue: tt-transformers sobre tt-metal (recomendado), y `transformers` con `AutoModelForCausalLM` para pruebas en bf16. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada; el comando de demo de tt-transformers incluye una prueba de rendimiento con batch-1, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Llama-3.1-8B-Instruct-Tenstorrent-Tensix (BFP8/BFP4) | 8,03B | no disponible | BFP8 / BFP4 | llama3.1 | Hugging Face, orientado a NPU Tensix |
| meta-llama/Llama-3.1-8B-Instruct | 8,03B | no disponible en esta ficha | bf16 original | llama3.1 | Hugging Face, GPU/CPU |
| Cuantizaciones GGUF/GPTQ de Llama 3.1 8B Instruct | 8,03B | no disponible | Q4_K_M, GPTQ, etc. | llama3.1 | Hugging Face, GPU/CPU |

La comparativa se limita al modelo base y a cuantizaciones genéricas; no se dispone de datos de rendimiento de tareas para comparar directamente con alternativas.

## Limitaciones y advertencias

- El modelo hereda los sesgos y riesgos de alucinación del Llama 3.1 8B Instruct original; la cuantización BFP puede ampliar ligeramente la degradación, especialmente en BFP4 (KL media de 0,02282 frente a 0,00085 en BFP8).
- La licencia Llama 3.1 Community License impone restricciones de uso comercial y una política de uso aceptable; es necesario revisar LICENSE y USE_POLICY.md antes de desplegar en producción.
- El soporte de hardware está limitado a Tenstorrent Tensix con tt-metal v0.81.1; no se documenta compatibilidad con CUDA, ROCm ni CPU más allá de la carga en bf16 con transformers.
- La longitud de contexto no se especifica en esta ficha; debe consultarse la model card del modelo base.
- Los idiomas declarados son en, de, fr, it, pt, hi, es y th; el coreano se usa en la evaluación KL pero no figura en la lista de idiomas soportados.
- El repositorio tiene 282 descargas y 1 like, por lo que la validación comunitaria es muy limitada.
- No se publican benchmarks de tareas (MMLU, HumanEval, GSM8K) que permitan comparar la calidad frente a otras cuantizaciones.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-Tenstorrent-Tensix-BFP8
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Código de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Repositorio tt-metal: https://github.com/tenstorrent/tt-metal
- Benchmarks: BENCHMARKS.md (en el repositorio de Hugging Face)
- Licencia: LICENSE y USE_POLICY.md (en el repositorio de Hugging Face)
