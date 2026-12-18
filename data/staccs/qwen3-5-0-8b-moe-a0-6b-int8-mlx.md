# staccs/Qwen3.5-0.8B-MoE-A0.6B-int8-mlx

## Resumen

Qwen3.5-0.8B-MoE-A0.6B-int8-mlx es una cuantizacion en 8 bits con cuantizacion afín de MLX del modelo bayliner1980/Qwen3.5-0.8B-MoE-A0.6B, realizada por el usuario staccs. Se trata de una variante de un modelo de lenguaje de tipo Mixture-of-Experts (MoE) con arquitectura hibrida que combina capas Gated DeltaNet y capas de atencion completa, disenada para generacion de texto conversacional en ingles.

El modelo base tiene 24 capas (18 Gated DeltaNet y 6 de atencion completa), 28 expertos con top-14 activos, y un vocabulario de 248.320 tokens con embeddings atados. La cuantizacion reduce el checkpoint de 1,41 GB en BF16 a 769 MiB en safetensors (826 MB de directorio), manteniendo routers, gates, normas, convoluciones y proyecciones in_proj_a/b en BF16 para preservar la calidad.

Su relevancia radica en que ofrece un punto de cuantizacion casi sin perdida de calidad para Apple Silicon (MLX / FreeToken-metal), con incrementos de rendimiento medidos de hasta un 48,5% en decodificacion respecto a BF16, lo que lo hace adecuado para despliegue local en equipos con memoria unificada de Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE (18 capas Gated DeltaNet + 6 capas de atencion completa) |
| Parametros totales | 0,8B (según nombre del modelo; recuento sin verificar) |
| Parametros activos | 0,6B (según nombre del modelo; recuento sin verificar) |
| Longitud de contexto | Hasta 64K (se menciona cache KV int8 a 64K); contexto nativo no disponible |
| Tipos de cuantizacion | MLX affine int8, group size 64 (embedding/LM-head, expertos enrutados, proyecciones de atencion/GDN y gate/up del experto compartido en int8; routers, gates, normas, convs e in_proj_a/b en BF16) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura Mixture-of-Experts hibrida de 24 capas, donde 18 capas usan Gated DeltaNet (un mecanismo de atencion lineal/estado recurrente) y 6 capas usan atencion completa. Dispone de 28 expertos con top-14 activos por token, y un vocabulario de 248.320 tokens con embeddings y LM-head atados. La cuantizacion se realizo con la herramienta `tools/quantize_checkpoint.py` de FreeToken-metal PR #27, de forma determinista (el checkpoint int4 resultante es byte-identico por SHA-256 al usado en benchmarks).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La innovacion tecnica destacable de esta ficha es la cuantizacion afín int8 con group size 64, que mantiene en BF16 las componentes sensibles (routers, gates, normas, convoluciones y proyecciones in_proj_a/b) para minimizar la perdida de calidad. Se reporta tambien el uso de kernel fusionado de decodificacion MoE afín (PR #29) y una cabeza LM codiciosa exacta con sombra de 2 bits (PR #26), que acelera la decodificacion manteniendo identidad token a token.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento y generacion de codigo (capacidades inferidas del tipo de modelo, no verificadas en la informacion disponible).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas a ingles segun la model card.
- Modo thinking: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.
- Contexto largo: se menciona gestion de cache KV int8 a 64K tokens.

## Casos de uso

- Asistente conversacional local en Apple Silicon: el modelo puede ejecutarse con FreeToken-metal en MacBook Pro con memoria unificada, ofreciendo decodificacion de ~222 tok/s a 2048 tokens de contexto en int8, adecuado para chat interactivo sin dependencia de la nube.
- Generacion de texto en aplicaciones de escritorio para macOS: al usar MLX y safetensors, se integra en aplicaciones nativas de Apple Silicon con consumo reducido de memoria (769 MiB de pesos).
- Prototipado de pipelines de generacion de texto en ingles: util para desarrolladores que necesitan un modelo pequeno y rapido para pruebas de concepto antes de escalar a modelos mayores.
- Servicio de inferencia con concurrencia acotada: el servidor `ftm serve` soporta hasta 32 peticiones concurrentes con rendimiento agregado de hasta 441,9 tok/s en int8, adecuado para entornos de desarrollo o equipos pequenos.
- Investigacion en cuantizacion de MoE: el checkpoint sirve como referencia reproducible (cuantizador determinista, metricas KL y coincidencia top-1) para estudiar el impacto de la cuantizacion afín int8 en modelos MoE.
- Evaluacion de decodificacion especulativa y kernels fusionados: permite medir el efecto de kernels afín de MoE y cabezas LM exactas en hardware Apple, con datos de throughput a 2048, 8192 y 32768 tokens.

## Benchmarks y rendimiento

Calidad frente a la fuente BF16 (20 prompts de siguiente token + 5 continuaciones codiciosas de 48 tokens):

| Metrica | Valor |
|---|---:|
| Coincidencia top-1 de siguiente token vs BF16 | 20 / 20 |
| Divergencia KL (bits) media / maxima | 0,0114 / 0,066 |
| Continuaciones codiciosas de 48 tokens identicas | 2 / 5 |
| Prefijo comun medio | 28,2 / 48 tokens |

Rendimiento de decodificacion (Qwen3.5-0.8B-MoE, codicioso, CommandGraph activado, MacBook Pro M5 Pro 24 GB, FreeToken-metal):

| Pesos | @2048 tok/s | @8192 tok/s | @32768 tok/s |
|---|---:|---:|---:|
| BF16 | 149,9 | 143,2 | 119,4 |
| int8 (este repo) | 222,6 (+48,5%) | 205,3 (+43,4%) | 164,9 (+38,1%) |
| int4 | 302,2 (+101,6%) | 267,3 (+86,7%) | 202,8 (+69,8%) |

Con el kernel fusionado de decodificacion MoE afín (PR #29): int8 alcanza 280,4 tok/s @2048 y 251,5 @8192 (+12,5% / +10,9% sobre la ruta previa). Con la cabeza LM exacta (PR #26, sombra de 2 bits + verificacion exacta): ~319 tok/s @2048 y ~286 @8192, con salida identica token a token en 240/240 tokens probados.

Barrido de concurrencia acotada (mac1, `ftm serve --max-running-requests 32 --num-token 32768 --linear-state-checkpoints 4`, prompts de ~890 tokens): decodificacion agregada int8 de 170,6 / 237,8 / 305,3 / 375,6 / 409,9 / 441,9 tok/s a concurrencia 1/2/4/8/16/32 (BF16: 128,8 / 196,9 / 262,6 / 346,7 / 398,1 / 444,3).

Contexto largo: con cache KV int8 (rama `feat/kv-quant`) a 64K, se pasa de 136,0 tok/s (pesos int8 automatico) a 163,2 tok/s (+20,0%).

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: 769 MiB de pesos en int8 (826 MB de directorio); el modelo base BF16 ocupa 1,41 GB. La memoria adicional depende del contexto y de la cache KV (int8 KV cache disponible como opcion no predeterminada).
- GPU recomendadas: Apple Silicon con Metal (medido en MacBook Pro M5 Pro 24 GB y M3 Pro 36 GB). No se reportan mediciones en GPU NVIDIA.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada; no hay datos para GPU de consumo NVIDIA.
- Opciones de despliegue: FreeToken-metal (`ftm serve`), con soporte de MLX; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput estimados: ~222 tok/s @2048 en int8 sin kernels extra; hasta ~319 tok/s @2048 con cabeza LM exacta; hasta 441,9 tok/s agregados con concurrencia 32.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-MoE-A0.6B-int8-mlx (este) | 0,8B totales / 0,6B activos | hasta 64K (KV int8) | ~222 tok/s @2048 en M5 Pro (int8) | Apache-2.0 | Hugging Face, MLX |
| Qwen3.5-0.8B-MoE-A0.6B (BF16) | 0,8B totales / 0,6B activos | no disponible | ~150 tok/s @2048 en M5 Pro | Apache-2.0 | Hugging Face |
| Qwen3.5-0.8B-MoE-A0.6B int4 | 0,8B totales / 0,6B activos | no disponible | ~302 tok/s @2048 en M5 Pro | Apache-2.0 | Hugging Face |
| Qwen3.5-0.8B denso | no disponible | no disponible | no evaluado frente a este modelo | no disponible | no disponible |

La model card indica explicitamente que no se ha evaluado frente al Qwen3.5-0.8B denso original.

## Limitaciones y advertencias

- La cuantizacion int8 no es bit-exacta: solo 2 de 5 continuaciones codiciosas de 48 tokens coinciden con BF16, con un prefijo comun medio de 28,2 tokens.
- El modelo solo soporta ingles; no hay evidencia de capacidades multilingues.
- Las mediciones son de una sola maquina (Apple M5 Pro 24 GB / M3 Pro 36 GB) y exclusivamente en Apple Silicon con Metal; no hay datos para otras plataformas.
- La cache KV int8 es con perdida y no esta activada por defecto.
- El recuento de parametros (0,8B / 0,6B) no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- No hay informacion sobre sesgos, riesgo de alucinacion ni evaluaciones de seguridad.
- Licencia Apache-2.0: permite uso comercial con atribucion, pero el modelo base y sus derivados deben cumplir las condiciones de la licencia.
- La model card recomienda int8 como punto de preservacion de calidad; int4 implica una perdida de calidad visible.
- No se han publicado benchmarks estandar (MMLU, HumanEval, GSM8K) que permitan comparar capacidades de razonamiento o codigo.

## Enlaces

- Hugging Face: https://huggingface.co/staccs/Qwen3.5-0.8B-MoE-A0.6B-int8-mlx
- Modelo base: https://huggingface.co/bayliner1980/Qwen3.5-0.8B-MoE-A0.6B
- Repositorio FreeToken-metal: https://github.com/FlashML-org/FreeToken-metal
- Fork con kernel de cuantizacion: https://github.com/staccDOTsol/FreeToken-metal
