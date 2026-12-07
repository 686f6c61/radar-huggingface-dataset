# wrenwar/flint-v1.1-nvfp4-gguf

## Resumen

Flint 1.1 NVFP4 GGUF es una compilación no oficial en formato GGUF para llama.cpp del modelo RecursiveSI/flint-v1.1-nvfp4, publicada por el usuario wrenwar. El modelo original lo desarrolla RecursiveSI y es un decoder de mezcla de expertos (MoE) de aproximadamente 40.000 millones de parámetros totales, orientado a generación de texto, código y uso agéntico. Esta compilación rellena el hueco hasta que RecursiveSI publique un GGUF oficial de la versión 1.1, ya que solo existe uno oficial para Flint 1.0.

La arquitectura combina 49 capas (2 densas y 47 MoE), con 256 expertos enrutados por capa (6 activos por token, enrutamiento sigmoide) más 2 expertos compartidos, atención con GQA (32 cabezas de consulta, 4 de clave-valor) y una proporción aproximada de 3:1 entre capas de atención con ventana deslizante (513 tokens) y capas de atención completa, con sumideros de atención aprendibles. Catorce capas prescinden de codificación posicional (NoPE) y el resto usa RoPE con theta 10.000. La longitud de contexto es de 262.144 tokens.

La relevancia de esta publicación radica en que ofrece los pesos en NVFP4 (W4A16) empaquetados de forma bit-exacta respecto al modelo original, sin recuantización, lo que permite ejecutar un MoE de 40B con unos 20,7 GiB de pesos en GPU y un contexto completo de 262k en torno a 29 GiB, algo viable en tarjetas de 48 GB o superiores. El modelo está pensado para tareas de código agéntico y uso de herramientas, con un formato de cuantización que en llama.cpp solo se ha probado en arquitecturas Blackwell.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder MoE (49 capas: 2 densas + 47 MoE) |
| Parámetros totales | 39.785.323.896 (~40B) |
| Parámetros activos | 6 expertos enrutados de 256 + 2 compartidos por token (no disponible el total activo exacto) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantización | NVFP4 weight-only (W4A16); embeddings y routers en BF16; normas y sumideros en F32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo `flint-v1.1-nvfp4.gguf`, 22,9 GB) |

## Arquitectura y entrenamiento

El modelo es un decoder de mezcla de expertos con 49 capas: las dos primeras son densas y las 47 restantes son MoE, cada una con 256 expertos enrutados (6 activos por token mediante enrutamiento sigmoide) más 2 expertos compartidos. El tamaño oculto es de 2.048, con 32 cabezas de consulta y 4 de clave-valor (GQA) de dimensión 128. La atención combina capas de ventana deslizante de 513 tokens con capas de atención completa en proporción aproximada de 3:1, e incorpora sumideros de atención aprendibles. Catorce capas no usan codificación posicional (NoPE) y el resto emplea RoPE con theta 10.000. El vocabulario es de 150.144 tokens y el tokenizador y la plantilla de chat son idénticos a los de Flint 1.0.

Según la model card del autor original, Flint 1.1 comparte la base preentrenada con Flint 1.0 pero incorpora un nuevo post-entrenamiento orientado a código agéntico, uso de herramientas y generalización entre distintos entornos de agente (harnesses). El proceso de cuantización emplea destilación consciente de cuantización y destilación on-policy en el formato NVFP4: valores de 4 bits E2M1 con escala FP8 E4M3 por cada 16 pesos y una escala FP32 por matriz. La conversión a GGUF se realizó con `convert_hf_to_gguf.py` de llama.cpp en el commit 59b7165, repaquetando los pesos sin recuantizar; los routers de expertos, almacenados inicialmente en F32 por el conversor, se devolvieron a BF16 de forma exacta. No se detalla en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Generación de texto conversacional y razonamiento de múltiples pasos.
- Generación y edición de código, con especial énfasis en flujos agénticos.
- Uso de herramientas (tool calling / function calling) con una tasa reportada de llamadas no ejecutables igual o inferior al 0,4 % en los entornos probados por el autor.
- Razonamiento agéntico multi-paso y generalización entre distintos harnesses de agente.
- Capacidad de contexto largo gracias a los 262.144 tokens de ventana.
- Modo de razonamiento extenso (cola de razonamiento larga), que puede requerir hasta 32k tokens solo para la salida según las notas del publicador.
- Entrada y salida exclusivamente de texto; no admite imágenes.
- Capacidades multilingües: no disponible.

## Casos de uso

- Automatización de tareas de ingeniería de software: el modelo puede recibir un repositorio y una descripción de issue, y proponer parches; su contexto de 262k permite incluir varios archivos y el historial de conversación en una sola ventana.
- Agentes de terminal y ejecución de comandos: con una tasa de llamadas de herramienta no ejecutables inferior al 0,4 %, es adecuado para bucles agénticos que invocan shell, editores o APIs y necesitan alta fiabilidad en el formato de las llamadas.
- Integración en pipelines de CI/CD: mediante tool calling puede consultar estado de builds, leer logs y proponer correcciones automáticas, desplegado con llama.cpp o vLLM.
- Asistentes de código en IDE o chat interno: la ventana larga permite mantener contexto de proyecto y conversaciones multi-turno sin truncar; requiere al menos 48 GB de VRAM para contexto completo.
- Análisis de bases de código extensas: la combinación de contexto largo y razonamiento multi-paso permite resumir, auditar o documentar repositorios grandes en una sola pasada.
- Investigación sobre agentes y evaluación de harnesses: al generalizar entre distintos entornos de agente, sirve como modelo de referencia para experimentos de tool use y planificación.
- Servicio de generación de texto autoalojado: con licencia Apache 2.0 y pesos NVFP4, puede desplegarse en infraestructura propia con vLLM 0.34.0 o superior sin coste de licencia.

## Benchmarks y rendimiento

Resultados reportados por RecursiveSI para Flint 1.1 (no reproducidos por el publicador de este GGUF):

| Benchmark | Resultado |
|---|---|
| Terminal-Bench 2.1 | 64,5 % |
| SWE-bench Pro v2 | 91,5 % |
| SWE-bench Verified | 76,6 % |
| Pérdida por cuantización a 4 bits NVFP4 | 1,2 puntos (92,0 % → 90,8 %), frente a 3,4 puntos en Flint 1.0 |
| Llamadas de herramienta no ejecutables | ≤ 0,4 % en los harnesses probados |

No se han publicado en la información disponible resultados de MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada: 22,4 GiB con contexto de 32.768 tokens (20,7 GiB de pesos, 0,96 GiB de caché KV en BF16, 0,14 GiB de cómputo); aproximadamente 29 GiB con contexto completo de 262.144 tokens (caché KV de ~7,4 GiB).
- Los embeddings de tokens (0,57 GiB) permanecen en memoria de CPU.
- La caché KV de atención completa cuesta 28 KiB por token; las capas de ventana deslizante añaden una cantidad fija pequeña.
- GPU recomendadas: RTX PRO 6000 Blackwell (96 GB) probada por el publicador; RecursiveSI recomienda al menos 48 GB. Una tarjeta de 24 GB admite en torno a 32k de contexto, ajustado para este modelo.
- Cabe en GPU de consumo de 24 GB solo con contexto reducido; no es viable en tarjetas de 16 GB o menos.
- Opciones de despliegue: llama.cpp (build con soporte Flint; imagen `ghcr.io/ggml-org/llama.cpp:server-cuda`, builds b12004 y b12949 probados) y vLLM 0.34.0 o superior (requiere carpeta con `config.json`, tokenizador y `chat_template.jinja` del modelo original).
- NVFP4 en llama.cpp solo se ha probado en Blackwell según el publicador.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Flint 1.1 NVFP4 GGUF (este) | ~40B (MoE) | 262.144 | Apache 2.0 | GGUF NVFP4 W4A16 | Compilación no oficial; SWE-bench Verified 76,6 % |
| Flint 1.1 (original) | ~40B (MoE) | 262.144 | Apache 2.0 | safetensors NVFP4 | Modelo base; mismas capacidades |
| Flint 1.0 NVFP4 GGUF (oficial) | ~40B (MoE) | no disponible | Apache 2.0 | GGUF NVFP4 | GGUF oficial de la versión anterior; mayor pérdida por cuantización (3,4 puntos) |

No se dispone en la información proporcionada de comparaciones con otros MoE de tamaño similar.

## Limitaciones y advertencias

- Compilación no oficial: el GGUF lo publica un tercero, no RecursiveSI; la validez de los pesos depende de la verificación del publicador (bit-exacta según su model card).
- Decodificación voraz: con entradas largas y repetitivas puede entrar en bucles de repetición; se recomienda muestreo con temperatura 1, top-p 0,95 y top-k 20.
- Cola de razonamiento larga: el modelo puede necesitar hasta 32k tokens solo para la salida, lo que hace que contextos de 32k sean ajustados en tarjetas de 24 GB.
- NVFP4 en llama.cpp solo probado en Blackwell; otras arquitecturas pueden no estar validadas.
- Riesgo de alucinación: no se documenta en la información disponible, pero es inherente a los modelos generativos; conviene validar salidas en producción.
- Sesgos conocidos: no disponible.
- Idiomas soportados: no disponible; la ausencia de esta información dificulta evaluar su rendimiento fuera del inglés.
- No admite entrada de imágenes, audio ni otras modalidades.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar la model card del modelo original para condiciones adicionales.
- La cuantización introduce una pérdida de rendimiento de 1,2 puntos respecto al modelo sin cuantizar según el autor.

## Enlaces

- Hugging Face (este GGUF): https://huggingface.co/wrenwar/flint-v1.1-nvfp4-gguf
- Modelo base NVFP4: https://huggingface.co/RecursiveSI/flint-v1.1-nvfp4
- Model card de Flint 1.1: https://huggingface.co/RecursiveSI/flint-v1.1
- GGUF oficial de Flint 1.0: https://huggingface.co/RecursiveSI/flint-nvfp4-gguf
- Commit de llama.cpp usado en la conversión: https://github.com/ggml-org/llama.cpp/commit/59b716523f1ba73be12a9f0f51eb4c072b7fa523
