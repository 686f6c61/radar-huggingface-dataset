# prithivMLmods/MiniCPM5-15B-A2.5B-GGUF

## Resumen

MiniCPM5-15B-A2.5B es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) disperso desarrollado por OpenBMB, disenado especificamente para agentes que se ejecutan de forma nativa en dispositivos (telefonos, PCs y hardware de borde). Cuenta con 15.000 millones de parametros totales y 2.500 millones de parametros activos por token, lo que le permite un rendimiento computacional cercano a un modelo denso de 2.5B pero con la capacidad de representacion de uno de 15B. Esta ficha cubre la cuantizacion GGUF publicada por prithivMLmods, que facilita su despliegue en llama.cpp y Ollama.

La arquitectura emplea 27 capas MoE tras una capa densa inicial, seleccionando 16 de 160 expertos enrutados mas 1 experto compartido por token. Dispone de una ventana de contexto de 524.288 tokens, lo que lo situa en la liga de los modelos de contexto largo. El post-entrenamiento combina JustRL-II (aprendizaje por refuerzo de horizonte largo) con destilacion on-policy multi-profesor (MOPD) de 22 profesores, ademas de un mecanismo nativo de prefetch de expertos para reducir la latencia en hardware de borde.

El modelo es relevante ahora porque demuestra que un MoE de 15B puede alcanzar cotas de razonamiento matematico de nivel de medalla (123/126 en CMO 2026, 32 en IMO 2026) y superar a baselines MoE de clase 30B en pruebas como AIME 2026 (95.8) o SWE-Bench Verified (68.4), todo ello con licencia Apache 2.0 y capacidad de ejecucion en un iPhone a 52 tokens/s. La publicacion GGUF amplia su accesibilidad a entornos con llama.cpp y hardware consumer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso (MiniCPM5MoEForCausalLM): 1 capa densa + 27 capas MoE, 160 expertos enrutados, top-16 + 1 experto compartido |
| Parametros totales | 15.002.582.728 (15B) |
| Parametros activos | 2.5B por token |
| Longitud de contexto | 524.288 tokens |
| Tipos de cuantizacion | NVFP4, MXFP4_MOE, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_K_S, Q4_K_M (y superiores en el repo) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de cuantizacion); el modelo base se distribuye en BF16, MLX, GPTQ y LiteRT-LM |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer con mezcla de expertos dispersa: una capa densa inicial seguida de 27 capas MoE, cada una con 160 expertos enrutados de los que se activan 16 por token, mas un experto compartido siempre activo. Esta configuracion mantiene el coste de inferencia en el orden de un modelo de 2.5B activos mientras preserva la capacidad de un modelo de 15B. Incorpora un mecanismo nativo de prefetch de expertos orientado a reducir la latencia en hardware de borde y a hacer viable el despliegue on-device.

El entrenamiento utiliza los datasets de OpenBMB: Ultra-FineWeb, UltraX-Preview, Ultra-FineWeb-L3, UltraData-Math, UltraData-Code, UltraData-SFT-2605, UltraData-SFT-Agent-2609 y UltraData-RL-2609. El post-entrenamiento combina JustRL-II (aprendizaje por refuerzo de horizonte largo) con destilacion on-policy multi-profesor (MOPD) de 22 profesores. El modelo soporta un modo de razonamiento hibrido conmutable mediante el parametro `enable_thinking`, asi como llamadas a multiples herramientas en paralelo en arneses como Claude Code y Codex CLI. El numero exacto de tokens de entrenamiento no esta disponible en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional y razonamiento de multiples pasos.
- Razonamiento matematico de alto nivel (nivel de medalla en competiciones, segun la model card).
- Generacion y edicion de codigo, con resultados en SWE-Bench y Terminal-Bench.
- Llamada a herramientas (tool calling / function calling) y llamada a multiples herramientas en paralelo.
- Soporte de agentes y razonamiento multi-paso en arneses como Claude Code y Codex CLI.
- Modo de razonamiento hibrido conmutable mediante `enable_thinking`.
- Capacidades multilingues limitadas a ingles y chino.
- Optimizado para despliegue on-device y edge (telefonos, PCs, hardware de borde).

## Casos de uso

- Agentes on-device en telefonos: el modelo puede ejecutarse en un iPhone 18 Pro Max a 52 tokens/s (o 30 tokens/s en ~3 GB de memoria), lo que permite asistentes locales con razonamiento multi-paso sin depender de la nube.
- Automatizacion de tareas de codigo en pipelines: con soporte de tool calling y resultados en SWE-Bench Verified (68.4) y Terminal-Bench v2.1 (50.2), puede integrarse en flujos de CI/CD para resolver issues, generar parches y ejecutar comandos en terminal.
- Razonamiento matematico y tutorizacion: sus resultados en AIME 2026 (95.8) e IMO-ProofBench (64.1) lo hacen adecuado para resolver problemas de competicion y explicar demostraciones paso a paso.
- Agentes de escritorio con contexto largo: la ventana de 524.288 tokens permite mantener conversaciones o documentos extensos en memoria, util para asistentes de PC que analizan repositorios o documentacion completa.
- Despliegue en hardware consumer con llama.cpp u Ollama: las cuantizaciones Q4_K_M (9.12 GB) e IQ4_XS (8.09 GB) permiten ejecutar el modelo en GPUs consumer y equipos con RAM moderada.
- Atencion al cliente multilingue (en/zh): conversaciones multi-turno con contexto largo en ingles y chino, con modo de razonamiento conmutable para equilibrar latencia y calidad.
- Procesamiento en el borde con requisitos de privacidad: al ejecutarse localmente en dispositivos, evita enviar datos sensibles a servidores externos, adecuado para entornos regulados.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| CMO 2026 | 123/126 |
| IMO 2026 | 32 |
| AIME 2026 | 95.8 |
| IMO-ProofBench | 64.1 |
| SWE-Bench Verified | 68.4 |
| SWE-Bench Pro Verified | 52.2 |
| Terminal-Bench v2.1 | 50.2 |
| Rendimiento on-device (iPhone 18 Pro Max) | 52 tokens/s (30 tokens/s en ~3 GB de memoria) |

Segun la model card, supera a baselines MoE de clase 30B en AIME 2026, IMO-ProofBench, SWE-Bench Verified, SWE-Bench Pro Verified y Terminal-Bench v2.1. No se proporcionan resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion: NVFP4 10.3 GB; MXFP4_MOE 8.75 GB; IQ4_NL 8.55 GB; IQ4_XS 8.09 GB; Q4_K_M 9.12 GB; Q4_K_S 8.59 GB; Q3_K_L 7.83 GB; Q3_K_M 7.23 GB; Q3_K_S 6.59 GB; IQ3_M 6.67 GB; IQ3_S 6.59 GB; IQ3_XS 6.25 GB; IQ3_XXS 5.87 GB; Q2_K 5.58 GB; IQ2_M 5.02 GB; IQ2_S 4.58 GB.
- GPU recomendadas: NVFP4 y MXFP4_MOE estan optimizadas para NVIDIA Blackwell (RTX Pro 6000, RTX 50-series, B200, B300). Las cuantizaciones Q4/IQ4 son adecuadas para GPUs consumer con 8-12 GB de VRAM.
- Cabe en GPU consumer: si, con cuantizaciones de 4 bits o inferiores (por ejemplo, Q4_K_M con 9.12 GB o IQ4_XS con 8.09 GB) en GPUs de 8-12 GB de VRAM.
- Opciones de despliegue: llama.cpp (llama-cli), Ollama, Transformers, vLLM, SGLang y MLX-VLM.
- Latencia y throughput: 52 tokens/s en iPhone 18 Pro Max; 30 tokens/s en ~3 GB de memoria. No se dispone de datos de throughput en GPU en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Notas |
|---|---|---|---|---|
| MiniCPM5-15B-A2.5B | 15B / 2.5B | 524.288 | Apache 2.0 | MoE on-device, modo thinking conmutable, tool calling paralelo |
| Baselines MoE de clase 30B (segun model card) | ~30B | no disponible | no disponible | Superados por MiniCPM5 en AIME 2026, IMO-ProofBench, SWE-Bench y Terminal-Bench |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | No se dispone de datos detallados de modelos comparables en la informacion proporcionada |

La model card menciona comparaciones con baselines MoE de clase 30B, pero no identifica modelos concretos ni proporciona sus especificaciones completas.

## Limitaciones y advertencias

- Idiomas limitados a ingles y chino; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Riesgo de alucinacion inherente a los modelos de lenguaje, especialmente en tareas de razonamiento abierto o generacion de codigo sin verificacion.
- Los resultados de benchmarks provienen de la model card del autor y no han sido verificados de forma independiente en la informacion disponible.
- Las cuantizaciones de 2 y 3 bits (IQ2_S, IQ2_M, Q2_K, IQ3_XXS) presentan perdida de calidad notable; para produccion se recomiendan IQ4_XS, IQ4_NL o Q4_K_M.
- NVFP4 y MXFP4_MOE requieren hardware NVIDIA Blackwell; en otras GPUs no aprovecharan la aceleracion FP4 nativa.
- El rendimiento on-device citado (52 tokens/s) corresponde a un dispositivo concreto (iPhone 18 Pro Max) y puede no reproducirse en otro hardware.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los terminos de los datasets de entrenamiento de OpenBMB para usos especificos.
- El tamano del repo GGUF es de 131.6 GB, lo que requiere espacio de almacenamiento considerable si se descargan multiples cuantizaciones.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/prithivMLmods/MiniCPM5-15B-A2.5B-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Dataset Ultra-FineWeb: https://huggingface.co/datasets/openbmb/Ultra-FineWeb
- Dataset UltraX-Preview: https://huggingface.co/datasets/openbmb/UltraX-Preview
- Dataset Ultra-FineWeb-L3: https://huggingface.co/datasets/openbmb/Ultra-FineWeb-L3
- Dataset UltraData-Math: https://huggingface.co/datasets/openbmb/UltraData-Math
- Dataset UltraData-Code: https://huggingface.co/datasets/openbmb/UltraData-Code
- Dataset UltraData-SFT-2605: https://huggingface.co/datasets/openbmb/UltraData-SFT-2605
- Dataset UltraData-SFT-Agent-2609: https://huggingface.co/datasets/openbmb/UltraData-SFT-Agent-2609
- Dataset UltraData-RL-2609: https://huggingface.co/datasets/openbmb/UltraData-RL-2609
