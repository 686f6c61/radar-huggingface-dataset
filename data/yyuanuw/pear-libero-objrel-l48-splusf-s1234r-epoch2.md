# yyuanuw/PEAR-LIBERO-objrel-L48-SplusF-s1234r-epoch2

## Resumen

PEAR-LIBERO-objrel-L48-SplusF-s1234r-epoch2 es un checkpoint de investigacion publicado en Hugging Face por el usuario yyuanuw. Se trata de una politica (policy) denominada PEAR LIBERO, afinada con perdidas de prediccion de observaciones y rejection sampling, orientada a tareas de manipulacion robotica en el conjunto de benchmarks LIBERO. El identificador del run (`objrelL48_s1234r`) sugiere una variante centrada en relaciones entre objetos y una configuracion de 48 capas.

El modelo se exporta en formato safetensors con un total de 27.356.728.560 parametros (aproximadamente 27,36 mil millones) y un repositorio de 54,7 GB, lo que corresponde a pesos en precision de 16 bits. El tag `qwen3_5` indica que parte de una arquitectura de la familia Qwen3.5, aunque la model card no detalla el tronco exacto ni los datos de entrenamiento. Solo se distribuyen los pesos, sin estado del optimizador.

La relevancia de este checkpoint es limitada y de caracter estrictamente investigador: es un artefacto intermedio de un experimento concreto, sin descargas ni likes en el momento de la consulta, sin licencia declarada y sin resultados de evaluacion publicados en la informacion disponible. Su interes reside en reproducir o inspeccionar el run `objrelL48_s1234r` dentro del harness PEAR sobre LIBERO-Plus/PRO (ext3500_p3k), no en un despliegue de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (tag `qwen3_5`; politica PEAR LIBERO sobre tronco tipo transformer) |
| Parametros totales | 27.356.728.560 (aprox. 27,36 B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos safetensors; sin GGUF ni cuantizaciones publicadas) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (solo pesos, sin estado del optimizador) |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo es un checkpoint de investigacion (exportacion a Hugging Face) del run `objrelL48_s1234r`, en la epoca 2. Se describe como una politica PEAR LIBERO afinada con perdidas de prediccion de observaciones (observation-prediction losses) y rejection sampling. El nombre del run sugiere una variante `objrel` (relaciones entre objetos) con 48 capas (`L48`) y un sufijo de configuracion `SplusF`, aunque la model card no desglosa el significado de estos identificadores.

El tag `qwen3_5` apunta a que el tronco pertenece a la familia Qwen3.5, pero no se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas como RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales mas alla de las perdidas de prediccion de observaciones y el rejection sampling mencionados. El checkpoint corresponde a la epoca 2 y se distribuye unicamente con los pesos, sin estado del optimizador, lo que impide reanudar el entrenamiento de forma directa.

## Capacidades

- Politica de manipulacion robotica para tareas del benchmark LIBERO, evaluable con el harness PEAR en LIBERO-Plus/PRO (configuracion ext3500_p3k).
- Afinado con perdidas de prediccion de observaciones, orientado a anticipar el estado visual del entorno.
- Rejection sampling aplicado durante el afinado, segun la model card.
- Evaluacion prevista a bajo esfuerzo de razonamiento ("low reasoning effort") con el harness PEAR.
- Capacidades de generacion de texto, codigo, matematicas, vision general, tool calling o agentes: no disponibles en la informacion proporcionada.
- Soporte multilingue: no disponible.

## Casos de uso

- Reproduccion de experimentos de investigacion en LIBERO: cargar el checkpoint y evaluarlo con el harness PEAR sobre LIBERO-Plus/PRO (ext3500_p3k) para comparar la epoca 2 del run `objrelL48_s1234r` frente a otras epocas o variantes.
- Analisis de la variante `objrel`: inspeccionar como influye el tratamiento de relaciones entre objetos en el rendimiento de la politica sobre tareas de manipulacion.
- Estudio de perdidas de prediccion de observaciones: utilizar el checkpoint como punto de partida para analizar el efecto de estas perdidas en la planificacion de acciones.
- Comparacion de estrategias de rejection sampling: emplear este run como referencia frente a otros sufijos de configuracion (`SplusF`) del mismo proyecto.
- Base para ablation studies: al disponer solo de pesos de la epoca 2, sirve como snapshot intermedio para estudiar la evolucion del entrenamiento.
- Evaluacion de robustez en LIBERO-Plus/PRO: medir el comportamiento de la politica en las variantes extendidas del benchmark (ext3500_p3k) bajo el protocolo PEAR.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de exito en LIBERO, LIBERO-Plus ni LIBERO-PRO, ni comparaciones numericas con otras politicas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 27,36 B parametros en safetensors, una carga en fp16 requeriria del orden de 55 GB de VRAM (coincidente con el tamano del repo de 54,7 GB); en cuantizacion de 8 bits rondaria los 27-30 GB y en 4 bits los 14-16 GB, estimaciones no verificadas por el autor.
- GPU recomendadas: no disponibles. Por tamano, el checkpoint en fp16 no cabe en GPUs de consumo y requeriria aceleradores de datacenter (A100 80 GB, H100 80 GB o similares).
- Cabe en GPU de consumo: no en precision completa; solo con cuantizacion agresiva (no publicada) podria encajar en GPUs de 24 GB.
- Opciones de despliegue: no disponibles. La model card solo menciona evaluacion con el harness PEAR; no se documentan vLLM, llama.cpp, Ollama ni TGI, y no se ofrecen pesos GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye resultados de rendimiento ni referencias a otros checkpoints comparables dentro del proyecto PEAR o de la familia LIBERO.

## Limitaciones y advertencias

- Checkpoint de investigacion intermedio (epoca 2): no es un modelo final ni esta validado para produccion.
- Sin licencia declarada: no se especifican condiciones de uso comercial, por lo que debe tratarse como no apto para uso comercial hasta que el autor publique terminos.
- Solo se distribuyen pesos: no hay estado del optimizador, lo que impide reanudar el entrenamiento tal cual.
- Sin resultados de evaluacion publicados: no hay evidencia en la informacion disponible de su tasa de exito en LIBERO-Plus/PRO.
- Sin datos de idiomas, contexto ni cuantizaciones: no se puede planificar un despliegue de inferencia generica.
- Cero descargas y cero likes en el momento de la consulta: artefacto sin validacion por parte de la comunidad.
- Uso previsto restringido al harness PEAR y al protocolo de evaluacion indicado; extrapolar su comportamiento fuera de LIBERO no esta respaldado.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/yyuanuw/PEAR-LIBERO-objrel-L48-SplusF-s1234r-epoch2
