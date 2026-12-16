# racore/BTTFV5

## Resumen

BTTFV5 (BACK TO THE F BTTF- Nervous Agi) es un modelo de lenguaje experimental de tipo recurrente desarrollado por Racore Labs (Loaii Abdalslam). Con 9,83 millones de parametros, es un modelo de investigacion que explora si predecir estados ocultos futuros puede mejorar la distribucion de probabilidad del token actual. Su arquitectura se basa en una red LSTM de dos capas con un bloque de refinamiento compartido que se aplica hasta tres veces por token, junto con cabezas de prediccion a distintos horizontes temporales.

El modelo se distribuye en formato SafeTensors con codigo personalizado para Transformers, e incluye un runner nativo en CPU que preserva el decodificador balanceado original. Esta entrenado sobre el corpus Tulu 3 SFT (allenai/tulu-3-sft-mixture) y esta orientado a generacion de texto conversacional de un solo turno en ingles.

Su relevancia es principalmente academica: el propio autor aclara que "AGI" es solo un nombre de proyecto y que el checkpoint no demuestra inteligencia artificial general. El estudio adjunto (18 paginas) analiza si el modelo rechaza peticiones o simplemente falla al recuperar la respuesta, un fenomeno relevante para entender el comportamiento de modelos pequenos con instruction tuning.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LSTM recurrente de 2 capas con bloque de refinamiento compartido y cabezas de prediccion futura |
| Parametros totales | 9.826.338 entrenables (9.834.530 en metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 896 tokens de prefijo agrupado (pooled) y 128 posiciones recurrentes por bloque; ventana total de 1.024 posiciones |
| Tipos de cuantizacion | No disponible (pesos en FP32; no se documentan variantes cuantizadas) |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | SafeTensors (FP32), con codigo Python personalizado para Transformers |

## Arquitectura y entrenamiento

El backbone son dos capas LSTM con tamano oculto de 192. Los tokens se representan con 1.024 caracteristicas proyectadas a 192, usando un tokenizador BPE a nivel de byte con 8.192 entradas. El mecanismo distintivo es un bloque de refinamiento compartido de 64 dimensiones que se aplica entre 1 y 3 veces por token; las cabezas de prediccion estiman ocho coordenadas ocultas en desplazamientos de 1, 2, 4 y 8 tokens hacia delante, y esas predicciones alimentan una proyeccion inversa y una actualizacion compartida. En inferencia el modelo solo recibe tokens precedentes. La inferencia adaptativa termina cuando el cambio cuadratico medio del estado cae por debajo de un umbral calibrado en validacion. La salida usa un softmax adaptativo ordenado por frecuencia.

El entrenamiento partio de un checkpoint previo entrenado con 100 millones de tokens BPE para preentrenamiento de embeddings mediante conteos de tokens adyacentes, seguido de entrenamiento conjunto sobre 100.000 pares de instrucciones. La version 0.5 continuo desde esos pesos con dos epocas de instruction tuning completamente teacher-forced sobre 15.743 pares (8.243 prompts adicionales y 7.500 de replay), con 2.826.978 objetivos de respuesta en ambas epocas. El checkpoint final se selecciono por negative log likelihood en validacion. Los datos provienen de Tulu 3 SFT (revision `b14afda60f1bbebe55d5d2fa1e4df5042f97f8be`), con una mezcla final de 5.906 WildChat, 4.761 No Robots, 4.383 FLAN y 693 OASST1. La etapa final favorece respuestas mayoritariamente ASCII de hasta 256 tokens. Los prompts normalizados exactos se separaron entre splits, aunque pueden quedar duplicados semanticos; el corpus incluye material humano y generado por maquina.

## Capacidades

- Generacion de texto conversacional de un solo turno en ingles, con plantilla de chat que anade el delimitador de respuesta (`<|answer|>`) y marca de fin (`<|end|>`).
- Instruction following basico derivado del ajuste sobre Tulu 3 SFT.
- Refinamiento iterativo configurable: el runner nativo acepta `auto`, 1, 2 o 3 iteraciones por token, con parada adaptativa basada en el cambio de estado.
- Scoring teacher-forced de respuestas: el adaptador devuelve log probabilidades normalizadas como logits, util para evaluar respuestas enmascarando las etiquetas del prompt con -100.
- Prediccion de estados ocultos futuros a 1, 2, 4 y 8 tokens como mecanismo interno de investigacion.
- No dispone de tool calling, function calling, capacidades de agente, vision, audio ni modo de razonamiento explicito (etiquetas think).
- Capacidades multilingues limitadas al ingles.

## Casos de uso

- Investigacion sobre modelos recurrentes: el modelo sirve como banco de pruebas para estudiar si la prediccion de estados ocultos futuros mejora la distribucion del token actual, con codigo de reproduccion offline incluido en el repositorio.
- Estudio de rechazos y fallos de recuperacion: el paper adjunto analiza la brecha entre un ejemplo de entrenamiento correcto y una disculpa generada no relacionada; el checkpoint permite reproducir esos diagnosticos sobre 1.000 ejemplos held-out de No Robots.
- Experimentos educativos de arquitecturas LSTM: con 9,83M de parametros y ejecucion en CPU con un solo hilo, es adecuado para demostrar instruction tuning y decodificacion adaptativa en entornos docentes sin GPU.
- Evaluacion de tecnicas de refinamiento iterativo: la posibilidad de fijar `max_loops = 3` con `adaptive_loops = False` permite comparar refinamiento fijo frente a adaptativo en tareas de generacion corta.
- Generacion de texto corto en ingles en entornos con recursos minimos: respuestas de hasta 256 tokens en CPU, util para prototipos de chatbots de un turno donde no hay GPU disponible.
- Analisis de sesgos de corpus SFT: al estar entrenado sobre una mezcla conocida de WildChat, No Robots, FLAN y OASST1, permite estudiar como esa composicion afecta al estilo de respuesta (predominio ASCII, longitud acotada).
- Reproducibilidad de papers: el repositorio incluye paper en PDF y DOCX, CSV de tasas de rechazo y suite offline (`python reproduce.py offline`), lo que facilita replicar resultados en revision por pares.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor reporta unicamente mediciones con el runner nativo sobre un conjunto held-out de 1.000 ejemplos de No Robots, y tasas de rechazo: 909 de 108.243 prompts distintos del corpus de instrucciones (0,84%) tenian una respuesta que coincidia con un patron de rechazo o incapacidad directa, y en la mezcla final de ajuste la tasa fue del 5,65%. El autor aclara que son coincidencias de redaccion en ingles, no juicios de intencion. Los valores numericos completos de evaluacion no estan disponibles en el extracto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (9,83M de parametros, unos 40 MB de pesos); el repositorio ocupa 0,1 GB.
- GPU recomendadas: no requiere GPU; el ejemplo oficial usa `torch.set_num_threads(1)` en CPU.
- Cabe en cualquier GPU consumer y en CPU convencional; tambien en entornos sin acelerador.
- Opciones de despliegue: Transformers con `trust_remote_code=True` (adaptador incluido) o el runner nativo `generate.py` en CPU. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. El runner nativo imprime el numero de iteraciones por paso y usa temperatura 0,78, top-p 0,91, top-k 64, penalizaciones de frecuencia por tokens recientes, prohibicion de trigramas repetidos y parada dependiente de la longitud. La generacion estandar de Transformers puede producir muestras distintas.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables de la misma categoria (LSTM recurrentes con instruction tuning de ~10M de parametros) en la informacion disponible.

## Limitaciones y advertencias

- El nombre "AGI" es solo un nombre de proyecto; el checkpoint no demuestra inteligencia artificial general, segun el propio autor.
- Ventana de contexto efectiva limitada: 896 tokens de prefijo agrupado y 128 posiciones recurrentes por bloque; la agrupacion de contexto antiguo no preserva el orden exacto en toda la ventana de 1.024 posiciones.
- Solo ingles; no hay soporte multilingue documentado.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido.
- Riesgo de alucinacion y de fallos de recuperacion: el estudio del autor muestra que el modelo puede generar disculpas no relacionadas en lugar de recuperar la respuesta correcta, y que eliminar la direccion marcadora no recupero la respuesta en 50 ensayos.
- Tasa de rechazo del 5,65% en la mezcla final de ajuste, medida por coincidencia de redaccion en ingles, no por intencion.
- Requiere `trust_remote_code=True`: el autor recomienda inspeccionar el codigo antes de habilitarlo y fijar un commit revisado al cargar desde el Hub.
- La generacion con Transformers estandar difiere del runner nativo; para reproducir resultados hay que usar el runner nativo o fijar la configuracion de refinamiento.
- Pueden existir duplicados semanticos en los splits de entrenamiento, aunque los prompts normalizados exactos se separaron.
- El corpus incluye material humano y generado por maquina, con los sesgos que ello implica.
- Modelo experimental con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/racore/BTTFV5
- Dataset Tulu 3 SFT: https://huggingface.co/datasets/allenai/tulu-3-sft-mixture
- Paper (PDF, en el repositorio): docs/BTTFV5-Refusal-Study.pdf
- Paper editable (DOCX): docs/BTTFV5-Refusal-Study.docx
- Experimentos: experiments/README.md
- Resultados: results/README.md
- CSV de tasas de rechazo: results/BTTFV5-Refusal-Rates.csv
