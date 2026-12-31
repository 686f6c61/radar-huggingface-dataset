# ubaidii123/rats-qwen3-1.7b

## Resumen

RATS-Qwen3-1.7B es un ajuste fino del modelo Qwen/Qwen3-1.7B desarrollado por el usuario ubaidii123 para la deteccion de anomalias en series temporales de sensores de servidores y maquinas. El modelo recibe entre 32 y 64 lecturas de un unico sensor y responde en JSON con una clasificacion (normal o anomalia), el tipo de anomalia y una explicacion textual. Se entrenó con QLoRA sobre el conjunto de datos RATs40K, derivado del articulo Time-RA.

El modelo resuelve un problema concreto de monitorizacion industrial: convertir una secuencia numerica de un sensor en una etiqueta binaria acompanada de una justificacion en lenguaje natural, algo que un clasificador clasico como XGBoost no ofrece. Es relevante como demostracion de que un modelo de lenguaje de 1.700 millones de parametros puede realizar tareas de clasificacion de series temporales con salida estructurada y explicativa, aunque con menor precision que un modelo tabular especializado.

Con 1,7 mil millones de parametros, licencia Apache 2.0 y un repositorio de 3,5 GB en formato safetensors, el modelo esta pensado para prototipado y experimentacion, no para decisiones de seguridad en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3-1.7B) |
| Parametros totales | 1,7 mil millones (modelo base Qwen3-1.7B) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | QLoRA de 4 bits durante el entrenamiento; cuantizaciones de inferencia no disponibles |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B, un transformer de 1.700 millones de parametros, y se ajusta mediante QLoRA en 4 bits con rango 16, alpha 32, aplicado a todas las capas lineales, durante una unica ronda, con tasa de aprendizaje 0,0002 y 16 ejemplos por paso. El entrenamiento se realizo en un portatil con 6 GB de memoria grafica. El repositorio incluye un script `predict.py` que calcula las mismas caracteristicas (facts) que se usaron durante el entrenamiento, por lo que es imprescindible para reproducir la inferencia.

Los datos proceden de RATs40K, un conjunto del articulo Time-RA (arXiv:2507.15066), restringido a servidores y maquinas: 9.069 ejemplos en total, con 1.479 senales normales y 7.597 anomalas seleccionadas, y 7 senales demasiado largas descartadas. Las etiquetas y los textos explicativos del conjunto RATs40K fueron generados por IA, de modo que el modelo hereda sus errores. El artículo Time-RA es la referencia directa de la metodologia de datos y tareas.

## Capacidades

- Clasificacion binaria de series temporales de sensores: normal frente a anomalia, a partir de 32 a 64 lecturas de un unico sensor.
- Identificacion del tipo de anomalia entre varias categorias definidas por el conjunto RATs40K.
- Generacion de una explicacion textual en lenguaje natural sobre el motivo de la clasificacion.
- Salida estructurada en formato JSON con los campos de decision y justificacion.
- Generacion de texto conversacional (etiqueta de pipeline text-generation).
- Entrada de datos numericos: el script auxiliar convierte la serie en caracteristicas que el modelo consume como texto.
- Soporte de tool calling, agentes, vision, audio o modo de razonamiento extendido: no disponible en la informacion proporcionada.

## Casos de uso

- Monitorizacion de sensores de servidores: pasar al modelo bloques de 32 a 64 lecturas de temperatura, uso de CPU o consumo energetico y obtener una etiqueta de anomalia junto con una explicacion legible para el operador de guardia.
- Analisis post-mortem de incidentes: alimentar el modelo con la serie historica previa a una caida y obtener una hipotesis textual del tipo de anomalia para anadir al informe del incidente.
- Triaje preliminar en pipelines de observabilidad: usar el modelo como primera capa que filtra las series candidatas a revision humana, dado que su tasa de acierto de anomalias ronda el 0,80.
- Generacion de anotaciones para etiquetado asistido: la salida JSON sirve como borrador de etiqueta y explicacion que un analista puede revisar y corregir.
- Experimentacion academica en series temporales: base para comparar enfoques de LLM frente a modelos tabulares (XGBoost) en tareas de deteccion de anomalias con explicabilidad.
- Educacion y prototipado: coste bajo de ejecucion (aproximadamente 0,2 segundos por etiqueta de decision en el modelo de 1,7B segun el autor) permite probar en un portatil con 6 GB de VRAM.
- Sistemas de alerta con explicacion para dashboards: integrar la salida JSON del modelo en una interfaz que muestre no solo la alerta sino tambien el motivo textual.

## Benchmarks y rendimiento

Resultados reportados por el autor. La validacion (mitad B) usa 800 senales, de las cuales 600 tienen tipo y texto; los limites de decision se fijaron en la mitad A.

| Metrica (validacion, mitad B) | XGBoost | Qwen3-1.7B | Qwen3-0.6B |
|---|---:|---:|---:|
| Precision equilibrada (balanced accuracy) | 0,945 | 0,838 | 0,852 |
| Anomalias detectadas (recall) | 0,976 | 0,808 | 0,790 |
| Falsas alarmas | 0,086 | 0,133 | 0,086 |
| Balanced accuracy con umbral 0,5 | 0,956 | 0,714 | 0,731 |
| Tipo correcto | 0,565 | 0,441 | 0,461 |
| Tipo, macro F1 | 0,390 | 0,228 | 0,253 |
| Respuestas validas | no disponible | 0,998 | 0,993 |
| Textos solo con numeros reales | no disponible | 0,968 | 0,895 |
| Segundos por etiqueta | 0,003 | 0,204 | 0,092 |
| Segundos por texto | no disponible | 1,835 | 4,563 |

Resultados en el conjunto de test bloqueado (879 senales, abierto una sola vez):

| Metrica (test bloqueado) | XGBoost | Qwen3-1.7B | Qwen3-0.6B |
|---|---:|---:|---:|
| Balanced accuracy | 0,921 | 0,798 | 0,795 |
| Anomalias detectadas | 0,981 | 0,795 | 0,746 |
| Falsas alarmas | 0,139 | 0,200 | 0,156 |
| Balanced accuracy con umbral 0,5 | 0,931 | 0,666 | 0,685 |
| Tipo correcto | 0,528 | 0,453 | 0,422 |
| Tipo, macro F1 | 0,342 | 0,228 | 0,236 |
| Respuestas validas | no disponible | 1,000 | 0,998 |
| Textos solo con numeros reales | no disponible | 0,985 | 0,933 |
| Segundos por etiqueta | 0,004 | 0,206 | 0,097 |
| Segundos por texto | no disponible | 1,822 | 4,316 |

El autor senala explicitamente que XGBoost obtiene 0,921 de balanced accuracy en test frente a 0,798 del modelo, y recomienda usar el LLM como experimento o cuando se necesite una respuesta en palabras. En el texto del propio conjunto de datos, el 90 % de las explicaciones contienen solo numeros reales.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma directa en la informacion proporcionada; el entrenamiento QLoRA en 4 bits se completo en un portatil con 6 GB de memoria grafica. Para inferencia en precision completa, un modelo de 1,7B en bf16 requiere del orden de 3,4 GB de pesos mas memoria de activaciones y caché KV.
- GPU recomendadas: no disponibles en la informacion. Por tamano, el modelo encaja en GPUs de consumo como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090, pero esta recomendacion es una estimacion basada en el tamano y no un dato del autor.
- Cabe en GPU de consumo: si, con cuantizacion de 4 o 8 bits cabe en tarjetas de 6 a 8 GB; esta afirmacion se apoya en el requisito de 6 GB reportado para el entrenamiento, no en una verificacion de inferencia.
- Opciones de despliegue: el autor proporciona `predict.py` con las funciones `load_model` y `check_signal` como via principal. No se indican adaptadores para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 0,204 s por etiqueta y 1,835 s por texto en validacion; 0,206 s por etiqueta y 1,822 s por texto en test bloqueado, segun el autor. No se especifica el hardware empleado en esas mediciones.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Balanced accuracy (test) | Velocidad | Licencia | Disponible |
|---|---|---:|---:|---|---|---|
| RATS-Qwen3-1.7B | LLM ajustado con QLoRA | 1,7B | 0,798 | 0,206 s/etiqueta | Apache 2.0 | Hugging Face |
| Qwen3-0.6B (version previa del autor) | LLM ajustado, sin facts calculados | 0,6B | 0,795 | 0,097 s/etiqueta | no disponible | Hugging Face |
| XGBoost (linea base del autor) | Modelo tabular de arboles | no aplica | 0,921 | 0,004 s/etiqueta | no disponible | no aplica |
| Qwen/Qwen3-1.7B | LLM base | 1,7B | no evaluado en esta tarea | no disponible | Apache 2.0 | Hugging Face |

La comparativa relevante es la del propio autor: XGBoost supera al LLM en precision y velocidad, mientras que el LLM aporta explicaciones textuales y salida estructurada. El modelo de 0,6B tiene rendimiento comparable al de 1,7B en balanced accuracy global, aunque peor en deteccion de anomalias (0,746 frente a 0,795) y notablemente mas lento por texto (4,316 s frente a 1,822 s).

## Limitaciones y advertencias

- Las etiquetas y los textos del conjunto RATs40K fueron escritos por IA; el modelo ha aprendido tambien sus errores.
- Solo cubre senales de servidores y maquinas, un unico sensor cada vez, con 32 a 64 lecturas por entrada.
- La explicacion textual es una conjetura, no una causa demostrada.
- No debe usarse para decisiones de seguridad.
- El autor indica explicitamente que XGBoost (0,921) supera al modelo (0,798) en las mismas senales; el LLM esta pensado como experimento o para casos en los que se precisa una respuesta en palabras.
- El modelo hereda las limitaciones del Qwen3-1.7B base: sesgos del preentrenamiento y riesgo de alucinacion, agravado aqui porque el modelo debe generar numeros y explicaciones plausibles, no verificar causas reales.
- La identificacion del tipo de anomalia es debil: macro F1 de 0,228 en test bloqueado y 0,441 de acierto de tipo, muy por debajo de la clasificacion binaria.
- El modelo depende de `predict.py`, que calcula las mismas caracteristicas que en el entrenamiento; omitir ese script invalida los resultados.
- La ventana de contexto no esta documentada; la entrada se define en numero de lecturas, no en tokens.
- Licencia Apache 2.0: uso comercial permitido con las obligaciones de atribucion e inclusion de aviso de licencia, aunque el uso recomendado por el autor es experimental.
- El repositorio tiene 0 descargas y 0 me gusta, y se creo el 31 de diciembre de 2026; no hay validacion externa de la comunidad.
- El alcance del recuento de parametros no esta verificado en la informacion proporcionada; no se deben inferir tamanos de pesos ni requisitos de VRAM a partir de ese recuento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ubaidii123/rats-qwen3-1.7b
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Conjunto de datos RATs40K: https://huggingface.co/datasets/Time-RA/RATs40K
- Articulo Time-RA: https://arxiv.org/abs/2507.15066
