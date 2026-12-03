# tejadabheja/Qwen3.6-35B-A3B-DioLLLE8-3bit-1M-MLX

## Resumen

Qwen3.6-35B-A3B-DioLLLE8-3bit-1M-MLX es una compresión del modelo Qwen/Qwen3.6-35B-A3B realizada por el autor independiente tejadabheja, publicada bajo licencia Apache 2.0. Se trata de una cuantización nativa para Apple Silicon sobre la librería MLX, con kernels Metal personalizados en C++, que reduce el modelo original de 35.950 millones de parámetros totales (3.000 millones activos por token, arquitectura MoE) a un peso en disco de 13.435 GiB más 0.325 GiB opcionales del módulo MTP. El objetivo es ejecutar un modelo MoE de gran tamaño con contexto de hasta un millón de tokens en Macs de memoria unificada, sin swap.

La técnica propietaria, denominada DioLLLE8 v3, combina una cuantización de celosía E8 (Gosset) con radix mixto y mariposa diofántica, GPTQ selectivo aplicado únicamente a las 240 proyecciones residuales lineales (RW-GPTQ-Gosset), y una caché KV polar sin sesgo (PolarQJL-BLUE) de 3.0625 bits por valor. El resultado declarado es de 3.332 bits efectivos por peso, una perplejidad WikiText-2 de 5.9193 y una velocidad de 50.55 tok/s de media (52.28 tok/s de pico) en un Apple M5 base.

La relevancia actual reside en que permite desplegar un modelo con ventana de un millón de tokens y soporte de tool calling, thinking extendido y API compatible con OpenAI y Anthropic en hardware de consumo Apple, con 13.266 GiB de RAM unificada en reposo y 16.97 GiB en contexto completo de 1M. Incluye servidor local, REPL de terminal y un artículo preprints con los detalles matemáticos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_5_moe) con atención lineal y MTP; cuantización de celosía E8 sobre MLX |
| Parámetros totales | 35.950 millones (modelo base); 3.889.984.128 tensores reportados en safetensors del repo |
| Parámetros activos | 3.000 millones por token |
| Longitud de contexto | 1.000.000 tokens (con extensión automática YaRN 4.0x) |
| Tipos de cuantización | 3.332 bits efectivos por peso (DioLLLE8 v3); caché KV a 3.0625 bpp; variante compañera a 2.576 bpw |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), sin pickle; módulo MTP opcional en safetensors separado |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B es un transformer de mezcla de expertos con 35.95 mil millones de parámetros totales y 3 mil millones activos por token. La versión publicada en este repositorio no reentrena el modelo, sino que aplica una compresión post-entrenamiento específica para Apple Silicon. La cuantización DioLLLE8 v3 emplea una celosía E8 (Gosset) de 65.536 palabras de código con radix mixto y transformación de mariposa diofántica, y aplica GPTQ con Cholesky pivotado selectivo solo a las 240 proyecciones del flujo residual lineal (self_attn.o_proj, linear_attn.out_proj, shared_expert.down_proj, switch_mlp.down_proj), preservando cuantización isotrópica en las proyecciones pre-gate para evitar la reamplificación multiplicativa de SwiGLU, RMSNormGated y normalize_qk.

La caché KV PolarQJL-BLUE sustituye el escalado escalar sesgado por una escala polar insesgada (gamma = ||y||² / <y, z>), con centrado causal de la media de claves NoPE en ventanas de 64 tokens y transformadas precondicionadas de Kronecker, alcanzando 24.55 dB de SQNR en KV y recuperación exacta de passkey a 32K. El repositorio incluye además un módulo MTP (multi-token prediction) opcional de 0.325 GiB que habilita decodificación especulativa sin pérdida. No se dispone de información sobre el dataset de entrenamiento original del modelo base ni sobre fases de RLHF o DPO en la documentación proporcionada.

## Capacidades

- Generación de texto y conversación multi-turno con contexto de hasta un millón de tokens.
- Razonamiento de varios pasos con modo thinking extendido.
- Generación y refactorización de código: el autor reporta 4/4 en Python 3.12 ejecutable, JSON estricto y refactorización de clases.
- Razonamiento matemático: 8/8 en GSM8K según el autor.
- Tool calling nativo, con soporte de function calling en el servidor local.
- Soporte de agentes y razonamiento multi-paso, probado con Claude Code y los SDK oficiales de OpenAI y Anthropic.
- Streaming de respuestas y caché de prefijos multi-slot.
- Decodificación especulativa sin pérdida mediante el módulo MTP opcional.
- API compatible con OpenAI (Chat Completions, Responses, Completions), Anthropic Messages y Gemini.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Asistente de código local en Mac: el modelo se integra con Claude Code y SDKs de OpenAI/Anthropic mediante el servidor incluido, permitiendo autocompletado, refactorización y generación de tests sin enviar código a la nube, con 13.266 GiB de RAM en reposo.
- Análisis de repositorios completos: con un millón de tokens de contexto y recuperación exacta de passkey a 32K, se puede cargar un árbol de código extenso o documentación técnica completa en una sola sesión.
- Agente autónomo con tool calling: el soporte nativo de function calling y streaming permite construir pipelines de agentes que consulten APIs, ejecuten comandos y encadenen pasos con caché de prefijos para reducir latencia.
- Atención al cliente automatizada: la ventana de 1M tokens permite mantener historiales de conversación muy largos y bases de conocimiento embebidas, con despliegue local compatible con las APIs de OpenAI y Anthropic.
- Procesamiento de documentos legales o académicos: la combinación de contexto largo y modo thinking extendido facilita el resumen y la extracción de entidades en contratos o papers de cientos de páginas.
- Prototipado e investigación en Mac: investigadores pueden evaluar un MoE de 35B en un portátil Apple M5 sin GPU dedicada, con 50.55 tok/s de media y carga en frío de 2.61 a 2.85 segundos.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse íntegramente en local con licencia Apache 2.0, es apto para datos sensibles que no pueden salir del dispositivo.

## Benchmarks y rendimiento

| Métrica | MLX-4bit (oficial) | DioLLLE8-3bit v2 | DioLLLE8-3bit v3 (este repo) | DioLLLE8-2.5bit v1 |
|---|---:|---:|---:|---:|
| Bits efectivos por peso | 4.50 bpw | 3.332 bpw | 3.332 bpw | 2.576 bpw |
| Peso en disco del backbone | 19.001 GiB | 13.435 GiB | 13.435 GiB (+0.325 MTP) | 10.388 GiB (+0.325 MTP) |
| RAM unificada en reposo | 18.169 GiB | 13.266 GiB | 13.266 GiB (12.95 sin MTP) | 10.220 GiB (9.89 sin MTP) |
| Tiempo de carga en frío (SSD M5) | 5.46 s | 2.61 s | 2.61–2.85 s | 2.08 s |
| Perplejidad WikiText-2 | 5.8280 | 5.9951 | 5.9193 | no disponible |
| Perplejidad código Python 3.12 | 1.6275 | 1.7000 | 1.6924 | no disponible |
| GSM8K | no disponible | no disponible | 8/8 (100%) | no disponible |
| Python ejecutable / JSON estricto / refactor | no disponible | no disponible | 4/4 (100%) | no disponible |
| Velocidad de decodificación | no disponible | no disponible | 50.55 tok/s media, 52.28 tok/s pico | 49.64 tok/s |
| SQNR backbone / expertos | no disponible | no disponible | 29.11 dB / 18.56 dB | no disponible |
| SQNR caché KV | no disponible | no disponible | 24.55 dB | no disponible |

Mediciones realizadas en un MacBook Pro Mac17,2 con Apple M5 base (153.6 GB/s) y 32 GB de memoria unificada, mediante el script benchmark_v3_dual_35b.py del autor.

## Requisitos de hardware

- RAM unificada: 13.266 GiB en reposo con MTP activado, 12.952 GiB sin MTP; 16.97 GiB con contexto completo de 1M tokens (13.266 GiB de pesos más 3.71 GiB de caché KV), sin swap en un Mac de 32 GB.
- GPU: diseñado específicamente para Apple Silicon con Metal; requiere chip de la familia M (probado en Apple M5 base con 153.6 GB/s de ancho de banda).
- GPU de consumo: no está pensado para GPUs NVIDIA o AMD; la variante de 2.5 bits (10.22 GiB) cabe en Macs de 16 GB.
- Opciones de despliegue: librería MLX con kernels Metal personalizados; servidor local incluido (diollle8_mlx/serve_cli.py y api_server.py) compatible con OpenAI, Anthropic y Gemini; instalador de un solo comando install_and_serve.sh para macOS.
- Latencia y throughput: 50.55 tok/s de media y 52.28 tok/s de pico en decodificación especulativa sin pérdida sobre M5 base; carga en frío de 2.61 a 2.85 segundos.
- Compatibilidad con vLLM, llama.cpp, Ollama o TGI: no disponible; el formato es MLX y los kernels son específicos de Metal.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | RAM en reposo | Licencia | Plataforma |
|---|---|---|---|---|---|---|
| DioLLLE8-3bit v3 (este repo) | 35.95B totales / 3B activos | 1M tokens | 3.332 bpw | 13.266 GiB | Apache 2.0 | Apple Silicon MLX |
| mlx-community/Qwen3.6-35B-A3B-4bit | 35.95B totales / 3B activos | no disponible | 4.50 bpw | 18.169 GiB | Apache 2.0 | Apple Silicon MLX |
| DioLLLE8-2.5bit v1 (mismo autor) | 35.95B totales / 3B activos | 1M tokens | 2.576 bpw | 10.220 GiB | Apache 2.0 | Apple Silicon MLX |
| Looped-Qwen3.8-27B-DioLLLE8-1M-MLX (mismo autor) | 27B (profundidad recurrente) | 1M tokens | no disponible | 13.43 GiB | no disponible | Apple Silicon MLX |

## Limitaciones y advertencias

- El modelo es una cuantización del Qwen3.6-35B-A3B original; la pérdida de precisión respecto al modelo sin cuantizar no está cuantificada en la información disponible, solo la comparación con MLX-4bit.
- Los benchmarks reportados (GSM8K 8/8, 4/4 en código, perplejidades) proceden del autor y se han medido con muestras pequeñas; no hay validación independiente publicada.
- La cuantización y los kernels Metal son específicos de Apple Silicon; no hay soporte documentado para GPUs NVIDIA, AMD ni para backends como vLLM, llama.cpp u Ollama.
- El contexto de 1M tokens depende de la caché PolarQJL-BLUE y de la extensión YaRN 4.0x; la calidad más allá de 32K solo está validada con recuperación de passkey, no con tareas generativas complejas.
- No se dispone de información sobre idiomas soportados ni sobre sesgos del modelo base en la documentación proporcionada.
- Riesgo de alucinación inherente al modelo base; no se documentan evaluaciones de fidelidad factual.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en producción ni sobre la estabilidad del servidor incluido.
- El repositorio tiene 1 like y 1774 descargas en el momento de la consulta, lo que indica escasa validación por parte de la comunidad.
- El modelo base Qwen3.6-35B-A3B debe verificarse por separado para conocer sus propios términos y limitaciones.

## Enlaces

- Hugging Face: https://huggingface.co/tejadabheja/Qwen3.6-35B-A3B-DioLLLE8-3bit-1M-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Variante de 2.5 bits: https://huggingface.co/tejadabheja/Qwen3.6-35B-A3B-DioLLLE8-2.5bit-1M-MLX
- Variante de profundidad recurrente: https://huggingface.co/tejadabheja/Looped-Qwen3.8-27B-DioLLLE8-1M-MLX
- Preprint (repo): https://huggingface.co/tejadabheja/DioLLLE8-Preprint
- Preprint (PDF): paper/DIOLLLE8_PREPRINT.pdf dentro del repositorio
- Preprint (LaTeX): paper/DIOLLLE8_PREPRINT.tex dentro del repositorio
- Preprint (Markdown): paper/DIOLLLE8_PREPRINT.md dentro del repositorio
- Resultados de benchmark (JSON): benchmark_v3_gptq_gosset_polar.json dentro del repositorio
