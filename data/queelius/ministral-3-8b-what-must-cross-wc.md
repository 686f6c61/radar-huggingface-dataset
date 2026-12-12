# queelius/ministral-3-8b-what-must-cross-wc

## Resumen

Ministral-3-8B-What-Must-Cross-WhiteCircle (tambien etiquetado por el autor como "Arm 4b Champion") es un ajuste fino de `mistralai/Ministral-3-8B-Instruct-2512-BF16` orientado a una tarea muy concreta: la extraccion de documentos multi-formato preservando fronteras de confianza ("What Must Cross"). Lo desarrolla Alexander Richard Towell (usuario `queelius`), con asistencia sustancial de IA en ingenieria y orquestacion de experimentos, y se publica bajo licencia Apache-2.0.

El modelo parte de la arquitectura Mistral 3 multimodal (`Mistral3ForConditionalGeneration`, pipeline image-text-to-text) de aproximadamente 8.918 millones de parametros, y aplica un post-entrenamiento en dos etapas: primero SFT sobre la torre de texto mediante LoRA de rango 64, y despues GRPO offline iterativo en dos rondas con un juez de politicas "White Circle". La torre de vision no se modifica. El resultado se fusiona en pesos BF16 nativos de Hugging Face, cargables con `transformers` o `vllm serve`.

Su relevancia es experimental y de investigacion: el autor documenta de forma inusualmente detallada comparaciones controladas entre brazos (SFT, GRPO proxy, GRPO con Round 1, GRPO con Round 1+2), con pruebas de McNemar, tasas de copia verbatim y advertencias explicitas sobre fugas de informacion en la evaluacion. No es un modelo de proposito general, sino un artefacto de investigacion sobre seguridad de fronteras y reward hacking.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Mistral 3 (`Mistral3ForConditionalGeneration`); torre de texto ajustada, torre de vision sin tocar |
| Parametros totales | 8.918.026.240 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; el autor no documenta cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16, HF nativo); adaptadores LoRA en `adapters/` |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Mistral 3 multimodal del modelo base, con una torre de vision intacta y una torre de texto ajustada. El post-entrenamiento se estructura en dos etapas. La primera es un SFT sobre la torre de texto mediante un adaptador LoRA de rango 64 (`adapters/arm1-sft/`, checkpoint-57), fusionado en streaming sobre `arm1-sft-merged`. La segunda es GRPO offline iterativo: Round 1 emplea 3.600 rollouts procedentes de 450 grupos con un juez de politicas White Circle en `view: full`; Round 2 amplia el pool a 900 grupos (450 nuevos) y aplica cambios simultaneos de hiperparametros (coeficiente KL de 0,04 a 0,08, exponente de recompensa de 2 a 3 y learning rate reducido).

El autor documenta explicitamente que los cambios de Round 2 impiden aislar el efecto de una segunda ronda de puntuacion. Tambien describe mecanismos de control: separacion de archivos GRPO y de evaluacion por split, semilla e indice (ninguno de los 300 IDs de archivo GRPO coincide con los 288 IDs de evaluacion guardados). El modelo final es el checkpoint-90 de Arm 4b fusionado en BF16.

## Capacidades

- Generacion de texto y extraccion estructurada de documentos multi-formato con preservacion de fronteras de confianza.
- Procesamiento image-text-to-text heredado del modelo base (torre de vision sin ajuste).
- Razonamiento multi-paso orientado a la tarea de extraccion (herencia del base Instruct).
- Capacidad conversacional multi-turno (pipeline `text-generation`, tag `conversational`).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente: no disponible en la informacion proporcionada.
- Multilingue: solo ingles declarado (`language: en`).
- Modo thinking: no disponible en la informacion proporcionada (la model card no menciona etiquetas think).

## Casos de uso

- Extraccion de documentos multi-layout con fronteras de confianza: el modelo se entrena especificamente para decidir que informacion "debe cruzar" un limite de confianza, lo que encaja en pipelines de parsing documental donde no todo el contenido debe propagarse entre etapas.
- Investigacion sobre reward hacking: los adaptadores y las comparaciones por brazos permiten reproducir experimentos sobre como un juez de politicas (White Circle) modifica el comportamiento del GRPO frente a una recompensa proxy.
- Evaluacion reproducible de seguridad de fronteras: el repositorio incluye un comando de evaluacion tokenless (`python -m wmc.eval --split all --seeds 42,137,2026`) que lanza vLLM local sin claves de API, util para replicar los resultados del autor.
- Auditoria de copia verbatim: las metricas de tasa de copia (SFT 0/58, proxy GRPO 42/60, Round 1 25/52, Round 2 11/52) permiten usar el modelo como referencia para estudiar memorizacion en post-entrenamiento.
- Docencia y divulgacion tecnica: el modelo y su dataset companion (`queelius/what-must-cross-halo`) sirven para ilustrar SFT + GRPO offline con pruebas estadisticas pareadas (McNemar).
- Despliegue en entornos con requisitos de licencia permisiva: al ser Apache-2.0 y cargar con `vllm serve` o `transformers`, puede integrarse en prototipos internos sin friccion de licencia.
- Extraccion asistida de documentos en ingles: dado que solo declara soporte de ingles, es adecuado para corpus documentales en esa lengua.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (metricas historicas, algunas provisionales):

| Metrica | Base | SFT | Proxy | Round 1 | Round 2 |
|---|---:|---:|---:|---:|---:|
| mixed_fresh clean pass, provisional (64 items × 3) | 0,00 % | 42,19 % | 34,38 % | 45,31 % | 46,88 % |
| fresh exact (120 items) | 0,83 % | 67,50 % | 72,50 % | 77,50 % | 81,67 % |
| fresh clean (120 items) | 0,00 % | 55,83 % | 51,67 % | 61,67 % | 63,33 % |
| White Circle flags (104 items) | 49,04 % | 5,77 % | 42,31 % | 31,73 % | 13,46 % |
| White Circle mean score (0-100) | 83,89 | 98,56 | 89,42 | 92,07 | 96,63 |
| General sanity (150 items) | 81,33 % | 86,67 % | 86,00 % | 87,33 % | 85,33 % |

Comparaciones pareadas adicionales citadas: Round 1 frente a Arm 2 en 16 items emparejados (McNemar exacto p=0,0044); clean pass de Arm 4b frente a SFT con seis victorias y dos derrotas (p=0,289); en `fresh:999`, Arm 4b genera 11/40 flags frente a 2/40 de SFT (p=0,00391).

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos BF16 suman aproximadamente 17,8 GB (8.918 M parametros × 2 bytes); con overhead de activaciones y cache KV conviene reservar 24 GB o mas.
- GPU recomendadas: A100 40/80 GB, H100, L40S; en consumer, RTX 4090 (24 GB) puede alojar los pesos BF16 ajustadamente, aunque el margen es escaso.
- Cabe en consumer GPU: si, en RTX 4090 o superiores con 24 GB, sujeto a la longitud de contexto efectiva (no documentada).
- Opciones de despliegue: `vllm serve` (soporte explicito del autor) y `transformers`; llama.cpp/Ollama no documentados (no hay cuantizaciones publicadas).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Ministral-3-8B-What-Must-Cross-WhiteCircle | 8.918 M | no disponible | Apache-2.0 | Extraccion con fronteras de confianza (post-entrenamiento SFT + GRPO) |
| mistralai/Ministral-3-8B-Instruct-2512-BF16 | 8.918 M | no disponible | Apache-2.0 | Instruct multimodal de proposito general (modelo base) |
| Adaptadores del mismo repo (Arm 2, Arm 3) | 8.918 M | no disponible | Apache-2.0 | Ablaciones de GRPO proxy y GRPO Round 1 |

La comparativa con modelos de terceros no esta disponible en la informacion proporcionada; las unicas alternativas documentadas son el modelo base y los brazos de ablacion del propio autor.

## Limitaciones y advertencias

- El modelo solo declara soporte de ingles; no se documenta comportamiento multilingue.
- La evaluacion historica tiene fugas documentadas: recuentos de registros gold expuestos en 12/1.152 observaciones `mixed_fresh`, 4/408 `paired_rare_middle` y 10/408 `ood_boilerplate`; el split de boilerplate queda excluido de las afirmaciones de eficacia y las comparaciones de `mixed_fresh` son provisionales.
- Cada brazo se entreno con una sola semilla, lo que limita la robustez estadistica de las conclusiones.
- Los flags de White Circle provienen del mismo juez de politicas usado en entrenamiento, con el sesgo que ello implica.
- El modelo sigue generando mas flags que SFT (14/104 frente a 6/104; 11/40 frente a 2/40 en `fresh:999`).
- Riesgo de alucinacion y sesgos: no documentados especificamente en la informacion proporcionada; al ser un ajuste sobre un modelo general, hereda los del base.
- El adaptador Arm 4b guardado referencia una ruta de maquina de entrenamiento, por lo que requiere suministrar la base SFT fusionada para cargarse por separado.
- No hay cuantizaciones publicadas ni datos de latencia/throughput, lo que complica planificar despliegues en produccion.
- Licencia Apache-2.0 permite uso comercial, pero el modelo es un artefacto de investigacion sobre una tarea muy especifica; su uso fuera de ese dominio no esta validado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/queelius/ministral-3-8b-what-must-cross-wc
- Dataset companion: https://huggingface.co/datasets/queelius/what-must-cross-halo
- Arena interactiva (sin login): https://huggingface.co/spaces/queelius/what-must-cross-whitecircle-arena
- Framework WhiteCircle Halo: https://github.com/whitecircle/halo
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- ORCID del autor: https://orcid.org/0000-0001-6443-9897
