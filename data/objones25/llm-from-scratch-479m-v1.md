# objones25/llm-from-scratch-479m-v1

## Resumen

`llm-from-scratch-479m-v1` es un transformer decoder-only de 478.553.760 parámetros entrenado desde cero por el usuario objones25 como proyecto educativo. El entrenamiento se realizó en una única GPU: preentrenamiento sobre FineWeb-Edu, ajuste fino supervisado sobre SmolTalk y una epoca de DPO con 1.403 pares de preferencias. El checkpoint publicado corresponde al paso 176 (`dpo-checkpoints/step_176.pt`) del repositorio GitHub del autor.

El modelo emplea una arquitectura tipo Llama con atención agrupada (GQA), SwiGLU, RMSNorm y RoPE, con una anchura de 1.440 y 20 capas. Su tokenizador es un BPE a nivel de byte de 32.768 tokens. El autor lo describe explícitamente como material didáctico cuyas respuestas a menudo son incorrectas, por lo que no está pensado para uso en producción.

Es relevante como referencia reproducible de un pipeline completo (preentrenamiento, SFT y DPO) en un presupuesto de una sola GPU, y como ejemplo de publicación de pesos en un formato propio que no es directamente compatible con `AutoModel` de Transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (estilo Llama: GQA + SwiGLU + RMSNorm + RoPE) |
| Parametros totales | 478.553.760 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en float32; no se documentan versiones cuantizadas) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (float32), `config.json` en formato propio del proyecto, `tokenizer.json` |

## Arquitectura y entrenamiento

Transformer decoder-only de 20 capas y anchura 1.440, con 20 cabezas de atención y 4 cabezas clave/valor (atención agrupada). El MLP es SwiGLU de anchura 3.840, la normalización es RMSNorm aplicada antes de cada subcapa y la codificación posicional es RoPE con base 10.000 en el formato de mitades de Llama. No emplea sesgos y la proyección de salida comparte la matriz de embedding de entrada. El tokenizador es BPE a nivel de byte de 32.768 tokens.

El pipeline de entrenamiento consta de tres fases: preentrenamiento sobre `HuggingFaceFW/fineweb-edu`, ajuste fino supervisado sobre `HuggingFaceTB/smoltalk` y una epoca de DPO sobre 1.403 pares de preferencias. No se documenta el número de tokens de entrenamiento ni la composición detallada del dataset. Los tensores usan nombres propios del proyecto y la matriz combinada clave/valor del checkpoint original se separa en `k_proj` y `v_proj`; según el autor no se modificó ningún valor.

## Capacidades

- Generación de texto en inglés con formato de prompt específico (`<|user|>` / `<|assistant|>`), terminando la generación al producir `[PAD]` (id 1).
- Con decodificación greedy responde correctamente a preguntas factuales simples (el ejemplo del autor: "The capital of France is Paris.").
- Razonamiento y conocimiento factual muy limitados: el autor documenta fallos en preguntas sencillas ("What is the opposite of down?" produce una explicación incorrecta sobre números negativos).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles; solo inglés.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Estudio de pipelines de entrenamiento desde cero: el modelo sirve como referencia reproducible de las fases de preentrenamiento, SFT y DPO con hiperparámetros y checkpoints documentados en el repositorio del autor.
- Experimentos académicos de comparación de técnicas de alineación: los 1.403 pares de DPO permiten reproducir y analizar el efecto de una epoca de DPO sobre un modelo base de ~479M.
- Evaluación de tokenizadores BPE a nivel de byte: el `tokenizer.json` de 32.768 tokens permite estudiar el impacto del vocabulario en modelos pequeños.
- Pruebas de integración de formatos propios de pesos: útil para desarrollar scripts de conversión de checkpoints no compatibles con `AutoModel` a formatos estándar (por ejemplo, mapear `k_proj`/`v_proj` y renombrar tensores).
- Docencia sobre el formato de prompt y control de fin de secuencia: el uso de `[PAD]` como token de parada permite ilustrar mecanismos de terminación de generación.
- Prototipado de inferencia en hardware modesto: con 478M parámetros en float32 el modelo ocupa aproximadamente 1,9 GB, lo que permite ejecutarlo en GPUs de consumo para experimentos de laboratorio, no para aplicaciones de usuario final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,9 GB solo para los pesos en float32; en la práctica, entre 2 y 3 GB contando caché de atención y activaciones para secuencias cortas.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el propio autor indica que el entrenamiento se realizó en una única GPU, aunque no especifica el modelo.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060 (12 GB), RTX 4060 Ti, RTX 4070, RTX 4090 y similares.
- Opciones de despliegue: no hay integración directa con vLLM, llama.cpp, Ollama o TGI documentada; los pesos no cargan con `AutoModel` de Transformers y requieren código propio o una conversión previa de nombres de tensores (separando `k_proj`/`v_proj`).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| llm-from-scratch-479m-v1 | 478,5M | no disponible | sin benchmarks publicados; autor indica respuestas frecuentemente incorrectas | Apache 2.0 | Hugging Face, formato propio no compatible con `AutoModel` |
| SmolLM-135M / SmolLM-360M | 135M / 360M | no disponible en la informacion proporcionada | no disponible | Apache 2.0 | Hugging Face, compatible con Transformers |
| Qwen2.5-0.5B | 0,5B | no disponible en la informacion proporcionada | no disponible | Apache 2.0 | Hugging Face, compatible con Transformers |

La comparativa se limita a modelos de tamaño cercano; los datos de contexto y rendimiento de los alternativas no están en la información proporcionada y no se han inventado.

## Limitaciones y advertencias

- El autor declara explícitamente que es un proyecto educativo y que sus respuestas a menudo son incorrectas; no debe usarse en producción.
- Riesgo alto de alucinación y errores en conocimiento factual y razonamiento básico, documentado con ejemplos en la model card.
- Solo soporta inglés; no hay capacidades multilingües.
- Longitud de contexto no documentada, lo que impide planificar aplicaciones con ventanas largas.
- Los pesos no cargan con `AutoModel` de Transformers: requieren conversión de nombres de tensores y del formato de `config.json`.
- El formato de prompt es rígido (`<|user|>` / `<|assistant|>` con salto de línea final) y la generación depende de que el modelo emita `[PAD]` (id 1) para detenerse.
- Licencia Apache 2.0: permite uso comercial, pero la calidad del modelo lo desaconseja para cualquier aplicación real.
- No se documentan sesgos conocidos, número de tokens de entrenamiento ni composición detallada del dataset más allá de FineWeb-Edu y SmolTalk.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/objones25/llm-from-scratch-479m-v1
- Repositorio GitHub del proyecto: https://github.com/objones25/llm-from-scratch
- Dataset de preentrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset de ajuste fino: https://huggingface.co/datasets/HuggingFaceTB/smoltalk
