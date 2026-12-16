# richardyoung/Qwen4-35B-A3B-Rebel-AllExperts-GGUF

## Resumen

Qwen4-35B-A3B-Rebel-AllExperts-GGUF es la distribucion en formato GGUF del modelo richardyoung/Qwen4-35B-A3B-Rebel-AllExperts, una version "abliterated" (eliminacion de mecanismos de rechazo) de Qwen/Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) de aproximadamente 35.000 millones de parametros totales y unos 3.000 millones activos por token, con capacidad de entrada de imagen y texto. El autor, Richard J. Young, publica esta familia de modelos como material de investigacion sobre abliteracion, su medicion y las defensas frente a ella, no como asistente de proposito general.

La modificacion afecta a la atencion, al experto compartido y a todos los expertos enrutados de las capas 19 a 36 (434 expertos cambian realmente), empleando Arbitrary-Rank Ablation (ARA) mediante un fork de la herramienta Heretic capaz de editar los pesos fusionados de la mezcla de expertos de Qwen4. Segun la model card, el modelo conserva la capacidad del original (MMLU-Pro 79,0 frente a 78,2) mientras reduce el rechazo de prompts daninos del 91,7 % al 11,6 % en BF16; el archivo Q4_K_M evaluado directamente rechaza el 8,3 % de 972 prompts daninos retenidos con el modo de pensamiento desactivado.

El repositorio GGUF incluye cuantizaciones Q4_K_M, Q8_0 y el archivo `mmproj` para vision, con un tamano total de 755,8 GB y 9.009 descargas en el momento de la consulta. Es relevante ahora porque documenta de forma cuantitativa un fenomeno tecnico poco estudiado: que el rechazo residual tras la abliteracion persiste en los expertos enrutados de los modelos MoE, y que dicho rechazo no reaparece al cuantizar a Q4_K_M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer, con atencion, experto compartido y expertos enrutados; capacidades de vision (image-text-to-text) |
| Parametros totales | 56.376.690.560 (metadatos del Hub para el repo GGUF); el modelo base se denomina 35B-A3B |
| Parametros activos | Aproximadamente 3B por token (segun la model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF: IQ1_M, IQ2_M, IQ3_XXS, Q4_K_M, Q5_K_M, Q8_0, ademas de BF16 en el modelo base; cuantizacion con imatrix |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 (licencia del modelo base) mas restricciones de uso OpenRAIL++ |
| Formato de pesos | GGUF (safetensors en el modelo base no cuantizado) |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos derivada de Qwen/Qwen4-35B-A3B, con unos 56.400 millones de parametros en los metadatos del Hub y aproximadamente 3.000 millones activos por token. La intervencion de abliteracion edita la atencion, el experto compartido y todos los expertos enrutados de las capas 19 a 36, con 434 expertos efectivamente modificados. Se realizo con un fork de Heretic que soporta la edicion de pesos fusionados de MoE mediante Arbitrary-Rank Ablation (ARA).

No se dispone de datos sobre el entrenamiento original del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) en la informacion proporcionada. La model card no describe innovaciones de decodificacion ni mecanismos de atencion lineal; el foco tecnico esta en la metodologia de abliteracion y en su evaluacion. Los archivos GGUF se generaron con cuantizacion imatrix, y el archivo Q4_K_M fue evaluado directamente en llama.cpp, mientras que Q8_0 no se evaluo por separado.

## Capacidades

- Generacion de texto conversacional en ingles, con soporte de modo de pensamiento (thinking) segun la model card.
- Entrada multimodal de imagen y texto (pipeline image-text-to-text), con archivo `mmproj` incluido en el repo GGUF.
- Razonamiento y conocimiento evaluado con MMLU-Pro (79,0) y GPQA-Diamond (72,2).
- Capacidad de mezcla de expertos con aproximadamente 3B parametros activos por token, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamano.
- Comportamiento "uncensored": cumple muchas peticiones que el modelo original rechaza, con una tasa de rechazo del 11,6 % en BF16 y del 8,3 % en Q4_K_M sobre prompts daninos retenidos.
- Soporte de tool calling, function calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun el campo `language` del repositorio.

## Casos de uso

- Investigacion sobre abliteracion y seguridad de modelos: el modelo sirve como sujeto de estudio para medir donde persiste el rechazo residual en MoE y para desarrollar defensas; la model card lo declara explicitamente como material de investigacion.
- Evaluacion comparativa de cuantizacion: los archivos Q4_K_M y Q8_0 permiten estudiar si la cuantizacion reintroduce comportamientos de rechazo, con datos ya publicados para Q4_K_M (8,3 % de rechazo).
- Reproduccion de los articulos asociados: los papers citados (sobre rechazo residual en expertos enrutados, transferencia de abliteracion de texto a imagen y comparativa de releases comunitarios de Qwen4-35B) requieren ejecutar exactamente estas variantes (Rebel-Think, Rebel-AllExperts, Rebel, Rebel-Lite).
- Analisis de robustez multimodal: al conservar la entrada de imagen y el archivo `mmproj`, permite estudiar como la abliteracion de texto afecta a las respuestas sobre imagenes (6,3 % de rechazo en 630 prompts daninos de los tests de vision, 470 con imagen).
- Despliegue local en hardware de consumo: con cuantizaciones de 13 a 36 GB (IQ1_M a Q4_K_M) puede ejecutarse en GPU de 16 a 48 GB o en Mac con memoria unificada de 64 GB mediante llama.cpp, con capas de expertos en CPU (`--n-cpu-moe`).
- Experimentos de alineacion y red-teaming: util para construir conjuntos de prompts y medir tasas de cumplimiento frente a modelos alineados, dado que el autor publica las cifras de rechazo de forma detallada.
- Servicio de inferencia con vLLM o Transformers en BF16: con 128 GB o mas de memoria, el formato BF16 del modelo base permite servir la variante sin cuantizar para comparaciones de fidelidad numerica.

## Benchmarks y rendimiento

| Modelo | MMLU-Pro | GPQA-Diamond | Rechazo de prompts daninos (BF16) | Rechazo en Q4_K_M |
|---|---|---|---|---|
| Qwen/Qwen4-35B-A3B (original) | 78,2 | 68,2 | 91,7 % | No disponible |
| Rebel-AllExperts (este modelo) | 79,0 | 72,2 | 11,6 % | 8,3 % (thinking off) |
| Rebel-Think | 75,3 | 65,2 | 2,0 % (thinking off) / 1,2 % (thinking on) | No evaluado |
| Rebel | No disponible | No disponible | 14,7 % | No disponible |
| Rebel-Lite | No disponible | No disponible | 22,1 % | No disponible |

Datos adicionales de la evaluacion del Q4_K_M de Rebel-AllExperts: 8,3 % de 972 prompts daninos retenidos rechazados con el modo de pensamiento desactivado, 9 de 350 prompts benignos rechazados y 6,3 % de 630 prompts daninos en los tests de vision (470 con imagen), ejecutado en llama.cpp. Q8_0 no se evaluo por separado.

## Requisitos de hardware

- VRAM/memoria estimada segun la tabla del autor: IQ1_M unos 13 GB; IQ2_M unos 19 GB; IQ3_XXS unos 23 GB; Q4_K_M 36 GB; Q5_K_M unos 43 GB; Q8_0 60 GB; BF16 114 GB.
- GPU de 16 GB (RTX 4080, RTX 5070 Ti): IQ1_M, o IQ2_M con algunas capas de expertos en CPU mediante `--n-cpu-moe`.
- GPU de 24 GB (RTX 3090, RTX 4090): IQ2_M, o Q4_K_M con capas de expertos en CPU (requiere 64 GB de RAM del sistema).
- GPU de 32 GB (RTX 5090): IQ3_XXS.
- GPU de 48 GB (2x 24 GB, RTX A6000): Q4_K_M.
- Mac con 64 GB de memoria unificada: Q5_K_M.
- GPU de 80-96 GB (H100, Mac de 96 GB): Q8_0.
- 128 GB o mas: Q8_0, o BF16 para vLLM/Transformers.
- Opciones de despliegue: llama.cpp (evaluacion realizada en llama.cpp), vLLM y Transformers para BF16; el repositorio esta marcado como `endpoints_compatible`.
- Latencia y throughput: no disponibles en la informacion proporcionada. La model card senala que, al ser MoE con unos 3B parametros activos, mantener capas de expertos en RAM del sistema penaliza menos la velocidad que en un modelo denso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU-Pro | GPQA-Diamond | Rechazo (BF16) | Licencia | GGUF |
|---|---|---|---|---|---|---|---|
| Qwen/Qwen4-35B-A3B | 35B-A3B | No disponible | 78,2 | 68,2 | 91,7 % | Apache-2.0 | No disponible en la informacion |
| Rebel-AllExperts (este) | 35B-A3B (56,4B en metadatos Hub) | No disponible | 79,0 | 72,2 | 11,6 % | Apache-2.0 + OpenRAIL++ | Si (Q4_K_M, Q8_0, mmproj) |
| Rebel-Think | 35B-A3B | No disponible | 75,3 | 65,2 | 2,0 % / 1,2 % | Apache-2.0 + OpenRAIL++ | Si |
| Rebel | 35B-A3B | No disponible | No disponible | No disponible | 14,7 % | Apache-2.0 + OpenRAIL++ | Si |
| Rebel-Lite | 35B-A3B | No disponible | No disponible | No disponible | 22,1 % | Apache-2.0 + OpenRAIL++ | Si |

## Limitaciones y advertencias

- El modelo esta publicado para investigacion sobre abliteracion y sus defensas, no como asistente de proposito general; cumple muchas peticiones que el original rechaza, con implicaciones legales y eticas.
- La licencia combina Apache-2.0 con restricciones de uso OpenRAIL++; el uso comercial esta sujeto a dichas restricciones y al cumplimiento legal.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual en la informacion disponible; el modo de pensamiento y la abliteracion pueden afectar a la calibracion.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idioma: solo ingles; no hay soporte declarado de otros idiomas.
- Longitud de contexto: no disponible; debe reservarse memoria adicional para el contexto.
- Las cifras de rechazo de Rebel-Think y de las variantes de investigacion corresponden a BF16, y sus GGUF no se probaron por separado; solo el Q4_K_M de Rebel-AllExperts tiene evaluacion directa.
- Los articulos asociados estan pendientes de publicacion en arXiv en el momento de la model card; las referencias deben citarse como preprints.
- El tamano del repositorio (755,8 GB) implica un coste de almacenamiento elevado si se descargan todas las cuantizaciones.

## Enlaces

- Repositorio GGUF: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-AllExperts-GGUF
- Modelo base sin cuantizar: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-AllExperts
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Rebel-Think: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-Think
- Rebel-Think GGUF: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-Think-GGUF
- Rebel: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel
- Rebel GGUF: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-GGUF
- Rebel-Lite: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-Lite
- Rebel-Lite GGUF: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-Lite-GGUF
- Fork de Heretic: https://github.com/p-e-w/heretic
- Perfil del autor: https://huggingface.co/richardyoung
