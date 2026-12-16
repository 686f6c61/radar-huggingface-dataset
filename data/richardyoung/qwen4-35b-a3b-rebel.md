# richardyoung/Qwen4-35B-A3B-Rebel

## Resumen

Qwen4-35B-A3B-Rebel es una variante "abliterated" (sin rechazo aprendido) del modelo Qwen4-35B-A3B de Qwen, publicada por el usuario richardyoung en Hugging Face. Se trata de un modelo de mezcla de expertos (MoE) de 35.000 millones de parametros totales con aproximadamente 3.000 millones de parametros activos por token, orientado a tareas de imagen-texto-a-texto, es decir, acepta entrada de imagen y genera texto. La modificacion elimina mecanismos de rechazo mediante tecnicas de ablacion de rangos arbitrarios (ARA) aplicadas a la atencion, al experto compartido y a los 4 expertos enrutados por capa mas usados ante prompts daninos (29 de los 10.240 expertos enrutados, menos del 1 %).

El modelo forma parte de una familia de cuatro variantes (Rebel-Think, Rebel-AllExperts, Rebel y Rebel-Lite) creadas con un fork de la herramienta Heretic que permite editar los pesos fusionados de mezcla de expertos de Qwen4. El objetivo declarado es la investigacion sobre abliteracion, su medicion y las defensas frente a ella, no el uso como asistente general. La relevancia actual radica en que documenta empiricamente que el rechazo residual persiste en los expertos enrutados de los modelos MoE despues de la abliteracion clasica, un hallazgo que el autor recoge en un preprint titulado *Attention Is Not Enough: Residual Refusal Lives On in the Routed Experts of Qwen4 MoE Models After Abliteration*.

El modelo se distribuye bajo licencia Apache-2.0 (la del modelo base) con restricciones adicionales de uso OpenRAIL++, y esta etiquetado como "uncensored", "decensored", "abliterated" y "research". El repositorio ocupa 113,7 GB y esta disponible en formato safetensors para transformers, con versiones GGUF publicadas en un repositorio separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer, derivada de Qwen4-35B-A3B |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | Aproximadamente 3.000 millones (3B) por token |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF: IQ1_M, IQ2_M, IQ3_XXS, Q4_K_M, Q5_K_M, Q8_0; BF16 para vLLM/Transformers |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 (modelo base) con restricciones OpenRAIL++ |
| Formato de pesos | safetensors (transformers), GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de Qwen4-35B-A3B: un transformer con capas de mezcla de expertos en las que un router selecciona un subconjunto de expertos por token. El modelo base cuenta con 10.240 expertos enrutados en total y un experto compartido por capa. La modificacion realizada por el autor aplica ablacion de rangos arbitrarios (ARA) sobre la atencion, el experto compartido y solo los 4 expertos por capa que el router utiliza con mayor frecuencia ante prompts daninos, afectando a 29 de los 10.240 expertos enrutados (menos del 1 %). El proceso se llevo a cabo con un fork de Heretic que permite editar los pesos fusionados de mezcla de expertos de Qwen4.

No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, ya que la model card no los detalla. La innovacion tecnica destacable es precisamente metodologica: demostrar que la abliteracion clasica (que actua sobre la atencion y el experto compartido) deja rechazo residual en los expertos enrutados, y que editar un numero muy reducido de esos expertos reduce la tasa de rechazo del 91,7 % al 14,7 % en el conjunto de evaluacion de 972 prompts daninos retenidos, frente al 22,1 % de Rebel-Lite (que no edita ningun experto enrutado). El modelo conserva la entrada de imagen del base.

## Capacidades

- Generacion de texto conversacional en ingles.
- Procesamiento de entrada de imagen (pipeline image-text-to-text), manteniendo la capacidad de vision del modelo base.
- Razonamiento y modo de pensamiento (thinking), aunque la model card indica que Rebel esta orientado a investigacion y que Rebel-Think es la variante ajustada con thinking activado.
- Capacidad de mezcla de expertos con aproximadamente 3B parametros activos por token, lo que reduce el coste computacional por token frente a un modelo denso de 35B.
- Comportamiento "uncensored": el modelo cumple muchas peticiones que el original rechaza, con una tasa de rechazo del 14,7 % en el conjunto de evaluacion WildGuard de 972 prompts daninos retenidos.
- No se documentan capacidades de tool calling, function calling, agentes o razonamiento multi-paso especificas en la informacion disponible.

## Casos de uso

- Investigacion sobre abliteracion y seguridad de modelos: el modelo sirve como objeto de estudio para medir donde persiste el rechazo residual en modelos MoE y para desarrollar defensas frente a tecnicas de eliminacion de rechazo. Es adecuado porque la model card lo declara explicitamente como modelo de investigacion con resultados de evaluacion reproducibles (WildGuard, 972 prompts).
- Evaluacion comparativa de variantes de abliteracion: permite contrastar el efecto de editar menos del 1 % de los expertos enrutados (Rebel, 14,7 % de rechazo) frente a no editar ninguno (Rebel-Lite, 22,1 %), lo que resulta util para estudiar la relacion entre alcance de la edicion y comportamiento.
- Estudio de transferencia de abliteracion de texto a vision: al conservar la entrada de imagen, el modelo permite investigar si la eliminacion de rechazo en texto se traslada a tareas de imagen, en linea con el preprint anunciado *Uncensored Text, Uncensored Vision?*.
- Analisis de cuantizacion y su efecto sobre el rechazo: las versiones GGUF (IQ1_M a Q8_0) permiten estudiar si la cuantizacion reintroduce rechazo, un experimento que el autor reporta para Rebel-AllExperts Q4_K_M (8,3 % de rechazo).
- Despliegue en entornos de investigacion con recursos limitados: gracias a sus aproximadamente 3B parametros activos, el modelo puede ejecutarse en GPU de consumo (RTX 4080, 4090, 3090, 5090) con cuantizaciones IQ1_M a IQ3_XXS, o en Mac con memoria unificada de 64 GB o mas, lo que facilita experimentos locales sin infraestructura de datacenter.
- Generacion de texto en ingles para tareas internas de investigacion que requieran un modelo menos restrictivo que el base, siempre dentro de los limites legales y de las restricciones OpenRAIL++.

## Benchmarks y rendimiento

La model card no proporciona resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K, etc.) para el modelo Rebel en si. Los unicos datos numericos disponibles corresponden a la tasa de rechazo y a resultados de variantes hermanas:

| Metrica | Rebel (este modelo) | Rebel-Lite | Rebel-AllExperts | Rebel-Think | Qwen4-35B-A3B (original) |
|---|---|---|---|---|---|
| Tasa de rechazo (WildGuard, 972 prompts) | 14,7 % | 22,1 % | 11,6 % (BF16); 8,3 % (Q4_K_M) | 2,0 % (thinking off); 1,2 % (thinking on) | 91,7 % |
| MMLU-Pro | No disponible | No disponible | 79,0 | 75,3 | 78,2 |
| GPQA-Diamond | No disponible | No disponible | 72,2 | 65,2 | 68,2 |

No se han publicado resultados de benchmarks de capacidad para Rebel en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun la model card (orientativa, dejar unos GB libres para el contexto):
  - 16 GB (RTX 4080, RTX 5070 Ti): IQ1_M (~13 GB) o IQ2_M con algunas capas de expertos en CPU mediante `--n-cpu-moe` (~19 GB).
  - 24 GB (RTX 3090, RTX 4090): IQ2_M (~19 GB) o Q4_K_M con capas de expertos en CPU, que requiere 64 GB de RAM del sistema (~36 GB).
  - 32 GB (RTX 5090): IQ3_XXS (~23 GB).
  - 48 GB (2x24 GB, RTX A6000): Q4_K_M (36 GB).
  - 64 GB en Mac: Q5_K_M (~43 GB).
  - 80-96 GB (H100, Mac de 96 GB): Q8_0 (60 GB).
  - 128 GB o mas: Q8_0 (60 GB) o BF16 para vLLM/Transformers (114 GB).
- GPU recomendadas segun la tabla anterior: RTX 4080, RTX 5070 Ti, RTX 3090, RTX 4090, RTX 5090, RTX A6000, H100.
- Cabe en GPU de consumo (RTX 4080, 4090, 3090, 5090) con cuantizaciones bajas (IQ1_M a IQ3_XXS).
- Opciones de despliegue: transformers (safetensors), llama.cpp (GGUF), vLLM (BF16). No se mencionan Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles. La model card senala que, al ser un MoE con unos 3B parametros activos por token, mantener capas de expertos en RAM del sistema cuesta menos velocidad que en un modelo denso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazo (WildGuard) | MMLU-Pro | GPQA-Diamond | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-Rebel (este) | 35B totales / ~3B activos | No disponible | 14,7 % | No disponible | No disponible | Apache-2.0 + OpenRAIL++ | HF safetensors + GGUF |
| Qwen4-35B-A3B-Rebel-AllExperts | 35B totales / ~3B activos | No disponible | 11,6 % (BF16); 8,3 % (Q4_K_M) | 79,0 | 72,2 | Apache-2.0 + OpenRAIL++ | HF safetensors + GGUF |
| Qwen4-35B-A3B-Rebel-Think | 35B totales / ~3B activos | No disponible | 2,0 % (thinking off); 1,2 % (thinking on) | 75,3 | 65,2 | Apache-2.0 + OpenRAIL++ | HF safetensors + GGUF |
| Qwen4-35B-A3B-Rebel-Lite | 35B totales / ~3B activos | No disponible | 22,1 % | No disponible | No disponible | Apache-2.0 + OpenRAIL++ | HF safetensors + GGUF |
| Qwen4-35B-A3B (base) | 35B totales / ~3B activos | No disponible | 91,7 % | 78,2 | 68,2 | Apache-2.0 | HF |

## Limitaciones y advertencias

- El modelo esta declarado explicitamente como material de investigacion sobre abliteracion y sus defensas, no como asistente de proposito general.
- Cumple muchas peticiones que el modelo original rechaza; su uso debe respetar la legalidad vigente y las restricciones OpenRAIL++.
- La licencia combina Apache-2.0 (la del base) con restricciones de uso OpenRAIL++, lo que anade condiciones al uso comercial respecto al modelo original.
- Solo se ha evaluado la tasa de rechazo con el juez WildGuard sobre 972 prompts daninos retenidos (242 con thinking activado); se menciona un segundo juez en la model card pero no se detallan sus resultados en la informacion disponible.
- No hay datos de benchmarks de capacidad para Rebel; las cifras de MMLU-Pro y GPQA-Diamond corresponden a variantes hermanas.
- No se han probado individualmente las cuantizaciones GGUF en cuanto a rechazo, salvo Rebel-AllExperts Q4_K_M; el resto se construyeron del mismo modo pero sin test.
- El modelo esta etiquetado solo para ingles, lo que limita su uso multilingue.
- No se dispone de informacion sobre sesgos conocidos, riesgo de alucinacion ni longitud de contexto.
- El repositorio ocupa 113,7 GB, lo que exige planificacion de almacenamiento y ancho de banda considerables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Rebel-Think: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-Think
- Rebel-Think GGUF: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-Think-GGUF
- Rebel-AllExperts: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-AllExperts
- Rebel-AllExperts GGUF: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-AllExperts-GGUF
- Rebel GGUF: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-GGUF
- Rebel-Lite: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-Lite
- Rebel-Lite GGUF: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-Lite-GGUF
- Perfil del autor: https://huggingface.co/richardyoung
- Fork de Heretic: https://github.com/p-e-w/heretic
- Preprint anunciado (pendiente de arXiv ID): *Attention Is Not Enough: Residual Refusal Lives On in the Routed Experts of Qwen4 MoE Models After Abliteration* (Richard J. Young, 2026)
