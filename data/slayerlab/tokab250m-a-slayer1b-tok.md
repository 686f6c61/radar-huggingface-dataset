# SlayerLab/TokAB250M-A-slayer1b-tok

## Resumen

TokAB250M-A-slayer1b-tok es un checkpoint de investigación desarrollado por SlayerLab dentro del experimento TOK-AB-250M, cuyo objetivo es medir el efecto aislado del tokenizador sobre el rendimiento de un modelo de lenguaje. Se trata de un transformer decoder-only de 252.028.048 parámetros (17 capas, d_model 1024, 16 cabezas, contexto de 2048 tokens) entrenado desde cero sobre 2.000.196.910 tokens con una semilla fija (1337), arquitectura y orden de documentos idénticos a los de otras dos variantes que solo difieren en el tokenizador (SuperBPE v11.1-32k y BPE v10 A-all 32K). Este checkpoint corresponde al brazo A, que emplea el tokenizador de SlayerLab/Slayer1B-1.10-Instruct-08.12.

El modelo no está pensado para uso downstream: es un artefacto experimental para comparar bits por byte (BPB) sobre texto retenido en inglés y polaco con presupuesto de bytes iguales (8,60 GB de texto, una época). El resultado principal es que el brazo A obtiene menor BPB que los brazos B y C en `en` y `pl` a igualdad de bytes, lo que sugiere que un tokenizador con mayor compresión (más bytes por token) no mejora necesariamente la eficiencia por byte a esta escala.

Su relevancia es metodológica: ofrece un punto de comparación reproducible (misma semilla, mismos datos, mismo entrenador `train_gpt_ref_r7.py`) para estudiar cómo el diseño del tokenizador afecta al coste por byte, un aspecto habitualmente confundido con mejoras de arquitectura o de datos. La licencia Apache 2.0 facilita su reutilización con fines de investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (SwiGLU, RMSNorm, RoPE theta 1e5, qk-norm, value residual, embeddings de entrada/salida atados) |
| Parametros totales | 252.028.048 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en fp32) |
| Idiomas soportados | inglés (79 % de tokens) y polaco (21 % de tokens) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp32), tokenizer.json, config.json, script de entrenamiento Python |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 17 capas con d_model 1024, 16 cabezas de atención, contexto de 2048 tokens y vocabulario de 32 768 entradas. Incorpora SwiGLU en las capas feed-forward, RMSNorm, RoPE con theta 1e5, qk-norm, value residual y embeddings de entrada y salida atados. El token de fin de documento tiene id 0.

El entrenamiento se realizó desde cero con el entrenador `train_gpt_ref_r7.py` (sha256 6741124f), optimizador Muon 0.02 combinado con AdamW de 6e-4 a 6e-5, schedule WSD (warmup de 500 pasos, decaimiento del 20 % de 7051 pasos), weight decay 0.1, batch de 128 × 2048 tokens y precisión bf16, con semilla 1337. Se consumieron 2.000.196.910 tokens (8,60 GB de texto, una época) procedentes de la selección Slayer 1.09 (fineweb-edu, gollem-web, finepdfs-edu-pol, FineWeb2-pol), deduplicada y filtrada de PII. El brazo A usa el tokenizador de Slayer1B-1.10-Instruct-08.12, con 4,298 bytes por token. No se aplicó RLHF ni DPO: es un modelo base de investigación.

## Capacidades

- Generación de texto autorregresiva básica en inglés y polaco, limitada por su escala (252M parámetros) y por un entrenamiento de una sola época.
- Modelado de lenguaje y estimación de probabilidad por byte (BPB) sobre texto retenido, que es su propósito principal.
- Manejo de documentos con token de fin de documento (id 0) para separar unidades de texto.
- No dispone de modo de razonamiento, tool calling, function calling ni capacidades de agente.
- No soporta visión, audio ni multimodalidad.
- Capacidad multilingüe limitada a inglés y polaco.
- No es un modelo instruct; no sigue instrucciones de forma fiable.

## Casos de uso

- Investigación sobre tokenizadores: comparar el efecto del tokenizador sobre BPB manteniendo arquitectura, datos y semilla, usando este checkpoint como brazo de referencia con el tokenizador de Slayer1B.
- Reproducción de experimentos: reentrenar o evaluar con `train_gpt_ref_r7.py` y la configuración publicada para verificar los resultados de BPB en `en` y `pl`.
- Estudio de eficiencia por byte: analizar la relación entre bytes por token (4,298 en este brazo) y calidad por byte frente a tokenizadores de mayor compresión.
- Evaluación de técnicas de arquitectura a pequeña escala: probar qk-norm, value residual o embeddings atados en un modelo de 252M parámetros antes de escalar.
- Análisis de dominio fuera de distribución: usar los conjuntos `code` y `agent` del benchmark para estudiar cómo generaliza un modelo entrenado solo con texto web educativo.
- Docencia y experimentación académica: servir como ejemplo reproducible de pipeline completo (datos, tokenizador, entrenamiento, evaluación BPB) en cursos de NLP.
- Base para ablaciones controladas: punto de partida para variar un solo factor (datos, schedule, optimizador) y medir su impacto con la misma metodología.

## Benchmarks y rendimiento

Resultados de BPB sobre texto retenido (menor es mejor), presupuesto eqbytes, ventana deslizante de 2048 con stride 1024:

| Brazo | en | pl | code | agent |
|---|---|---|---|---|
| A (este modelo) | 0,9660 | 1,0014 | 1,2743 | 1,1623 |
| B (SuperBPE v11.1-32k) | 0,9868 | 1,0217 | 1,4703 | 1,2704 |
| C (BPE v10 A-all 32K) | 0,9828 | 1,0187 | 1,3333 | 1,2267 |

El autor indica que los benchmarks de 9 tareas están mayoritariamente a nivel de azar a esta escala y no los reporta como métricas útiles. No se han publicado resultados de MMLU, HumanEval, GSM8K ni similares en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,0 GB solo para pesos (252M × 4 bytes), más activaciones y caché KV para contexto de 2048; en la práctica, menos de 2 GB en fp32 y por debajo de 1 GB en fp16/bf16.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; cabe holgadamente en RTX 3060, RTX 4060, RTX 4090, A100 y H100.
- Cabe en GPU de consumo: sí, en todas las GPU modernas con 4 GB o más; también en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: el repo incluye el script `train_gpt_ref_r7.py` para cargar el modelo con PyTorch y safetensors; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y al no publicarse pesos en GGUF habría que convertirlos.
- Latencia y throughput: no disponibles en la información proporcionada; a 252M parámetros y contexto 2048 se espera un throughput alto en GPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| TokAB250M-A-slayer1b-tok | 252M | 2048 | Apache 2.0 | Ablación de tokenizador, base de investigación |
| Brazo B (SuperBPE v11.1-32k) | ~252M | 2048 | no disponible | Misma ablación, tokenizador SuperBPE |
| Brazo C (BPE v10 A-all 32K) | ~252M | 2048 | no disponible | Misma ablación, BPE v10 |
| Slayer1B-1.10-Instruct-08.12 | ~1,1B (según nombre) | no disponible | no disponible | Modelo instruct del que se toma el tokenizador |

La comparación relevante es interna al experimento TOK-AB-250M: los tres brazos comparten arquitectura, datos y semilla, y solo cambian el tokenizador. No se dispone de comparación con modelos públicos de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- Modelo base de investigación: no es un modelo instruct y no está destinado a uso downstream.
- Entrenado con una sola semilla, 252M parámetros y 2B tokens; los resultados son exploratorios y no extrapolables sin validación.
- El tokenizador del brazo A se ajustó a la misma familia de datos que el texto de entrenamiento, lo que puede favorecerlo frente a los brazos B y C.
- Los benchmarks de 9 tareas están mayoritariamente a nivel de azar a esta escala; no debe usarse para evaluar capacidades reales.
- Riesgo alto de alucinación y de generación incoherente fuera de los dominios de entrenamiento (inglés y polaco web educativo).
- Cobertura lingüística limitada a inglés y polaco; no se ha validado en castellano.
- Contexto corto (2048 tokens), insuficiente para tareas de contexto largo.
- Licencia Apache 2.0 permite uso comercial, pero el autor desaconseja explícitamente el uso en producción por su naturaleza experimental.
- Los pesos se publican en fp32; no hay versiones cuantizadas oficiales.

## Enlaces

- Hugging Face: https://huggingface.co/SlayerLab/TokAB250M-A-slayer1b-tok
- Tokenizador de origen: https://huggingface.co/SlayerLab/Slayer1B-1.10-Instruct-08.12 (referencia @6b449e9a)
- Script de entrenamiento incluido en el repo: `train_gpt_ref_r7.py` (sha256 6741124f)
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información disponible.
