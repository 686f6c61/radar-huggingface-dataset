# sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-sft-r5

## Resumen

`gsm8k-su-s01c_language_medium-qwen35-2b-sft-r5` es un checkpoint de ajuste fino con LoRA publicado por el usuario `sanggusti` sobre el modelo base `Qwen/Qwen3.5-2B`. Forma parte de un estudio de ajuste fino con preferencias nativas (denominado `s01c_language_medium`) cuyo objetivo es mejorar el rendimiento en tareas de razonamiento matemático (GSM8K) en lengua sundanés (`su`), un idioma de bajos recursos. El entrenamiento emplea la técnica RFT-SFT (rejection fine-tuning seguido de supervisión fina) con LoRA, semilla 55, y un conjunto de datos de 390 filas procedente de `sanggusti/gsm8k-su-rft`.

El modelo es relevante en el contexto de la investigación sobre adaptación de modelos multilingües a idiomas con poca representación, donde técnicas de ajuste fino ligero (LoRA) permiten obtener mejoras medibles sin reentrenar el modelo completo. Los resultados reportados muestran una mejora de +3,87 puntos de precisión en sundanés respecto al modelo base, a costa de una regresión de -4,02 puntos en inglés, lo que ilustra el compromiso entre especialización lingüística y olvido catastrófico.

El checkpoint se distribuye en formato safetensors con licencia MIT, tiene un tamaño de repositorio de 3,9 GB y está etiquetado como artefacto de investigación. No se proporcionan datos sobre arquitectura interna, contexto o cuantización más allá de lo heredado del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada de Qwen/Qwen3.5-2B) |
| Parametros totales | no disponible (el recuento del repo no está verificado; no se infiere del tamaño) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | su (sundanés); el modelo base soporta multilingüe, pero no se detalla |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El checkpoint se obtiene mediante ajuste fino con LoRA sobre `Qwen/Qwen3.5-2B`, un modelo de la familia Qwen 3.5 de 2B parámetros. La técnica empleada es RFT-SFT (rejection fine-tuning seguido de supervisión fina), un enfoque de ajuste con preferencias nativas que filtra respuestas correctas antes de la fase supervisada. Los hiperparámetros registrados incluyen: rango LoRA `r=16`, `lora_alpha=32`, `lora_dropout=0.05`, módulos objetivo lineales (`in_proj_qkv`, `out_proj`, `in_proj_b`, `up_proj`, `o_proj`, `q_proj`, `down_proj`, `v_proj`, `gate_proj`, `in_proj_z`, `k_proj`, `in_proj_a`), `learning_rate=0.0002`, `batch_size=4`, 3 épocas, scheduler coseno con `scheduler_num_cycles=0.5`, `warmup_ratio=0.03`, `weight_decay=0.0`, `max_grad_norm=1.0` y `train_on_inputs=True`.

El conjunto de entrenamiento es `sanggusti/gsm8k-su-rft` (revisión `aea949aa550a4a515552406caf98c40807848b02`), con 390 filas y cobertura 0,390. La evaluación se realiza con el scorer `numeric_match_locale`, temperatura de decodificación 0,0 y máximo de 2048 tokens, con intervalos de confianza de Wilson al 95 %.

## Capacidades

- Generación de texto conversacional (etiqueta `conversational`).
- Razonamiento matemático orientado a problemas de tipo GSM8K en sundanés.
- Ajuste especializado en un idioma de bajos recursos (`su`).
- Capacidad multilingüe heredada del modelo base Qwen/Qwen3.5-2B (no detallada en la model card).
- Integración con la librería `transformers` y endpoints compatibles.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente, aunque el razonamiento matemático de GSM8K implica pasos intermedios.
- Modo de pensamiento (thinking): no disponible en la información proporcionada.
- Visión o audio: no disponible.

## Casos de uso

- Investigación en adaptación lingüística de modelos: el checkpoint sirve como referencia reproducible para estudiar el compromiso entre especialización en un idioma de bajos recursos (sundanés) y olvido en inglés, con métricas y semilla documentadas.
- Evaluación de técnicas RFT-SFT y LoRA: permite comparar configuraciones de ajuste fino ligero sobre un modelo base de 2B con un protocolo de evaluación estandarizado (`numeric_match_locale`, Wilson 95 %).
- Resolución de problemas matemáticos escolares en sundanés: el modelo puede utilizarse para generar respuestas a problemas de aritmética de nivel GSM8K en ese idioma, con una precisión reportada de 0,2828 en el conjunto de evaluación nativo.
- Generación de datos sintéticos en sundanés: el checkpoint puede emplearse para producir borradores de soluciones matemáticas en `su` que luego se filtren manualmente, aprovechando su ajuste específico al idioma.
- Prototipado de asistentes educativos en idiomas minoritarios: como artefacto de investigación, permite explorar interfaces conversacionales en sundanés antes de invertir en modelos mayores.
- Estudio de regresión multilingüe: sirve para medir el impacto del ajuste fino en un idioma concreto sobre el rendimiento en inglés (regresión reportada de -4,02 puntos), útil para diseñar estrategias de mitigación del olvido catastrófico.
- Base para experimentos de cuantización y despliegue ligero: al ser un adaptador LoRA sobre un modelo de 2B, puede combinarse con el base y cuantizarse para pruebas de inferencia en entornos con recursos limitados (sin cifras de VRAM publicadas).

## Benchmarks y rendimiento

| Eval | Condición | Precisión | n | Base | Delta | Conjunto de evaluación |
|---|---|---|---|---|---|---|
| en | Regresión en inglés (comprobación de olvido) | 0,7506 [0,727; 0,773] | 1319 | 0,7908 | -4,02 | `sanggusti/gsm8k-en@7b1298ef` |
| su | Nativo (idioma de entrenamiento y evaluación coinciden) | 0,2828 [0,259; 0,308] | 1319 | 0,2441 | +3,87 | `sanggusti/gsm8k-su@f1708e79` |
| su (pro1) | Nativo sobre la reinstanciación pro1 | 0,2547 [0,232; 0,279] | 1319 | 0,2100 | +4,47 | `sanggusti/gsm8k-su-pro1@3dfc5940` |

Los intervalos son de Wilson al 95 %. El delta se expresa en puntos de precisión respecto al modelo base evaluado en el mismo split.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el recuento de parámetros del repo no está verificado y no se infiere del tamaño de 3,9 GB).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: `transformers` (librería declarada); endpoints compatibles según las etiquetas del repo. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento GSM8K-su | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gsm8k-su-s01c_language_medium-qwen35-2b-sft-r5 | no disponible | no disponible | 0,2828 (nativo) | MIT | Hugging Face (`sanggusti/...`) |
| Qwen/Qwen3.5-2B (base) | no disponible | no disponible | 0,2441 (nativo) | no disponible en la información | Hugging Face |
| Alternativas de ajuste LoRA sobre Qwen 3.5-2B para otros idiomas | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la información proporcionada otros checkpoints comparables de la misma serie `s01c_language_medium` ni modelos de referencia para GSM8K en sundanés.

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card indica "Research artifact; see the study reports for scope", por lo que no está pensado para uso en producción sin validación adicional.
- Regresión en inglés: se reporta una caída de -4,02 puntos de precisión en GSM8K en inglés respecto al modelo base, lo que evidencia olvido catastrófico parcial.
- Precisión absoluta baja en sundanés: 0,2828 de precisión nativa, insuficiente para aplicaciones de producción con requisitos de exactitud matemática.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no evaluado explícitamente en la model card; el dominio GSM8K implica respuestas numéricas verificables, pero no se documentan tasas de alucinación.
- Limitaciones de contexto o idioma: el contexto no está documentado; el ajuste se centra en `su` y el conjunto de entrenamiento es pequeño (390 filas), lo que limita la generalización.
- Restricciones de licencia: MIT permite uso comercial, pero el modelo base `Qwen/Qwen3.5-2B` tiene su propia licencia que debe verificarse antes de uso comercial.
- Caveat de producción: el recuento de parámetros del repo no está verificado y no debe inferirse del tamaño de 3,9 GB; los datos de hardware y despliegue no están documentados.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-sft-r5
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Conjunto de datos de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-su-rft
- Conjunto de evaluación en inglés: https://huggingface.co/datasets/sanggusti/gsm8k-en
- Conjunto de evaluación en sundanés: https://huggingface.co/datasets/sanggusti/gsm8k-su
- Conjunto de evaluación en sundanés (pro1): https://huggingface.co/datasets/sanggusti/gsm8k-su-pro1
