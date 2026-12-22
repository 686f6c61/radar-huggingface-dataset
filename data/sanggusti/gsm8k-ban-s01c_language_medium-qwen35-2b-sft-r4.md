# sanggusti/gsm8k-ban-s01c_language_medium-qwen35-2b-sft-r4

## Resumen

Este repositorio contiene un checkpoint de ajuste fino LoRA sobre el modelo base Qwen/Qwen3.5-2B, desarrollado por el usuario sanggusti como parte de un estudio de preference tuning nativo (configuracion s01c_language_medium, semilla 44). El modelo esta especializado en el idioma ban (balines) y se ha entrenado con la tecnica RFT-SFT (Rejection Fine-Tuning con Supervised Fine-Tuning) sobre un subconjunto de 418 filas del dataset sanggusti/gsm8k-ban-rft, orientado a tareas de razonamiento matematico escolar (GSM8K) en ese idioma de bajos recursos.

El interes de este checkpoint es fundamentalmente de investigacion: demuestra que un ajuste fino LoRA ligero (r=16, alpha=32, todas las capas lineales) sobre un modelo de 2.000 millones de parametros puede mejorar la precision en un idioma de bajos recursos en +8,19 puntos sobre el modelo base, a costa de una regresion de -2,58 puntos en ingles. No es un modelo de produccion generalista, sino un artefacto reproducible de un estudio sistematico sobre adaptacion linguistica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen/Qwen3.5-2B, tipo qwen3_5_text); adaptador LoRA |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado; no se infiere del tamano de pesos) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | ban (balines); evaluacion de regresion en en |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen3.5-2B, un transformer denso de la familia Qwen 3.5. Sobre el se aplica un adaptador LoRA con rango 16, alpha 32 y dropout 0.05, entrenando todos los modulos lineales (q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj, in_proj_qkv, in_proj_b, in_proj_z, in_proj_a, out_proj). El entrenamiento utiliza RFT-SFT: primero se genera un dataset de rechazo/aceptacion (gsm8k-ban-rft) y despues se hace SFT sobre el.

Hiperparametros: batch size 4, learning rate 2e-4, scheduler coseno con 0.5 ciclos, warmup ratio 0.03, 3 epocas, weight decay 0.0, max grad norm 1.0, train_on_inputs=True. El dataset de entrenamiento tiene 418 filas (cobertura 0.418) de sanggusti/gsm8k-ban-rft en la revision a9eb6632. No se menciona RLHF ni DPO; el unico mecanismo de preferencia es el filtrado por rechazo implicito en RFT.

## Capacidades

- Generacion de texto conversacional en balines (ban).
- Razonamiento aritmetico de nivel escolar (GSM8K) en balines, con precision del 26,46 % en el split de evaluacion nativo.
- Ajuste fino sobre un modelo base con capacidades generales de Qwen3.5-2B (razonamiento, codigo, matematicas) parcialmente preservadas, aunque con regresion medida en ingles.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada (depende del modelo base).
- Soporte de agentes y multi-step reasoning: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al idioma objetivo (ban) y al ingles como referencia de regresion.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre adaptacion linguistica de bajos recursos: el checkpoint sirve como punto de comparacion reproducible para estudiar el trade-off entre mejora en el idioma objetivo (+8,19 puntos) y olvido catastrofico en ingles (-2,58 puntos).
- Evaluacion de tecnicas RFT-SFT con LoRA: permite replicar el pipeline (dataset de 418 filas, LoRA r=16, 3 epocas) y medir el efecto de cada hiperparametro en un caso controlado.
- Benchmarking de razonamiento matematico en balines: util como referencia para comparar futuros modelos o adaptadores sobre el mismo split (sanggusti/gsm8k-ban@cfd6043c).
- Estudio de regresion multilingue: el split de evaluacion en ingles (sanggusti/gsm8k-en@675872dd) permite cuantificar el olvido al adaptar un modelo a un idioma minoritario.
- Generacion de respuestas aritmeticas en balines para prototipos educativos: con la precision del 26,46 %, es adecuado solo para demos y no para uso real en aulas.
- Base para experimentos de destilacion o merging de adaptadores: al ser un LoRA sobre Qwen3.5-2B, se puede combinar con otros adaptadores del mismo estudio para analizar interferencia entre tareas.

## Benchmarks y rendimiento

Evaluacion con scorer `numeric_match_locale`, temperatura 0.0, max tokens 2048, intervalos Wilson al 95 %.

| Eval | Condicion | Precision | n | Base | Delta |
|---|---|---|---|---|---|
| ban | nativo (idioma de train y eval coinciden) | 0.2646 [0.241, 0.289] | 1319 | 0.1827 | +8.19 |
| ban (pro1) | nativo sobre re-instanciacion pro1 | 0.2540 [0.231, 0.278] | 1319 | 0.1676 | +8.64 |
| en | regresion en ingles (chequeo de olvido) | 0.7650 [0.741, 0.787] | 1319 | 0.7908 | -2.58 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada (el tamano del repo es de 3,9 GB, pero el recuento de parametros no esta verificado y no se infiere).
- GPU recomendadas: no disponible.
- Cabe en consumer GPU: no disponible.
- Opciones de despliegue: transformers (libreria declarada); el tag endpoints_compatible sugiere compatibilidad con endpoints de inferencia gestionados. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision ban (GSM8K) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sanggusti/gsm8k-ban-s01c_language_medium-qwen35-2b-sft-r4 | No disponible | No disponible | 0.2646 | MIT | Hugging Face |
| Qwen/Qwen3.5-2B (base) | No disponible | No disponible | 0.1827 | No disponible | Hugging Face |
| Otros adaptadores del estudio s01c_language_medium | No disponible | No disponible | No disponible | MIT (segun este repo) | No disponible |

No se dispone de datos suficientes para comparar con alternativas externas de la misma categoria (adaptadores LoRA para idiomas de bajos recursos sobre modelos de ~2B).

## Limitaciones y advertencias

- Artefacto de investigacion: la propia model card lo declara como "research artifact" y remite a los informes del estudio para el alcance.
- Precision baja en la tarea objetivo: 26,46 % en GSM8K balines, insuficiente para uso en produccion.
- Olvido en ingles: regresion de -2,58 puntos en el split en, lo que indica perdida de capacidades generales tras el ajuste.
- Cobertura limitada del dataset: solo 418 filas de entrenamiento (cobertura 0,418), lo que limita la generalizacion.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado en la informacion proporcionada; el dominio aritmetico y el bajo rendimiento sugieren riesgo relevante en respuestas fuera de distribucion.
- Limitaciones de contexto e idioma: solo se evalua ban y en; no hay datos de otros idiomas ni de longitud de contexto.
- Restricciones de licencia: MIT, permite uso comercial, pero el modelo base Qwen/Qwen3.5-2B puede tener sus propias condiciones que deben verificarse.
- Caveat de produccion: el recuento de parametros no esta verificado y no se debe inferir tamano de pesos ni VRAM a partir del mismo.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-ban-s01c_language_medium-qwen35-2b-sft-r4
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-ban-rft
- Dataset de evaluacion (ban): https://huggingface.co/datasets/sanggusti/gsm8k-ban
- Dataset de evaluacion (pro1): https://huggingface.co/datasets/sanggusti/gsm8k-ban-pro1
- Dataset de evaluacion (en): https://huggingface.co/datasets/sanggusti/gsm8k-en
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
