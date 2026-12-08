# Rumiii/Qwen3.5-35B-A3B-Sentinel

## Resumen

Qwen3.5-35B-A3B-Sentinel es un ajuste fino (post-entrenamiento) del modelo Qwen3.5-35B-A3B de Alibaba, publicado por el usuario Rumiii. Su objetivo concreto es mejorar el comportamiento del modelo cuando una llamada a herramienta (tool call) falla o devuelve un resultado vacío: en lugar de bloquearse o repetir la misma llamada fallida, Sentinel reformula la consulta y vuelve a invocar la herramienta. El modelo conserva además sus capacidades generales de function calling multi-turno. Fue presentado a la competición White Circle Halo, en la categoría de post-entrenamiento `ft-hf`, y entrenado con la herramienta Halo 1.3.0.

El modelo hereda la arquitectura MoE de Qwen3.5-35B-A3B, con 35.951.822.704 parámetros totales según los pesos en safetensors. El nombre "A3B" indica que se activan aproximadamente 3.000 millones de parámetros por token, aunque el dato exacto de parámetros activos no se detalla en la información disponible. El repositorio ocupa 71,9 GB, lo que corresponde a pesos en BF16.

Es relevante para desarrolladores que construyen agentes y pipelines de tool calling, porque ataca un fallo típico en producción: la recuperación tras errores de herramienta. Los resultados publicados muestran una mejora de 2,8 veces en exact match sobre trayectorias de recuperación de errores, aunque con un conjunto de evaluación reducido y sin regresión significativa en uso general de herramientas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (qwen3_5_moe), multimodal image-text-to-text |
| Parametros totales | 35.951.822.704 |
| Parametros activos | aproximadamente 3B (indicado por "A3B"; cifra exacta no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (entrenado y evaluado en BF16; se menciona QLoRA 4-bit solo para el entrenamiento) |
| Idiomas soportados | inglés (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-35B-A3B, un transformer de mezcla de expertos (MoE) con capacidad multimodal de entrada imagen-texto (pipeline `image-text-to-text`). Sentinel se obtiene mediante SFT con QLoRA en 4 bits: LoRA con r = 64, α = 128 y dropout 0,05 aplicado a las proyecciones `q_proj`, `k_proj`, `v_proj` y `o_proj`. Los adaptadores se fusionan en pesos BF16 independientes. El entrenamiento usa pérdida solo sobre las completaciones del asistente, plantilla de chat `qwen3.5-native`, 1 época, 225 pasos, LR 1e-4 con decaimiento coseno, 32 pasos de calentamiento, semilla 42 y lotes de 16 secuencias empaquetadas de 8.192 tokens. Se ejecutó con Halo 1.3.0 sobre una RTX PRO 6000 Blackwell de 96 GB en Hugging Face Jobs.

Los datos provienen de dos fuentes normalizadas al formato OpenAI `messages` + `tools`, deduplicadas por mensaje de sistema y primer mensaje de usuario, y divididas 80/20 estratificando por patrón de trayectoria: 6.614 ejemplos de entrenamiento y 1.654 de test. La primera fuente, `agentic-tool-recovery-sft`, aporta 3.750 trayectorias sintéticas que cubren recuperación tras resultado vacío, estrechamiento de consulta, refinamiento de palabras clave y éxito directo. La segunda, `APIGen-MT-5k`, aporta 5.000 diálogos de function calling multi-turno para preservar el comportamiento general. No se menciona uso de RLHF ni DPO; el método es SFT supervisado puro.

## Capacidades

- Generación de texto conversacional multi-turno.
- Function calling y tool calling en formato nativo de Qwen3.5.
- Recuperación de errores de herramienta: reformula consultas y reintenta tras resultados vacíos o errores.
- Estrechamiento de consulta y refinamiento de palabras clave en búsquedas.
- Razonamiento agéntico de varios pasos dentro de un diálogo con herramientas.
- Procesamiento de entrada imagen-texto (heredado del modelo base).
- Modo thinking disponible en la plantilla, aunque la evaluación se realizó con `enable_thinking=False`.
- Idioma: inglés.

## Casos de uso

- Agentes de búsqueda con APIs poco fiables: cuando una búsqueda devuelve cero resultados, Sentinel reescribe la consulta y reintenta en lugar de detenerse, lo que reduce bucles de fallo en asistentes de reservas o catálogos.
- Automatización de atención al cliente con herramientas internas: el modelo gestiona conversaciones multi-turno e invoca funciones de consulta de pedidos, con recuperación ante respuestas vacías del backend.
- Pipelines de CI/CD con llamadas a APIs: integrado vía vLLM con `--enable-auto-tool-choice`, puede encadenar pasos de despliegue y reintentar llamadas fallidas con parámetros corregidos.
- Asistentes de investigación documental: uso de herramientas de búsqueda con refinamiento iterativo de términos cuando la primera consulta no arroja resultados.
- Orquestación de agentes en producción: el modo no-thinking y la temperatura baja (0,2) lo hacen adecuado para flujos deterministas con salida estructurada de tool calls.
- Prototipado de sistemas agénticos: al estar bajo Apache 2.0 y con pesos safetensors, sirve como base para experimentar con recuperación de errores en entornos de investigación.
- Asistentes multimodales con herramientas: al aceptar imagen y texto, puede combinarse con funciones de búsqueda visual o de catálogo.

## Benchmarks y rendimiento

Evaluación retenida del siguiente tool call, base frente a Sentinel, sobre los mismos casos. Media de 3 semillas, 200 casos por semilla (100 por fuente).

| Metrica | Base | Sentinel | Delta |
|---|---|---|---|
| Overall · exact match | 0,3317 | 0,4683 | +0,1366 |
| Overall · tool-name accuracy | 0,8933 | 0,9550 | +0,0617 |
| Tool-error recovery · exact match | 0,1367 | 0,3800 | +0,2433 |
| Tool-error recovery · tool-name accuracy | 0,9200 | 1,0000 | +0,0800 |
| General multi-turn (APIGen-MT) · exact match | 0,5267 | 0,5567 | +0,0300 |
| General multi-turn (APIGen-MT) · tool-name accuracy | 0,8667 | 0,9100 | +0,0433 |

Exact match global por semilla:

| Semilla | Base | Sentinel |
|---|---|---|
| 42 | 0,340 | 0,465 |
| 43 | 0,310 | 0,485 |
| 44 | 0,345 | 0,455 |

El intervalo de confianza al 95 % para la mejora en recuperación es de +17,6 a +31,1 puntos. La variación de +3,0 puntos en APIGen-MT cae dentro del ruido (IC 95 %: −5,0 a +11,0), por lo que debe interpretarse como ausencia de regresión, no como mejora. El protocolo de inferencia fue BF16, `enable_thinking=False`, temperatura 0,2, top_p 0,95, max_new_tokens 256, sobre una RTX PRO 6000 Blackwell de 96 GB.

## Requisitos de hardware

- VRAM para inferencia en BF16: aproximadamente 72 GB solo para pesos, más overhead de activaciones y KV cache; se necesita una GPU de 80 GB o superior.
- GPU de referencia usada en evaluación: 1× RTX PRO 6000 Blackwell (96 GB).
- GPU recomendadas: A100 80 GB, H100 80 GB, RTX PRO 6000 Blackwell 96 GB. En consumer GPU no cabe en BF16; requeriría cuantización a 4 bits (no publicada en el repositorio) para intentar encajar en 24 GB, con pérdida de calidad no evaluada.
- Opciones de despliegue: transformers (`AutoModelForImageTextToText`) y vLLM con `--enable-auto-tool-choice --tool-call-parser qwen3_coder --reasoning-parser qwen3`. No se mencionan GGUF, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| Qwen3.5-35B-A3B-Sentinel | 35,9B totales, ~3B activos | no disponible | Recuperación de errores en tool calling | apache-2.0 |
| Qwen3.5-35B-A3B (base) | 35,9B totales, ~3B activos | no disponible | Modelo general multimodal | apache-2.0 |
| Qwen3-Coder (variantes) | no disponible | no disponible | Código y tool calling | no disponible |

La información disponible no incluye datos de contexto ni benchmarks de terceros que permitan una comparación cuantitativa con alternativas de la misma categoría. La comparación más sólida es con su propio modelo base, para el que se dispone de los resultados de la tabla anterior.

## Limitaciones y advertencias

- El conjunto de evaluación es reducido (200 casos por semilla, 300 por fuente agregando semillas) y los propios autores advierten que los intervalos son ligeramente optimistas al tratar los casos como independientes.
- La mejora en uso general de herramientas (APIGen-MT) no es estadísticamente significativa; no debe presentarse como ganancia.
- Idioma limitado al inglés; no se declaran otros idiomas soportados.
- Longitud de contexto no documentada en la información disponible.
- El dataset `APIGen-MT-5k` está bajo CC-BY-NC-4.0; aunque los pesos se publican con Apache 2.0, conviene revisar los términos de esa fuente antes de un uso comercial.
- Riesgo de alucinación inherente al modelo base, no cuantificado en la información disponible.
- Sesgos conocidos: no documentados.
- El modo thinking está disponible pero la evaluación se hizo en modo no-thinking; el comportamiento en modo thinking no está validado.
- No se publican pesos cuantizados, lo que limita el despliegue en hardware de consumo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rumiii/Qwen3.5-35B-A3B-Sentinel
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-35B-A3B
- Repositorio Halo: https://github.com/whitecircle/halo
- Dataset agentic-tool-recovery-sft: https://huggingface.co/datasets/CompassioninMachineLearning/agentic-tool-recovery-sft
- Dataset APIGen-MT-5k: https://huggingface.co/datasets/Salesforce/APIGen-MT-5k
- Dataset de mezcla preparado: https://huggingface.co/datasets/Rumiii/agentic-tool-recovery-mix
- Dataset de evaluación: https://huggingface.co/datasets/Rumiii/agentic-tool-recovery-eval (referencia parcial en la model card)
