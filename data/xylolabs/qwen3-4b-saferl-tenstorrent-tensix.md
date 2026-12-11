# Xylolabs/Qwen3-4B-SafeRL-Tenstorrent-Tensix

## Resumen

Qwen3-4B-SafeRL-Tenstorrent-Tensix es una versión cuantizada del modelo Qwen3-4B-SafeRL de Alibaba Qwen, adaptada específicamente para su ejecución en aceleradores NPU Tensix de Tenstorrent. La publicación corre a cargo de Xylolabs, que aplica su pipeline de cuantización por bloques de coma flotante (block-floating-point, BFP) sobre los pesos originales en bf16 para generar variantes en bfloat4_b y bfloat8_b compatibles con el stack tt-metal/ttnn.

El modelo base, Qwen3-4B-SafeRL, es una variante alineada en seguridad de Qwen3-4B, entrenada con aprendizaje por refuerzo usando una señal de recompensa procedente de Qwen3Guard-Gen. Esta cuantización mantiene la licencia Apache 2.0 y el pipeline de generación de texto del original, pero reorienta el artefacto hacia el despliegue en hardware Tensix en lugar de GPU convencionales.

La relevancia de esta ficha radica en que documenta un caso poco habitual: un modelo de lenguaje de 4.000 millones de parámetros empaquetado en formatos propietarios de una NPU (tiles Tensix), con métricas de divergencia KL frente a bf16 publicadas por el autor. El repositorio ocupa 22,8 GB e incluye cuatro carpetas (bfp4, bfp4-packed, bfp8, bfp8-packed) con distintos compromisos entre tamaño y fidelidad numérica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-4B) |
| Parametros totales | 4.000 millones (aproximado, según modelo base Qwen3-4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | bfloat4_b (BFP4) y bfloat8_b (BFP8) sobre el decoder; resto en bf16 |
| Idiomas soportados | en, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con empaquetado adicional en tiles Tensix para las variantes `-packed`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen3-4B original: un transformer decoder-only denso de aproximadamente 4.000 millones de parámetros. Sobre esa base, Qwen3-4B-SafeRL aplica un proceso de aprendizaje por refuerzo con una función de recompensa derivada de Qwen3Guard-Gen, orientado a reforzar la robustez frente a peticiones problemáticas. Xylolabs no reentrena el modelo, sino que cuantiza los pesos del decoder a formatos de bloque flotante propios de Tensix (bfloat4_b y bfloat8_b), dejando el resto de tensores en bf16.

La innovación técnica del artefacto es el pipeline de cuantización BFP con empaquetado en tiles Tensix. El autor publica la divergencia KL media frente a bf16 sobre 16.240 posiciones evaluadas con textos en inglés y coreano (cuatro fragmentos de cada uno, en formato raw y chat): 0,0672 para BFP4 y 0,00115 para BFP8. Las carpetas `-packed` contienen los mismos valores almacenados como bytes de tile Tensix y requieren tensix-runner 1cd8d64 o posterior para cargarse; el autor verifica que los valores coinciden tensor a tensor con las carpetas sin empaquetar, salvo el signo del cero (-0.0 se carga como +0.0).

## Capacidades

- Generación de texto y razonamiento conversacional, heredados del modelo base Qwen3-4B-SafeRL.
- Alineamiento de seguridad reforzado mediante RL con recompensa de Qwen3Guard-Gen, orientado a reducir respuestas dañinas.
- Soporte de plantilla de chat con control de modo de pensamiento: la model card muestra `enable_thinking=False` en el ejemplo de uso, lo que implica que el tokenizador acepta la etiqueta de control de razonamiento (etiquetas think).
- Capacidades multilingües limitadas a inglés y coreano según los metadatos declarados.
- Ejecución en NPU Tensix mediante ttnn, con conversión directa de tensores a layout TILE y dtype bfloat4_b/bfloat8_b.
- Compatibilidad con Transformers 5.23.0 y PyTorch para inferencia en GPU/CPU sobre las carpetas BFP sin empaquetar.
- No se documentan en la información disponible capacidades de tool calling, function calling ni agentes multi-paso para esta variante.

## Casos de uso

- Despliegue en hardware Tenstorrent: el formato de tiles Tensix permite cargar los pesos directamente en NPU Tensix mediante ttnn, aprovechando la memoria DRAM del acelerador y evitando conversiones en tiempo de ejecución.
- Inferencia de bajo coste en entornos con NPU dedicada: la variante BFP4 (2,822 GB empaquetada) reduce el espacio en memoria frente a bf16, adecuada para servir un modelo de 4B en un acelerador con memoria limitada.
- Evaluación de fidelidad de cuantización: las métricas KL publicadas permiten comparar BFP4 y BFP8 frente a bf16 sobre textos en inglés y coreano, útil para decidir el formato según tolerancia a degradación.
- Generación de texto conversacional con filtro de seguridad: al estar alineado con Qwen3Guard-Gen, encaja en asistentes donde se prioriza reducir respuestas dañinas, siempre que el idioma sea inglés o coreano.
- Prototipado en Transformers: las carpetas `bfp4/` y `bfp8/` sin empaquetar se cargan con `AutoModelForCausalLM` en bf16, lo que permite validar la calidad antes de pasar al hardware Tensix.
- Investigación en cuantización BFP: el repositorio incluye `pack_tensix.py` y `verify_grid.py` (tensix-bfp-gptq v0.1.0), reutilizables para empaquetar y verificar otros modelos en el mismo formato.
- Pipeline de verificación numérica: el round-trip con `--device` permite comprobar que los valores empaquetados coinciden con los originales antes de desplegar en producción.

## Benchmarks y rendimiento

El autor publica métricas de divergencia KL frente a bf16, no benchmarks de tareas estándar (MMLU, HumanEval, GSM8K).

| Carpeta | Formato | Tamano (GB, empaquetado) | KL media vs bf16 |
|---|---|---|---|
| bfp4/ | Decoder bfloat4_b, resto bf16 | 2,822 | 0,067215654 |
| bfp4-packed/ | Igual que bfp4, en tiles Tensix | 3,612 | 0,067215654 |
| bfp8/ | Decoder bfloat8_b, resto bf16 | 4,639 | 0,001148298 |
| bfp8-packed/ | Igual que bfp8, en tiles Tensix | 5,428 | 0,001148298 |

La KL se calcula sobre 16.240 posiciones evaluadas con textos en inglés y coreano, en formato raw y chat. No se han publicado resultados de benchmarks de tareas en la información disponible.

## Requisitos de hardware

- VRAM estimada: la variante BFP4 sin empaquetar ocupa 2,822 GB en disco; en bf16 el modelo base de 4B requiere aproximadamente 8 GB de pesos, más overhead de activaciones y caché KV.
- GPU recomendadas: no especificadas por el autor; el ejemplo de Transformers usa `device_map="auto"` y `dtype="bfloat16"`, por lo que cabe en GPU consumer con 12-16 GB (RTX 4070/4080/4090) para las carpetas sin empaquetar.
- Hardware objetivo: NPU Tensix de Tenstorrent mediante ttnn y tt-metal; las carpetas `-packed` requieren tensix-runner 1cd8d64 o posterior.
- Opciones de despliegue: Transformers 5.23.0 con PyTorch para las carpetas BFP; ttnn para Tensix. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3-4B-SafeRL-Tenstorrent-Tensix | ~4B | no disponible | safetensors BFP4/BFP8 + tiles Tensix | Apache 2.0 | Cuantizado para NPU Tensix |
| Qwen/Qwen3-4B-SafeRL | ~4B | no disponible | safetensors bf16 | Apache 2.0 | Modelo base sin cuantizar |
| Qwen/Qwen3-4B | ~4B | no disponible | safetensors bf16 | Apache 2.0 | Modelo original sin alineamiento RL de seguridad |

La comparación se limita a la familia Qwen3-4B porque la información disponible no incluye datos de rendimiento frente a alternativas de otros autores. No se dispone de métricas de tareas para establecer diferencias de calidad más allá de la KL publicada.

## Limitaciones y advertencias

- Idiomas limitados a inglés y coreano según los metadatos; el rendimiento en castellano no está documentado y probablemente sea inferior.
- La cuantización BFP4 introduce una divergencia KL media de 0,0672 frente a bf16, notablemente superior a la de BFP8 (0,00115); puede degradar la calidad en tareas sensibles.
- El alineamiento de seguridad se basa en RL con Qwen3Guard-Gen y no garantiza la ausencia de respuestas dañinas; requiere filtros adicionales en producción.
- Riesgo de alucinación inherente a un modelo de 4B, no mitigado específicamente por esta variante.
- Las carpetas `-packed` solo se cargan con tensix-runner 1cd8d64 o posterior y están atadas al ecosistema Tensix; no son portables a GPU sin desempaquetar.
- El repositorio ocupa 22,8 GB, lo que obliga a descargar selectivamente la carpeta necesaria con `--include`.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar el NOTICE y citar la release original de Qwen/Qwen3-4B-SafeRL.
- No se documentan capacidades de tool calling ni de agentes; no debe asumirse su disponibilidad en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-SafeRL-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-SafeRL
- Modelo original Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Repositorio de código tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Tensix runner: https://github.com/XylolabsInc/tensix-runner/tree/1cd8d64fb829993e939e63bf24aa222678e4f3c6
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Benchmarks completos: https://huggingface.co/Xylolabs/Qwen3-4B-SafeRL-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Paper referenciado (arXiv:2510.14276): https://arxiv.org/abs/2510.14276
