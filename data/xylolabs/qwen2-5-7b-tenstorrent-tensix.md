# Xylolabs/Qwen2.5-7B-Tenstorrent-Tensix

## Resumen

Qwen2.5-7B-Tenstorrent-Tensix es una versión cuantizada del modelo Qwen2.5-7B de Alibaba Qwen, publicada por Xylolabs y optimizada para su ejecución en aceleradores Tensix de Tenstorrent (NPUs). El modelo conserva la arquitectura y los pesos del transformer denso original de 7.600 millones de parámetros, pero reformatea las matrices de atención y MLP en formatos de coma flotante por bloques (block floating point, BFP) de 4 y 8 bits, nativos del hardware Tensix.

La relevancia de esta ficha radica en que no se trata de una cuantización genérica para GPU, sino de un empaquetado específico para el stack tt-metal/ttnn de Tenstorrent, con dos variantes de precisión (BFP4 y BFP8) y dos representaciones de almacenamiento (rejilla y empaquetada en tiles Tensix). El repositorio incluye scripts de empaquetado y verificación, además de métricas de divergencia KL frente al modelo en BF16, lo que permite evaluar la pérdida de calidad de forma objetiva.

El modelo base Qwen2.5-7B es un transformer decoder-only con 7.600 millones de parámetros y 32.000 tokens de contexto, entrenado sobre un corpus multilingüe (principalmente inglés y chino). Esta versión cuantizada mantiene la licencia Apache 2.0 y está pensada para despliegues en hardware Tenstorrent, no para inferencia convencional en GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen2.5) |
| Parametros totales | 7.600 millones (modelo base Qwen2.5-7B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.000 tokens (heredada del modelo base Qwen2.5-7B) |
| Tipos de cuantizacion | BFP4 (MLP bfloat4_b, atención bfloat8_b, resto bf16) y BFP8 (atención y MLP bfloat8_b, resto bf16) |
| Idiomas soportados | Inglés (etiqueta declarada); el modelo base soporta además chino y otros idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (rejilla y empaquetado en tiles Tensix) |

## Arquitectura y entrenamiento

El modelo base Qwen2.5-7B es un transformer decoder-only denso con 7.600 millones de parámetros, atención multi-cabeza con RoPE, normalización RMSNorm y activación SwiGLU en las capas MLP. Fue entrenado por el equipo Qwen sobre un corpus de aproximadamente 18 billones de tokens, con una fase posterior de ajuste supervisado y optimización por preferencias (DPO) para alineamiento. Esta versión de Xylolabs no reentrena el modelo: parte de los pesos publicados de Qwen2.5-7B y aplica una cuantización post-entrenamiento con un esquema de coma flotante por bloques (BFP) compatible con el hardware Tensix.

La innovación técnica principal es el uso de bfloat4_b y bfloat8_b, formatos de bloque propios de Tenstorrent que comparten exponente entre grupos de valores y almacenan mantisas reducidas. Xylolabs publica métricas de divergencia KL frente al modelo en BF16 sobre 8.184 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano): 0,05152 para BFP4 y 0,00133 para BFP8. El repositorio incluye los scripts `pack_tensix.py` y `verify_grid.py` para empaquetar y verificar los tensores, y las carpetas `bfp4-packed/` y `bfp8-packed/` contienen los mismos pesos almacenados como tiles Tensix listos para cargar con tensix-runner.

## Capacidades

- Generación de texto autoregresiva en inglés (modelo preentrenado, no ajustado a instrucciones).
- Continuación de texto y modelado de lenguaje; no se comporta como asistente conversacional sin un ajuste posterior.
- Razonamiento y conocimiento general heredados de Qwen2.5-7B, con degradación controlada por la cuantización BFP.
- Soporte de contexto largo de hasta 32.000 tokens, útil para documentos extensos.
- Capacidades multilingües del modelo base (inglés y chino principalmente), aunque la etiqueta del repositorio solo declara inglés.
- No incluye tool calling ni function calling de forma nativa en esta versión preentrenada.
- No incorpora modo de razonamiento explícito ni etiquetas think.
- No dispone de capacidades de visión ni audio.

## Casos de uso

- Despliegue en hardware Tenstorrent: el modelo está empaquetado para NPUs Tensix con tt-metal y ttnn, por lo que es adecuado para entornos que ya cuentan con aceleradores Tenstorrent y buscan ejecutar un LLM de 7B sin GPU convencional.
- Investigación en cuantización BFP: los formatos bfloat4_b y bfloat8_b y las métricas KL publicadas permiten estudiar el impacto de la precisión reducida en la calidad del modelo dentro del ecosistema Tensix.
- Generación de texto en lote: al ser un modelo preentrenado, encaja en pipelines de continuación de texto, aumento de datos o generación de borradores donde no se requiere alineamiento conversacional.
- Prototipado en entornos de bajo consumo: la variante BFP4 ocupa 6,26 GB empaquetada, lo que facilita pruebas en dispositivos con memoria limitada frente a los 9,11 GB de BFP8.
- Evaluación comparativa de precisión: las carpetas bfp4 y bfp8 permiten medir la degradación (KL de 0,05152 frente a 0,00133) y elegir el equilibrio entre tamaño y fidelidad para una tarea concreta.
- Integración en el stack tt-forge: el modelo puede formar parte de flujos de compilación y despliegue de Tenstorrent para aplicaciones de inferencia de texto en producción interna.

## Benchmarks y rendimiento

La información proporcionada solo incluye métricas de divergencia KL frente al modelo en BF16, no resultados de benchmarks estándar (MMLU, HumanEval, GSM8K).

| Variante | Tamano empaquetado (GB) | KL medio frente a BF16 |
|---|---|---|
| BFP4 (`bfp4/`) | 6,262 | 0,05152 |
| BFP4 empaquetado (`bfp4-packed/`) | 6,269 | 0,05152 |
| BFP8 (`bfp8/`) | 9,114 | 0,00133 |
| BFP8 empaquetado (`bfp8-packed/`) | 9,121 | 0,00133 |

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido convencional; el modelo está pensado para memoria DRAM de NPUs Tensix. El tamaño empaquetado es de 6,26 GB (BFP4) y 9,11 GB (BFP8).
- GPU recomendadas: no es un modelo orientado a GPU; para ejecución en GPU se requeriría el modelo base Qwen2.5-7B en BF16 (aproximadamente 15 GB) o una cuantización GGUF/AWQ equivalente.
- Cabe en GPU de consumo: la variante BFP4 podría cargarse en GPUs con 8 GB o más si se convierte a un formato estándar, pero el formato Tensix no es directamente compatible con CUDA.
- Opciones de despliegue: tt-metal v0.81.1 con tt-transformers y `--use_hf_rope`, tensix-runner (commit 1cd8d64 o posterior) para las carpetas empaquetadas, y transformers con `dtype="bfloat16"` para inspección o conversión.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Qwen2.5-7B-Tenstorrent-Tensix (BFP4/BFP8) | 7,6 B | 32.000 | safetensors Tensix | Apache 2.0 | NPU Tensix |
| Qwen2.5-7B (base) | 7,6 B | 32.000 | safetensors BF16 | Apache 2.0 | GPU/CPU |
| Qwen2.5-7B-Instruct | 7,6 B | 32.000 | safetensors BF16 | Apache 2.0 | GPU/CPU |
| Otras cuantizaciones de Qwen2.5-7B (GGUF, AWQ, GPTQ) | 7,6 B | 32.000 | GGUF, safetensors | Apache 2.0 | CPU/GPU |

La comparativa directa con cuantizaciones GGUF o AWQ no está disponible en la información proporcionada; las diferencias principales son el formato BFP específico de Tensix y las métricas KL publicadas.

## Limitaciones y advertencias

- El modelo es preentrenado, no ajustado a instrucciones: no debe usarse como asistente conversacional sin un ajuste adicional.
- La cuantización BFP4 introduce una divergencia KL de 0,05152 frente a BF16, lo que puede degradar tareas sensibles a la precisión numérica.
- El formato de pesos está diseñado para hardware Tensix; no es directamente ejecutable en GPU o CPU sin conversión.
- La etiqueta de idioma solo declara inglés, aunque el modelo base soporta chino y otros idiomas; el rendimiento multilingüe puede variar.
- Riesgo de alucinación inherente al modelo base Qwen2.5-7B, no mitigado por esta cuantización.
- La licencia Apache 2.0 permite uso comercial, pero se deben conservar los avisos de cambios recogidos en NOTICE.
- Requiere versiones específicas de tt-metal (v0.81.1) y tensix-runner, lo que limita la portabilidad.
- No se han publicado benchmarks estándar de calidad en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B
- Repositorio de código: https://github.com/XylolabsInc/tensix-bfp-gptq
- tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/1cd8d64fb829993e939e63bf24aa222678e4f3c6
- Documentación Tenstorrent: https://docs.tenstorrent.com
- Blog Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
- Paper Qwen2: https://arxiv.org/abs/2407.10671
- Benchmarks completos: BENCHMARKS.md en el repositorio de Hugging Face
