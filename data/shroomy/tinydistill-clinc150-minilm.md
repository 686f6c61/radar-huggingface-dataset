# Shroomy/tinydistill-clinc150-minilm

## Resumen

tinydistill-clinc150-minilm es un clasificador de texto compacto obtenido por destilación de conocimiento desde un modelo docente de gran tamano (`google/gemma-4-12B-it`) hacia un encoder pequeno (`sentence-transformers/all-MiniLM-L6-v2`). El resultado se exporta a ONNX para inferencia rapida en CPU. Lo desarrolla el usuario Shroomy y se publica bajo licencia CC-BY-3.0. Su proposito es resolver la clasificacion de intenciones en 151 clases del conjunto de datos CLINC150, tipico de asistentes conversacionales y sistemas de atencion al cliente.

El modelo combina la ligereza de un encoder BERT de tipo MiniLM (aproximadamente 22 millones de parametros en su forma original) con el conocimiento de un LLM mucho mayor, destilado mediante etiquetas suaves sobre 15 250 textos de entrenamiento y un pequeno conjunto de etiquetas doradas (1208 textos). Frente al docente, el estudiante reduce el tamano de 7,5 GB a 23-91 MB y acelera la inferencia hasta 1540 veces en lote de 1, manteniendo una precision del 0,859-0,861 frente al 0,941 del docente.

Es relevante ahora porque demuestra una via practica para desplegar clasificadores de intenciones de alta calidad en entornos sin GPU, con latencia sub-milisegundo en int8 y la posibilidad de usar una cascada estudiante-docente para recuperar precision a coste controlado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT, base all-MiniLM-L6-v2), exportado a ONNX |
| Parametros totales | no disponible (base MiniLM-L6, ~22 M en su forma original) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32 y int8 (ONNX) |
| Idiomas soportados | no disponible |
| Licencia | cc-by-3.0 |
| Formato de pesos | ONNX (fp32 e int8); tambien disponible en PyTorch |
| Clases de salida | 151 (150 intenciones CLINC150 + `oos`) |
| Tamano del repo | 0,8 GB |
| Tamano del modelo | 91 MB (fp32), 23 MB (int8) |
| Dataset de entrenamiento | clinc/clinc_oos (15 250 textos + 1208 etiquetas doradas) |
| Modelo docente | google/gemma-4-12B-it |

## Arquitectura y entrenamiento

La arquitectura del estudiante es un encoder BERT de la familia MiniLM-L6, tomado de `sentence-transformers/all-MiniLM-L6-v2`, con una cabeza de clasificacion sobre 151 etiquetas. El docente es un LLM de 12B de parametros; el estudiante aprende de sus etiquetas suaves (soft labels) sobre los 15 250 textos de entrenamiento de CLINC150, complementadas con entropia cruzada sobre 1208 textos con etiqueta dorada (8 por clase, peso 1,0). El docente genera sus predicciones combinando su salida en contexto (con 16 ejemplos similares por consulta) con una sonda lineal ajustada sobre sus estados ocultos, alcanzando un 98,8% de precision combinada en el subconjunto de validacion.

El proceso de destilacion usa el framework `tinydistill`. Cada estudiante reserva un 5% de sus textos de entrenamiento para validacion y conserva la epoca con menor perdida (hasta 10 epocas, parada temprana tras 3 sin mejora; en la practica se conservaron las 10). Se entrenaron tres semillas y se exporto a ONNX el primer modelo. La innovacion principal no esta en la arquitectura sino en el pipeline: destilacion desde un LLM grande con etiquetas suaves, exportacion a ONNX y cuantizacion int8, mas un esquema de cascada en el que el estudiante responde todo y deriva al docente los textos de baja confianza.

## Capacidades

- Clasificacion de texto en 151 clases de intencion del dominio CLINC150 (consultas bancarias, reservas, clima, recetas, alarmas, viajes, etc.).
- Deteccion de fuera de dominio mediante la clase `oos`.
- Inferencia en CPU con latencia de 0,8 ms (int8, lote 1) y throughput de hasta 1429,8 textos/s.
- Salida de probabilidades por clase, lo que permite umbrales de confianza y cascadas con un modelo mayor.
- No soporta generacion de texto, tool calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multimodales (ni vision ni audio).
- Capacidades multilingues: no disponibles; el dataset CLINC150 es predominantemente en ingles.

## Casos de uso

- Enrutamiento de intenciones en asistentes conversacionales: el modelo clasifica cada turno del usuario en una de las 151 intenciones y permite dirigir la conversacion al flujo adecuado (pago de factura, reserva, cambio de PIN, etc.) con latencia inferior al milisegundo en CPU.
- Clasificacion previa en pipelines de atencion al cliente: se ejecuta como primer filtro sobre tickets o mensajes; los casos de baja confianza se escalan a un LLM mayor mediante la cascada documentada, que con un 30% derivado alcanza 0,938 de precision.
- Deteccion de consultas fuera de dominio: la clase `oos` permite descartar peticiones que no encajan en el catalogo de intenciones y redirigirlas a un agente humano o a un modelo generativo.
- Procesamiento por lotes de registros historicos: con 1429,8 textos/s en int8 y 2 hilos de CPU, es viable etiquetar grandes volumenes de transcripciones o logs sin infraestructura GPU.
- Despliegue en dispositivos de borde o entornos con recursos limitados: 23 MB en int8 permiten integrarlo en servicios contenerizados ligeros, funciones serverless o incluso dispositivos con poca memoria.
- Prototipado rapido de clasificadores de intenciones: sirve como linea base reproducible para comparar con clasificadores propios sobre CLINC150 antes de invertir en modelos mayores.
- Filtro de seguridad o moderacion por categoria: las 151 etiquetas pueden mapearse a categorias operativas para preclasificar consultas sensibles antes de un analisis mas profundo.

## Benchmarks y rendimiento

Resultados sobre 5500 textos de test con etiqueta dorada de CLINC150, segun la model card:

| Modelo | Dispositivo | Precision | Macro-F1 | Top-3 | Acuerdo con docente | Latencia lote 1 (ms) | Latencia lote 32 (ms) | Throughput (textos/s) | Tamano (MB) | Aceleracion lote 1 |
|---|---|---|---|---|---|---|---|---|---|---|
| Docente (16 ejemplos, 4-bit, sonda) | cuda | 0,941 | 0,950 | 0,971 | n/a | 1299,5 | 38430,5 | 0,8 | 7504 | 1,0x |
| Estudiante PyTorch | cpu | 0,860 ± 0,005 | 0,898 ± 0,004 | 0,915 ± 0,002 | 0,870 ± 0,004 | 3,4 | 47,4 | 674,7 | 91 | 384,2x |
| Estudiante ONNX fp32 | cpu | 0,861 | 0,898 | 0,916 | 0,870 | 2,0 | 45,5 | 703,1 | 91 | 639,3x |
| Estudiante ONNX int8 | cpu | 0,859 | 0,896 | 0,917 | 0,868 | 0,8 | 22,4 | 1429,8 | 23 | 1540,1x |

Cascada estudiante-docente (estudiante primero, textos dudosos al docente):

| Porcentaje derivado | Umbral de confianza | Precision | Macro-F1 | Latencia media por texto (ms) |
|---|---|---|---|---|
| 0% | 0,074 | 0,859 | 0,896 | 0,8 |
| 10% | 0,505 | 0,911 | 0,929 | 130,8 |
| 20% | 0,806 | 0,933 | 0,946 | 260,7 |
| 30% | 0,922 | 0,938 | 0,949 | 390,7 |
| 50% | 0,968 | 0,942 | 0,951 | 650,6 |
| 100% | 1,000 | 0,941 | 0,950 | 1300,4 |

## Requisitos de hardware

- Inferencia en CPU sin GPU: el modelo int8 ocupa 23 MB y corre con 2 hilos a 0,8 ms por texto en lote 1.
- VRAM: no requiere GPU; en caso de usarse GPU, el modelo fp32 (91 MB) cabe en cualquier tarjeta con al menos 1 GB de memoria.
- GPU recomendadas: no necesarias; funciona en cualquier CPU moderna. Una RTX 4090 o A100 no aportarian ventaja practica frente a la CPU para este tamano.
- Cabe en GPU de consumo: si, en cualquier GPU consumer, aunque el caso de uso optimo es CPU.
- Opciones de despliegue: ONNX Runtime, el CLI `tinydistill serve`, `pip install tinydistill`, y la integracion con text-embeddings-inference segun los tags del repo; tambien `tinydistill predict` para uso puntual.
- Latencia y throughput: 0,8 ms/texto (int8, lote 1, 2 hilos), 22,4 ms en lote de 32 y 1429,8 textos/s; en fp32, 2,0 ms y 703,1 textos/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision en CLINC150 | Licencia | Formato |
|---|---|---|---|---|---|
| tinydistill-clinc150-minilm (int8) | ~22 M (base MiniLM) | no disponible | 0,859 | cc-by-3.0 | ONNX |
| Docente google/gemma-4-12B-it (4-bit, sonda) | 12 B | no disponible | 0,941 | no disponible | safetensors |
| all-MiniLM-L6-v2 sin destilar | ~22 M | 256 tokens (tipico de MiniLM) | no disponible | Apache-2.0 (habitual) | safetensors, ONNX |

La comparativa con otros clasificadores especificos de CLINC150 no esta disponible en la informacion proporcionada. Frente al docente, el estudiante sacrifica unos 8 puntos de precision a cambio de reducir el tamano en dos ordenes de magnitud y multiplicar la velocidad por mas de 600.

## Limitaciones y advertencias

- Dominio restringido: solo clasifica las 151 intenciones de CLINC150; fuera de ese catalogo solo puede responder `oos`, con la incertidumbre que ello implica.
- Precision limitada: 0,859-0,861, inferior al 0,941 del docente; para aplicaciones criticas conviene usar la cascada o validar con umbrales propios.
- Idioma: no se declaran idiomas soportados; el dataset es mayoritariamente en ingles, por lo que el rendimiento en castellano es incierto.
- Sesgos: no documentados en la model card; al derivar de un LLM docente, puede heredar sesgos presentes en sus etiquetas suaves.
- Riesgo de alucinacion: bajo en el sentido generativo (no genera texto), pero puede asignar una intencion incorrecta con alta confianza en entradas ambiguas.
- Licencia CC-BY-3.0: permite uso comercial con atribucion; conviene revisar las condiciones de la licencia del modelo base y del dataset CLINC150 antes de desplegar en produccion.
- Los umbrales de la cascada se fijaron sobre el conjunto de test; en produccion deben recalibrarse sobre una particion de validacion propia.
- El modelo se entreno con 10 epocas sin parada temprana efectiva, lo que puede indicar cierto sobreajuste segun la propia model card.
- Fecha de creacion posterior a la actual (2026), dato a verificar antes de citarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Shroomy/tinydistill-clinc150-minilm
- Framework tinydistill: https://github.com/Andreas-Hum/tinydistill
- Modelo base: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
- Dataset CLINC150: https://huggingface.co/datasets/clinc/clinc_oos
