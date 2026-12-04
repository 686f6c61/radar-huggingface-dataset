# RTorney/Hy4-Flash-Kurhah-GGUF

## Resumen

Hy4-Flash-Kurhah-GGUF es una familia de cuantizaciones GGUF de muy baja precisión derivadas del modelo base `tencent/Hy4-flash`, un transformer MoE multimodal de 222.680 millones de parámetros con capacidades de razonamiento y visión. El trabajo lo publica el usuario RTorney y no se trata de un modelo entrenado desde cero, sino de una destilación y optimización de cuantización sobre el BF16 oficial. Su propuesta central es hacer viable un modelo de escala frontier en hardware de consumo: dos RTX 3090 (48 GB de VRAM) o una estación de trabajo Blackwell de 96 GB.

La innovación técnica se apoya en tres piezas: una pipeline de streaming que recorre los 445 GB del BF16 oficial capturando logits del profesor, puntuaciones de saliencia REAP por experto y estadísticas de activación; una destilación de conocimiento generalizada (GKD) en FP32 contra las distribuciones del profesor; y PV-Tuning aplicado directamente sobre las escalas de superbloque de los tensores IQ2. El resultado son ficheros de entre 32,78 y 59,01 GiB que, según el autor, superan en perplejidad y divergencia KL a cuantizaciones de 2 y 3 bits sin destilar, e incluso a Q4_K_M en código fuera de dominio.

Es relevante ahora porque demuestra que la poda de expertos (REAP al 25 %) combinada con destilación de precisión completa permite ejecutar un MoE de 222B con 384 expertos y K=12 en 48 GB de VRAM, manteniendo visión y contexto largo, algo que hasta hace poco requería hardware de centro de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (texto + visión), con bridges mHC, expertos compartidos, routers, atención MLA y módulo Engram |
| Parametros totales | 222.680 millones (modelo base) |
| Parametros activos | K=12 sobre 384 expertos (variante Ultra) o K=16 sobre 512 expertos (variantes XS y S); número exacto de parámetros activos no disponible |
| Longitud de contexto | No disponible en la información proporcionada; el autor menciona ejecución con "32K+Vision" en la variante Ultra |
| Tipos de cuantizacion | IQ2_XXS, IQ2_XS, IQ2_S, IQ3_XXS, Q6_K, Q8_0, FP8_E4M3 (shard Engram), BF16 (proyector de visión) |
| Idiomas soportados | Inglés, francés, chino |
| Licencia | other (heredada del modelo base; condiciones concretas no disponibles) |
| Formato de pesos | GGUF (con shard 2 obligatorio en FP8_E4M3 y proyector de visión BF16 en GGUF) |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) de 222.680 millones de parámetros que combina texto y visión. La arquitectura incluye componentes específicos citados por el autor: bridges mHC, expertos compartidos, routers por capa, atención MLA con tensores `k_b`, un módulo Engram con embedding por capa (`per_layer_token_embd`) y un proyector de visión independiente. Las variantes Kurhah modifican la topología del MoE: la Ultra aplica REAP al 25 %, reteniendo 384 de los 512 expertos con K=12 y conservando el 95,70 % de la saliencia media del BF16; las variantes XS y S mantienen los 512 expertos con K=16.

El proceso de cuantización se ejecuta en tres fases. Primero, un streaming capa a capa del BF16 oficial (445 GB) a través de flujos residuales FP32 en una GPU Blackwell de 96 GB, que captura los top-64 logits del profesor y la masa de cola sobre un corpus multilingüe de 524.288 tokens (35 % código Python, 25 % wiki en inglés, 20 % wiki en francés, 20 % matemáticas GSM8K), además de las puntuaciones de saliencia REAP y la importancia para la cuantización IQ2/IQ3 de expertos, con backbone de alta precisión en Q8_0 y Q6_K. Segundo, una destilación GKD con pesos maestros FP32 (cast a FP16 en forward) y grupos de AdamW diferenciales (lr=5e-5 en matrices 2D, lr=7.5e-6 en bridges mHC, normas y sesgos), con una discrepancia de exportación a GGUF verificada inferior a 0,0002. Tercero, PV-Tuning sobre las 72,5 millones de escalas de superbloque FP16 de los tensores IQ2, parcheadas directamente en los campos `ggml_half d` del GGUF sin bytes adicionales.

## Capacidades

- Generación de texto y razonamiento multi-paso, incluyendo algebra y problemas tipo GSM8K.
- Generación de código en Python y C++, con verificación del autor en pruebas de código fuera de dominio.
- Comprensión de imágenes mediante el proyector de visión BF16 (`mmproj-Hy4-flash-bf16.gguf`), que habilita entradas multimodales.
- Soporte multilingüe en inglés, francés y chino.
- Ejecución con contexto largo (el autor reporta 32K más visión en la variante Ultra sobre 2× RTX 3090).
- No se documenta soporte explícito de tool calling, function calling ni modo thinking en la información disponible.

## Casos de uso

- Inferencia local de un MoE de escala frontier en dos RTX 3090: la variante Ultra (32,78 GiB) deja 15,2 GiB libres para contexto largo y visión, lo que permite desplegar el modelo completo en una estación de trabajo de consumo sin offload a RAM.
- Asistencia de código en local: el autor verifica código C++ fuera de dominio y Python, y la variante Ultra supera a Q4_K_M en perplejidad de código C++ (3,0579 frente a 3,3143), lo que la hace adecuada para autocompletado y revisión en entornos con requisitos de privacidad.
- Procesamiento de documentos con imágenes: el proyector de visión BF16 permite extraer información de capturas, diagramas o páginas escaneadas combinándolo con el contexto largo del modelo.
- Razonamiento matemático y tutoría: el corpus de calibración incluye un 20 % de GSM8K y el autor verifica razonamiento algebraico multi-paso, lo que respalda su uso en resolución guiada de problemas.
- Atención multilingüe en inglés, francés y chino: útil para equipos que necesitan un único modelo local que cubra esos tres idiomas sin depender de APIs externas.
- Experimentación en investigación sobre cuantización extrema: los ficheros y la metodología (REAP, GKD, PV-Tuning) sirven como referencia reproducible para estudiar el equilibrio entre tamaño, perplejidad y divergencia KL en MoE de gran escala.
- Despliegue en estación Blackwell de 96 GB: la variante S (49,39 GiB) ofrece la mayor fidelidad (KLD 0,4692) y velocidad de 30,4 t/s en ese hardware.

## Benchmarks y rendimiento

Datos medidos por el autor con `llama-perplexity` (`-fa on -c 512`) y comparación de logits contra el BF16 oficial en un conjunto de test disjunto de 100 chunks de `wikitext-2-raw-v1` (51.200 tokens).

| Modelo (base 222,68B) | Shard 1 | Expertos / activos | KLD ciego vs BF16 | Top-1 / Top-5 | PPL C++ OOD | PPL Wikitext-2 | Velocidad |
|---|---:|---|---:|---:|---:|---:|---|
| Hy4-flash-Q4_K_M oficial | 97,78 GiB | 512 / K=16 | no disponible | no disponible | 3,3143 | 17,6969 | no cabe en 48 GB |
| Maya-XS (GPTQ IQ2_XXS, ref.) | 41,71 GiB | 512 / K=16 | no disponible | no disponible | 3,7713 | 20,4939 | no disponible |
| Kurhah-XS-Base (pre-destilado) | 41,78 GiB | 512 / K=16 | 0,7674 | 67,93 % / 91,00 % | 3,7982 | 22,5340 | ~30 t/s (G4) |
| Kurhah-S-Base (pre-destilado) | 49,39 GiB | 512 / K=16 | no disponible | no disponible | 3,6425 | 20,4922 | ~30 t/s (G4) |
| Kurhah-Ultra-384E-K12-PV | 32,78 GiB | 384 / K=12 | 0,5854 | 69,93 % / 92,75 % | 3,0579 | 12,7712 | 40,6 t/s (2× 3090, 32K+visión), 64,8 t/s (G4) |
| Kurhah-XS-Distill | 41,78 GiB | 512 / K=16 | 0,5170 | 71,84 % / 93,81 % | 2,9216 | 11,0401 | 33,0 t/s (2× 3090), 30,5 t/s (G4) |
| Kurhah-S-Distill | 49,39 GiB | 512 / K=16 | 0,4692 | 73,02 % / 94,47 % | 2,8668 | 10,4672 | 30,4 t/s (G4) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 32,78 GiB para la variante Ultra, 41,78 GiB para XS-Distill, 49,39 GiB para S-Distill y 59,01 GiB para el shard 2 obligatorio (Engram FP8_E4M3).
- El shard 2 puede mantenerse en RAM del sistema con `-ot "per_layer_token_embd=CPU"`, lo que reduce la VRAM efectiva necesaria.
- El proyector de visión BF16 ocupa 997 MiB adicionales en VRAM con `--mmproj`.
- GPU recomendadas: 2× RTX 3090 (48 GB) para Ultra con 15,2 GiB libres para contexto largo y visión; estación de trabajo Blackwell de 96 GB para todas las variantes; configuraciones híbridas GPU+RAM.
- Cabe en GPU de consumo: sí, en dos RTX 3090 o en una GPU única de 48 GB o más; no cabe en una RTX 4090 de 24 GB sin offload.
- Despliegue: llama.cpp (el autor usa `llama-perplexity`, `llama-cli` y `llama-context.cpp`); no se documentan otros runners como vLLM, TGI u Ollama.
- Rendimiento medido: 40,6 t/s en generación con 2× RTX 3090 (prefill 169,8 t/s) y 64,8 t/s en Blackwell G4 para Ultra; 33,0 t/s (prefill 111,1 t/s) para XS-Distill en 2× 3090; 30,4 t/s para S-Distill en G4.

## Comparativa con modelos similares

| Modelo | Parámetros | Expertos / activos | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| Hy4-Flash-Kurhah-Ultra | 222,68B (384 expertos) | K=12 | 32K+ (según autor) | other | GGUF en HF | 32,78 GiB, 40,6 t/s en 2× 3090 |
| Hy4-flash-Q4_K_M oficial | 222,68B | 512 / K=16 | no disponible | other | GGUF en HF | 97,78 GiB, no cabe en 48 GB, PPL C++ 3,3143 |
| Maya-XS (GPTQ IQ2_XXS) | 222,68B | 512 / K=16 | no disponible | no disponible | referencia del autor | 41,71 GiB, PPL C++ 3,7713 |
| Kurhah-XS-Base (pre-destilado) | 222,68B | 512 / K=16 | no disponible | other | GGUF en HF | 41,78 GiB, KLD 0,7674, PPL C++ 3,7982 |

## Limitaciones y advertencias

- La licencia es "other" y hereda las condiciones del modelo base `tencent/Hy4-flash`; no se detallan en la información disponible las restricciones concretas para uso comercial, por lo que deben consultarse antes de producción.
- Solo se declaran tres idiomas (inglés, francés y chino); el rendimiento en castellano no está verificado.
- La cuantización IQ2 extrema introduce pérdida de fidelidad medible: incluso la mejor variante (S-Distill) presenta una KLD de 0,4692 y un acuerdo Top-1 del 73,02 % frente al BF16, lo que implica divergencia respecto al modelo original.
- Riesgo de alucinación inherente al modelo base y potencialmente amplificado por la cuantización agresiva y la poda de expertos; no se han publicado evaluaciones de factualidad.
- La variante Ultra reduce el número de expertos de 512 a 384, lo que puede degradar capacidades especializadas no representadas en el corpus de calibración.
- El repositorio ocupa 197,5 GB y exige descargar el shard 2 (59,01 GiB) por separado y renombrarlo o enlazarlo para que coincida con el shard 1 elegido.
- El shard 2 en FP8_E4M3 requiere gestión explícita de offload a CPU en configuraciones de 48 GB.
- No hay datos publicados de benchmarks estándar (MMLU, HumanEval, GSM8K) ni evaluaciones independientes; todas las métricas proceden del autor.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, sin validación de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/RTorney/Hy4-Flash-Kurhah-GGUF
- Modelo base: https://huggingface.co/tencent/Hy4-flash
