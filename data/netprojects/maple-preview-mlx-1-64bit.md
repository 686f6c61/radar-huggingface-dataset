# netprojects/Maple-Preview-MLX-1.64bit

## Resumen

Maple-Preview-MLX-1.64bit es una republicación en formato MLX del modelo de razonamiento deepgrove/maple-preview, un modelo de mezcla de expertos (MoE) de 20B parámetros entrenado con pesos ternarios. La republicación corre a cargo de netprojects (Paris Michalas) y está optimizada para Macs con Apple Silicon, empaquetando los pesos ternarios a 1,64 bits por peso mediante la herramienta mlx-ternary-pack.

El modelo base, desarrollado por DeepGrove, activa 8 de 256 expertos por token (aproximadamente 1B de pesos activos) y está orientado a razonamiento puro, con poca preparación específica para tareas de agentes. Esta versión reduce la descarga de 5,31 GB a 4,40 GB manteniendo los pesos exactamente idénticos: no hay recuantización, y cada capa empaquetada se comparó valor por valor con el original (0 diferencias).

Su relevancia radica en que demuestra que el empaquetado ternario en Apple Silicon permite reducir el peso en disco y, en el modo `small`, la memoria del proceso a 6,1 GB con 321 tok/s de decodificación, sin perder calidad respecto al modelo original.

## Especificaciones técnicas

| Parametero | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer con pesos ternarios; 256 expertos, 8 activos por token |
| Parámetros totales | 20B (modelo base); recuento sin verificar en este repo |
| Parámetros activos | Aproximadamente 1B (8 de 256 expertos activos por token) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Pesos ternarios (-1, 0, +1) empaquetados a 1,64 bits por peso; embeddings y cabeza de salida en 4 bits; router y normas sin cuantizar; modos de ejecución `small`, `fast` y `stock` |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors con empaquetado ternario (5 pesos por byte en formato 1,58 bits + escala; 1,64 bits por peso con la escala) |
| Tamaño del repo | 4,4 GB |
| Librería | MLX |
| Modelo base | deepgrove/maple-preview (revisión de origen: deepgrove/maple-preview-2bit-mlx, revisión e8be321f) |
| Tarea | Generación de texto / conversacional |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo mezcla de expertos (MoE) de 20B parámetros con 256 expertos, de los cuales se activan 8 por token (aproximadamente 1B de pesos activos). Los pesos son ternarios: cada peso toma el valor -1, 0 o +1 multiplicado por una escala compartida por toda una fila de salida. DeepGrove publicó el modelo en formato MLX 2-bit; la republicación de netprojects empaqueta esos mismos códigos de 2 bits en 5 pesos por byte, obteniendo 1,64 bits por peso incluyendo la escala. Los embeddings de tokens y la cabeza de salida se mantienen en 4 bits, y el router y las normas se conservan sin cuantizar.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. El autor del modelo base indica que esta preview se centra en razonamiento puro y que recibió poco entrenamiento para tareas de agentes. La arquitectura de Maple no forma parte de mlx-lm, por lo que se requiere `--trust-remote-code` y se incluye el archivo de modelo original de DeepGrove (`maple.py`, sin cambios), además de su cabeza de salida rápida opcional (`use_flash_head`). Los pesos empaquetados se verificaron valor por valor contra el original (0 diferencias), por lo que los resultados de calidad del modelo base aplican sin cambios.

## Capacidades

- Generación de texto en inglés con modo de razonamiento (etiquetas think mencionadas en la model card).
- Razonamiento multi-paso orientado a problemas de lógica y matemáticas.
- Conversación multi-turno (pipeline `text-generation` / `conversational`).
- Ejecución local en Apple Silicon mediante MLX, con tres modos de memoria/velocidad (`small`, `fast`, `stock`).
- Servidor compatible con la API de OpenAI a través de `mlx-ternary-pack server`.
- Cabeza de salida rápida opcional (`use_flash_head`) para acelerar la generación en modo `stock`.
- No hay soporte declarado de visión, audio ni tool calling en la información disponible.
- Soporte multilingüe limitado al inglés.

## Casos de uso

- Razonamiento matemático y lógico local en un Mac: el modelo está orientado a razonamiento puro y, con 1B de parámetros activos, cabe en un MacBook Pro con Apple Silicon usando el modo `small` (6,1 GB de memoria de proceso), lo que permite resolver problemas de forma privada sin conexión.
- Asistente de desarrollo offline en portátiles Apple: con 321 tok/s en modo `small` y 4,4 GB de descarga, se puede desplegar como servidor local compatible con OpenAI (`mlx-ternary-pack server`) para experimentar con prompts de razonamiento sin depender de la nube.
- Investigación sobre cuantización ternaria: el paquete incluye verificación de checksums por tensor (`mlx-ternary-pack verify`) y tres modos de ejecución, lo que lo convierte en una base reproducible para estudiar el compromiso entre memoria, velocidad y fidelidad numérica en Apple Silicon.
- Evaluación de arquitecturas MoE en entornos con memoria limitada: al mantener los pesos empaquetados en memoria en modo `small`, permite probar un MoE de 20B en equipos donde un build 2-bit estándar no cabría cómodamente.
- Prototipado de aplicaciones conversacionales en inglés: el modelo responde en modo conversacional y puede servir como backend local para prototipos de chat con requisitos de privacidad.
- Integración en pipelines de generación con `mlx-lm` 0.32.2 o superior: el runtime se incluye como `mlx_ternary_pack_model.py`, lo que facilita su uso desde scripts existentes de `mlx_lm.generate` con `--trust-remote-code`.
- Benchmarking de rendimiento en hardware concreto: el autor publica mediciones reproducibles (M5 Max, MLX 0.33.0, mlx-lm 0.32.2, 128 tokens greedy tras un prompt de ~2.000 tokens), útiles para comparar configuraciones de despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor indica que, al no recuantizar, los números de calidad del modelo original aplican sin cambios, pero no se incluyen en esta ficha.

Sí hay datos de rendimiento y memoria medidos en un MacBook Pro M5 Max con mlx-ternary-pack 0.3.0, MLX 0.33.0 y mlx-lm 0.32.2 (decodificación greedy de 128 tokens tras un prompt de unos 2.000 tokens, mediana de tres ejecuciones):

| Configuración | Descarga | Memoria (proceso completo) | Decodificación |
|---|---|---|---|
| Original 2-bit MLX | 5,31 GB | 7,8 GB (modo `stock`) | 362 tok/s |
| Esta republicación, `small` (por defecto) | 4,40 GB | 6,1 GB | 321 tok/s |
| Esta republicación, `fast` | 4,40 GB | 7,3 GB | 352 tok/s |
| Esta republicación, `stock` | 4,40 GB | 7,8 GB | 362 tok/s |

Con la cabeza de salida rápida (`use_flash_head`) en modo `stock`, una prueba anterior alcanzó 393 tok/s frente a 363 tok/s sin ella. No hay datos de la longitud de contexto ni de latencia de prefill más allá de que el modo `small` lee los prompts aproximadamente un tercio más despacio que el 2-bit estándar.

## Requisitos de hardware

- Hardware objetivo: Macs con Apple Silicon (MLX); no está pensado para GPU NVIDIA ni CUDA.
- Memoria: la medición del autor es de 6,1 GB (modo `small`), 7,3 GB (modo `fast`) y 7,8 GB (modo `stock`) de pico para todo el proceso; la descarga ocupa 4,4 GB en disco.
- GPU recomendadas: Apple Silicon; el equipo de referencia para las mediciones es un MacBook Pro con M5 Max. No hay datos para otros chips (M1, M2, M3, M4).
- Cabe en hardware de consumo Apple: sí, con al menos ~6-8 GB de memoria unificada disponible según el modo, aunque el autor no publica requisitos mínimos por chip.
- Opciones de despliegue: `mlx-ternary-pack` (comandos `generate`, `chat`, `server` compatible con OpenAI) o `mlx-lm` 0.32.2 o superior, ambos con `--trust-remote-code`. Existe además un fork de mlx-lm de DeepGrove con kernels extra para el build 2-bit.
- Latencia y throughput: 321 tok/s (`small`), 352 tok/s (`fast`) y 362 tok/s (`stock`) en M5 Max; hasta 393 tok/s con `use_flash_head` en `stock` según una prueba previa.
- El modo `small` usa menos memoria pero lee los prompts aproximadamente un tercio más despacio que el 2-bit estándar.

## Comparativa con modelos similares

| Modelo | Parámetros | Formato / bits | Descarga | Memoria (proceso) | Decodificación | Licencia |
|---|---|---|---|---|---|---|
| netprojects/Maple-Preview-MLX-1.64bit (`small`) | 20B MoE, ~1B activos | 1,64 bits por peso (ternario empaquetado) | 4,40 GB | 6,1 GB | 321 tok/s | MIT |
| deepgrove/maple-preview-2bit-mlx | 20B MoE, ~1B activos | 2 bits | 5,31 GB | 7,8 GB (`stock`) | 362 tok/s | MIT |
| deepgrove/maple-preview (original) | 20B MoE, ~1B activos | Pesos ternarios (formato original) | No disponible | No disponible | No disponible | MIT |

No hay modelos comparables de terceros con datos en la información proporcionada.

## Limitaciones y advertencias

- El modelo está entrenado principalmente en inglés; no hay soporte declarado de otros idiomas.
- La model card del modelo base advierte de que esta preview se centra en razonamiento puro y tiene poco entrenamiento para tareas de agentes; no es recomendable como base para flujos agénticos complejos sin validación.
- No se declara soporte de tool calling ni function calling.
- En los modos `small` y `fast`, los cálculos se acumulan en un orden distinto al de las capas 2-bit de MLX, por lo que en respuestas largas pueden elegir una palabra distinta cuando dos opciones están prácticamente empatadas; el modo `stock` reproduce el texto exacto del original.
- La memoria y velocidad medidas provienen de un único equipo (M5 Max); el rendimiento en otros chips Apple Silicon no está verificado.
- Requiere `--trust-remote-code`, lo que implica ejecutar código del repositorio (`maple.py`); conviene revisar los archivos antes de cargar el modelo.
- Licencia MIT, permisiva para uso comercial, pero el autor de la republicación (netprojects) no está afiliado a DeepGrove; se incluye la licencia original del modelo base.
- El recuento de parámetros de este repo no está verificado y no debe usarse para inferir el tamaño de los pesos ni la VRAM.
- Riesgo de alucinación genérico de los modelos de razonamiento ternarios; no hay evaluaciones publicadas de calidad en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Maple-Preview-MLX-1.64bit
- Modelo base: https://huggingface.co/deepgrove/maple-preview
- Build 2-bit de origen: https://huggingface.co/deepgrove/maple-preview-2bit-mlx
- Herramienta de empaquetado: https://github.com/internet-projects/mlx-ternary-pack
- Informe técnico: https://doi.org/10.5281/zenodo.25680871
- Fork de mlx-lm de DeepGrove: https://github.com/deepgrove-ai/mlx-lm-deepgrove
- Colección de modelos en formato ternario MLX: https://huggingface.co/collections/netprojects/175-bit-ternary-mlx-6b280f204ebe9eb3b7331397
- Sitio del republicador: https://netprojects.com
