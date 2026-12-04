# Shree-007/whisper-turbo-hindi-disfluency

## Resumen

Whisper-turbo-hindi-disfluency es un ajuste fino de openai/whisper-large-v3-turbo desarrollado por el usuario Shree-007 para una tarea muy concreta: la restauracion de disfluencias en hindi. No es un modelo de reconocimiento automatico del habla al uso, sino un clasificador de huecos (gap classifier) que, dada una transcripcion limpia y el audio correspondiente, decide en que posiciones de la frase original habia muletillas o rellenos (fillers) y cuales eran, para reconstruir la transcripcion verbatim.

El modelo se entreno exclusivamente para la competicion de Kaggle *DLP 26T3 NPPE-2: Automatic Disfluency Restoration* y solo vio los 900 clips de entrenamiento de dicha competicion. Su uso previsto es, por tanto, el de un componente dentro de un pipeline de restauracion de disfluencias, no el de un transcriptor generico.

La relevancia es acotada pero clara para quien trabaje en transcripcion verbatim de hindi: ofrece un mecanismo reproducible (puntuacion de verosimilitud por par de frases mas regresion logistica) para decidir la insercion de rellenos, con pesos publicados bajo licencia MIT y un tamano de repositorio de 4,1 GB. No hay datos publicados de benchmarks ni de rendimiento independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3-turbo) con ajuste fino de las 4 ultimas capas del encoder y el decoder |
| Parametros totales | no disponible (hereda la arquitectura de whisper-large-v3-turbo; el autor no publica el recuento) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio propia de Whisper large-v3-turbo; el autor no la especifica) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors sin variantes GGUF/INT8 documentadas) |
| Idiomas soportados | hindi (hi) |
| Licencia | MIT |
| Formato de pesos | safetensors (model.safetensors y fold_weights.safetensors) mas config.json, generation_config.json, tokenizer y processor |

## Arquitectura y entrenamiento

El modelo parte de openai/whisper-large-v3-turbo y se ajusta de forma selectiva: solo las 4 ultimas capas del encoder y el decoder reciben entrenamiento, segun la model card. El entrenamiento se realizo unicamente sobre los 900 clips de entrenamiento de la competicion DLP 26T3 NPPE-2, con validacion cruzada de 5 folds; los pesos de todos los folds se guardan en fold_weights.safetensors con claves fold{k}.<parametro>, mientras que model.safetensors corresponde al fold 0.

La innovacion tecnica no esta en el transformer sino en el procedimiento de inferencia. Para cada hueco entre dos palabras limpias y cada relleno candidato, el modelo compara la verosimilitud de la frase limpia con la de la misma frase con el relleno insertado en ese hueco. Las diferencias de puntuacion, junto con algunas caracteristicas del hueco, alimentan una regresion logistica que estima la probabilidad de cada relleno en cada posicion; el relleno se inserta solo cuando reduce el error esperado de palabras. Para las filas con transcripcion limpia vacia (clips compuestos solo de rellenos), se puntuan todos los patrones de relleno vistos en entrenamiento y se elige el de menor WER esperado. Se incluyen ademas tablas de reparacion para filas de test que perdieron la letra "ha".

## Capacidades

- Puntuacion de verosimilitud de pares de frases (limpia frente a limpia con relleno) para decidir la insercion de muletillas en hindi.
- Clasificacion de huecos mediante regresion logistica a partir de las diferencias de puntuacion y caracteristicas del hueco.
- Reconstruccion de transcripciones verbatim con rellenos a partir de una transcripcion limpia y el audio.
- Manejo de clips compuestos integramente por rellenos mediante seleccion del patron de menor WER esperado.
- Reparacion de filas de test que han perdido la letra "ha" mediante tablas especificas.
- Carga directa con WhisperForConditionalGeneration.from_pretrained.
- No se documentan capacidades de tool calling, agentes, vision, audio adicional ni modo de razonamiento explicito.
- Capacidad multilingue limitada al hindi.

## Casos de uso

- Restauracion de disfluencias en corpus de hindi: dado un audio y su transcripcion limpia, el modelo inserta las muletillas en las posiciones correctas para producir la transcripcion verbatim, lo que resulta util para construir datasets de habla espontanea con anotacion fiel.
- Evaluacion de sistemas de ASR en hindi: permite medir de forma mas realista el error sobre habla espontanea al disponer de una referencia verbatim, en lugar de comparar solo contra texto limpio.
- Investigacion en linguistica de corpus: facilita el estudio de la distribucion y frecuencia de rellenos en hindi a partir de transcripciones restauradas de forma automatica.
- Preprocesado para entrenamiento de modelos de habla: las transcripciones verbatim generadas pueden emplearse para ajustar modelos de ASR que preserven disfluencias en lugar de eliminarlas.
- Reproduccion de la competicion DLP 26T3 NPPE-2: el repositorio incluye inference.ipynb, que carga todos los artefactos y genera el fichero de submission, lo que permite replicar el pipeline completo.
- Prototipado de pipelines de transcripcion verbatim: al ser un componente modular (modelo mas pipeline.json), se puede integrar en un sistema mayor que primero transcriba de forma limpia y despues aplique la restauracion.
- Analisis de calidad de audio en hindi: las diferencias de verosimilitud entre frase limpia y frase con relleno pueden servir como senal auxiliar para detectar segmentos con habla espontanea densa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de WER, MMLU ni metricas comparativas; solo menciona que el objetivo de la competicion es minimizar el error de palabras (WER) sobre las transcripciones verbatim.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 4,1 GB, lo que sugiere que los pesos en precision de entrenamiento requieren al menos ese orden de magnitud de memoria, mas el overhead de activaciones y del pipeline de puntuacion por pares de frases.
- GPU recomendadas: no especificadas por el autor. Por el tamano del modelo base (whisper-large-v3-turbo) es razonable esperar que quepa en GPUs de consumo con suficiente VRAM, pero no hay confirmacion en la informacion proporcionada.
- Cabe en GPU de consumo: no confirmado en la documentacion.
- Opciones de despliegue: carga mediante transformers con WhisperForConditionalGeneration.from_pretrained; el repositorio incluye inference.ipynb como referencia de ejecucion. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El procedimiento de inferencia evalua cada hueco contra cada relleno candidato, por lo que el coste crece con el numero de huecos y de rellenos, pero no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Shree-007/whisper-turbo-hindi-disfluency | no disponible (base whisper-large-v3-turbo) | no disponible | Restauracion de disfluencias en hindi | MIT | Hugging Face |
| openai/whisper-large-v3-turbo | no disponible en la informacion | no disponible | ASR multilingue | MIT (modelo base) | Hugging Face, API OpenAI |
| openai/whisper-large-v3 | no disponible en la informacion | no disponible | ASR multilingue | MIT (modelo base) | Hugging Face |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con alternativas. Los unicos modelos comparables identificables en la informacion son el modelo base y su version anterior, ambos de proposito general y sin capacidad especifica de restauracion de disfluencias.

## Limitaciones y advertencias

- Entrenado exclusivamente con 900 clips de una competicion concreta; la generalizacion a otros dominios, acentos o registros de hindi no esta validada.
- No es un transcriptor autonomo: requiere una transcripcion limpia previa y el audio para funcionar; no genera texto a partir de audio solo.
- El procedimiento de puntuacion por pares de frases y regresion logistica depende de los rellenos candidatos y umbrales fijados en pipeline.json, por lo que rellenos no vistos en entrenamiento no se detectaran.
- Riesgo de alucinacion de rellenos: la decision se basa en diferencias de verosimilitud, que pueden favorecer inserciones espurias en audio ruidoso o con habla solapada.
- Solo soporta hindi; no hay capacidades multilingues documentadas.
- No se han publicado benchmarks ni evaluaciones independientes; el rendimiento real en produccion es desconocido.
- Licencia MIT permite uso comercial, pero el modelo base whisper-large-v3-turbo y los datos de entrenamiento de la competicion pueden tener condiciones adicionales que el autor no detalla.
- Las tablas de reparacion para filas que pierden la letra "ha" son un parche especifico del conjunto de test de la competicion y no una solucion general.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Shree-007/whisper-turbo-hindi-disfluency
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- No se han encontrado en la informacion proporcionada enlaces adicionales a papers, blogs, repositorios o demos.
