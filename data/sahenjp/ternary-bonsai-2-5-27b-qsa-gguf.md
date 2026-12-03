# sahenjp/Ternary-Bonsai-2.5-27B-QSA-GGUF

## Resumen

Ternary-Bonsai-2.5-27B-QSA-GGUF es una cuantización ternaria de 2 bits del modelo Qwen3.8-27B (26.948.433.408 parámetros) publicada por el usuario sahenjp, que añade Qwen Sparse Attention (QSA, arXiv:2608.30320) a la familia Ternary-Bonsai-2.5-27B de PrismML. El resultado es un modelo de 27B que cabe en una sola GPU de 24 GB con 256K de contexto (15,85 GiB de VRAM pico) y en una GPU de 16 GB con 192K de contexto (13,23 GiB), manteniendo los pesos ternarios originales sin modificar.

La innovación principal es la incorporación de 80 tensores FP32 de indexación QSA (top_k=2048, block_size=4) destilados contra Ternary-Bonsai-2.5-27B, que permiten atención block-sparse con máscara cero sobre una arquitectura híbrida en la que 48 de las 64 capas son Gated DeltaNet de coste O(1). Esto reduce el crecimiento de VRAM al limitar la caché KV a las 16 capas de atención restantes.

El modelo está pensado para despliegue en llama.cpp con un parche de motor específico (rama `prism` de PrismML-Eng/llama.cpp), soporta decodificación especulativa mediante una cabeza MTP (Multi-Token Prediction) empaquetada y está orientado a cargas agénticas y de tool calling con contexto largo. Se distribuye en seis variantes GGUF (PTQ1_0, PQ2_0, Q2_0, con y sin MTP) bajo licencia Apache-2.0, con idiomas declarados inglés y japonés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: 64 capas, 48 Gated DeltaNet (O(1)) + 16 capas de atención con Qwen Sparse Attention (QSA) block-sparse |
| Parametros totales | 26.948.433.408 (≈27B) |
| Parametros activos | No disponible (no se declara como MoE) |
| Longitud de contexto | 256K (192K en GPU de 16 GB; 64K–96K en GPU de 12 GB) |
| Tipos de cuantizacion | Ternaria 2-bit: PTQ1_0 (1,75 bpw), PQ2_0 (2,13 bpw), Q2_0; caché KV en F16 y Q8_0 (rotada con Hadamard) |
| Idiomas soportados | Inglés (en), japonés (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (6 variantes, 5,78–7,56 GiB) + indexadores QSA en safetensors (200 MiB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-27B y hereda la cuantización ternaria de PrismML (Ternary-Bonsai-2.5-27B), que se preserva verbatim en las seis variantes GGUF. La modificación de sahenjp consiste en destilar 80 tensores FP32 de indexación QSA contra el modelo ternario original e integrarlos en el grafo, de modo que la atención de las 16 capas densas pasa a ser block-sparse con máscara cero (top_k=2048, block_size=4). Las 48 capas restantes son Gated DeltaNet con coste O(1), lo que explica que la VRAM escale solo con la caché KV de las 16 capas de atención.

El paquete incluye una cabeza MTP (Multi-Token Prediction) opcional para decodificación especulativa, con parámetros de control `--spec-type draft-mtp --spec-draft-n-max 2` y `--spec-draft-window`. El kernel QSA (`qsa-attn.cu`) no asigna el buffer denso `[n_kv, n_tokens]`, lo que habilita el contexto largo en hardware consumer. No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO en la información proporcionada. El script `scripts/bonsai_qsa_graft.py` permite injertar los indexadores de forma independiente.

## Capacidades

- Generación de texto conversacional multi-turno con ventana de hasta 256K tokens.
- Razonamiento de múltiples pasos y flujos agénticos con contexto largo sostenido.
- Tool calling / function calling (etiqueta `tool-calling` y `agentic` en el modelo).
- Decodificación especulativa mediante cabeza MTP empaquetada (hasta 128K de contexto recomendado).
- Soporte multilingüe limitado a inglés y japonés.
- Inferencia en CPU y CUDA mediante llama.cpp parcheado (kernel QSA block-sparse).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- No se declaran capacidades de visión, audio ni modo thinking explícito en la información disponible.

## Casos de uso

- Asistencia agéntica con contexto largo: el modelo puede mantener 256K tokens de historial y documentos en una sola GPU de 24 GB, adecuado para agentes que acumulan trazas de herramientas y resultados de búsqueda sin truncar.
- Análisis de repositorios y bases de código: con 192K de contexto en una T4 de 16 GB (13,23 GiB pico) se pueden cargar múltiples ficheros y mantener coherencia entre ellos en tareas de revisión o refactorización.
- Atención al cliente automatizada: conversaciones multi-turno con recuperación de documentos largos (manuales, políticas) caben en la ventana de 128K–256K con caché KV en Q8_0.
- Despliegue en hardware consumer: una RTX 3060 o 4070 de 12 GB soporta 64K–96K de contexto con ~8,6–9,9 GiB de VRAM, lo que permite prototipado local de agentes sin GPU de datacenter.
- Generación de código en pipelines: el soporte de tool calling y la decodificación MTP (36,6–86,5 tok/s según contexto) permiten integrarlo en flujos de CI/CD o asistentes de IDE con latencia aceptable.
- Procesamiento de documentos largos en japonés e inglés: resúmenes y extracción sobre contratos o informes extensos aprovechando la ventana de 256K y el soporte bilingüe declarado.
- Servicio de inferencia de bajo coste: al ocupar 5,78–7,56 GiB en disco y 15,85 GiB de VRAM pico a 256K, se pueden multiplexar varias instancias en una GPU de 48 GB (L40S/A6000).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible. Sí se publican métricas de throughput y VRAM medidas en una sola GPU con PTQ1_0 (`-ngl 999 -fa on -np 1 -b 512 -ub 512`):

| GPU | Contexto práctico | VRAM pico (PTQ1_0) | Decode medido (tok/s) |
|---|---:|---:|---:|
| 12 GB (RTX 3060 / 4070) | 64K–96K | ~8,6–9,9 GiB | No disponible (escala con ancho de banda) |
| 16 GB (Tesla T4, sm_75) | 128K–192K | 10,77 GiB (128K) / 13,23 GiB (192K) | 23,18 (128K) / 21,51 (192K) |
| 24 GB (A10G / RTX 3090 / 4090) | 256K | 15,85 GiB (256K) | 44,06 (256K en A10G) |
| 48 GB (L40S / A6000) | 256K | 16,04 GiB (Q8_0 a 256K) | 58,09 (256K, 2.224 PP) |

Aceleración declarada frente a atención densa: 2,36x en decode y 1,55x en prefill a 256K; 4,32x en decode a 128K en GPU de 16 GB. Con MTP activo en T4: 36,6–44,3 tok/s entre 8K y 64K; en GPU de 24 GB: 50,4–86,5 tok/s entre 8K y 128K.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Ternary-Bonsai-2.5-27B-QSA (este) | 27B | 256K | Ternaria 2-bit + QSA | Apache-2.0 | GGUF en HF, requiere llama.cpp parcheado |
| prism-ml/Ternary-Bonsai-2.5-27B-GGUF (base) | 27B | No disponible | Ternaria 2-bit | No disponible en la información | GGUF en HF |
| Qwen/Qwen3.8-27B (modelo original) | 27B | No disponible | BF16 | No disponible en la información | Pesos en HF |
| higa2515/Qwen3.8-27B-QSA-BF16 | 27B | No disponible | BF16 + QSA | No disponible en la información | Safetensors en HF |

La comparativa se limita a los modelos de la cadena de derivación; no se dispone de datos de benchmarks que permitan comparar calidad frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- Requiere un parche de motor no upstream: llama.cpp estándar no ejecuta GGUFs QSA; hay que aplicar `patches/bonsai-qsa-engine.patch` sobre la rama `prism` de PrismML-Eng/llama.cpp y recompilar con CUDA Toolkit 12+ (o CPU).
- Idiomas limitados a inglés y japonés; el rendimiento en castellano no está declarado ni medido.
- La cuantización ternaria de 2 bits implica una pérdida de calidad frente al modelo BF16 original que no se cuantifica en la información disponible.
- Riesgo de alucinación inherente a modelos de 27B cuantizados; no se documentan evaluaciones de fidelidad.
- La cabeza MTP no se recomienda a 256K (conviene omitirla o usar `--spec-draft-window`), lo que reduce el throughput en el extremo de contexto.
- La ventana práctica depende fuertemente de la VRAM: 12 GB limita a 64K–96K, muy por debajo de los 256K nominales.
- Aunque la licencia es Apache-2.0, las licencias de los modelos base (Qwen3.8-27B, Ternary-Bonsai-2.5-27B) no se detallan en la información proporcionada; conviene verificarlas antes de uso comercial.
- El repositorio ocupa 44 GB y contiene seis variantes; es necesario descargar solo la variante deseada y verificar con `SHA256SUMS`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sahenjp/Ternary-Bonsai-2.5-27B-QSA-GGUF
- Paper QSA: https://arxiv.org/abs/2608.30320
- Modelo base ternario: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF
- Modelo original: https://huggingface.co/Qwen/Qwen3.8-27B
- Variante BF16 con QSA: https://huggingface.co/higa2515/Qwen3.8-27B-QSA-BF16
- Motor llama.cpp parcheado: https://github.com/PrismML-Eng/llama.cpp (rama `prism`)
- README en japonés: README.ja.md (en el repositorio del modelo)
