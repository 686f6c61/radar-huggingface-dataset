# prithivMLmods/MiniCPM5-15B-A2.5B-GGUF

## Resumen

MiniCPM5-15B-A2.5B es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) disperso desarrollado por OpenBMB, disenado para agentes nativos que se ejecutan en dispositivos de borde como telefonos, PCs y hardware embebido. Combina 15.000 millones de parametros totales con solo 2.500 millones de parametros activos por token, lo que permite un equilibrio entre calidad de razonamiento y eficiencia computacional. La arquitectura, implementada como `MiniCPM5MoEForCausalLM`, selecciona 16 de 160 expertos enrutados mas 1 experto compartido a lo largo de 27 capas MoE que siguen a una capa densa.

El modelo destaca por su ventana de contexto de 524.288 tokens, su entrenamiento post-entrenamiento mediante JustRL-II (aprendizaje por refuerzo de horizonte largo) y destilacion on-policy multi-profesor (MOPD) con 22 profesores, y su capacidad de llamada a herramientas en paralelo. Segun la model card, alcanza 52 tokens por segundo en un iPhone 18 Pro Max y 30 tokens por segundo en aproximadamente 3 GB de memoria, lo que lo posiciona como una opcion viable para inferencia en dispositivo.

Esta ficha corresponde especificamente a la version GGUF publicada por prithivMLmods, que ofrece cuantizaciones desde 2 bits (IQ2_S, 4,58 GB) hasta 4 bits (Q4_K_M, 9,12 GB), incluyendo una variante MXFP4_MOE optimizada para hardware NVIDIA Blackwell. La licencia es Apache 2.0 y los idiomas soportados son ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso (MiniCPM5MoEForCausalLM), 1 capa densa + 27 capas MoE |
| Parametros totales | 15.002.556.640 (15B) |
| Parametros activos | 2.5B por token (16 de 160 expertos enrutados + 1 experto compartido) |
| Longitud de contexto | 524.288 tokens |
| Tipos de cuantizacion | IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ4_XS, IQ4_NL, MXFP4_MOE, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M (BF16 en el modelo base) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (esta version); el modelo base tambien en BF16, MLX, GPTQ y LiteRT-LM |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mixture-of-Experts dispersa con 15B parametros totales y 2.5B activos por token. La red consta de una capa densa inicial seguida de 27 capas MoE, cada una con 160 expertos enrutados de los que se seleccionan 16 por token, mas un experto compartido. Incorpora enrutamiento con prefetch nativo de expertos, una tecnica orientada a reducir la latencia de acceso a expertos en hardware de borde. El contexto maximo es de 524.288 tokens.

El post-entrenamiento combina JustRL-II, un esquema de aprendizaje por refuerzo de horizonte largo, con destilacion on-policy multi-profesor (MOPD) empleando 22 profesores. Los datos de entrenamiento provienen de los datasets de OpenBMB: Ultra-FineWeb, UltraX-Preview, Ultra-FineWeb-L3, UltraData-Math, UltraData-Code, UltraData-SFT-2605, UltraData-SFT-Agent-2609 y UltraData-RL-2609. El numero exacto de tokens de entrenamiento no esta disponible en la informacion proporcionada. El modelo base incluye modelos draft especulativos DSpark para decodificacion especulativa.

## Capacidades

- Generacion de texto y razonamiento de multiples pasos.
- Razonamiento matematico avanzado, con resultados reportados de 123/126 en CMO 2026 y 32 en IMO 2026.
- Generacion y comprension de codigo, con soporte para tareas de ingenieria de software (SWE-Bench).
- Modo de pensamiento hibrido conmutable mediante el parametro `enable_thinking`.
- Llamada a herramientas en paralelo (multi-tool calling) compatible con arneses como Claude Code y Codex CLI.
- Soporte de function calling y uso como agente nativo en flujos multi-paso.
- Capacidades multilingues limitadas a ingles y chino.
- Optimizado para inferencia en dispositivo (telefonos, PCs, hardware de borde).

## Casos de uso

- Agentes en dispositivo para telefonos y PCs: el modelo puede ejecutar tareas de agente multi-paso localmente gracias a sus 2.5B parametros activos y su contexto de 524.288 tokens, evitando la dependencia de la nube y reduciendo la latencia.
- Asistencia de codigo en IDE: con soporte de tool calling y modo de pensamiento conmutable, puede integrarse en entornos de desarrollo para autocompletado, refactorizacion y explicacion de codigo, activando el razonamiento profundo solo cuando sea necesario.
- Automatizacion de ingenieria de software: su rendimiento reportado en SWE-Bench Verified (68,4) y Terminal-Bench v2.1 (50,2) lo hace adecuado para pipelines que resuelven issues y ejecutan comandos en terminal.
- Razonamiento matematico y educativo: los resultados en competiciones (CMO, IMO) permiten su uso en tutoria de matematicas avanzadas y verificacion de demostraciones.
- Procesamiento de documentos largos: la ventana de 524.288 tokens permite analizar codigos, contratos o expedientes extensos en una sola pasada sin truncamiento.
- Atencion al cliente multilingue (en/zh): conversaciones multi-turno con contexto largo para mercados angloparlantes y chinos, con despliegue local en hardware de borde.
- Despliegue en hardware con recursos limitados: las cuantizaciones de 2 y 3 bits (desde 4,58 GB) permiten ejecutar el modelo en dispositivos con poca RAM, y la variante MXFP4_MOE aprovecha aceleracion FP4 en GPUs Blackwell.

## Benchmarks y rendimiento

| Benchmark | MiniCPM5-15B-A2.5B |
|---|---|
| CMO 2026 | 123/126 |
| IMO 2026 | 32 |
| AIME 2026 | 95,8 |
| IMO-ProofBench | 64,1 |
| SWE-Bench Verified | 68,4 |
| SWE-Bench Pro Verified | 52,2 |
| Terminal-Bench v2.1 | 50,2 |

Segun la model card, el modelo supera a lineas base MoE de clase 30B en AIME 2026, IMO-ProofBench, SWE-Bench Verified, SWE-Bench Pro Verified y Terminal-Bench v2.1. No se dispone de los valores numericos de esas lineas base en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada segun cuantizacion: IQ2_S ~4,58 GB; IQ3_XS ~6,25 GB; IQ4_XS ~8,09 GB; Q4_K_M ~9,12 GB; MXFP4_MOE ~8,75 GB (mas overhead de contexto KV).
- Inferencia en dispositivo: la model card reporta 52 tokens/s en un iPhone 18 Pro Max y 30 tokens/s en aproximadamente 3 GB de memoria.
- GPU recomendadas: la variante MXFP4_MOE esta optimizada para NVIDIA Blackwell (RTX Pro 6000, RTX 50-series, B200, B300) con aceleracion nativa FP4. Para las cuantizaciones K-quant e IQ, cualquier GPU consumer con suficiente VRAM (por ejemplo, RTX 4090 con 24 GB) puede ejecutar las variantes de 4 bits.
- Cabe en GPU consumer: si, las cuantizaciones de 2 a 4 bits caben en GPUs con 8-12 GB de VRAM; las de 4 bits son adecuadas para RTX 4090 y similares.
- Opciones de despliegue: llama.cpp, Ollama, vLLM, SGLang, Transformers, MLX-VLM y text-generation-inference.
- Latencia y throughput: los unicos datos disponibles son los de dispositivo movil citados (52 y 30 tokens/s); no se dispone de cifras para GPU en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Notas |
|---|---|---|---|---|
| MiniCPM5-15B-A2.5B | 15B / 2.5B | 524.288 | Apache 2.0 | MoE orientado a borde, modo thinking, multi-tool calling |
| Lineas base MoE de clase 30B | ~30B / no disponible | no disponible | no disponible | Segun la model card, superadas por MiniCPM5 en AIME 2026, IMO-ProofBench, SWE-Bench y Terminal-Bench v2.1 |
| Alternativas de 7-8B densas | ~7-8B / densas | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos detallados de modelos comparables especificos en la informacion proporcionada; la unica referencia son las lineas base MoE de clase 30B mencionadas en la model card.

## Limitaciones y advertencias

- Idiomas limitados a ingles y chino; el rendimiento en castellano u otros idiomas no esta documentado.
- Riesgo de alucinacion inherente a los modelos de lenguaje; los benchmarks de razonamiento no garantizan correccion factual en produccion.
- Sesgos potenciales derivados de los datasets de entrenamiento (Ultra-FineWeb y otros de OpenBMB), no cuantificados en la informacion disponible.
- Las cuantizaciones de 2 y 3 bits pueden degradar la calidad de forma notable; la propia model card advierte de perdida de calidad en IQ2_S, IQ3_XXS y Q2_K.
- El rendimiento en dispositivo depende del hardware; las cifras de tokens/s corresponden a un dispositivo concreto (iPhone 18 Pro Max) y no son extrapolables.
- Aunque la licencia Apache 2.0 permite uso comercial, conviene verificar las condiciones de los datasets de entrenamiento y de los modelos base.
- Esta version GGUF es una cuantizacion de terceros (prithivMLmods); para produccion critica se recomienda validar contra el modelo base BF16.

## Enlaces

- Repositorio GGUF: https://huggingface.co/prithivMLmods/MiniCPM5-15B-A2.5B-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Perfil del autor de la cuantizacion: https://huggingface.co/prithivMLmods
