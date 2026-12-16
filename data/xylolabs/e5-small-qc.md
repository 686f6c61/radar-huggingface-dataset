# Xylolabs/e5-small-QC

## Resumen

e5-small-QC es un paquete de contextos binarios QNN cuantizados del modelo de embeddings `intfloat/e5-small`, compilados para ejecutarse en la NPU Hexagon de Qualcomm. Lo publica Xylolabs, un proyecto comunitario independiente no afiliado a Qualcomm, y su objetivo es llevar un encoder BERT de 12 capas y 384 dimensiones a aceleradores Hexagon HTP mediante ONNX Runtime con el proveedor QNN.

El modelo original `intfloat/e5-small` es un encoder denso de frases en ingles orientado a recuperacion y busqueda semantica, con pooling medio sobre una secuencia maxima de 256 tokens. Esta version mantiene la arquitectura y los pesos cuantizados en W8A16 (activaciones de 16 bits y pesos de 8 bits), lo que reduce el binario del encoder a 40,9 MB.

Su relevancia radica en que permite ejecutar inferencia de embeddings en hardware movil o de borde con NPU Qualcomm sin depender de GPU, con una latencia medida de 40,78 ms por secuencia de 256 tokens y una paridad coseno de 0,9794 frente al modelo original. Es un ejemplo de despliegue especializado en NPU, no un modelo nuevo entrenado desde cero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT encoder de 12 capas, 384 dimensiones, mean pooling (base: intfloat/e5-small) |
| Parametros totales | No disponible (el modelo base e5-small tiene aproximadamente 33 millones; no se indica en la informacion disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens (seq_len=256) |
| Tipos de cuantizacion | W8A16 (pesos 8 bits, activaciones 16 bits) en contextos binarios QNN |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | Contextos binarios QNN para Hexagon NPU, ejecutados via ONNX Runtime con el proveedor QNN (onnxruntime-qnn) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo `intfloat/e5-small`, un transformer encoder de tipo BERT con 12 capas y dimension de embedding de 384, entrenado para producir representaciones densas de frases mediante pooling medio. La version QC no reentrena el modelo: toma los pesos del checkpoint `intfloat/e5-small` (revision `e272f3049e85`) y los compila a contextos binarios QNN en precision W8A16 para el Hexagon HTP v68 de Qualcomm.

La innovacion tecnica de esta ficha es el proceso de compilacion y cuantizacion orientado a NPU: el binario del encoder ocupa 40,9 MB y se ejecuta en modo `burst` sobre el HTP. No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens ni si hubo fases de RLHF o DPO, ya que la model card no los detalla y corresponden al modelo base.

## Capacidades

- Generacion de embeddings densos de frases y documentos en ingles (feature-extraction).
- Pooling medio sobre secuencias de hasta 256 tokens con salida de 384 dimensiones.
- Recuperacion semantica y busqueda por similitud vectorial.
- Ejecucion acelerada en NPU Qualcomm Hexagon mediante ONNX Runtime y el proveedor QNN.
- No soporta generacion de texto, tool calling, razonamiento multi-paso ni capacidades de vision o audio.
- No dispone de modo de pensamiento ni etiquetas think.
- Soporte multilingue limitado al ingles.

## Casos de uso

- Busqueda semantica en aplicaciones de borde: el modelo genera embeddings de consultas y documentos en ingles directamente en la NPU de un dispositivo Qualcomm, evitando enviar datos a la nube y aprovechando la latencia de 40,78 ms por secuencia.
- Recuperacion aumentada en asistentes locales: se usa como encoder de recuperacion para indexar y consultar bases documentales pequenas en dispositivos moviles o industriales con SoC QCS6490.
- Clasificacion y agrupamiento de textos: los embeddings de 384 dimensiones sirven para agrupar tickets, resenas o incidencias en ingles mediante similitud coseno en pipelines de analitica en el borde.
- Deduplicacion de contenido: comparar embeddings de articulos o registros para detectar duplicados y near-duplicates en sistemas de ingestion de datos.
- Filtrado previo en sistemas de recomendacion: calcular similitud entre perfiles y elementos en ingles para prefiltrar candidatos antes de un ranking mas costoso.
- Deteccion de anomalias semanticas: monitorizar la deriva de embeddings de mensajes entrantes para alertar de contenido fuera de distribucion en entornos de produccion con NPU Qualcomm.
- Prototipado de pipelines RAG en hardware movil: validar la calidad de recuperacion con el modelo cuantizado antes de escalar a un despliegue en servidor.

## Benchmarks y rendimiento

Datos medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`):

| Componente | Hardware | Precision | Binario | Latencia / Velocidad | Paridad |
|---|---|---|---|---|---|
| Encoder (seq=256) | QCS6490 DragonWing | W8A16 | 40,9 MB | 40,78 ms (24,52 emb/s) | cos 0,9794 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que el modelo es un encoder de embeddings y no un modelo generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido tradicional; el modelo se ejecuta en NPU Hexagon, no en GPU. El binario del encoder ocupa 40,9 MB.
- GPU recomendadas: no aplica; el despliegue esta orientado a NPU Qualcomm Hexagon HTP v68 (plataforma QCS6490 DragonWing).
- Cabe en consumer GPU: no es el objetivo del paquete; los contextos binarios QNN estan compilados para Hexagon y no para GPU de consumo.
- Opciones de despliegue: ONNX Runtime con el proveedor QNN (`onnxruntime-qnn`), junto con `numpy`, `tokenizers` y `huggingface-hub` para la descarga y ejecucion mediante el script `run_bge_m3_qc.py`.
- Latencia y throughput estimados: 40,78 ms por secuencia de 256 tokens y 24,52 embeddings por segundo en QCS6490 DragonWing en modo `burst`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision / formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| e5-small-QC (esta ficha) | No disponible (base e5-small, ~33M) | 256 tokens | W8A16, contextos QNN | MIT | Hugging Face, solo NPU Hexagon |
| intfloat/e5-small | ~33M | 512 tokens (modelo base) | FP32/FP16, safetensors | MIT | Hugging Face, CPU/GPU |
| intfloat/e5-base | ~110M | 512 tokens | FP32/FP16, safetensors | MIT | Hugging Face, CPU/GPU |
| bge-small-en-v1.5 | ~33M | 512 tokens | FP32/FP16, safetensors | MIT | Hugging Face, CPU/GPU |

La diferencia clave de e5-small-QC frente al resto es su compilacion especifica para NPU Hexagon y su cuantizacion W8A16, con una ventana de contexto reducida a 256 tokens y una paridad coseno de 0,9794 respecto al modelo base. Los datos de rendimiento de los modelos comparables no se incluyen en la informacion disponible.

## Limitaciones y advertencias

- Solo soporta ingles; no es adecuado para tareas multilingues.
- La ventana de contexto se limita a 256 tokens, menor que los 512 del modelo base, por lo que textos largos deben truncarse o dividirse.
- La cuantizacion W8A16 introduce una perdida de fidelidad (paridad coseno 0,9794), que puede afectar a tareas de recuperacion muy sensibles.
- El paquete esta compilado exclusivamente para NPU Qualcomm Hexagon HTP v68; no funciona en GPU ni en CPU sin recompilacion.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Qualcomm Incorporated; Qualcomm, Dragonwing y Hexagon son marcas de Qualcomm.
- El modelo no genera texto y no debe usarse para tareas generativas, tool calling ni razonamiento multi-paso.
- Riesgo de sesgos y alucinacion heredado del modelo base `intfloat/e5-small`; no se documentan analisis de sesgo en la informacion disponible.
- Licencia MIT del modelo base; se recomienda revisar el archivo NOTICE del repositorio para condiciones adicionales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/e5-small-QC
- Modelo base: https://huggingface.co/intfloat/e5-small/tree/e272f3049e85
- Benchmarks detallados: BENCHMARKS.md (referenciado en el repositorio)
- Aviso legal: NOTICE (referenciado en el repositorio)
- Repositorio del proyecto: https://github.com/XylolabsInc/tensix-bfp-gptq
