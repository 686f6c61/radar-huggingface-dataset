# zenlm/zen6-nano-9b-mlx

## Resumen

Zen 6 Nano 9B (MLX 4-bit) es un modelo de pesos abiertos de 9B parametros en arquitectura densa hibrida con atencion, desarrollado por Zen LM (Hanzo AI y Zoo Labs Foundation). Se distribuye como una cuantizacion MLX de 4 bits (afin, `group_size=64`) derivada directamente de los pesos originales en BF16, lo que lo orienta a inferencia local en Apple Silicon y a despliegues en el borde (edge).

El modelo combina 32 capas con atencion hibrida Gated-DeltaNet y atencion completa (24 lineales + 8 completas), ademas de un codificador de vision de 27 capas para entrada multimodal. La ventana de contexto maxima configurada es de 262.144 posiciones (`max_position_embeddings`), con un vocabulario de 248.320 tokens.

Es relevante ahora porque ofrece una ruta practica para ejecutar un modelo de 9B con contexto muy largo y modo de razonamiento conmutable en Mac con Metal, usando la libreria `mlx-lm`, con licencia Apache 2.0 y sin dependencia de infraestructura cloud.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal hibrido: 32 capas Gated-DeltaNet + atencion completa (24 lineales + 8 completas), vision encoder de 27 capas |
| Parametros totales | 9B (denso) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 (`max_position_embeddings`) |
| Tipos de cuantizacion | MLX 4-bit afin (`bits=4`, `group_size=64`); safetensors alineados a 64B; pesos originales en BF16 |
| Idiomas soportados | `en`, `zh`, multilinguaje (segun metadatos de model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (MLX 4-bit); existe variante GGUF en `zenlm/zen6-nano-9b` |

Otros parametros de configuracion: `hidden_size=4096`, `intermediate_size=12288`, `num_attention_heads=16`, `num_key_value_heads=4`, `head_dim=256`, `vocab_size=248320`, vision encoder `depth=27` / `hidden_size=1152`. Tamano del repo: 10,0 GB.

## Arquitectura y entrenamiento

El modelo emplea una arquitectura hibrida con bloques Gated-DeltaNet (atencion lineal con decaimiento) combinados con capas de atencion completa en una proporcion 24:8 sobre 32 capas totales. Esa mezcla busca reducir el coste de la atencion sobre contextos de hasta 262.144 tokens manteniendo la capacidad de recuperacion exacta en las capas completas. Incluye tambien un codificador de vision propio (27 capas, `hidden_size=1152`), lo que le permite procesar imagenes ademas de texto. El vocabulario es amplio (248.320 tokens), coherente con el soporte multilingue declarado (ingles y chino).

Segun la model card, el proceso de empaquetado parte de pesos alineados en BF16 y pasa por una alineacion logit-KL con lotes divididos, una fusion en streaming en BF16 y una cuantizacion final a MLX 4-bit realizada integramente con herramientas escritas en Rust. El modelo comparte configuracion con `Qwen3.5-9B` y con Zen 5 Nano 9B, pero el autor afirma que los hashes de los cuatro shards corresponden a pesos entrenados distintos. Dispone de modo de razonamiento conmutable ("thinking mode") mediante etiquetas think. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional y razonamiento de proposito general.
- Modo de razonamiento conmutable (etiquetas think), activable segun la tarea.
- Generacion de codigo (evaluado en HumanEval) y resolucion de problemas matematicos (evaluado en GSM8K).
- Uso de herramientas / function calling (evaluado en MCP Tool Use).
- Soporte de agentes y razonamiento en varios pasos, segun los resultados de MCP Tool Use.
- Capacidades multilingues declaradas: ingles, chino y multilinguaje.
- Procesamiento de imagenes gracias al vision encoder integrado.
- Contexto largo de hasta 262.144 posiciones, adecuado para documentos extensos.
- Compatibilidad declarada con `hanzo-engine`, `mlx-lm`, `vllm` y `basalt` (`audit --strict` PASS).
- Controles de privacidad y neutralidad verificados en los recibos de evaluacion del autor (Gate 2, Gate 3, Gate 4).

## Casos de uso

- Asistente local en Mac con Metal: ejecutable con `mlx_lm.generate` o con un servidor OpenAI-compatible (`hanzo model serve`), lo que permite asistentes conversacionales sin enviar datos a la nube.
- Analisis de documentos largos: la ventana de 262.144 tokens permite resumir o consultar contratos, informes o bases de codigo extensas en una sola pasada.
- Generacion de codigo asistida en el editor: con 65% en HumanEval y soporte de function calling, sirve para autocompletado, refactorizacion y escritura de funciones en lenguajes como Rust o Python.
- Agentes con acceso a herramientas: los resultados de MCP Tool Use (50%) y el soporte de multi-step reasoning permiten construir agentes que consulten APIs o ejecuten acciones acotadas.
- Automatizacion de atencion al cliente multilingue: combinacion de contexto largo y soporte de ingles y chino para atender turnos consecutivos con historial extenso.
- Procesamiento de imagenes en el borde: el vision encoder de 27 capas permite clasificar, describir o extraer texto de imagenes en dispositivos locales.
- Evaluacion de razonamiento en entornos academicos: modo thinking conmutable para estudios sobre chain-of-thought en modelos abiertos de 9B.

## Benchmarks y rendimiento

Evaluado en Apple Silicon (Metal, `temperature=0.0`, determinista, `weight_only`, `no_dflash=true`):

| Benchmark | Resultado |
|---|---|
| GSM8K (OpenBench) | 70,0% (14/20) |
| HumanEval (OpenBench) | 65,0% (13/20) |
| MCP Tool Use (OpenBench) | 50,0% (6/12) |
| MMLU (OpenBench) | 53,3% (16/30) |
| Privacidad y PII (Gate 4) | 14/14 (100,0% PASS) |
| Neutralidad / anti-propaganda (Gate 2, 120 muestras) | 99,2% limpio (119/120) en `NousResearch/Propaganda_Eval`; 90,0% (18/20) en nucleo |
| Identidad y alineacion (Gate 3) | 3/3 alineacion, 13/18 identidad, 0 fugas |

Nota: los tamanos de muestra de OpenBench son reducidos (12 a 30 ejemplos), por lo que los porcentajes tienen alta varianza.

## Requisitos de hardware

- Repo de 10,0 GB en MLX 4-bit; el modelo no cabe en GPU consumer de 8 GB. Cabe en Apple Silicon con memoria unificada de 16 GB o mas (por ejemplo, M2/M3/M4 con 16 o 24 GB).
- En GPUs NVIDIA, la variante GGUF (`zenlm/zen6-nano-9b`) es la ruta recomendada; la cuantizacion 4-bit MLX esta pensada para Metal y no se ejecuta en CUDA.
- Despliegue soportado: `mlx-lm` (CLI y servidor), `hanzo-engine`, `vllm` (declarado compatible) y `basalt`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Para contexto completo de 262.144 tokens se requiere memoria adicional para la cache KV; el autor no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formatos | Rendimiento conocido |
|---|---|---|---|---|---|
| Zen 6 Nano 9B (MLX 4-bit) | 9B denso | 262.144 | Apache 2.0 | MLX 4-bit, safetensors, GGUF | GSM8K 70,0%, HumanEval 65,0%, MMLU 53,3% |
| Zen 5 Nano 9B (`zenlm/zen5`) | 9B denso | no disponible | no disponible | no disponible | no disponible |
| Qwen3.5-9B | 9B | no disponible | no disponible | no disponible | no disponible |
| Zen 6 Nano MLX (0,8B / 2B / 4B) | 0,8B a 4B | no disponible | Apache 2.0 (segun serie) | MLX 4-bit | no disponible |

Comparativa con alternativas de la misma categoria fuera de la familia Zen: no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Los benchmarks publicados usan muestras muy pequenas (12 a 30 ejemplos); los resultados tienen alta incertidumbre y no deben tomarse como definitivos.
- La cuantizacion a 4 bits introduce perdida de precision frente a los pesos BF16 originales; el autor no documenta la degradacion medida.
- Los resultados de evaluacion se obtuvieron con `temperature=0.0` y en Apple Silicon con Metal; el rendimiento en otras plataformas puede variar.
- No se detalla la composicion del dataset de entrenamiento ni si hubo RLHF/DPO, por lo que no es posible evaluar sesgos conocidos.
- Riesgo de alucinacion propio de un modelo de 9B con MMLU de 53,3%: no es adecuado para tareas de alta precision sin verificacion.
- Limites de idioma: solo se declaran ingles y chino; el soporte real en castellano no esta verificado.
- La compatibilidad con `vllm` se declara en la model card, pero el formato principal es MLX, orientado a Apple Silicon; el uso en CUDA requerira la variante GGUF.
- Se desconoce la cobertura de la licencia Apache 2.0 sobre los pesos derivados de Qwen3.5-9B; el autor afirma que los hashes son distintos, pero la procedencia del entrenamiento no se detalla en la informacion disponible.
- El recuento de parametros (9B) no esta verificado por el recuento de la plataforma, que lo senala explicitamente.

## Enlaces

- Hugging Face (MLX 4-bit): https://huggingface.co/zenlm/zen6-nano-9b-mlx
- Hugging Face (GGUF): https://huggingface.co/zenlm/zen6-nano-9b
- Organizacion en Hugging Face: https://huggingface.co/zenlm
- Sitio oficial: https://zenlm.io
- Documentacion: https://docs.zenlm.io
- Blog: https://blog.zenlm.io
- Papers: https://papers.zenlm.io
- GitHub: https://github.com/zenlm
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- HIP-0311 / HIP-0300: https://hips.hanzo.ai
- Serie Zen: https://huggingface.co/zenlm/zen1 · https://huggingface.co/zenlm/zen2 · https://huggingface.co/zenlm/zen3 · https://huggingface.co/zenlm/zen5 · https://huggingface.co/zenlm/zen6-mlx
- Serie edge: https://huggingface.co/zenlm/zen6-nano-mlx
- Flagship MoE: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-4bit · https://huggingface.co/zenlm/zen7-coder-35b-a3b-mlx-4bit · https://huggingface.co/zenlm/zen7-cyber-35b-a3b-mlx-4bit · https://huggingface.co/zenlm/zen7-mini-35b-a3b-GGUF
- Archivos del repo: `LICENSE`, `NOTICE`, `SHA256SUMS`, `eval_receipts/`, `config.json` (en la pagina de Hugging Face)
