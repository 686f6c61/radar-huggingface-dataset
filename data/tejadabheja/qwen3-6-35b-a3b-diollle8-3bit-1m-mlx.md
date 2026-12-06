# tejadabheja/Qwen3.6-35B-A3B-DioLLLE8-3bit-1M-MLX

## Resumen

Qwen3.6-35B-A3B-DioLLLE8-3bit-1M-MLX es una compresion cuantizada a 3 bits del modelo Qwen/Qwen3.6-35B-A3B, desarrollada por el usuario tejadabheja y publicada bajo licencia Apache 2.0. El modelo base es un transformer de tipo Mixture of Experts (MoE) con 35.950 millones de parametros totales y aproximadamente 3.000 millones de parametros activos por token. La compresion emplea una combinacion propietaria de tecnicas denominada DioLLLE8 v3, que incluye cuantizacion GPTQ selectiva sobre las proyecciones residuales, cuantizacion de celosia de Gosset (E8) y un esquema de cache KV polar sin sesgo para contextos de hasta un millon de tokens.

El modelo esta disenado especificamente para Apple Silicon, con pesos en formato MLX safetensors y kernels Metal personalizados. Su principal propuesta de valor es reducir el uso de memoria GPU unificada en aproximadamente 4,9-5,2 GiB (un 27-28,7%) respecto a la version oficial de 4 bits de mlx-community, manteniendo una degradacion de perplejidad muy contenida (de 5,8280 a 5,9193 en WikiText-2) y un rendimiento de generacion de 50,55-52,28 tokens por segundo en un Apple M5 base.

La relevancia actual del modelo radica en que permite ejecutar un modelo MoE de casi 36.000 millones de parametros con un contexto de un millon de tokens en un Mac de 32 GB de memoria unificada, sin swap, con un consumo en reposo de 13,27 GiB y un servidor compatible con las APIs de OpenAI, Anthropic y Gemini integrado. Esto lo posiciona como una opcion practica para desarrollo local de agentes y aplicaciones de contexto largo en hardware de consumo Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) con atencion hibrida (self-attention y linear attention), cuantizacion DioLLLE8 v3 sobre base Qwen3.6-35B-A3B |
| Parametros totales | 35.950 millones (35,95B) segun model card; 3.889.984.128 segun metadatos de safetensors |
| Parametros activos | Aproximadamente 3.000 millones (3,0B) por token |
| Longitud de contexto | 1.000.000 tokens (extension YaRN 4,0x automatica) |
| Tipos de cuantizacion | 3,332 bits efectivos por peso (3-bit); esquema DioLLLE8 v3 con GPTQ-Gosset selectivo, PolarQJL-BLUE para cache KV (3,0625 bpp) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (MLX), sin pickle; incluye mtp-diollle8.safetensors opcional |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B es un transformer MoE que combina capas de self-attention con capas de linear attention, e incorpora un modulo de prediccion multi-token (MTP) para decodificacion especulativa. La compresion DioLLLE8 v3 aplica un esquema de cuantizacion mixta en el que la matriz Hessiana lineal del GPTQ se aplica exclusivamente a las 240 proyecciones del flujo residual (self_attn.o_proj, linear_attn.out_proj, shared_expert.down_proj y switch_mlp.down_proj), mientras que las proyecciones previas a las puertas mantienen una cuantizacion isotropica de Gosset. Esta separacion evita la reamplificacion multiplicativa aguas abajo de las puertas SwiGLU, RMSNormGated y normalize_qk.

La innovacion tecnica principal es el uso de cuantizacion por celosia E8 (Gosset) con un mapeo Voronoi exacto mediante el metodo D8+ Weyl-Chamber, alcanzando un SQNR de 29,11 dB en el backbone y 18,56 dB en los expertos, lo que representa el 99,93% del oraculo de fuerza bruta sobre 65.536 codewords. La cache KV emplea PolarQJL-BLUE con escala polar sin sesgo (gamma_unb = ||y||2^2 / <y, z>), centrado causal de medias de claves NoPE de 64 tokens y transformaciones precondicionadas de Kronecker, logrando 24,55 dB de SQNR en la cache KV y un 100% de exito en recuperacion de passkey a 32K. No se dispone de informacion sobre el dataset de entrenamiento del modelo base ni sobre procesos de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto de hasta un millon de tokens.
- Razonamiento matematico: 8/8 (100%) en GSM8K segun la model card.
- Generacion de codigo: 4/4 (100%) en pruebas ejecutables de Python, JSON estricto y refactorizacion de clases.
- Tool calling y function calling nativo, con soporte para streaming y modo de pensamiento extendido.
- Soporte de agentes y razonamiento multi-paso mediante decodificacion especulativa con MTP.
- Compatibilidad con APIs de OpenAI (Chat Completions, Responses, Completions), Anthropic Messages y Gemini.
- Cache de prefijos multi-slot para acelerar conversaciones recurrentes.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de pensamiento extendido (etiquetas think) segun la model card.

## Casos de uso

- Desarrollo local de agentes en macOS: el modelo puede ejecutarse con un servidor compatible con OpenAI y Anthropic en un Mac de 32 GB, permitiendo probar agentes con Claude Code y SDKs oficiales sin depender de la nube.
- Analisis de documentos de contexto largo: con un millon de tokens de contexto y cache KV de 3,71 GiB, es adecuado para procesar libros completos, bases de codigo extensas o historiales de conversacion largos en una sola pasada.
- Generacion de codigo en produccion local: el modelo soporta tool calling y streaming, y puede integrarse en pipelines de CI/CD o asistentes de codigo que requieran ejecucion en hardware Apple sin conexion.
- Atencion al cliente automatizada: la ventana de contexto de un millon de tokens y el cache de prefijos multi-slot permiten gestionar conversaciones multi-turno con historial extenso y baja latencia en hardware de consumo.
- Prototipado de aplicaciones con APIs compatibles: al exponer endpoints compatibles con OpenAI, Anthropic y Gemini, sirve como backend local para aplicaciones ya construidas sobre esos SDKs sin cambios de codigo.
- Investigacion en cuantizacion extrema: el modelo y su preprint asociado documentan tecnicas de cuantizacion por celosia y cache KV polar que pueden reproducirse o extenderse en entornos academicos.
- Despliegue en Macs de 16 GB: la variante companion de 2,5 bits (10,22 GiB de RAM) permite ejecutar el modelo en equipos con memoria unificada limitada.

## Benchmarks y rendimiento

Los datos disponibles provienen de la model card y comparan la version v3 con la cuantizacion oficial de 4 bits y la version v2 del mismo autor, medidos en un Apple M5 base con 32 GB de memoria unificada.

| Metrica | MLX-4bit (oficial) | DioLLLE8-3bit (v2) | DioLLLE8-3bit (v3) | DioLLLE8-2.5bit (v1) |
|---|---:|---:|---:|---:|
| Bits efectivos por peso | 4,50 bpw | 3,332 bpw | 3,332 bpw | 2,576 bpw |
| Disco del backbone (safetensors) | 19,001 GiB | 13,435 GiB | 13,435 GiB (+0,325 MTP) | 10,388 GiB (+0,325 MTP) |
| RAM GPU unificada en reposo | 18,169 GiB | 13,266 GiB | 13,266 GiB (12,95 sin MTP) | 10,220 GiB (9,89 sin MTP) |
| Tiempo de carga en frio (SSD M5) | 5,46 s | 2,61 s | 2,61-2,85 s | 2,08 s |
| Perplejidad WikiText-2 (16K @ 2K) | 5,8280 | 5,9951 | 5,9193 | no disponible |
| Perplejidad codigo Python 3.12 | 1,6275 | 1,7000 | 1,6924 | no disponible |
| GSM8K | no disponible | no disponible | 8/8 (100%) | no disponible |
| Tokens por segundo (media) | no disponible | no disponible | 50,55 (pico 52,28) | 49,64 |
| SQNR backbone | no disponible | no disponible | 29,11 dB | no disponible |
| SQNR expertos | no disponible | no disponible | 18,56 dB | no disponible |
| SQNR cache KV | no disponible | no disponible | 24,55 dB | no disponible |

No se han publicado resultados de benchmarks estandar adicionales (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM unificada estimada para inferencia: 13,27 GiB en reposo con MTP activado (12,95 GiB sin MTP) para los pesos base; la cache KV de un millon de tokens anade 3,71 GiB, totalizando 16,97 GiB para contexto completo.
- GPU recomendadas: Apple Silicon exclusivamente (kernels MLX y Metal personalizados). Probado en Apple M5 base con 153,6 GB/s de ancho de banda y 32 GB de memoria unificada.
- Cabe en GPU de consumo: si, en Macs con memoria unificada de 32 GB o superior para contexto completo; la variante de 2,5 bits cabe en Macs de 16 GB.
- Opciones de despliegue: servidor integrado compatible con OpenAI, Anthropic y Gemini (diollle8_mlx/api_server.py), REPL de terminal (serve_cli.py), instalador de un comando install_and_serve.sh para macOS. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 50,55 tokens/s de media y 52,28 tokens/s de pico en Apple M5 base con decodificacion especulativa sin perdida; tiempo de carga en frio de 2,61-2,85 s.
- Swap: 0,0 MB con contexto de un millon de tokens en un Mac de 32 GB segun la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | RAM GPU | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| DioLLLE8-3bit (este modelo) | 35,95B totales / 3,0B activos | 1.000.000 tokens | 3,332 bpw | 13,27 GiB (+3,71 KV a 1M) | Apache 2.0 | Hugging Face, MLX |
| MLX-4bit oficial (mlx-community) | 35,95B totales / 3,0B activos | no disponible | 4,50 bpw | 18,169 GiB | Apache 2.0 | Hugging Face, MLX |
| DioLLLE8-2.5bit (mismo autor) | 35,95B totales / 3,0B activos | 1.000.000 tokens | 2,576 bpw | 10,22 GiB | Apache 2.0 | Hugging Face, MLX |
| Looped-Qwen3.8-27B-DioLLLE8-1M (mismo autor) | 27B (recurrente en profundidad) | 1.000.000 tokens | DioLLLE8 | 13,43 GiB | Apache 2.0 | Hugging Face, MLX |

La comparativa se limita a variantes del mismo modelo base y a otras publicaciones del mismo autor, ya que no se dispone de datos de benchmarks frente a modelos de otros desarrolladores en la informacion proporcionada.

## Limitaciones y advertencias

- Exclusividad de plataforma: el modelo requiere Apple Silicon con MLX y kernels Metal personalizados; no es ejecutable en GPUs NVIDIA, AMD ni en CPU convencional con las herramientas documentadas.
- Degradacion por cuantizacion: aunque contenida, existe una perdida de calidad respecto a la version de 4 bits (+0,091 de perplejidad en WikiText-2 y +0,065 en codigo Python).
- Riesgo de alucinacion: no se documentan evaluaciones de factualidad ni de sesgos en la informacion disponible; al ser una cuantizacion agresiva, el riesgo puede verse incrementado respecto al modelo original.
- Idiomas soportados: no disponibles; no se puede confirmar el rendimiento multilingue de esta variante.
- Madurez del proyecto: el repositorio tiene 1 like y 2.171 descargas, con fecha de creacion en noviembre de 2026, lo que sugiere un proyecto reciente y con validacion externa limitada.
- Dependencia de tecnicas propietarias: el esquema DioLLLE8 v3, la cache PolarQJL-BLUE y los kernels Metal son especificos del autor y requieren su codigo (diollle8_mlx) para funcionar; no son compatibles con otras herramientas de inferencia.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3.6-35B-A3B debe verificarse por separado para confirmar que su licencia es compatible.
- Validacion limitada de benchmarks: los resultados de GSM8K y codigo (8/8 y 4/4) corresponden a conjuntos de prueba muy pequenos, por lo que no deben interpretarse como indicadores robustos de rendimiento general.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tejadabheja/Qwen3.6-35B-A3B-DioLLLE8-3bit-1M-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Variante de 2,5 bits: https://huggingface.co/tejadabheja/Qwen3.6-35B-A3B-DioLLLE8-2.5bit-1M-MLX
- Variante recurrente en profundidad: https://huggingface.co/tejadabheja/Looped-Qwen3.8-27B-DioLLLE8-1M-MLX
- Preprint DioLLLE8: https://huggingface.co/tejadabheja/DioLLLE8-Preprint
- Paper en el repositorio: paper/DIOLLLE8_PREPRINT.pdf, paper/DIOLLLE8_PREPRINT.tex, paper/DIOLLLE8_PREPRINT.md
