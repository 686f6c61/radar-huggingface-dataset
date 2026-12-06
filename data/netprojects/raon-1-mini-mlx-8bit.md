# netprojects/Raon-1-mini-MLX-8bit

## Resumen

Raon-1-mini es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por KRAFTON AI y entrenado desde cero. Cuenta con 28.800 millones de parámetros totales, de los cuales 4.300 millones están activos por token (6 de 128 expertos enrutados más 1 compartido), una ventana de contexto de 262.144 tokens y una arquitectura híbrida que combina 18 capas de Raon Delta Attention con 7 capas de MLA con compuerta. Está especialmente orientado a conversación en coreano y tareas agénticas, con modo de razonamiento integrado y seis niveles de esfuerzo configurables por petición.

Esta ficha concreta corresponde a `netprojects/Raon-1-mini-MLX-8bit`, una conversión de 8 bits para Apple Silicon (30,1 GB) realizada por NetProjects a partir de la publicación MXFP8 de KRAFTON. El repositorio incluye el código MLX original de KRAFTON sin modificar (`raon_mlx_model.py`), el tokenizador, la plantilla de chat, el modelo borrador DFlash2 y el cabezal de salida opcional en dos etapas. No se ha reentrenado ni alterado ningún peso: los expertos enrutados conservan los códigos y escalas MXFP8 originales bit a bit, y el resto de capas lineales usan cuantización afín de 8 bits con grupo de 64.

La relevancia de esta build radica en que permite ejecutar localmente en Macs con Apple Silicon un MoE de casi 29.000 millones de parámetros con contexto de 256K y modo de razonamiento, algo que hasta ahora requería GPUs de centro de datos. El autor reporta 105 tok/s en decodificación plana sobre un MacBook Pro M5 Max de 128 GB, con una fidelidad Top-1 del 97,4 % frente a los pesos bf16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido: 18 capas Raon Delta Attention + 7 capas gated MLA |
| Parametros totales | 28.800 millones (según model card; el repo safetensors declara 10.333.536.482 tensores de parámetros, discrepancia no aclarada) |
| Parametros activos | 4.300 millones por token (6 de 128 expertos enrutados + 1 compartido) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | 8 bits (expertos enrutados en MXFP8 nativo de MLX; resto de lineales en afín 8 bits, grupo 64; router, `kv_b_proj` y puertas RDA en bf16) |
| Idiomas soportados | Coreano, inglés, japonés, chino, español, francés y tailandés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

Raon-1-mini emplea una arquitectura MoE con 128 expertos enrutados de los que se activan 6 por token, más un experto compartido, lo que da 4.300 millones de parámetros activos sobre 28.800 millones totales. La columna vertebral alterna 18 capas de Raon Delta Attention (RDA) con 7 capas de atención MLA con compuerta, una combinación poco habitual que busca equilibrar eficiencia de atención de largo alcance con capacidad de representación. El modelo fue entrenado desde cero por KRAFTON AI, aunque la información disponible no detalla el número de tokens de entrenamiento ni la composición exacta del dataset, ni si hubo fases de RLHF o DPO.

La build de NetProjects no modifica el entrenamiento: parte de la revisión `aa14d2989727` de KRAFTON en formato MXFP8 (expertos enrutados en fp8 con una escala potencia de dos por cada 32 entradas, resto en bf16). Aproximadamente el 89 % de los pesos corresponden a los expertos enrutados, que se mantienen idénticos bit a bit; el resto de capas lineales se cuantizan a 8 bits afín con grupo 64, mientras que el cabezal de salida y el embedding de tokens quedan en 8 bits y el router, `kv_b_proj` y las puertas RDA permanecen en bf16. Incluye el modelo borrador DFlash2 para decodificación especulativa, aunque en esta build de 8 bits no aporta velocidad frente a la generación plana.

## Capacidades

- Generación de texto y conversación multi-turno con contexto de hasta 262.144 tokens.
- Razonamiento con seis niveles de esfuerzo seleccionables por petición: `none`, `low`, `medium`, `high`, `xhigh` y `max`.
- Razonamiento matemático y científico de competición (resultados reportados en AIME 2026, HMMT Feb 2026 y GPQA Diamond).
- Soporte de tool calling y function calling, con configuraciones para Hermes Agent, Pi y OpenCode.
- Capacidades agénticas y de razonamiento multi-paso, incluida búsqueda web (BrowseComp Plus).
- Multilingüe nativo en coreano, inglés, japonés, chino, español, francés y tailandés.
- Modo de pensamiento activable mediante `enable_thinking` en la plantilla de chat.
- Cabezal de salida opcional en dos etapas (`head_stage1_a2g64gm.safetensors`).
- Servidor compatible con OpenAI que acepta el parámetro `reasoning_effort`.

## Casos de uso

- Asistente de conversación en coreano: el modelo está entrenado específicamente para diálogo coreano y mantiene coherencia en conversaciones multi-turno largas gracias a su ventana de 262K tokens, lo que lo hace adecuado para atención al cliente o asistentes personales en ese idioma.
- Agente de búsqueda y navegación: con 55,9 en BrowseComp Plus y soporte de tool calling, puede orquestar llamadas a APIs de búsqueda, leer resultados y sintetizar respuestas en varios pasos.
- Resolución de problemas matemáticos y científicos: los niveles de esfuerzo `high`, `xhigh` y `max` permiten activar cadenas de razonamiento extensas para problemas de competición o análisis técnico, con penalización de presencia recomendada a 0 en matemáticas.
- Generación de código en local: la build MLX permite ejecutar el modelo en un MacBook Pro para autocompletado, revisión o generación de código, integrándolo en editores o scripts mediante el servidor compatible con OpenAI.
- Procesamiento de documentos largos en varios idiomas: con 256K de contexto y siete idiomas, puede resumir, extraer información o responder preguntas sobre contratos, informes o bases de conocimiento extensas.
- Automatización de flujos agénticos en Apple Silicon: al ejecutarse con `mlx-lm` y `raon_serve.py`, se puede desplegar como backend de agentes que necesiten razonamiento configurable y tool calling sin depender de la nube.
- Evaluación e investigación de modelos MoE: la disponibilidad del código MLX original y de tres builds (3, 6 y 8 bits) facilita experimentos de cuantización y comparativas de fidelidad frente a bf16.

## Benchmarks y rendimiento

Los datos de benchmarks proceden de KRAFTON y se midieron sobre la publicación original, no sobre esta build cuantizada.

| Benchmark | Resultado |
|---|---|
| AIME 2026 | 96,7 |
| HMMT Feb 2026 | 87,1 |
| GPQA Diamond | 86,0 |
| MultiChallenge | 64,9 |
| BrowseComp Plus | 55,9 |

Rendimiento de esta build (MacBook Pro M5 Max, 128 GB, prompt de código greedy de 400 tokens, esfuerzo `none`):

| Build | Tamano | Top-1 vs bf16 | Decodificacion plana | Decodificacion DFlash2 |
|---|---|---|---|---|
| 6 bits (recomendada) | 24,0 GB | 97,8 % | 118 tok/s | 184 tok/s |
| 8 bits (esta) | 30,1 GB | 97,4 % | 105 tok/s | 81 tok/s |
| 3 bits mixta | 14,4 GB | 93,9 % | 133 tok/s | 252 tok/s |

La métrica Top-1 mide la coincidencia del siguiente token con los pesos bf16 sobre 311 posiciones forzadas por profesor en 8 prompts cortos en inglés y coreano, con pensamiento activado y desactivado.

## Requisitos de hardware

- VRAM/unified memory estimada: 30,1 GB de pesos más overhead de contexto; se recomienda un Mac con al menos 36-48 GB de memoria unificada para contexto moderado y 64-128 GB para contextos largos.
- GPU recomendadas: Apple Silicon (M-series) con memoria unificada amplia; el autor reporta pruebas en MacBook Pro M5 Max de 128 GB. No está pensado para GPUs NVIDIA/AMD, ya que usa MLX.
- Cabe en GPU de consumo: sí, en Macs con memoria unificada suficiente; la build de 3 bits mixta (14,4 GB) está pensada para Macs de 24 GB.
- Opciones de despliegue: `raon_mlx_model.py` (CLI y servidor compatible con OpenAI), `mlx-lm` (`load`/`generate` y `python -m mlx_lm server`), con `trust_remote_code=True`. Requiere Python 3.11+, `mlx==0.32.4`, `mlx-lm==0.32.2` y `transformers==5.20.1`.
- Latencia y throughput: 105 tok/s en decodificación plana y 81 tok/s con DFlash2 en esta build sobre M5 Max; el autor recomienda `--no-dflash` porque el borrador no acelera en 8 bits. Cifras indicativas, dependientes del prompt y de la aceptación de tokens borrador.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Raon-1-mini (esta build MLX 8 bits) | 28,8B | 4,3B | 262.144 | Apache 2.0 | MLX en HF |
| Raon-1-mini (original KRAFTON) | 28,8B | 4,3B | 262.144 | Apache 2.0 | MXFP8/bf16 en HF |
| Raon-1-mini MLX 6 bits (NetProjects) | 28,8B | 4,3B | 262.144 | Apache 2.0 | MLX en HF |
| Raon-1-mini MLX 3 bits mixta (NetProjects) | 28,8B | 4,3B | 262.144 | Apache 2.0 | MLX en HF |
| KRAFTON/Raon-1-mini-mlx (4 bits NVFP4) | 28,8B | 4,3B | 262.144 | Apache 2.0 | MLX en HF |

No se dispone en la información proporcionada de comparativas con modelos de otros fabricantes de la misma categoría (por ejemplo, otros MoE de ~30B con contexto largo), por lo que no se incluyen datos de rendimiento cruzado.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; al ser un modelo entrenado mayoritariamente en coreano e inglés, el rendimiento en español, francés, tailandés y japonés puede ser inferior y no está cuantificado.
- Riesgo de alucinación inherente a los modelos generativos; los benchmarks de razonamiento no garantizan corrección factual en dominios abiertos.
- La discrepancia entre los 28,8B declarados en la model card y los 10.333.536.482 parámetros del repo safetensors no está aclarada en la información disponible y conviene verificarla antes de dimensionar despliegues.
- DFlash2 no aporta velocidad en esta build de 8 bits; el autor recomienda `--no-dflash`, lo que reduce el throughput frente a las builds de 6 y 3 bits.
- El servidor `python -m mlx_lm server` ignora `reasoning_effort`, por lo que para controlar el nivel de razonamiento hay que usar `raon_serve.py`.
- Requiere `trust_remote_code=True` y versiones fijadas de `mlx`, `mlx-lm` y `transformers`; incompatibilidades de versión pueden romper la carga.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los términos del modelo base KRAFTON y de los componentes incluidos (tokenizador, plantilla de chat, modelo borrador).
- Solo funciona en Apple Silicon con MLX; no hay soporte para CUDA, llama.cpp, vLLM ni TGI en esta build.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/netprojects/Raon-1-mini-MLX-8bit
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-mini
- Build MLX oficial de KRAFTON (4 bits NVFP4): https://huggingface.co/KRAFTON/Raon-1-mini-mlx
- Build MLX 6 bits de NetProjects: https://huggingface.co/netprojects/Raon-1-mini-MLX-6bit
- Build MLX 3 bits mixta de NetProjects: https://huggingface.co/netprojects/Raon-1-mini-MLX-3bit-mixed
- NetProjects: https://netprojects.com
