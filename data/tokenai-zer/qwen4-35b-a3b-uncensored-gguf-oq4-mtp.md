# TokenAI-zer/Qwen4-35B-A3B-Uncensored-GGUF-oQ4-mtp

## Resumen

Qwen4-35B-A3B-Uncensored-GGUF-oQ4-mtp es una cuantización no oficial en formato oMLX oQ4 del modelo Qwen4-35B-A3B Uncensored en BF16 publicado por AtomicChat, empaquetada por el usuario independiente TokenAI-zer para Apple Silicon. El modelo subyacente es un transformer de tipo MoE con arquitectura Qwen4MoeForConditionalGeneration, 40 capas, 256 expertos enrutados con top-8 más un experto compartido, y capacidad de visión (pipeline image-text-to-text). El checkpoint cuantizado ocupa 32,82 GiB y conserva tanto el codificador visual como la cabeza MTP del modelo original.

La relevancia de esta variante es práctica: reduce el peso del modelo base a 4,958 bits efectivos por peso (4,80 en el modelo de lenguaje) manteniendo la cabeza MTP para decodificación especulativa Lightning MTP en oMLX, lo que permite ejecutar un modelo de gran tamaño en hardware Apple Silicon con memoria unificada. En las pruebas del autor alcanza 129,1 tok/s de media en decodificación sobre un M5 Max.

Es importante señalar que se trata de una cuantización de terceros, no oficial de Qwen ni de Alibaba Cloud, y que el modelo base es una variante "uncensored" (sin los filtros de alineamiento del modelo original), lo que tiene implicaciones directas para su uso en producción. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4MoeForConditionalGeneration (MoE híbrido: Gated DeltaNet y Qwen Sparse Attention en proporción 3:1), 40 capas |
| Parametros totales | 56.823.261.843 (56,82B) |
| Parametros activos | top-8 de 256 expertos enrutados más 1 experto compartido (número exacto de parámetros activos no disponible) |
| Longitud de contexto | 1.048.576 tokens según config; el contexto usable depende de la memoria disponible |
| Tipos de cuantizacion | oMLX oQ4 (Affine 4-bit grupo 64 dominante, con mezcla de 4/5/6/8 bits y BF16 en el codificador visual); variante hermana oQ8-mtp disponible |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors MLX (7 shards, 32,80 GiB); el repo base incluye también GGUF, FP8 y NVFP4 |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 40 capas que combina dos mecanismos de atención: Gated DeltaNet y Qwen Sparse Attention, intercalados en proporción 3:1. El tamaño oculto es de 2048 y la capa MoE cuenta con 256 expertos enrutados (top-8) más un experto compartido. Incluye una tabla de embeddings n-gram en la capa 2 (20,48B de pesos lógicos) y una cabeza MTP (multi-token prediction) de una capa y 0,859B de parámetros, pensada para decodificación especulativa. El codificador visual aporta 0,447B de parámetros en BF16.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo original. La model card del autor de la cuantización no detalla el proceso de entrenamiento del modelo base. Como referencia de fidelidad, AtomicChat reporta para su checkpoint BF16 fusionado un 89,392% de acuerdo top-1 y un KL medio de 0,09548 frente al modelo Qwen BF16 original. La cuantización oQ4 es con pérdida (lossy) y aplica ajustes de cuantización diferenciados por componente: el modelo de lenguaje usa Affine 4-bit grupo 64 (4,80 bits/peso), la tabla n-gram Affine 4-bit grupo 32 (5,00 bits/peso) y el codificador visual se mantiene en BF16 (16 bits/peso).

## Capacidades

- Generación de texto y razonamiento, con modo de razonamiento configurable mediante `reasoning_effort` (en las pruebas se usa `low`).
- Generación de código: en el test de velocidad produce funciones Python con type hints, docstring y tests de pytest.
- Capacidades de visión: pipeline image-text-to-text, con codificador visual conservado en BF16.
- Decodificación especulativa mediante la cabeza MTP y Lightning MTP de oMLX, con tasas de aceptación de borradores del 72,8% al 79,9% en las pruebas publicadas.
- Soporte multilingüe limitado a inglés y chino.
- Variante "uncensored": el modelo base ha sido modificado para reducir los filtros de rechazo del modelo original.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking: la model card no detalla etiquetas think explícitas; el razonamiento se controla vía `reasoning_effort`.

## Casos de uso

- Asistencia de código en local sobre Mac: el modelo genera funciones con type hints, docstrings y tests, y su ventana de contexto de 1.048.576 tokens permite cargar repositorios completos o varios ficheros en una sola sesión, algo útil para refactorizaciones guiadas.
- Prototipado de agentes con contexto largo: la ventana de contexto configurada admite conversaciones multi-turno muy extensas o documentos largos; conviene validar el contexto real usable según la memoria unificada del equipo.
- Procesamiento de documentos con imagen: al conservar el codificador visual, puede describir o extraer información de capturas, diagramas o páginas escaneadas en flujos image-text-to-text.
- Inferencia en estación de trabajo Apple Silicon: con 32,82 GiB de directorio y 129,1 tok/s de media en M5 Max, es viable para asistentes interactivos locales sin GPU dedicada.
- Generación de texto en inglés y chino: adecuado para tareas de redacción o traducción entre ambos idiomas, los únicos declarados.
- Investigación sobre cuantización y decodificación especulativa: la variante incluye métricas de aceptación MTP y comparativa oQ4/oQ8, útil para estudiar el equilibrio entre bits por peso y velocidad en oMLX.
- Experimentación con modelos sin alineamiento: para estudios de comportamiento, red teaming o evaluación de sesgos, dado el carácter uncensored del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos publicados son de fidelidad del checkpoint base y de velocidad de decodificación.

| Metrica | Valor |
|---|---|
| Acuerdo top-1 del BF16 fusionado de AtomicChat frente al Qwen original | 89,392% |
| KL medio del BF16 fusionado frente al Qwen original | 0,09548 |
| Decode speed oQ4-mtp (media de 3 ejecuciones) | 129,1 tok/s (rango 106-154) |
| Decode speed oQ8-mtp (media de 3 ejecuciones) | 102,2 tok/s (rango 84-127) |
| Borradores MTP aceptados, oQ4-mtp | 72,8% / 79,9% / 78,1% |
| Borradores MTP aceptados, oQ8-mtp | 69,9% / 79,6% / 77,8% |

Condiciones del test: MacBook Pro con Apple M5 Max (18 núcleos CPU, 40 núcleos GPU, 128 GB de memoria unificada), macOS 27.2.1, oMLX 0.8.6rc1, `reasoning_effort=low`, `max_tokens=4096`, Lightning MTP activado. Son pruebas cortas de una sola petición; el propio autor advierte que un benchmark completo debería evaluar también precisión y contexto largo.

## Requisitos de hardware

- Almacenamiento: 32,82 GiB (35,24 GB) para el directorio del modelo; la variante oQ8-mtp requiere 57,82 GiB (62,08 GB).
- Memoria: el modelo necesita memoria unificada suficiente para los pesos más el contexto; el autor no publica una cifra mínima, pero con 128 GB ejecuta oQ4 con la tabla n-gram residente y oQ8 con la tabla mapeada desde SSD.
- Hardware objetivo: Apple Silicon con oMLX 0.8.6rc1 o superior y Trust Remote Code activado; el autor no declara compatibilidad con GPUs NVIDIA.
- Cabe en GPU de consumo: no disponible; el formato es MLX safetensors y la librería declarada es mlx, orientada a Apple Silicon.
- Opciones de despliegue: oMLX (versión mínima 0.8.6rc1) con Trust Remote Code; requiere `tiktoken`, que oMLX incluye. No se indica soporte para vLLM, llama.cpp, Ollama o TGI en esta variante.
- Throughput: 129,1 tok/s de media en decodificación (oQ4-mtp) y 102,2 tok/s (oQ8-mtp) en M5 Max con Lightning MTP.
- Nota operativa: el tokenizador y el renderizado de chat ejecutan código Python incluido en el repositorio (`tokenization_qwen4.py`, `encoding_qwen4.py`), por lo que es obligatorio activar Trust Remote Code antes de cargar el modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-oQ4-mtp (este) | 56,82B totales, MoE top-8/256 | 1.048.576 tokens (config) | oQ4, 4,958 bits/peso, 32,82 GiB | apache-2.0 | Hugging Face, formato MLX |
| Qwen4-35B-A3B-Uncensored-oQ8-mtp | 56,82B totales, MoE top-8/256 | 1.048.576 tokens (config) | oQ8, 8,736 bits/peso, 57,82 GiB | apache-2.0 | Hugging Face, formato MLX |
| AtomicChat/Qwen4-35B-A3B-Uncensored (BF16 y GGUF/FP8/NVFP4) | 56,82B totales, MoE top-8/256 | 1.048.576 tokens (config) | BF16, FP8, NVFP4, GGUF | apache-2.0 | Hugging Face |

Rendimiento comparado: solo se dispone de la velocidad de decodificación entre oQ4 (129,1 tok/s) y oQ8 (102,2 tok/s); no hay datos de calidad comparada entre variantes ni frente al BF16. Para el modelo base no se han publicado benchmarks de tareas en la información disponible.

## Limitaciones y advertencias

- Modelo "uncensored": el base ha reducido los filtros de alineamiento, por lo que puede generar contenido que los modelos alineados rechazarían; requiere moderación externa en cualquier despliegue público.
- Cuantización con pérdida: oQ4 degrada la fidelidad respecto al BF16; el autor no publica métricas de calidad de esta variante frente al original.
- Idiomas limitados a inglés y chino; no se declara soporte de castellano.
- Contexto: aunque la configuración declara 1.048.576 tokens, el contexto usable depende de la memoria disponible y no se han publicado pruebas de contexto largo.
- Requiere Trust Remote Code: el tokenizador y el renderizado de chat ejecutan código Python del repositorio, lo que implica un riesgo de seguridad que debe evaluarse antes de usar en producción.
- Compatibilidad restringida: formato MLX y librería mlx, pensado para Apple Silicon con oMLX 0.8.6rc1 o superior; no se documenta soporte en otros runtimes.
- Es una cuantización no oficial de un tercero independiente de AtomicChat, Qwen y Alibaba Cloud; no hay garantía de soporte ni de mantenimiento.
- Sin benchmarks de tareas publicados (MMLU, HumanEval, GSM8K) ni datos de tool calling o comportamiento agéntico.
- Riesgo de alucinación: no cuantificado en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base y el cumplimiento de las condiciones de Trust Remote Code.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/TokenAI-zer/Qwen4-35B-A3B-Uncensored-GGUF-oQ4-mtp
- Variante oQ8-mtp: https://huggingface.co/TokenAI-zer/Qwen4-35B-A3B-Uncensored-GGUF-oQ8-mtp
- Modelo base (AtomicChat): https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Pesos BF16 del modelo base: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF/tree/95e7771c7eddf10c46201b6f425bf03d353b175c/bf16
- Model card del base con evaluación y variantes GGUF/FP8/NVFP4: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF#safetensors
- Licencia del modelo base: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF/blob/95e7771c7eddf10c46201b6f425bf03d353b175c/bf16/LICENSE
