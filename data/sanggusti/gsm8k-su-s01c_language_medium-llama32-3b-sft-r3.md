# sanggusti/gsm8k-su-s01c_language_medium-llama32-3b-sft-r3

## Resumen

`sanggusti/gsm8k-su-s01c_language_medium-llama32-3b-sft-r3` es un checkpoint de ajuste fino (SFT con LoRA) publicado por el usuario sanggusti sobre el modelo base `meta-llama/Llama-3.2-3B-Instruct`. Forma parte de un estudio de ajuste por preferencias nativo (identificado como `s01c_language_medium`, semilla 33) orientado a lenguas de bajos recursos, en concreto el idioma `su` (sundanés), aplicado a la tarea de aritmética escolar de GSM8K.

El modelo se entrenó con el método RFT-SFT (LoRA) sobre el dataset `sanggusti/gsm8k-su-rft` (390 filas, revisión fijada en la model card) y se evaluó con el scorer `numeric_match_locale` sobre `sanggusti/gsm8k-su`, obteniendo una precisión de 0,3268 (intervalo de Wilson al 95 %: [0,302, 0,353], n = 1319). Es un artefacto de investigación, no un modelo de producción, y su relevancia radica en documentar el comportamiento de un ajuste LoRA de bajo coste sobre un modelo de 3B en un idioma de bajos recursos.

La licencia declarada es MIT, aunque el modelo base `meta-llama/Llama-3.2-3B-Instruct` tiene su propia licencia de comunidad de Llama 3.2, que condiciona el uso comercial del derivado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste LoRA sobre el modelo base |
| Parametros totales | 3B (heredados del base `meta-llama/Llama-3.2-3B-Instruct`; el recuento no esta verificado en la ficha) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el base Llama 3.2 3B Instruct soporta hasta 128k tokens, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se listan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | `su` (sundanes, segun la model card); el resto de idiomas del base no se detalla |
| Licencia | MIT (model card); el base tiene licencia de comunidad Llama 3.2 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El checkpoint es un ajuste LoRA del modelo `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only de 3B parametros. El entrenamiento uso LoRA con r = 16, alpha = 32, dropout = 0,05 y modulos objetivo `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj` (todas las capas lineales). Se aplico SFT con `train_on_inputs = True`, 3 epocas, batch size 4, learning rate 2e-4, scheduler coseno con 0,5 ciclos, warmup ratio 0,03, weight decay 0 y max_grad_norm 1,0.

Los datos de entrenamiento provienen de `sanggusti/gsm8k-su-rft` (revision `aea949aa...`, 390 filas, cobertura 0,390), un subconjunto de GSM8K traducido o adaptado al sundanes. El metodo se etiqueta como RFT-SFT (rejection fine-tuning seguido de SFT) dentro de un estudio de ajuste por preferencias nativo. No se documenta en la ficha el numero total de tokens de entrenamiento, la composicion completa del dataset ni si hubo etapas adicionales de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en sundanes (`su`) y en los idiomas del base Llama 3.2 3B Instruct.
- Resolucion de problemas aritmeticos de estilo GSM8K (razonamiento paso a paso con respuesta numerica final).
- Razonamiento multi-paso de tipo cadena de pensamiento, heredado del base Instruct.
- Seguimiento de instrucciones y formato conversacional (chat template de Llama 3.2).
- Capacidad multilingue limitada al idioma de entrenamiento (`su`) mas lo que conserve el base; no se documenta una evaluacion multilingue adicional.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en esta ficha.

## Casos de uso

- Evaluacion de investigacion en lenguas de bajos recursos: usar el checkpoint como referencia para medir el efecto de un ajuste LoRA de bajo coste sobre GSM8K en sundanes, comparando la precision de 0,3268 con el base y con otras variantes del estudio.
- Reproduccion de experimentos de RFT-SFT: el checkpoint permite replicar la configuracion (r = 16, alpha = 32, 3 epocas) y comparar semillas y tamanos de dataset dentro del mismo marco experimental.
- Generacion de explicaciones aritmeticas en sundanes: para conjuntos de problemas de primaria traducidos, el modelo produce pasos intermedios y una respuesta numerica final evaluable con `numeric_match_locale`.
- Prototipado de asistentes educativos en sundanes: con 3B parametros y pesos en safetensors, el modelo se puede servir en un endpoint de transformers o TGI para pruebas de concepto de tutoria matematica.
- Fine-tuning posterior (continual learning): al ser un adaptador LoRA sobre Llama 3.2 3B Instruct, sirve como punto de partida para nuevos ajustes en dominios o idiomas cercanos.
- Analisis de robustez y alucinacion: util como caso de estudio de como un ajuste pequeno (390 filas) afecta a la precision aritmetica y a la fidelidad de los pasos de razonamiento en un idioma de bajos recursos.

## Benchmarks y rendimiento

| Eval | Condicion | Precision | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| su | native, contrast base | 0,3268 [0,302, 0,353] | 1319 | no disponible | no disponible | `sanggusti/gsm8k-su@f1708e79` |

Notas: scorer `numeric_match_locale` (principal), decodificacion con temperatura 0,0 y max tokens 2048. Intervalos de Wilson al 95 %. La model card indica que no hay referencia del base disponible ("dev evals outside the matrix"), por lo que no se puede calcular el delta frente al modelo original. No se publican resultados de MMLU, HumanEval ni otros benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia general para un modelo de 3B en safetensors (fp16/bf16), se situa en torno a 6-8 GB de VRAM; no obstante, la ficha no confirma el tamano exacto de los pesos ni las cuantizaciones disponibles.
- GPU recomendadas: no disponible en la informacion proporcionada. El modelo base de 3B cabe en GPUs de consumo como RTX 3060 12 GB, RTX 4070 o RTX 4090 en fp16; no se documenta en la ficha.
- Opciones de despliegue: transformers (libreria declarada) y text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`). No se listan conversiones a GGUF, Ollama ni vLLM.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento GSM8K su | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (`gsm8k-su-s01c_language_medium-llama32-3b-sft-r3`) | 3B | no disponible | 0,3268 (n = 1319) | MIT (base con licencia Llama 3.2) | Hugging Face, 171 descargas |
| `meta-llama/Llama-3.2-3B-Instruct` (base) | 3B | hasta 128k (segun documentacion del base) | no disponible | Licencia de comunidad Llama 3.2 | Hugging Face |
| Otras variantes del estudio `s01c_language_medium` (semillas distintas) | 3B | no disponible | no disponible | MIT | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada; la comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- Artefacto de investigacion: la propia model card lo etiqueta como "Research artifact" y remite a los informes del estudio para el alcance; no esta pensado para produccion.
- Precision aritmetica limitada: 0,3268 sobre GSM8K en sundanes implica que aproximadamente dos tercios de las respuestas evaluadas no coinciden numericamente; el riesgo de alucinacion en pasos intermedios es alto.
- Sin referencia del base: no se puede cuantificar si el ajuste mejora o degrada el rendimiento respecto a `Llama-3.2-3B-Instruct`, al no estar disponibles las evaluaciones del base.
- Cobertura de datos reducida: solo 390 filas de entrenamiento (cobertura 0,390), lo que limita la generalizacion a dominios y estilos fuera de GSM8K.
- Idiomas: el ajuste se centra en `su`; el comportamiento en castellano u otros idiomas no esta evaluado.
- Licencia: aunque la ficha declara MIT, el modelo base esta sujeto a la licencia de comunidad de Llama 3.2, por lo que el uso comercial del derivado debe cumplir ambas condiciones.
- Contexto y cuantizaciones: no se documentan la longitud de contexto efectiva tras el ajuste ni conversiones cuantizadas, lo que complica el despliegue en entornos con VRAM limitada.
- Sin soporte documentado de tool calling, agentes ni vision; no debe asumirse su disponibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-su-s01c_language_medium-llama32-3b-sft-r3
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-su-rft
- Dataset de evaluacion: https://huggingface.co/datasets/sanggusti/gsm8k-su
