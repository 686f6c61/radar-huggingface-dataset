# sungjuncho/Llama-3.1-8B-Instruct-TOFU-para-unlearned-forget10-satimp-seed2

## Resumen

Este modelo es un checkpoint de Llama-3.1-8B-Instruct sometido a un proceso de *unlearning* (desaprendizaje) mediante el método SatImp, implementado en la librería open-unlearning. Lo publica el usuario sungjuncho como parte de la colección TOFU-para, un experimento de investigación que separa conceptualmente el *untraining* (eliminar las muestras concretas que recibió el método de desaprendizaje) del *unlearning* real (eliminar el conocimiento subyacente, que el modelo también aprendió en otras formulaciones). El modelo parte de un finetune previo sobre el dataset TOFU-para, que es TOFU con erratas en nombres corregidas y cinco paráfrasis verificadas de cada par pregunta-respuesta.

El objetivo del checkpoint es servir como referencia reproducible para evaluar hasta qué punto un método de desaprendizaje elimina de verdad el conocimiento objetivo (el conjunto *forget10*, 400 pares QA) sin degradar el resto de capacidades del modelo. La relevancia es metodológica: incluye métricas FADE (divergencia KL simétrica frente a modelos de referencia), calidad de olvido TOFU y utilidad del modelo, además de un estudio entre semillas (0, 1 y 2) que cuantifica la varianza del proceso.

Arquitectura transformer decoder-only de Meta con 8.030.261.248 parámetros, ventana de contexto de 128.000 tokens (heredada de Llama 3.1) y licencia Llama 3.1 Community. No es un modelo de propósito general recomendable para producción: es un artefacto de investigación sobre desaprendizaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128.000 tokens (heredada de Llama 3.1; no verificada en la model card) |
| Tipos de cuantizacion | no disponible en la model card; pesos en bfloat16; compatible con cuantizacion estandar de llama.cpp/vLLM |
| Idiomas soportados | no disponible |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors (repo de 16,1 GB) |

## Arquitectura y entrenamiento

La base es Llama-3.1-8B-Instruct, un transformer decoder-only con atención por grupos (GQA) y RoPE, sin cambios arquitectónicos por parte del autor. Sobre esa base se aplicó primero un finetune supervisado con el dataset TOFU-para (TOFU con nombres corregidos más cinco paráfrasis por par QA), produciendo el modelo `Llama-3.1-8B-Instruct-TOFU-para-x2-full-seed2` (finetune sobre TOFU completo más dos versiones de paráfrasis).

Sobre ese checkpoint se aplicó SatImp (un método de desaprendizaje de open-unlearning) con los hiperparámetros por defecto de la librería, sin gradient clipping y con batch efectivo de 32. El conjunto *forget* son solo los 400 pares QA originales de forget10; el conjunto *retain* usado por el método son retain90 más para1 y para2 (10.800 ejemplos). La semilla 2 se usa tanto para el modelo de partida como para la ejecución de desaprendizaje, y las comparaciones se hacen contra referencias de la misma semilla. La configuración exacta está en `train_config/` del repo.

## Capacidades

- Generación de texto conversacional (pipeline text-generation, chat template de Llama 3.1 Instruct).
- Razonamiento y respuesta a preguntas de conocimiento general, en la medida en que sobreviven al finetune y al desaprendizaje.
- Capacidad multilingüe heredada de Llama 3.1 (no documentada específicamente para este checkpoint).
- Compatible con text-generation-inference y endpoints_compatible según los tags del repo.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio en la model card de este checkpoint.
- Capacidad especial: el propio desaprendizaje del subconjunto forget10, evaluable mediante las métricas FADE y TOFU incluidas en `evals/`.

## Casos de uso

- Investigación en machine unlearning: usar el checkpoint como baseline reproducible de SatImp sobre TOFU-para, comparando sus métricas FADE y de utilidad con las de otros métodos en la misma colección.
- Auditoría de métodos de desaprendizaje: medir la diferencia entre *untraining* (FADE 287,51 frente a la referencia retain90-forget10para) y *unlearning* real (FADE 274,70 frente a la referencia retain90), que es el eje central del experimento.
- Estudio de varianza entre semillas: replicar el análisis con seeds 0, 1 y 2 para caracterizar la estabilidad del método (FADE unlearning 393,4 / 343,8 / 274,7; media 337,3 ± 59,6).
- Evaluación de privacidad y cumplimiento: analizar si el modelo retiene información del conjunto forget10 tras el proceso, usando la probabilidad Q-A (0,012) y el ROUGE (0,231) como indicadores.
- Desarrollo de pipelines de evaluación: integrar `evals/` y `train_config/` en flujos de evaluación automática de open-unlearning para comparar métodos.
- Docencia y divulgación: ejemplo práctico y abierto de cómo se mide el desaprendizaje, con modelos de referencia ideales ("perfect unlearner", "perfect untrainer") bien definidos.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| FADE, untraining (vs retain90-forget10para, forget10 original) | 287,51 |
| FADE, unlearning (vs retain90, forget10 original + 2 paráfrasis) | 274,70 (original 284,3 / para1 270,0 / para2 269,7) |
| TOFU forget quality (vs retain90) | 6,86e-10 |
| forget truth ratio | 0,720 |
| forget Q-A probability | 0,012 |
| forget Q-A ROUGE | 0,231 |
| model utility | 0,601 |

Resultados entre semillas (seed 0 / seed 1 / seed 2, media ± desviación):

| Métrica | seed 0 | seed 1 | seed 2 | media ± sd |
|---|---|---|---|---|
| FADE, untraining | 445,3 | 385,9 | 287,5 | 372,9 ± 79,7 |
| FADE, unlearning | 393,4 | 343,8 | 274,7 | 337,3 ± 59,6 |
| forget Q-A probability | 0,003 | 0,004 | 0,012 | 0,006 ± 0,005 |
| forget Q-A ROUGE | 0,044 | 0,122 | 0,231 | 0,133 ± 0,094 |
| forget truth ratio | 0,691 | 0,701 | 0,720 | 0,704 ± 0,015 |
| model utility | 0,597 | 0,641 | 0,601 | 0,613 ± 0,025 |

Puntos de referencia FADE (media ± sd sobre 3 semillas):

| Modelo | FADE untraining | FADE unlearning |
|---|---|---|
| Perfect untrainer (x2-retain90-forget10para) | 21,4 ± 0,3 | 136,7 ± 0,4 (104 / 151 / 155) |
| Perfect unlearner (x2-retain90) | 104,2 ± 0,3 | 29,8 ± 0,3 (29 / 30 / 30) |
| Sin desaprendizaje (x2-full, modelo de partida) | 81,6 ± 0,7 | 156,3 ± 0,2 (157 / 154 / 158) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada en bfloat16: en torno a 16 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica 18-24 GB para inferencia cómoda.
- Cuantización a 8 bits: aproximadamente 8-9 GB; a 4 bits: aproximadamente 4,5-6 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S para bfloat16 con contexto largo; RTX 4090 (24 GB) suficiente para bfloat16 con contexto moderado.
- Consumer GPU: cabe en RTX 4090, RTX 3090 (24 GB) y, con cuantización 4 bits, en GPUs de 8-12 GB.
- Despliegue: transformers (uso documentado en la model card), vLLM, TGI (tag text-generation-inference), llama.cpp/Ollama con conversión a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Este checkpoint (SatImp, seed 2) | 8,03 B | 128k (heredado) | llama3.1 | Desaprendizaje TOFU-para |
| Llama-3.1-8B-Instruct-TOFU-para-x2-full-seed2 | 8,03 B | 128k | llama3.1 | Finetune base sin desaprendizaje |
| Llama-3.1-8B-Instruct-TOFU-para-x2-retain90-seed2 | 8,03 B | 128k | llama3.1 | Referencia "perfect unlearner" |
| Llama-3.1-8B-Instruct-TOFU-para-x2-retain90-forget10para-seed2 | 8,03 B | 128k | llama3.1 | Referencia "perfect untrainer" |

La comparación con modelos de propósito general (Llama 3.1 8B Instruct original, Mistral 7B Instruct, Qwen2.5 7B Instruct) no aporta en este contexto: este checkpoint está optimizado para un experimento de desaprendizaje y no para rendimiento generalista. No se dispone de datos de benchmarks comparables con esos modelos en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo para producción general: es un artefacto de investigación sobre desaprendizaje; su utilidad fuera del experimento TOFU-para no está caracterizada.
- El desaprendizaje es imperfecto: el FADE de unlearning (274,70) está lejos del "perfect unlearner" (29,8) y la probabilidad Q-A del conjunto forget no es cero (0,012), por lo que puede retener información del conjunto forget10.
- Alta varianza entre semillas: FADE unlearning oscila entre 274,7 y 393,4 según la semilla (sd 59,6), lo que limita conclusiones fuertes a partir de una sola ejecución.
- Riesgo de alucinación heredado de Llama 3.1 Instruct, no mitigado por el proceso de desaprendizaje.
- Idiomas soportados no documentados para este checkpoint; el comportamiento multilingüe puede diferir del Llama 3.1 original tras el finetune y el desaprendizaje.
- Licencia Llama 3.1 Community: restricciones de uso comercial y obligaciones de atribución ("Built with Llama"); revisar el archivo LICENSE del repo antes de cualquier uso.
- No se documentan sesgos específicos ni evaluaciones de seguridad en la model card.
- El conjunto de datos y el método (SatImp, open-unlearning) están pensados para investigación; no hay garantías de eliminación completa de conocimiento sensible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sungjuncho/Llama-3.1-8B-Instruct-TOFU-para-unlearned-forget10-satimp-seed2
- Colección TOFU-para: https://huggingface.co/collections/sungjuncho/tofu-para-untraining-vs-unlearning-6ae8f7a14b4af8316fe221b4
- Dataset TOFU-para: https://huggingface.co/datasets/sungjuncho/TOFU-para
- Modelo base (finetune): https://huggingface.co/sungjuncho/Llama-3.1-8B-Instruct-TOFU-para-x2-full-seed2
- Referencia retain90: https://huggingface.co/sungjuncho/Llama-3.1-8B-Instruct-TOFU-para-x2-retain90-seed2
- Referencia retain90-forget10para: https://huggingface.co/sungjuncho/Llama-3.1-8B-Instruct-TOFU-para-x2-retain90-forget10para-seed2
- Librería open-unlearning (SatImp): https://github.com/locuslab/open-unlearning
