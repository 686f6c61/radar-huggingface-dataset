# waheeb711/Smart-Accounting-LSTM-Model

## Resumen

Smart-Accounting-LSTM-Model es un clasificador de texto en arabe desarrollado por el usuario waheeb711 (Waheeb Mohammed Mohsen) como parte de un proyecto de sistema contable inteligente. Su funcion es mapear descripciones de transacciones contables a categorias predefinidas (ventas, compras, movimientos de inventario, gastos operativos, devoluciones, etc.). A diferencia de los LLM generativos, se trata de un modelo discriminativo pequeno construido con Keras/TensorFlow.

La arquitectura es una red recurrente clasica: capa de embeddings de 300 dimensiones (compatible con FastText arabe preentrenado), dos capas LSTM (64 y 32 unidades), dropout de 0.2 y una capa densa con activacion softmax sobre el numero de clases contables. El autor informa de una accuracy aproximada del 96,03 % y una loss de 0,108 en el conjunto de prueba, cifras no verificadas de forma independiente.

Su relevancia es acotada: es un artefacto educativo y experimental de nicho (NLP arabe aplicado a contabilidad), con 0 descargas y 0 likes en el momento de la ficha, publicado bajo licencia MIT. Resulta util como referencia para tareas de clasificacion de texto arabe de dominio especifico con modelos ligeros, no como componente de produccion sin validacion propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal recurrente (Embedding 300 dims + LSTM 64 + LSTM 32 + Dropout 0.2 + Dense softmax) |
| Parametros totales | No disponible (no se publica el recuento; el repositorio ocupa 0,0 GB) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible como contexto generativo; el ejemplo de uso emplea `maxlen=100` tokens en `pad_sequences` |
| Tipos de cuantizacion | No disponible (pesos en formato nativo Keras; no se ofrecen variantes cuantizadas) |
| Idiomas soportados | Arabe (`ar`) |
| Licencia | MIT |
| Formato de pesos | Keras (`accounting_model.keras`), mas `tokenizer.pkl` y `label_encoder.pkl` |

## Arquitectura y entrenamiento

El modelo es una red recurrente de dos capas LSTM para clasificacion de secuencias. La entrada pasa por una capa de embeddings de 300 dimensiones, descrita por el autor como compatible con representaciones FastText arabe preentrenadas en el pipeline de entrenamiento original. Sobre ella se apilan una LSTM de 64 unidades con `return_sequences=True`, una segunda LSTM de 32 unidades, un `Dropout(0.2)` y una capa densa final con activacion softmax cuyo numero de neuronas coincide con el numero de categorias contables. No hay mecanismos de atencion, decodificacion especulativa ni atencion lineal.

El entrenamiento se realizo sobre el conjunto `waheeb711/Smart-Accounting-Dataset`, compuesto por descripciones de transacciones contables en arabe ya etiquetadas. No se documentan el numero de tokens, la composicion exacta del dataset, el numero de ejemplos ni si se aplicaron tecnicas de ajuste como RLHF o DPO (no procede en un clasificador de este tipo). El autor reporta una accuracy de aproximadamente 96,03 % y una loss de aproximadamente 0,108 sobre el conjunto de prueba, advirtiendo de que son cifras de la ejecucion original y que deben reevaluarse sobre la misma particion de datos.

## Capacidades

- Clasificacion de texto en arabe en un numero cerrado de categorias contables (ventas, compras, movimientos de inventario, gastos operativos, devoluciones, entre otras).
- Asignacion de una etiqueta unica por entrada (clasificacion multiclase con softmax).
- Devuelve probabilidades por clase, lo que permite aplicar umbrales de confianza.
- Tokenizacion y codificacion de etiquetas mediante artefactos serializados con `pickle` (`tokenizer.pkl`, `label_encoder.pkl`).
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni agentes.
- No dispone de modo de razonamiento ni de capacidades multimodales.

## Casos de uso

- Clasificacion automatica de asientos contables: dado el texto libre de una transaccion en arabe, el modelo asigna la categoria contable correspondiente, lo que permite prellenar el plan de cuentas en un ERP o en una hoja de calculo.
- Conciliacion bancaria asistida: las descripciones de movimientos bancarios se clasifican en gastos, ingresos o devoluciones para agrupar partidas antes de la revision humana.
- Etiquetado masivo de historicos contables: procesar lotes de descripciones almacenadas sin categoria para poblar informes de gasto por area.
- Prototipado academico de NLP arabe: servir de linea base reproducible para comparar clasificadores recurrentes frente a modelos basados en transformers en un dominio concreto.
- Filtrado previo en pipelines de auditoria: marcar transacciones con baja confianza (probabilidad por debajo de un umbral) para revision manual.
- Deteccion de devoluciones y ajustes: separar transacciones de signo contrario a ventas y compras, util en informes de cierre mensual.
- Demo educativa de despliegue Keras: ejemplo minimo de carga de modelo, tokenizador y codificador de etiquetas para ensenar el ciclo completo de inferencia.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| Accuracy | ~96,03 % | Conjunto de prueba (segun el autor) |
| Loss | ~0,108 | Conjunto de prueba (segun el autor) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las cifras anteriores son autorreportadas a partir de la ejecucion de entrenamiento original y no han sido verificadas de forma independiente.

## Requisitos de hardware

- VRAM estimada: no disponible con precision; por el tamano descrito (embeddings 300 dims, LSTM de 64 y 32 unidades) el modelo cabe holgadamente en menos de 1 GB de memoria en CPU.
- GPU recomendadas: no es necesario GPU; funciona en CPU. Cualquier GPU consumer (por ejemplo, GTX 1650, RTX 3060, RTX 4090) ejecutaria la inferencia con latencias muy bajas.
- Compatibilidad con GPU consumer: si, en cualquier GPU con soporte TensorFlow, y tambien en CPU.
- Opciones de despliegue: TensorFlow/Keras en Python; exportacion a TensorFlow SavedModel, TensorFlow Lite o conversion a ONNX para servir con ONNX Runtime. No hay pesos GGUF, por lo que llama.cpp u Ollama no son aplicables directamente.
- Latencia y throughput: no disponibles; por la arquitectura, la inferencia por muestra seria del orden de milisegundos en CPU, pero no hay mediciones publicadas.
- Dependencias: el ejemplo de uso requiere `tensorflow`, `keras`, `numpy` y `pickle` de la biblioteca estandar.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / secuencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Smart-Accounting-LSTM-Model | LSTM + Dense (clasificacion) | No disponible | `maxlen=100` en el ejemplo | MIT | Hugging Face (`waheeb711/Smart-Accounting-LSTM-Model`) |
| Modelos BERT arabes (por ejemplo, AraBERT) | Transformer encoder | No disponible en esta ficha | Hasta 512 tokens tipicamente | No disponible | Repositorios publicos |
| Clasificadores FastText supervisados | Bolsa de n-gramas | No disponible | No aplica | No disponible | Libreria fastText |

No hay datos de benchmarks comparativos en la informacion disponible. La comparacion se limita a categoria y arquitectura: este modelo es un clasificador recurrente especifico de dominio, frente a encoders transformer multiuso o clasificadores lineales de n-gramas.

## Limitaciones y advertencias

- El propio autor lo describe como modelo educativo/experimental y advierte de que no debe usarse como unica base para decisiones contables o financieras reales.
- La accuracy reportada depende de la calidad del texto y de su similitud con la distribucion de los datos de entrenamiento; no hay evaluacion fuera de dominio.
- Requiere aplicar exactamente el mismo preprocesado y normalizacion del arabe que en el entrenamiento; un tokenizador o una limpieza distintos degradaran las predicciones.
- El tokenizador y el codificador de etiquetas se distribuyen como archivos `pickle`, lo que introduce un riesgo de seguridad al deserializarlos; conviene inspeccionarlos o regenerarlos antes de cargarlos.
- El numero de clases y su definicion no se detallan en la model card; es necesario inspeccionar `label_encoder.pkl` para conocer el catalogo.
- No se documentan sesgos conocidos, pero al tratarse de un dataset contable de dominio especifico el modelo reflejara la distribucion de la fuente y fallara ante terminologia o dialectos no representados.
- La licencia MIT permite uso comercial, pero sin garantia alguna ni soporte del autor.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si existe riesgo de clasificacion erronea con confianza alta cuando la entrada es ambigua o esta fuera de distribucion.
- El repositorio no pesa nada en el momento de la consulta (0,0 GB) y no registra descargas ni likes, lo que sugiere baja validacion por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/waheeb711/Smart-Accounting-LSTM-Model
- Dataset asociado mencionado en la model card: `waheeb711/Smart-Accounting-Dataset` (referencia textual; no se incluye URL verificada)
- No se han encontrado en la informacion disponible papers, blogs, repositorios adicionales ni demos.
