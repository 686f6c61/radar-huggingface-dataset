# turtle0001/Qwen4-35B-A3B-Dual-PLE

## Resumen

Qwen4-35B-A3B-Dual-PLE es un paquete de pesos publicado por el usuario turtle0001 en Hugging Face que combina un backbone MoE multimodal Qwen4-35B-A3B con un injerto de alineación de n-gramas derivado de Qwen 3.8 Flash Next, denominado Dual-PLE. El componente principal es un alineador SwiGLU-4096 entrenado (`dual_ple_swiglu_15m_v3_s100.safetensors`) que se acopla en la capa 2 (`blk.1`) del modelo base para incorporar una segunda tabla de embeddings por capa (Per-Layer Token Embeddings) proyectada desde el modelo donante.

La innovación técnica consiste en consultar en paralelo la PLE nativa de Qwen4 y la PLE proyectada de Qwen 3.8 Flash Next a partir de trigramas `[t_i, t_{i-1}, t_{i-2}]`, con 16 cabezas de búsqueda n-grama, y filtrar las señales mal alineadas mediante una puerta coseno en el espacio `W_v` (umbral 0,35). La tabla secundaria Q8_0 ocupa 40,53 GiB y se lee de forma perezosa con `mmap` (`MADV_RANDOM`), de modo que puede ejecutarse junto a un modelo base cuantizado en configuraciones de 16 GB de VRAM.

El repositorio tiene 99,5 GB, 40.960.196.608 parámetros según los metadatos del Hub y licencia Apache 2.0. Está orientado a usuarios de `llama.cpp` (fork específico) y de Basalt, con soporte CUDA 13 en Linux x64.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (backbone Qwen4-35B-A3B) con injerto Dual-PLE SwiGLU-4096 en la capa 2 (`blk.1`) |
| Parametros totales | 40.960.196.608 (metadatos del Hub) |
| Parametros activos | no disponible (la nomenclatura A3B sugiere ~3B activos, pero no se confirma en la informacion proporcionada) |
| Longitud de contexto | 32.768 tokens (valor usado en los comandos de ejemplo de `llama-server` y `llama-cli`) |
| Tipos de cuantizacion | Modelo base: cualquier GGUF (ejemplos con `-ctk q8_0 -ctv q8_0`); tabla PLE secundaria: `Q8_0`; PLE nativa Qwen4: `IQ4_NL`; proyeccion SVD `160-d → 128-d` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, bin, GGUF y pack `.basalt` |

## Arquitectura y entrenamiento

El modelo parte del backbone Qwen4-35B-A3B, una arquitectura MoE multimodal, y le añade un mecanismo Dual-PLE que actúa en la capa 2. El alineador es una red SwiGLU-4096 (`dual_ple_swiglu_15m_v3_s100.safetensors` / `.bin`) que proyecta los embeddings secundarios `e_38` de 2048 dimensiones al espacio `W_v` nativo de Qwen4 (`val_38`). Las consultas n-grama se realizan con 16 cabezas en paralelo sobre los trigramas `[t_i, t_{i-1}, t_{i-2}]`, combinando la PLE nativa de Qwen4 (cuantizada en `IQ4_NL`) con la PLE proyectada de Qwen 3.8 Flash Next (cuantizada en `Q8_0` y reducida de 160 a 128 dimensiones mediante SVD).

La señal alineada se filtra con una puerta coseno en espacio `W_v` (`cos > 0.35`), que descarta señales desalineadas o con colisiones de hash antes de multiplicar por la Key Gate nativa (`Conv1D → SiLU`). El parámetro `alpha_v` (por defecto 0,75) controla la intensidad de mezcla de la señal de valor alineada; con `alpha_v = 0.0` se recupera el comportamiento stock de Qwen4. No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento heredados del backbone Qwen4-35B-A3B (no se detallan capacidades específicas en la información disponible).
- Capacidad multimodal declarada en la descripción del backbone ("Multimodal MoE backbone"), aunque no se especifican modalidades concretas.
- Mejora de la alineación de n-gramas mediante la PLE secundaria de Qwen 3.8 Flash Next, con control fino por variables de entorno (`DUAL_PLE_ALPHA_V`, `DUAL_PLE_WV_COS_GATE`, `DUAL_PLE_COS_MIN`).
- Modo de comparación A/B: `DUAL_PLE_DISABLE=1` (solo en Basalt) permite ejecutar la PLE stock para evaluar el efecto del injerto.
- Soporte de servidor compatible con OpenAI (`llama-server` en `/v1/chat/completions`).
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Evaluación de injertos de embeddings entre modelos: el paquete permite comparar el rendimiento de Qwen4-35B-A3B con y sin la PLE secundaria de Qwen 3.8 Flash Next usando `DUAL_PLE_DISABLE=1` en Basalt, útil para investigación sobre transferencia de representaciones entre modelos de distinta generación.
- Servidor de inferencia local compatible con OpenAI: `llama-server` expone `/v1/chat/completions` con contexto de 32.768 tokens, integrable en aplicaciones existentes que ya consuman la API de OpenAI sin cambios de cliente.
- Despliegue en estaciones con 16 GB de VRAM: gracias a la carga perezosa de la tabla PLE Q8_0 (40,53 GiB) mediante `mmap` y a la descarga de capas MoE a CPU (`-ot 'per_layer_token_embd=CPU,blk\.[2-3][0-9]\.ffn_.*_exps\.=CPU'`), el modelo puede ejecutarse en GPUs de consumo de la serie RTX 30/40/50.
- Investigación sobre alineación de n-gramas: los parámetros `alpha_v` y `cos_min` permiten estudiar el efecto del filtrado coseno en la calidad de las señales de embedding, con umbral configurable entre 0 y 1.
- Ajuste de cuantización de la tabla secundaria: el repositorio separa la tabla PLE (`qwen4-ple-graft-00002-of-00002.gguf`, Q8_0) del modelo base, lo que facilita experimentar con distintas cuantizaciones del backbone (GGUF) manteniendo fija la tabla.
- Pruebas de rendimiento en `llama.cpp` y Basalt: el paquete incluye binarios precompilados (CUDA 13 para RTX 30/40/50 y `sm_120` para RTX 50 en Basalt), lo que permite medir latencia y throughput del injerto frente al modelo stock en el mismo hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no se proporciona una cifra cerrada; la configuración de ejemplo de `llama-server` está pensada para 16 GB de VRAM con el modelo base cuantizado en GGUF, KV cache en `q8_0`, flash attention activada (`-fa on`) y descarga de capas MoE a CPU.
- La tabla PLE secundaria Q8_0 ocupa 40,53 GiB en disco y se lee de forma perezosa con `mmap` (`MADV_RANDOM`), por lo que no se carga íntegra en VRAM ni en RAM del sistema al arrancar.
- GPU recomendadas: RTX 30/40/50 con CUDA 13 (binario `llama.cpp` del fork); RTX 50 serie (`sm_120`) con Basalt.
- Cabe en GPU de consumo: sí, según la configuración de 16 GB de VRAM documentada en la model card.
- Opciones de despliegue: `llama.cpp` (fork `marekoth/Qwen4-Dual-PLE-llama.cpp`, release `dual-ple-v1.0`) y Basalt (fork `marekoth/Qwen4-Dual-PLE-Basalt`, release `dual-ple-v1.0`). No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada. La única referencia directa es el propio backbone Qwen4-35B-A3B sin injerto, que puede ejecutarse con `DUAL_PLE_DISABLE=1` (Basalt) o con `DUAL_PLE_ALPHA_V=0.0` para comparar el efecto del Dual-PLE.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Dual-PLE | 40.960.196.608 (Hub) | 32.768 (config. de ejemplo) | Apache 2.0 | Hugging Face + forks de llama.cpp y Basalt |
| Qwen4-35B-A3B (stock, sin injerto) | no disponible | no disponible | no disponible | referenciado como modelo base |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | referenciado como modelo donante de la PLE |

## Limitaciones y advertencias

- El mecanismo Dual-PLE introduce señales de n-gramas que pueden sufrir colisiones de hash; la puerta coseno (`cos > 0.35`) mitiga este efecto, pero no lo elimina por completo, y el umbral es un hiperparámetro ajustable que afecta a la calidad.
- La tabla PLE secundaria (40,53 GiB) se lee de forma perezosa desde disco; el rendimiento dependerá de la velocidad del almacenamiento y del patrón de acceso aleatorio (`MADV_RANDOM`).
- El repositorio no declara idiomas soportados; no se puede asumir cobertura multilingüe sin verificación.
- Riesgo de alucinación: no evaluado en la información disponible; al ser un injerto sobre un backbone MoE, el comportamiento en tareas factuales no está documentado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y el donante referenciados (Qwen4-35B-A3B y Qwen3.8-Flash-Next) tienen sus propias condiciones que deben verificarse por separado.
- La model card está parcialmente truncada en la información proporcionada (falta el cierre de la sección de enlaces), por lo que pueden existir recursos adicionales no listados.
- El paquete depende de forks específicos de `llama.cpp` y Basalt; no es compatible con las distribuciones estándar de `llama.cpp` sin aplicar los cambios del fork.
- La configuración de ejemplo descarga capas MoE a CPU, lo que implica una penalización de latencia frente a una ejecución totalmente en GPU.
- El repositorio tiene 1.882 descargas y 1 like en el momento de la consulta; no hay evidencia pública de validación independiente en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/turtle0001/Qwen4-35B-A3B-Dual-PLE
- Repositorio principal e informe técnico: https://github.com/marekoth/qwen4-dual-ple
- Fork de llama.cpp (release dual-ple-v1.0): https://github.com/marekoth/Qwen4-Dual-PLE-llama.cpp/releases/tag/dual-ple-v1.0
- Fork de Basalt (release dual-ple-v1.0): https://github.com/marekoth/Qwen4-Dual-PLE-Basalt/releases/tag/dual-ple-v1.0
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
