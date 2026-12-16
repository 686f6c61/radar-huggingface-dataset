# ToxGl/ToxSB-Gen2-v1.0

## Resumen

ToxSB Gen 2 v1.0 es un modelo de generacion de texto especializado en programacion de sistemas y backend (ISO C, Python, TypeScript y SQL), desarrollado por ToxGl como parte de la familia de pesos abiertos ToxSB v1.0 (5,34B a 9,08B). Se construye de forma secuencial sobre un tronco congelado bit-exacto de Qwen/Qwen3.5-4B, preservando el 100% de los tensores del tronco y de la generacion anterior mediante SHA-256, con el objetivo declarado de evitar olvido catastrofico ("zero-forgetting").

El modelo emplea una arquitectura MoE modular con 6.478.631.072 parametros totales y un rango de parametros activos estimado entre 4,2B y 5,3B. Su relevancia radica en que anade capacidades de generacion de codigo backend sobre un tronco congelado, sin degradar el conocimiento general del modelo base, y ofrece un motor de inferencia propio (`toxsb serve`) con cuantizacion automatica segun la VRAM disponible, lo que permite ejecutarlo desde GPUs de 6 GB.

La ficha se basa en la informacion publicada en la model card y los metadatos del Hub; los datos no disponibles se indican explicitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE modular (custom_code, `tox sb_text`) sobre tronco congelado Qwen/Qwen3.5-4B |
| Parametros totales | 6.478.631.072 (6,48B) |
| Parametros activos | ~4,2B–5,3B (rango declarado por el autor) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, INT8 (W8A16 nativo), INT4 g64, INT4 g32, INT4 mixed (tronco INT8 + rutados INT4 g64), NF4 (GPUs legacy) |
| Idiomas soportados | en, ru |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (tamano del repo: 13,0 GB) |

## Arquitectura y entrenamiento

ToxSB Gen 2 v1.0 se construye sobre un tronco Qwen/Qwen3.5-4B congelado de forma bit-exacta (426/426 tensores del tronco de texto y tensores de Gen 1 preservados por SHA-256), sobre el que se anaden modulos de routing MoE personalizados. El autor declara un 0% de olvido respecto al modelo base y a la generacion previa, verificable mediante el script `verify/verify_integrity.py`. El modelo es de tipo text-only y esta etiquetado como `modular-llm`, `moe`, `coding` y `zero-forgetting`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card menciona soporte de modo "thinking" mediante `enable_thinking=True` en el chat template, pero no detalla el proceso de entrenamiento que lo habilita. Los modulos de routing personalizados requieren `trust_remote_code=True` en `transformers` o el motor `toxsb serve`.

## Capacidades

- Generacion de texto y codigo especializado en backend y sistemas: ISO C, Python, TypeScript y SQL (SQLite).
- Razonamiento multi-paso y modo "thinking" activable mediante el chat template (`enable_thinking=True`).
- Generacion de codigo para tareas complejas de backend (BigCodeBench-Hard, BIRD-SQLite).
- Conversacion multi-turno (etiqueta `conversational`).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: el motor `toxsb serve` expone una API compatible con OpenAI y ofrece configuracion para harnesses de agentes (hermes, opencode, cline, roo, continue, aider).
- Capacidades multilingues limitadas a ingles y ruso.
- Capacidades de vision o audio: no disponibles (modelo text-only).

## Casos de uso

- Generacion de codigo backend en Python: el modelo puede producir capas de repositorio SQLite con pooling de conexiones y modo WAL, tarea usada como ejemplo en la model card; su especializacion en SQL y Python lo hace adecuado para este tipo de codigo.
- Generacion de codigo C de sistemas: con un 62,0% en McEval-C (50 tareas), es util para tareas de programacion en C dentro de pipelines de desarrollo asistido.
- Desarrollo de APIs TypeScript: con un 82,4% en MultiPL-E TS (159 tareas), puede integrarse en flujos de generacion de codigo TypeScript para backend.
- Consultas y generacion SQL sobre SQLite: con un 17,3% en BIRD-SQLite (150 tareas), es aplicable a tareas de traduccion de lenguaje natural a SQL en entornos SQLite, aunque con margen de mejora.
- Asistente de codigo local en GPU de consumo: gracias a la cuantizacion automatica (`--quant auto`), puede desplegarse en GPUs de 6 GB (por ejemplo, RTX 3060 o 4050 Laptop) con ~4,6 GB de pesos en INT4 y velocidades de 86,5–97,8+ tok/s en RTX 3080 10GB.
- Integracion en harnesses de agentes de codigo: el servidor OpenAI-compatible de `toxsb serve` permite conectarlo a herramientas como aider, cline o continue para asistencia de codigo en local.
- Evaluacion comparativa de tecnicas de congelacion de tronco: el modelo sirve como caso de estudio reproducible de entrenamiento modular sin olvido, con verificacion SHA-256 de integridad de pesos.

## Benchmarks y rendimiento

Resultados declarados por el autor, medidos en BF16 puro con harnesses y presupuestos de tokens identicos. La comparativa es frente al modelo base congelado Qwen/Qwen3.5-4B.

| Benchmark | Qwen3.5-4B | ToxSB Gen 2 v1.0 | Delta |
|---|---:|---:|---|
| Combined Backend (621 tareas) | 309/621 (49,8%) | 328/621 (52,8%) | +19 (p = 0,0344) |
| HumanEval+ (164, 2304t) | 136/164 (82,9%) | 139/164 (84,8%) | +3 |
| MultiPL-E TS (159, 2304t) | 130/159 (81,8%) | 131/159 (82,4%) | +1 |
| BigCodeBench-Hard (148, 3072t) | 27/148 (18,2%) | 32/148 (21,6%) | +5 (+3,4 pp) |
| BIRD-SQLite (150, 2304t) | 18/150 (12,0%) | 26/150 (17,3%) | +8 (+5,3 pp) |
| McEval-C (50, 2304t) | 22/50 (44,0%) | 31/50 (62,0%) | +9 |

No se han publicado resultados de MMLU, GSM8K ni otros benchmarks generales en la informacion disponible. Los logs por tarea estan publicados en el repositorio de GitHub del autor.

## Requisitos de hardware

- VRAM estimada segun cuantizacion (pesos del modelo Gen 2):
  - INT4 g64: ~4,6 GB (cabe en GPUs de 6 GB con margen de KV cache).
  - INT4 g32: ~4,9 GB (GPUs de 8 GB).
  - INT4 mixed (tronco INT8 + rutados INT4): ~5,7 GB (GPUs de 10–12 GB).
  - INT8 (W8A16): ~7,5 GB (GPUs de 16 GB).
  - BF16: ~13,0 GB (GPUs de 24 GB o mas).
- GPUs recomendadas por clase: 6 GB (RTX 3060, 4050 Laptop), 8 GB (RTX 3070, 4060 8G), 10–12 GB (RTX 3080 10G, 3060 12G, 4070 12G), 16 GB (RTX 4060 Ti 16G, 4080, 5080), 24+ GB (RTX 3090, 4090, 5090, A100).
- GPUs legacy (sm < 8.0, RTX 20xx): requieren `pip install 'toxsb[legacy-gpu]'` para cuantizacion NF4 (~4,6 GB).
- Throughput de referencia medido en RTX 3080 10GB con el modelo Gen 4 (Gen 2 es igual o mas rapido): 86,5–97,8+ tok/s en INT4, 70,3–75,2+ tok/s en INT4 mixed, ~55–75+ tok/s en INT8.
- Opciones de despliegue: `toxsb serve gen2` (servidor OpenAI-compatible con cuantizacion automatica), `transformers` con `trust_remote_code=True`. GGUF, llama.cpp y Ollama no estan soportados actualmente por los modulos de routing personalizados.
- Plataformas verificadas: NVIDIA CUDA (Windows nativo sin WSL y Linux). AMD ROCm y Apple Silicon MPS marcados como experimentales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ToxSB Gen 2 v1.0 | 6,48B totales (~4,2–5,3B activos) | no disponible | Codigo backend (C, Python, TS, SQL) sobre tronco congelado | apache-2.0 | Hugging Face + motor `toxsb` |
| Qwen/Qwen3.5-4B (modelo base) | 4B | no disponible | Proposito general | no disponible en la informacion | Hugging Face |
| ToxSB Gen 1 / Gen 4 (misma familia) | 5,34B–9,08B | no disponible | Generaciones previas/posteriores de la familia | apache-2.0 | Hugging Face (ToxGl) |

No se dispone de datos de benchmarks de Qwen3.5-4B fuera de los publicados por ToxGl en su comparativa. No se han identificado en la informacion proporcionada otros modelos comparables de la misma categoria con datos verificables.

## Limitaciones y advertencias

- Techo de conocimiento general: al estar el tronco criptograficamente congelado, el conocimiento general no relacionado con codigo es equivalente al de Qwen/Qwen3.5-4B; no se espera mejora en tareas generales.
- Formato de ejecucion: los modulos de routing personalizados no son soportados por GGUF, llama.cpp ni Ollama; es necesario usar `toxsb serve` o `transformers` con `trust_remote_code=True`.
- Alcance de plataformas: verificado en NVIDIA CUDA (Windows nativo y Linux); AMD ROCm y Apple Silicon MPS son experimentales.
- Idiomas limitados a ingles y ruso; no hay soporte declarado de castellano.
- Rendimiento en SQL y tareas complejas de backend moderado: 17,3% en BIRD-SQLite y 21,6% en BigCodeBench-Hard, lo que implica riesgo de errores en tareas de alta dificultad.
- Riesgo de alucinacion en generacion de codigo no evaluado explicitamente en la informacion disponible.
- Sesgos conocidos: no se documentan sesgos en la model card.
- Licencia apache-2.0: permite uso comercial, pero debe verificarse el cumplimiento de la licencia del modelo base Qwen3.5-4B, cuyos terminos no se detallan en la informacion proporcionada.
- El modelo tiene 90 descargas y 0 likes en el momento de la consulta; su ecosistema y validacion comunitaria son reducidos.

## Enlaces

- Hugging Face: https://huggingface.co/ToxGl/ToxSB-Gen2-v1.0
- Repositorio GitHub (motor de inferencia, benchmarks y script de verificacion): https://github.com/ToxGL/toxsb
- Logs de benchmarks: https://github.com/ToxGL/toxsb/tree/main/benchmarks
- Familia de modelos ToxSB: https://huggingface.co/ToxGl
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
