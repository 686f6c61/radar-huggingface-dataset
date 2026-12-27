# WaveCut/Looped-DeepSeek-V4.1-Flash-Adapter-NInfer-all

## Resumen

Looped-DeepSeek-V4.1-Flash-Adapter-NInfer-all es un adaptador de tipo overlay publicado por WaveCut para el motor de inferencia NInfer-all. Se aplica sobre el modelo base deepseek-ai/DeepSeek-V4.1-Flash-1017, un transformer de mezcla de expertos (MoE) de DeepSeek, y convierte sus bloques 24 a 35 en un nucleo recurrente que se ejecuta dos veces por token, reinyectando el estado de salida de la primera pasada en la segunda.

El adaptador procede del checkpoint v41-000060 de Jason Titus (sliderforthewin) y contiene 31,5 millones de parametros en FP32, 428 tensores y 126 MB de archivo. No incluye pesos base ni tokenizador: es un conjunto de actualizaciones de rango 16 sobre las proyecciones de atencion (query, key/value y output) y sobre el experto compartido, ademas de una entrada sobre cada uno de los cuatro flujos de hiperconexion. Su relevancia radica en que permite aumentar la profundidad efectiva del modelo sin cargar una variante nueva completa, con control directo del numero de pasadas mediante las opciones --loop-passes y --loop-cd-omega.

La licencia es MIT y el unico motor compatible es NInfer-all 2026-12-17.1 o posterior (binarios para Linux y Windows, o imagen Docker ghcr.io/iamwavecut/ninfer-all:cuda13.4).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador de profundidad recurrente (looped transformer) sobre modelo base MoE transformer; nucleo recursivo en bloques 24-35 |
| Parametros totales | 31,5 M en el adaptador (FP32); parametros del modelo base: no disponible |
| Parametros activos | no disponible (el modelo base es MoE; su configuracion de expertos no se detalla en la ficha) |
| Longitud de contexto | no disponible en la ficha (las pruebas citadas procesan hasta 64 K tokens por problema) |
| Tipos de cuantizacion | El adaptador se distribuye en FP32; los artefactos base compatibles usan GSQ-RCO IQ1_M e IQ2_XXS y tabla Engram en IQ4_NL |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | .ninfer (formato propio de NInfer-all); 126.009.344 bytes, 428 tensores en FP32 |

## Arquitectura y entrenamiento

Sobre el modelo base DeepSeek-V4.1-Flash-1017, el adaptador intercepta los bloques 24 a 35 y los recorre dos veces por token: la segunda pasada vuelve a entrar en el nucleo desde el estado que dejo la primera, mediante una entrada sobre cada uno de los cuatro flujos de hiperconexion del modelo. Ademas, inserta actualizaciones LoRA de rango 16 en las proyecciones query, key/value y output de la atencion y en el experto compartido, tanto en el nucleo (bloques 24-35) como en los bloques 36 y 37. Los bloques 38 y 39 no se modifican y permanecen como en el modelo base. El adaptador no altera ningun experto enrutado, por lo que es compatible con variantes podadas de expertos como la build Coder IQ2_XXS.

El checkpoint v41-000060 es el que su autor recomienda para todos los motores. El repositorio conserva ademas dos overlays de checkpoints descatalogados (r5a-000300 y r5a-000250, formato ninfer-v3) que el autor desaconseja porque, con pesos de baja precision, el razonamiento a veces no termina. Los datos de entrenamiento, el volumen de tokens y el proceso de ajuste (RLHF, DPO u otro) no se detallan en la informacion disponible. Segun la model card del modelo de origen, sobre 53 problemas de LiveCodeBench v6 con pesos de precision completa en vLLM se resolvieron 47 con el modelo base, 46 con dos pasadas y 48 con tres pasadas y LoopCD 0.3.

## Capacidades

- Generacion de texto y razonamiento de varios pasos, con modo de razonamiento prolongado configurable mediante el numero de pasadas del nucleo.
- Generacion de codigo, con la configuracion recomendada de tres pasadas y --loop-cd-omega 0.3 para problemas de programacion complejos.
- Razonamiento con control de profundidad: --loop-passes 1 recupera el comportamiento del modelo base; valores mayores reutilizan el nucleo recurrente.
- Compatibilidad con agentes y borradores de decodificacion especulativa: la configuracion por defecto (dos pasadas, sin LoopCD) se orienta a velocidad, chat, agentes y borradores DSpark.
- Capacidades de vision heredadas del modelo base, ya que los artefactos compatibles incluyen el vision tower.
- Multilingue: no disponible en la informacion proporcionada.
- Tool calling y function calling: no detallado en la ficha; dependen del modelo base y del motor.

## Casos de uso

- Resolucion de problemas de programacion competitiva y de codigo de alta dificultad: con --loop-passes 3 y --loop-cd-omega 0.3, el nucleo recurrente procesa el contexto dos veces por capa, lo que segun las mediciones del modelo de origen eleva los problemas resueltos de 47 a 48 sobre 53 y reduce la longitud media de la respuesta con razonamiento de 18.121 a 14.014 tokens.
- Asistentes de chat y agentes con presupuesto de latencia ajustado: la configuracion por defecto de dos pasadas sin LoopCD es la recomendada por el autor para velocidad, chat, agentes y borradores DSpark.
- Integracion en pipelines de generacion de codigo con modelos cuantizados de baja precision: el adaptador pesa 126 MB y se superpone al artefacto base GSQ-RCO Coder IQ2_XXS, que ya incorpora expertos podados, por lo que permite anadir profundidad recurrente sin rehacer el despliegue de pesos.
- Despliegue en entornos con VRAM limitada: al ocupar 0,12 GiB en FP32 y no incluir pesos base, la sobrecarga sobre el artefacto base IQ1_M es minima, lo que hace viable el ajuste de profundidad en configuraciones ya cuantizadas.
- Aplicaciones con requisitos de vision y generacion de texto: los artefactos base compatibles incluyen el vision tower, de modo que el adaptador puede emplearse en tareas multimodales soportadas por el modelo base.
- Evaluacion comparativa de profundidad recurrente en investigacion: el parametro --loop-passes permite alternar entre modelo base, dos y tres pasadas con los mismos pesos cuantizados para medir el efecto de la recurrencia en calidad y longitud de razonamiento.
- Experimentacion con decodificacion especulativa: la configuracion por defecto menciona explicitamente borradores DSpark, util para desplegar el modelo con aceleracion especulativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks completos en la informacion disponible. La unica medicion recogida en la model card procede de la ficha del modelo de origen (Looped DeepSeek-V4.1-Flash) y corresponde a pesos de precision completa en vLLM:

| Metrica | Base | 2 pasadas | 3 pasadas + LoopCD 0.3 |
|---|---|---|---|
| Problemas resueltos (LiveCodeBench v6, 53 problemas, hasta 64 K tokens) | 47 | 46 | 48 |
| Longitud media de respuesta con razonamiento (tokens) | 18.121 | 14.350 | 14.014 |

La calidad de respuesta sobre artefactos cuantizados de NInfer no fue medida. No se dispone de resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion proporcionada.

## Requisitos de hardware

- VRAM del adaptador: 0,12 GiB en FP32 (126 MB). No incluye pesos base; la VRAM total depende del artefacto base DeepSeek-V4.1-Flash-1017 elegido (GSQ-RCO IQ1_M o IQ2_XXS), cuyo consumo en VRAM no se detalla en la informacion disponible.
- GPU recomendadas: no disponible. La unica referencia de plataforma es la imagen Docker ghcr.io/iamwavecut/ninfer-all:cuda13.4, que indica CUDA 13.4.
- Compatibilidad con GPU de consumo: no disponible; las pruebas citadas por el autor se realizaron en vLLM con pesos de precision completa sobre un numero no especificado de las GPUs alquiladas por el mantenimiento del proyecto.
- Opciones de despliegue: unicamente NInfer-all 2026-12-17.1 o posterior, con binarios para Linux y Windows o la imagen Docker indicada. No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI en esta ficha; el adaptador usa el formato propietario .ninfer.
- Latencia y throughput: no disponibles. La configuracion por defecto (dos pasadas, sin LoopCD) es la recomendada para velocidad, y las mediciones de longitud de respuesta de LiveCodeBench sugieren un ahorro de tokens de razonamiento, pero no se aportan cifras de latencia ni de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|---|
| Looped-DeepSeek-V4.1-Flash-Adapter-NInfer-all (este) | Adaptador de profundidad recurrente sobre DeepSeek-V4.1-Flash-1017 | 31,5 M (adaptador) | no disponible (hasta 64 K en pruebas) | MIT | NInfer-all unicamente | LiveCodeBench v6: 46/53 con 2 pasadas, 48/53 con 3 pasadas y LoopCD 0.3 |
| Looped-DeepSeek-V4.1-Flash-1214-Adapter-NInfer-all | Adaptador recurrente para DeepSeek-V4.1-Flash-1214 | no disponible en la informacion | no disponible | no disponible en la informacion | NInfer-all | no disponible |
| deepseek-ai/DeepSeek-V4.1-Flash-1017 (modelo base) | MoE transformer | no disponible | no disponible | no disponible en la informacion | Hugging Face | LiveCodeBench v6: 47/53, longitud media 18.121 tokens |
| Looped DeepSeek-V4.1-Flash (origen del adaptador, sliderforthewin) | Checkpoint v41-000060 | no disponible | no disponible | no disponible en la informacion | Hugging Face | Mediciones realizadas con pesos completos en vLLM |

No se dispone de datos suficientes para comparar con otros adaptadores recurrentes o MoE de terceros.

## Limitaciones y advertencias

- Dependencia estricta del motor: el archivo .ninfer solo funciona en NInfer-all 2026-12-17.1 o posterior. No se puede cargar en vLLM, llama.cpp, Ollama ni TGI.
- Compatibilidad de version del modelo base: este adaptador es para DeepSeek-V4.1-Flash-1017. Para DeepSeek-V4.1-Flash-1214 hay que usar el adaptador especifico de la variante 1214.
- Calidad no medida en cuantizacion: las cifras de LiveCodeBench provienen de pesos de precision completa en vLLM; la calidad sobre artefactos cuantizados de NInfer no se ha evaluado.
- Checkpoints descatalogados: los overlays r5a-000300 y r5a-000250 se conservan por compatibilidad de comandos antiguos, pero el autor los desaconseja porque con pesos de baja precision el razonamiento puede no terminar. Si hay varios overlays en el repositorio, hay que especificar el nombre del archivo en --loop-adapter.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion disponible; al heredar el comportamiento del modelo base, los sesgos y el riesgo de alucinacion dependen de este.
- Idiomas: no se indica la lista de idiomas soportados ni si el adaptador altera el rendimiento multilingue del modelo base.
- Formato Engram: los artefactos base solo leen filas IQ4_NL en la tabla Engram; usar otro formato de fila no funciona.
- Licencia MIT para el adaptador, pero las condiciones del modelo base y de los artefactos cuantizados de terceros (ISTA-DASLab) no se detallan y deben revisarse por separado antes de un uso comercial.
- Requiere descargar y alojar el artefacto base completo ademas del adaptador; no es un modelo autonomo.
- El mantenimiento del motor depende de un proyecto que busca patrocinio de forma explicita, lo que supone un riesgo para la continuidad a largo plazo de las actualizaciones y de la infraestructura de pruebas.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/WaveCut/Looped-DeepSeek-V4.1-Flash-Adapter-NInfer-all
- Adaptador para DeepSeek-V4.1-Flash-1214: https://huggingface.co/WaveCut/Looped-DeepSeek-V4.1-Flash-1214-Adapter-NInfer-all
- Modelo de origen del checkpoint v41-000060: https://huggingface.co/sliderforthewin/Looped-DeepSeek-V4.1-Flash
- Documentacion tecnica de Looped DeepSeek-V4.1 (matematicas, opciones y mediciones): https://iamwavecut.github.io/ninfer-all/docs/looped-deepseek.html
- Motor NInfer-all en GitHub: https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Imagen Docker: ghcr.io/iamwavecut/ninfer-all:cuda13.4
- Artefacto base GSQ-RCO IQ1_M: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1017-GSQ-RCO-IQ1_M-NInfer-all
- Artefacto base GSQ-RCO Coder IQ2_XXS: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1017-GSQ-RCO-Coder-IQ2_XXS-NInfer-all
- Tabla Engram IQ4_NL: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-Engram-IQ4_NL-NInfer-all
- Contacto para patrocinio: https://selit.ski/#contact
- Modelo base en Hugging Face: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
