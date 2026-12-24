# sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-dpo-r2

## Resumen

Checkpoint de ajuste fino con DPO (variante sigmoid) sobre el modelo base Qwen/Qwen3.5-2B, publicado por el usuario sanggusti dentro de un estudio de ajuste de preferencias nativo denominado s01c_language_medium. El objetivo concreto es mejorar el rendimiento en tareas de razonamiento matematico (GSM8K) en el idioma su, un idioma de Indonesia de bajos recursos, partiendo de un modelo de ~2 mil millones de parametros.

El modelo emplea LoRA con rango 16 en todas las capas lineales y se entrena sobre el conjunto de datos sanggusti/gsm8k-su-rft-pairs (345 filas, cobertura 0.345) con 3 epocas, learning rate 5e-06 y beta 0.1. Se trata de un artefacto de investigacion orientado a medida el efecto del ajuste DPO en lenguas de bajos recursos sin degradar el rendimiento en ingles.

Es relevante porque documenta de forma reproducible (semilla 22, datos con revision fijada, intervalos de Wilson al 95%) una mejora moderada pero consistente: +4.17 puntos en su y +2.12 puntos en ingles frente al base. El ID de cuantizacion/arquitectura sigue la familia Qwen3.5 textual, pero la model card no aporta detalles adicionales sobre el contexto o el diseno interno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3_5_text (familia Qwen3.5), adaptado mediante LoRA sobre el base Qwen/Qwen3.5-2B |
| Parametros totales | ~2B (tamano nominal del modelo base; recuento no verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (max_length de entrenamiento: 3072) |
| Tipos de cuantizacion | no disponible en la model card |
| Idiomas soportados | su (principal); datos adicionales de evaluacion en en |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 3.9 GB, libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte del transformer Qwen/Qwen3.5-2B y anade un adaptador LoRA con rango 16, alpha 32, dropout 0.05 y modulos objetivo en todas las proyecciones lineales (q_proj, k_proj, v_proj, o_proj, up_proj, down_proj, gate_proj), ademas de proyecciones especificas del bloque de atencion mezclada (in_proj_qkv, in_proj_z, in_proj_a, in_proj_b, out_proj). El ajuste se realiza por DPO con funcion de perdida sigmoid (beta 0.1) durante 3 epocas, batch efectivo de 4, learning rate 5e-06, scheduler coseno con warmup del 3%, truncation_mode keep_end y max_length 3072.

Los datos provienen de sanggusti/gsm8k-su-rft-pairs (revision fija 3dd765e0, 345 filas, cobertura 0.345), pares de preferencia derivados de GSM8K en su. El entrenamiento incluye train_on_inputs=True, weight_decay 0.0 y seed 22. La evaluacion se realiza con numeric_match_locale, temperatura 0.0 y max_tokens 2048, con intervalos de Wilson al 95%.

## Capacidades

- Generacion de texto conversacional y razonamiento matematico de tipo GSM8K.
- Resolucion de problemas aritmeticos de varios pasos en el idioma su.
- Capacidad multilingue parcial: la evaluacion demuestra retencion (y ligera mejora) en ingles, con 0.8120 de precision.
- Compatibilidad con la libreria transformers y endpoints_compatible, lo que permite uso en pipelines Hugging Face.
- Ajuste fino mediante LoRA, lo que abre la puerta a reutilizar el adaptador sobre el base.
- Capacidad de tool calling y agentes: no disponible en la model card.
- Modo thinking o etiquetas think: no disponible en la model card.

## Casos de uso

- Evaluacion academica comparativa: sirve como checkpoint de referencia en estudios de DPO para idiomas de bajos recursos; su configuracion reproducible (semilla, datos, hiperparametros) permite replicar el experimento y medir deltas frente al base Qwen/Qwen3.5-2B.
- Educacion matematica en lengua su: el modelo puede resolver problemas aritmeticos de niveles escolares en su, con una precision de 0.2858 (intervalo 0.262-0.311), util para clasificacion o apoyo a docentes, no para auto-correccion sin supervision.
- Investigacion sobre regresion multilingue: por su evaluacion en ingles (0.8120 frente a 0.7908 base) permite analizar si el ajuste de preferencias en un idioma de bajos recursos degrada menos de lo esperado en la lengua dominante.
- Punto de partida para nuevos ciclos de ajuste: al tratarse de un adaptador LoRA, se puede combinar con otros adaptadores o continuar entrenamiento con mas datos de sanggusti/gsm8k-su-rft-pairs.
- Generacion de pares de preferencia en pipelines de RFT: puede integrarse en sistemas que sintetizan datos comparativos para RLHF/DPO posteriores en su.
- Banco de pruebas de cuantizacion ligera: con aproximadamente 2B de parametros puede servir para validar pipelines de despliegue en GPU de consumo, aunque los pesos especificos de cuantizacion no estan publicados.
- Estudio de sesgos y calidad multilingue: al ser un artefacto de investigacion con datos limitados (345 filas), es util para analizar la curva de aprendizaje en lenguas de bajos recursos.

## Benchmarks y rendimiento

| Evaluacion | Condicion | Precision | n | Base | Delta |
|---|---|---|---|---|---|
| en (regresion en ingles, checkpoint DPO) | numeric_match_locale, T=0, max_tokens 2048 | 0.8120 [0.790, 0.832] | 1319 | 0.7908 | +2.12 |
| su (checkpoint DPO sigmoid) | numeric_match_locale, T=0, max_tokens 2048 | 0.2858 [0.262, 0.311] | 1319 | 0.2441 | +4.17 |

## Requisitos de hardware

- VRAM para inferencia: no disponible en la model card (el repo pesa 3.9 GB; el tamano nominal de 2B sugiere que la inferencia en fp16 rondaria 4-5 GB, pero es una estimacion no confirmada).
- GPU recomendadas: no disponible en la model card. Para un 2B en fp16, una GPU consumer de gama media-alta suele ser suficiente como referencia general.
- Capacidad en GPU de consumo: probablemente si (no confirmado en la model card).
- Opciones de despliegue: transformers (libreria confirmada, endpoints_compatible). No se documenta vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento GSM8K su | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-dpo-r2 | ~2B (adaptador LoRA sobre Qwen3.5-2B) | no disponible | 0.2858 (n=1319) | MIT | Hugging Face |
| Qwen/Qwen3.5-2B (base) | ~2B | no disponible | 0.2441 (n=1319) | Qwen (ver model card del base) | Hugging Face |
| Otros adaptadores DPO del mismo estudio (s01c_language_medium) | no disponible | no disponible | no disponible | no disponible | no disponibles en la ficha |

## Limitaciones y advertencias

- Artefacto de investigacion: la propia model card indica "Research artifact; see the study reports for scope", por lo que el uso en produccion no es su proposito principal.
- Precision baja en su: 0.2858 (IC 0.262-0.311), insuficiente para tareas donde un error matematico tenga coste real.
- Datos de entrenamiento muy limitados: 345 filas con cobertura 0.345, lo que implica riesgo de sobreajuste y de generalizar mal fuera del dominio GSM8K.
- Sesgos: no se documentan analisis de sesgo. El modelo hereda los sesgos del base Qwen3.5-2B.
- Riesgo de alucinacion: no se detalla en la model card; en tareas aritmeticas y multilingues con datos escasos es esperable.
- Idiomas: el soporte en su es experimental; la evaluacion en en muestra retencion, pero no hay datos de otros idiomas de Indonesia pese a la etiqueta indonesian-languages.
- Licencia MIT del adaptador: no aclara restricciones derivadas del modelo base Qwen3.5-2B; es necesario revisar la licencia del base por separado.
- El recuento de parametros (~2B) es nominal del modelo base; no se ha verificado el tamano real de los pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-dpo-r2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-su-rft-pairs (revision 3dd765e0105497c49c4352713cac1dffc24f576e)
- Evaluacion GSM8K en su: https://huggingface.co/datasets/sanggusti/gsm8k-su (revision f1708e79)
- Evaluacion GSM8K en en: https://huggingface.co/datasets/sanggusti/gsm8k-en (revision 675872dd)
- Otros enlaces (study ledger, configuracion de serie, papers): no disponibles en la informacion proporcionada.
