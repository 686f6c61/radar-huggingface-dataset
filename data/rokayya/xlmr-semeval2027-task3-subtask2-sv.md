# Rokayya/xlmr-semeval2027-task3-subtask2-sv

## Resumen

El modelo `Rokayya/xlmr-semeval2027-task3-subtask2-sv` es un clasificador binario de frases obtenido mediante el ajuste fino de `xlm-roberta-base` sobre los datos suecos de la tarea SemEval-2027 Task 3, Subtask 2 (deteccion de cambio lexico-semantico guiada por hipotesis). Dado un uso concreto de una palabra objetivo marcada en la frase, el modelo predice si ese uso expresa el sentido hipotetizado (etiqueta 1) o no (etiqueta 0). Lo desarrolla el equipo Squid de la Universidad de Alejandria y se publica con licencia MIT.

Se trata de un transformer encoder de tipo XLM-RoBERTa con 278.046.722 parametros (aproximadamente 278 M), sin componente generativo, orientado exclusivamente a clasificacion de texto. El contexto de entrada queda limitado a 256 tokens y la frase se recorta a 300 caracteres a cada lado del termino objetivo, que se delimita con los tokens especiales `<TGT>` y `</TGT>`.

Su relevancia es acotada y de caracter investigador: es un checkpoint de un sistema de competicion (SemEval-2027) centrado en sueco y en solo 10 palabras objetivo, con un macro F1 de 0,7290 en validacion. Resulta util como referencia reproducible para experimentos de deteccion de cambio de sentido, pero no como modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (transformer encoder) con cabeza de clasificacion de secuencias |
| Parametros totales | 278.046.722 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (entrada recortada a 300 caracteres por lado del objetivo) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada por el autor) |
| Idiomas soportados | sueco (sv) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `xlm-roberta-base`, un transformer encoder multilingue, al que se anade una cabeza de clasificacion binaria (`AutoModelForSequenceClassification`). La innovacion no esta en la arquitectura, sino en el formato de entrada `F1_sent_marked`: la frase se presenta con el termino objetivo envuelto en los tokens especiales `<TGT>` y `</TGT>`, lo que senala explicitamente al encoder el span cuya desambiguacion se evalua.

El ajuste fino se realizo sobre los datos de entrenamiento y desarrollo de SemEval-2027 Task 3 para sueco, que comprenden 1.983 usos de 10 palabras objetivo. Se aplico un split estratificado 80/20 con semilla 42 para entrenamiento y validacion. Los hiperparametros fueron: learning rate 3e-05, batch size 16, 5 epocas, optimizador AdamW con weight decay 0,01, warm-up lineal del 10 %, precision fp16 y semilla de entrenamiento 42. La seleccion de formato e hiperparametros se hizo sobre el split de validacion mediante una busqueda por etapas descrita en el articulo. No se documenta el uso de RLHF ni DPO, algo esperable en un clasificador de este tipo.

## Capacidades

- Clasificacion binaria de usos de palabras: predice si un uso expresa el sentido hipotetizado (1) o no (0).
- Deteccion de cambio lexico-semantico guiada por hipotesis sobre palabras objetivo marcadas.
- Procesamiento de frases en sueco con contexto local de hasta 256 tokens.
- Manejo de tokens especiales propios (`<TGT>`, `</TGT>`) para delimitar el termino objetivo.
- Salida de probabilidad calibrada mediante softmax sobre los logits de la clase positiva.
- No soporta generacion de texto, tool calling, agentes, vision, audio ni modo de razonamiento explicito.
- Capacidad multilingue limitada en la practica al sueco, pese a partir de un modelo multilingue.

## Casos de uso

- Investigacion en cambio lexico-semantico: el modelo sirve como linea base reproducible para experimentos de deteccion de sentido en sueco, con formato de entrada e hiperparametros documentados.
- Evaluacion comparativa de sistemas SemEval: util para contrastar pipelines de clasificacion en la Subtask 2 sobre el mismo conjunto de 10 palabras.
- Anotacion asistida de corpus: dado un uso marcado, el clasificador puede priorizar candidatos para revision humana en tareas de etiquetado de sentidos.
- Analisis diacronico de corpus suecos: aplicado a usos extraidos de textos de distintas epocas para senalar posibles cambios de sentido respecto a una hipotesis dada.
- Docencia y reproduccion de experimentos: el codigo, cuaderno y articulo enlazados permiten replicar el ajuste fino con recursos modestos.
- Filtrado previo en pipelines de NLP: como etapa de bajo coste que descarta usos claramente no compatibles con un sentido hipotetizado antes de un analisis mas costoso.

## Benchmarks y rendimiento

| Split | Metrica | Valor |
|---|---|---|
| Validacion (20 % aleatorio, este checkpoint) | Macro F1 por palabra, promediado | 0,7290 |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) ni comparaciones con otros sistemas. El autor advierte que la puntuacion de validacion es optimista porque las palabras de validacion tambien aparecen en entrenamiento y los hiperparametros se ajustaron sobre ese mismo split; en validacion cruzada agrupada por palabra el rendimiento cae de forma acusada.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: en torno a 0,6 GB de pesos (278 M parametros), mas overhead de activaciones; cabe holgadamente en cualquier GPU consumer.
- VRAM estimada en fp32: aproximadamente 1,1 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; RTX 3060, RTX 4090, A100 o H100 son mas que suficientes.
- Cabe en GPU consumer y en CPU; la inferencia en CPU es viable para volumenes moderados.
- Opciones de despliegue: `transformers` (referencia del autor), ONNX Runtime, TorchScript, Hugging Face TGI y vLLM para clasificacion; tambien es posible exportar a GGUF para llama.cpp, aunque no esta documentado por el autor.
- Latencia y throughput: no disponibles en la informacion proporcionada; por tamano y arquitectura se espera un throughput alto en lote sobre GPU moderna.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rokayya/xlmr-semeval2027-task3-subtask2-sv | 278 M | 256 tokens | Clasificacion binaria de sentido (sueco) | MIT | Hugging Face |
| xlm-roberta-base (Conneau et al., 2020) | 278 M | 512 tokens | Encoder multilingue de proposito general | MIT | Hugging Face |
| Modelos BERT multilingues ajustados para clasificacion | ~110-180 M | 512 tokens | Clasificacion de texto | variable | Hugging Face |

La comparacion con otros sistemas de la Subtask 2 de SemEval-2027 no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Las puntuaciones de validacion son optimistas: las palabras de validacion aparecen en entrenamiento y los hiperparametros se ajustaron sobre el mismo split.
- El rendimiento sobre palabras no vistas cae drasticamente en validacion cruzada agrupada por palabra, segun advierte el autor.
- Cobertura lexica muy reducida: solo 10 palabras objetivo y datos exclusivamente en sueco.
- Modelo orientado a investigacion; no se documenta su robustez en dominios o registros distintos del corpus de entrenamiento.
- Riesgo de sesgo y de alucinacion de sentido en usos ambiguos o en frases con el termino objetivo mal delimitado.
- Contexto limitado a 256 tokens y recorte a 300 caracteres por lado, lo que puede eliminar informacion relevante en frases largas.
- La licencia MIT permite uso comercial, pero el modelo no esta pensado ni validado para produccion.
- No se documentan idiomas distintos del sueco ni evaluaciones fuera del dominio de la tarea.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rokayya/xlmr-semeval2027-task3-subtask2-sv
- Codigo, cuaderno y articulo: https://github.com/rokayyaaly/NLP_semeval3
- Modelo base (Conneau et al., 2020): https://huggingface.co/xlm-roberta-base
