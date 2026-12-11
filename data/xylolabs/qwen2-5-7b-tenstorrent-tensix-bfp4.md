# Xylolabs/Qwen2.5-7B-Tenstorrent-Tensix-BFP4

## Resumen

Qwen2.5-7B-Tenstorrent-Tensix-BFP4 es una cuantización del modelo Qwen2.5-7B de Qwen (Alibaba) realizada por Xylolabs para su ejecución sobre aceleradores Tenstorrent Tensix (NPUs). El modelo base es un transformer decoder-only de 7.615.616.512 parámetros entrenado por el equipo Qwen, publicado originalmente en septiembre de 2024 bajo licencia Apache 2.0. Esta versión aplica cuantización de bloque en coma flotante (block floating point, BFP) en formatos bfloat4_b y bfloat8_b propios de la arquitectura Tensix, empaquetando los pesos como tiles nativos del hardware.

El interés de esta ficha reside en que es un ejemplo de cuantización orientada a hardware específico: no busca un GGUF genérico, sino pesos que cargan directamente en las NPUs Tensix mediante tt-metal y ttnn, con métricas de divergencia KL frente al modelo BF16 original publicadas por el autor. El repositorio incluye dos niveles de precisión (BFP4 y BFP8) y variantes empaquetadas en tiles.

Es relevante para desarrolladores que trabajan con hardware Tenstorrent (tarjetas Grayskull, Wormhole) y necesitan desplegar un modelo de 7B con huella de memoria reducida (6,26 GB en BFP4 frente a los ~15 GB en BF16) manteniendo una calidad medible. Al ser el modelo base sin ajuste de instrucciones, está pensado para continuación de texto y como punto de partida para fine-tuning, no para uso conversacional directo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | bfloat4_b (MLP), bfloat8_b (atencion y MLP), bf16 para el resto; carpetas bfp4, bfp4-packed, bfp8, bfp8-packed |
| Idiomas soportados | en (segun la model card); el modelo base Qwen2.5 es multilingue |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (incluye variantes empaquetadas como tiles Tensix) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-7B, un transformer decoder-only con atención por ventanas deslizantes combinada con atención completa, normalización RMSNorm, activación SwiGLU y embeddings de tipo rotary (RoPE). Los detalles exactos de entrenamiento del modelo base (número de tokens, composición del corpus, fases de RLHF/DPO) no se incluyen en la información proporcionada; la model card únicamente remite al blog y al informe técnico de Qwen2.5.

La contribución de Xylolabs es la cuantización BFP: los pesos de las capas MLP se almacenan en bfloat4_b y los de atención en bfloat8_b, mientras que el resto de tensores permanece en bf16. La divergencia KL media frente al modelo BF16 se reporta como 0,05152 para BFP4 y 0,00133 para BFP8, medida sobre 8.184 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano). Las variantes `-packed` almacenan los mismos valores como bytes de tiles Tensix y requieren tensix-runner 1cd8d64 o posterior; el autor verifica que son idénticas tensor a tensor salvo el signo del cero (-0.0 se carga como +0.0).

## Capacidades

- Generación de texto por continuación (modelo preentrenado, no ajustado a instrucciones).
- Razonamiento y conocimiento general heredados de Qwen2.5-7B.
- Generación de código y matemáticas (capacidades del modelo base, no verificadas en esta cuantización).
- Soporte de tool calling y function calling: no disponible en esta versión (requiere el modelo base ajustado a instrucciones).
- Capacidades de agente y razonamiento multi-paso: no disponible en esta versión.
- Multilingüismo: la model card declara solo inglés, aunque el modelo base Qwen2.5 soporta varios idiomas; la evaluación KL incluye coreano.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- Despliegue en hardware Tenstorrent: cargar los pesos BFP4 o BFP8 directamente en NPUs Tensix mediante tt-metal y ttnn, aprovechando el empaquetado en tiles para evitar conversiones en tiempo de ejecución.
- Investigación en cuantización: comparar la divergencia KL de BFP4 (0,05152) frente a BFP8 (0,00133) sobre el mismo modelo base para estudiar el impacto de la precisión en capas MLP y de atención.
- Generación de texto en entornos con memoria limitada: los 6,26 GB del formato BFP4 permiten alojar un modelo de 7B en aceleradores con DRAM reducida, frente a los ~15 GB en BF16.
- Punto de partida para fine-tuning: al ser un modelo preentrenado, sirve como base para ajuste supervisado o DPO en tareas específicas antes de volver a cuantizar.
- Evaluación de pipelines de serving sobre Tensix: usar el formato empaquetado con tensix-runner para medir latencia y throughput reales del hardware con un modelo de referencia conocido.
- Reproducción de benchmarks de cuantización: el repositorio incluye BENCHMARKS.md con comparativas frente a rivales, útil para validar metodologías de evaluación de precisión.

## Benchmarks y rendimiento

| Formato | Tamano empaquetado (GB) | KL media frente a BF16 |
|---|---|---|
| BFP4 (`bfp4/`) | 6,262 | 0,05152 |
| BFP4 empaquetado (`bfp4-packed/`) | 6,269 | 0,05152 |
| BFP8 (`bfp8/`) | 9,114 | 0,00133 |
| BFP8 empaquetado (`bfp8-packed/`) | 9,121 | 0,00133 |

La KL se calcula sobre 8.184 posiciones de WikiText-2 test y Wikipedia en coreano. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/DRAM estimada: 6,26 GB para BFP4 y 9,11 GB para BFP8 en formato empaquetado; el repo completo ocupa 40,4 GB.
- Hardware objetivo: NPUs Tenstorrent Tensix (Grayskull, Wormhole) con tt-metal v0.81.1 y ttnn; tt-transformers requiere `--use_hf_rope`.
- GPU consumer: los pesos en safetensors pueden cargarse en GPUs con suficiente memoria (una RTX 4090 de 24 GB aloja el modelo en bf16), pero la cuantización BFP está pensada para Tensix, no para CUDA.
- Opciones de despliegue: tt-metal/ttnn, tt-forge, tensix-runner (versión 1cd8d64 o posterior) y transformers para carga en bf16.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs Qwen2.5-7B-Tenstorrent-Tensix-BFP4 | 7,6 B | no disponible | BFP4/BFP8 | Apache 2.0 | Tenstorrent Tensix |
| Qwen/Qwen2.5-7B (base) | 7,6 B | no disponible | bf16 | Apache 2.0 | GPU/CPU genéricas |
| Qwen2.5-7B-Instruct | 7,6 B | no disponible | bf16, GPTQ, AWQ | Apache 2.0 | GPU/CPU genéricas |

La comparativa se limita a variantes del mismo modelo base porque la información disponible no incluye datos de rendimiento frente a otras familias. La diferencia clave de esta versión es el formato BFP orientado a Tensix y sus métricas KL publicadas.

## Limitaciones y advertencias

- Modelo preentrenado: no está ajustado a instrucciones, por lo que no debe usarse directamente en tareas conversacionales sin fine-tuning.
- Idioma declarado: solo inglés en la model card; el comportamiento en castellano no está verificado.
- La cuantización BFP4 introduce una divergencia KL de 0,05152, notablemente superior a la de BFP8 (0,00133); puede degradar tareas sensibles a la precisión numérica.
- Riesgo de alucinación inherente al modelo base, no evaluado en esta versión.
- Sesgos: no se documentan análisis de sesgo en la información proporcionada.
- Dependencia de hardware: los formatos empaquetados requieren tensix-runner y tt-metal específicos; no son portables a otras plataformas sin conversión.
- Licencia Apache 2.0 permite uso comercial, pero las modificaciones deben reflejarse en NOTICE según indica el autor.
- El repositorio completo ocupa 40,4 GB, lo que puede complicar su descarga y almacenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B
- Repositorio de código: https://github.com/XylolabsInc/tensix-bfp-gptq
- tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/1cd8d64fb829993e939e63bf24aa222678e4f3c6
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Blog de Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
- Informe técnico Qwen2: https://arxiv.org/abs/2407.10671
