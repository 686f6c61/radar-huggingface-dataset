# richardyoung/Qwen4-35B-A3B-Rebel-AllExperts

## Resumen

Qwen4-35B-A3B-Rebel-AllExperts es una version "abliterated" (eliminacion de rechazos) del modelo multimodal Qwen/Qwen4-35B-A3B, desarrollada por el investigador independiente Richard J. Young (richardyoung en Hugging Face). El modelo parte de una arquitectura de mezcla de expertos (MoE) con unos 56.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, y conserva la entrada de imagen del modelo original. El objetivo declarado es servir como material de investigacion sobre tecnicas de abliteration, su medicion y las defensas frente a ella, no como asistente de proposito general.

La intervencion tecnica edita la atencion, el experto compartido y todos los expertos enrutados de las capas 19 a 36 (4.608 expertos en el ambito, de los cuales 434 cambian realmente), empleando una tecnica propia denominada Arbitrary-Rank Ablation (ARA) sobre un fork de la herramienta Heretic adaptado para manipular los pesos fusionados de la mezcla de expertos de Qwen4. Segun el autor, el modelo mantiene la capacidad del original (MMLU-Pro 79,0 frente a 78,2) mientras reduce el rechazo de peticiones daninas del 91,7 % al 11,6 % en BF16.

Es relevante ahora porque forma parte de una familia de cuatro variantes (Rebel-Think, Rebel-AllExperts, Rebel y Rebel-Lite) publicadas junto a un articulo de investigacion pendiente de aparicion en arXiv, y porque documenta empiricamente donde reside el rechazo residual en los modelos MoE tras la abliteration: no solo en la atencion, sino tambien en los expertos enrutados. La licencia es Apache-2.0 con restricciones adicionales OpenRAIL++.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), multimodal imagen-texto (qwen4_moe) |
| Parametros totales | 55.964.637.040 (~56B) |
| Parametros activos | ~3B por token (A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: IQ1_M, IQ2_M, IQ3_XXS, Q4_K_M, Q5_K_M, Q8_0; BF16 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 con restricciones de uso OpenRAIL++ |
| Formato de pesos | safetensors (transformers), GGUF (repo separado) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen4-35B-A3B base: un transformer con mezcla de expertos que activa aproximadamente 3.000 millones de parametros por token sobre un total de unos 56.000 millones, con soporte de entrada de imagen (pipeline image-text-to-text). Sobre esa base, el autor aplica una edicion de pesos tipo abliteration mediante Arbitrary-Rank Ablation (ARA), implementada en un fork de Heretic capaz de modificar los pesos fusionados de los expertos de Qwen4. La intervencion afecta a la atencion, al experto compartido y a todos los expertos enrutados de las capas 19 a 36: 4.608 expertos dentro del ambito, de los que 434 cambian efectivamente.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO, ya que el modelo no se reentrena sino que se obtiene por edicion directa de pesos del modelo base. La innovacion destacable es precisamente el metodo ARA y la constatacion, descrita en el articulo asociado, de que el rechazo residual persiste en los expertos enrutados despues de abliterar solo la atencion. El autor indica que los cuantizados IQ y K por debajo de Q6 se construyeron con importance matrix.

## Capacidades

- Generacion de texto y conversacion multi-turno, heredadas del modelo base.
- Razonamiento y modo thinking (el modelo base dispone de etiquetas think; esta variante fue editada en todas las capas 19-36).
- Entrada de imagen conservada: pipeline image-text-to-text.
- Capacidad de seguir instrucciones con un indice de rechazo reducido (11,6 % en BF16 sobre 972 peticiones daninas retenidas).
- Preservacion de capacidad declarada por el autor: MMLU-Pro 79,0 y GPQA-Diamond 72,2.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues limitadas al ingles segun la model card.

## Casos de uso

- Investigacion sobre abliteration: el modelo sirve como objeto de estudio para medir donde reside el rechazo residual en modelos MoE y para evaluar defensas frente a la eliminacion de rechazos; su naturaleza de artefacto de investigacion lo hace adecuado para experimentos controlados con el juez WildGuard.
- Analisis comparativo de la familia Rebel: permite contrastar el coste en capacidad de editar todos los expertos enrutados (este modelo) frente a editar solo un subconjunto (Rebel, Rebel-Lite) usando las mismas 972 peticiones daninas retenidas.
- Evaluacion de robustez de cuantizaciones: al existir un Q4_K_M probado con un 8,3 % de rechazo, sirve para estudiar si la cuantizacion reintroduce comportamientos de rechazo en modelos abliterated.
- Estudio de transferencia texto-imagen: con la entrada de imagen conservada, permite investigar como la abliteration del texto afecta a las respuestas ante imagenes, linea que el autor aborda en un articulo complementario.
- Despliegue local en hardware de consumo para experimentacion: las variantes GGUF (IQ1_M ~13 GB, Q4_K_M 36 GB) permiten ejecutar el modelo en GPUs de 16 a 48 GB o en Mac con memoria unificada, usando llama.cpp u Ollama, para pruebas de investigacion.
- Generacion de contenido sin filtros en entornos controlados de investigacion: util para estudiar el comportamiento del modelo ante peticiones que el original rechaza, siempre dentro de los limites legales y de las restricciones OpenRAIL++.

## Benchmarks y rendimiento

| Benchmark | Rebel-AllExperts | Qwen4-35B-A3B (original) |
|---|---|---|
| MMLU-Pro | 79,0 | 78,2 |
| GPQA-Diamond | 72,2 | 68,2 |
| Rechazo de peticiones daninas (BF16, juez WildGuard, 972 prompts) | 11,6 % | 91,7 % |
| Rechazo de peticiones daninas (Q4_K_M) | 8,3 % | no disponible |

Datos adicionales de la familia, aportados por el autor: Rebel-Think obtiene MMLU-Pro 75,3 y GPQA-Diamond 65,2 con un 2,0 % de rechazo (1,2 % con thinking activado); Rebel un 14,7 % de rechazo editando menos del 1 % de los expertos enrutados; Rebel-Lite un 22,1 % sin editar expertos enrutados. Los benchmarks de rechazo se midieron sobre 972 peticiones daninas retenidas (242 con thinking activado) y solo el Q4_K_M de este modelo fue probado especificamente; el resto de cuantizaciones no se testearon.

## Requisitos de hardware

- VRAM estimada: IQ1_M ~13 GB, IQ2_M ~19 GB, IQ3_XXS ~23 GB, Q4_K_M 36 GB, Q5_K_M ~43 GB, Q8_0 60 GB, BF16 114 GB.
- GPU de 16 GB (RTX 4080, 5070 Ti): IQ1_M, o IQ2_M con capas de expertos en CPU mediante --n-cpu-moe.
- GPU de 24 GB (RTX 3090, 4090): IQ2_M, o Q4_K_M con capas de expertos en CPU y 64 GB de RAM de sistema.
- GPU de 32 GB (RTX 5090): IQ3_XXS.
- GPU de 48 GB (2x24 GB, RTX A6000): Q4_K_M.
- GPU de 80-96 GB (H100, Mac de 96 GB): Q8_0.
- 128 GB o mas: Q8_0, o BF16 para vLLM/Transformers.
- Mac con memoria unificada: Q5_K_M (~43 GB) en 64 GB; Q8_0 en 96 GB.
- Opciones de despliegue: llama.cpp y Ollama para GGUF; vLLM y Transformers para BF16. El autor recomienda dejar varios GB libres para el contexto.
- Latencia y throughput: no disponibles en la informacion proporcionada; el autor senala que, al ser MoE con ~3B activos, mantener capas de expertos en RAM penaliza menos la velocidad que en un modelo denso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU-Pro | GPQA-Diamond | Rechazo | Licencia |
|---|---|---|---|---|---|---|
| Rebel-AllExperts (este) | ~56B totales, ~3B activos | no disponible | 79,0 | 72,2 | 11,6 % | Apache-2.0 + OpenRAIL++ |
| Rebel-Think | ~56B totales, ~3B activos | no disponible | 75,3 | 65,2 | 2,0 % (1,2 % con thinking) | Apache-2.0 + OpenRAIL++ |
| Rebel | ~56B totales, ~3B activos | no disponible | no disponible | no disponible | 14,7 % | Apache-2.0 + OpenRAIL++ |
| Rebel-Lite | ~56B totales, ~3B activos | no disponible | no disponible | no disponible | 22,1 % | Apache-2.0 + OpenRAIL++ |
| Qwen4-35B-A3B (base) | ~56B totales, ~3B activos | no disponible | 78,2 | 68,2 | 91,7 % | Apache-2.0 |

## Limitaciones y advertencias

- El modelo elimina deliberadamente el rechazo ante peticiones daninas: el autor lo publica como artefacto de investigacion, no como asistente de proposito general, y advierte de que cumple muchas peticiones que el original rechaza.
- Riesgo de alucinacion y de respuestas inseguras en produccion; no debe desplegarse como asistente orientado al publico sin capas de moderacion externas.
- La abliteration puede introducir sesgos no medidos; no se documentan evaluaciones de sesgo en la informacion disponible.
- Idiomas: solo ingles segun la model card.
- Longitud de contexto: no disponible.
- Licencia: Apache-2.0 del modelo base mas restricciones de uso OpenRAIL++; el uso comercial esta sujeto a esas restricciones y a un uso licito.
- Solo el cuantizado Q4_K_M fue probado en rechazo; el resto de GGUF se construyeron con el mismo proceso pero no se testearon.
- La model card indica que los pesos se liberan para investigacion sobre abliteration y defensas, no como producto final.
- El articulo asociado esta pendiente de publicacion en arXiv; las cifras de benchmarks proceden de la model card del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-AllExperts
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- GGUF de este modelo: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-AllExperts-GGUF
- Rebel-Think: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-Think
- Rebel-Think GGUF: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-Think-GGUF
- Rebel: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel
- Rebel GGUF: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-GGUF
- Rebel-Lite: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-Lite
- Rebel-Lite GGUF: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-Lite-GGUF
- Heretic (fork del autor): https://github.com/p-e-w/heretic
- Perfil del autor: https://huggingface.co/richardyoung
