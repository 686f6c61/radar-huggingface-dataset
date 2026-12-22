# sanggusti/gsm8k-ban-s01c_language_medium-qwen35-2b-sft-r1

## Resumen

El modelo `sanggusti/gsm8k-ban-s01c_language_medium-qwen35-2b-sft-r1` es un checkpoint de ajuste fino mediante LoRA y SFT con refinamiento iterativo (RFT-SFT) sobre el modelo base `Qwen/Qwen3.5-2B`. Lo desarrolla el usuario `sanggusti` como parte de un estudio de preference-tuning nativo centrado en el idioma `ban` (balines), una lengua de bajos recursos dentro del grupo de idiomas indonesios.

El problema que aborda es el bajo rendimiento de los modelos multilingues genericos en razonamiento aritmetico cuando se evaluan en lenguas de bajos recursos. El ajuste se realiza sobre el dataset `sanggusti/gsm8k-ban-rft` (418 filas), derivado de GSM8K en balines, con el objetivo de mejorar la precision en tareas de matematicas de primaria en ese idioma sin degradar en exceso el rendimiento en ingles.

Es relevante ahora porque documenta de forma reproducible (semilla 11, hiperparametros completos, evaluacion con intervalos de Wilson) el efecto de un ajuste fino ligero sobre un modelo de 2B en un idioma de bajos recursos, con una mejora medida de +8,64 puntos porcentuales en balines frente al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: Qwen/Qwen3.5-2B, tipo `qwen3_5_text`) |
| Parametros totales | no disponible (etiqueta `Qwen/Qwen3.5-2B`; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | `ban` (balines) como idioma de entrenamiento; evaluacion de regresion en `en` |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El checkpoint es un adaptador LoRA fusionado sobre `Qwen/Qwen3.5-2B`, un modelo de la familia Qwen3.5 de tipo texto. La arquitectura subyacente no se detalla en la model card; los modulos objetivo del LoRA incluyen `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj`, `in_proj_a`, `in_proj_b`, `in_proj_qkv` y `in_proj_z`, lo que indica que el ajuste cubre proyecciones de atencion y de mezcla (posiblemente con componentes de estado o hibridos, aunque no se confirma).

El entrenamiento usa RFT-SFT (Supervised Fine-Tuning con refinamiento iterativo) con LoRA de rango 16, alpha 32, dropout 0,05 y todos los modulos lineales entrenables. Hiperparametros: batch size 4, learning rate 2e-4, scheduler coseno con 0,5 ciclos, warmup ratio 0,03, weight decay 0,0, 3 epocas, `train_on_inputs=True`, semilla 11. El dataset de entrenamiento es `sanggusti/gsm8k-ban-rft` (revision `a9eb6632...`, 418 filas, cobertura 0,418). No se menciona RLHF ni DPO; el metodo declarado es SFT con RFT.

## Capacidades

- Generacion de texto en balines (`ban`) orientada a resolucion de problemas aritmeticos de estilo GSM8K.
- Razonamiento numerico basico en el dominio de matematicas de primaria (el scorer de evaluacion es `numeric_match_locale`).
- Conversacion multi-turno (tag `conversational` en la model card).
- Capacidad de regresion en ingles: el checkpoint conserva un 77,26 % de precision en GSM8K en ingles, frente al 79,08 % del base.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.
- Capacidades multilingues: solo se evalua `ban` y la regresion en `en`; no hay datos de otros idiomas.

## Casos de uso

- Investigacion en lenguas de bajos recursos: el checkpoint sirve como referencia reproducible para medir el efecto de SFT con LoRA sobre un modelo de 2B en balines, con semilla e hiperparametros documentados.
- Evaluacion de olvido catastrofico: el par de metricas `ban` (+8,64) frente a `en` (-1,82) permite estudiar el compromiso entre mejora en el idioma objetivo y degradacion en ingles.
- Generacion de datos sinteticos en balines: el modelo puede producir soluciones paso a paso a problemas aritmeticos para ampliar datasets de entrenamiento en ese idioma.
- Tutoria educativa en balines: resolucion de problemas de matematicas de primaria con explicaciones en el idioma local, adecuado por el bajo coste de inferencia de un modelo de 2B.
- Baseline para comparativas de preference-tuning: al estar integrado en una serie de experimentos (`s01c_language_medium`), permite comparar RFT-SFT con otras estrategias sobre el mismo base y dataset.
- Prototipado de asistentes conversacionales en balines: el tag `conversational` y la licencia MIT facilitan pruebas de concepto sin restricciones comerciales.
- Analisis de robustez de la evaluacion: la evaluacion sobre dos re-instanciaciones del conjunto (`gsm8k-ban` y `gsm8k-ban-pro1`) permite estudiar la variabilidad de las metricas.

## Benchmarks y rendimiento

Evaluacion con scorer `numeric_match_locale`, temperatura 0,0, max tokens 2048, intervalos de Wilson al 95 %, n = 1319.

| Eval | Condicion | Precision | n | Base | Delta |
|---|---|---|---|---|---|
| ban | nativo (idioma de train y eval coinciden) | 0,2691 [0,246; 0,294] | 1319 | 0,1827 | +8,64 |
| ban (pro1) | nativo sobre la re-instanciacion pro1 | 0,2487 [0,226; 0,273] | 1319 | 0,1676 | +8,11 |
| en | regresion en ingles (control de olvido) | 0,7726 [0,749; 0,794] | 1319 | 0,7908 | -1,82 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la model card. El tamano del repositorio es de 3,9 GB, lo que sugiere pesos en precision alta (probablemente bf16) para un modelo de 2B; la estimacion exacta de VRAM no se proporciona.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no confirmado por el autor; por el tamano del repo (3,9 GB) es plausible en GPUs de consumo con 8-16 GB de VRAM, pero no hay dato oficial.
- Opciones de despliegue: el modelo es compatible con `transformers` y `endpoints_compatible`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en ban | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sanggusti/gsm8k-ban-s01c_language_medium-qwen35-2b-sft-r1 | no disponible (base 2B) | no disponible | 0,2691 (GSM8K-ban) | MIT | Hugging Face |
| Qwen/Qwen3.5-2B (base) | 2B (etiqueta) | no disponible | 0,1827 (GSM8K-ban) | no disponible en esta ficha | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa directa disponible en la informacion es frente al modelo base, con una mejora de +8,64 puntos en balines y una perdida de -1,82 puntos en ingles. No se han identificado otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto de investigacion: la model card indica explicitamente "Research artifact; see the study reports for scope".
- Precision absoluta baja en balines: 0,2691 sobre GSM8K-ban, insuficiente para uso en produccion sin supervision.
- Olvido en ingles: la precision en GSM8K-en cae 1,82 puntos respecto al base (0,7726 frente a 0,7908).
- Sesgos conocidos: no documentados en la model card.
- Riesgo de alucinacion: no evaluado en la informacion disponible; en tareas aritmeticas el riesgo de respuestas plausibles pero incorrectas es relevante.
- Limitaciones de idioma: solo se entrena y evalua en `ban`; no hay cobertura documentada de otros idiomas.
- Restricciones de licencia: MIT, sin restricciones conocidas para uso comercial, aunque el caracter de investigacion del checkpoint desaconseja su despliegue directo en produccion.
- Caveat de evaluacion: los intervalos de Wilson son amplios (por ejemplo, 0,246-0,294 en balines), lo que refleja incertidumbre considerable en la metrica.
- Parametros sin verificar: el recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-ban-s01c_language_medium-qwen35-2b-sft-r1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-ban-rft
- Dataset de evaluacion (ban): https://huggingface.co/datasets/sanggusti/gsm8k-ban
- Dataset de evaluacion (ban pro1): https://huggingface.co/datasets/sanggusti/gsm8k-ban-pro1
- Dataset de evaluacion (en): https://huggingface.co/datasets/sanggusti/gsm8k-en
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
