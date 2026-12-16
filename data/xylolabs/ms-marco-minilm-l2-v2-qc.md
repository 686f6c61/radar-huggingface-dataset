# Xylolabs/ms-marco-MiniLM-L2-v2-QC

## Resumen

ms-marco-MiniLM-L2-v2-QC es una version cuantizada del cross-encoder de reordenamiento (reranker) `cross-encoder/ms-marco-MiniLM-L2-v2`, publicada por Xylolabs como binarios de contexto QNN para la NPU Hexagon de Qualcomm. El modelo original es un cross-encoder MiniLM de 2 capas entrenado sobre MS MARCO para puntuar pares consulta-documento, y esta variante lo compila en precision W8A16 para ejecutarse en aceleradores Hexagon HTP mediante `onnxruntime-qnn`.

El problema que resuelve es el despliegue de rerankers de recuperacion de informacion en hardware de borde con NPU Qualcomm: en lugar de ejecutar el modelo en CPU o GPU, se ofrecen binarios QNN ya compilados con una latencia medida de 6,78 ms por par (147,58 pares/s) en un QCS6490 DragonWing, con un binario de 7,0 MB y una paridad de MAE de logit de 0,25 respecto al modelo en punto flotante.

Es relevante para desarrolladores que integran pipelines RAG o busqueda semantica en dispositivos con Snapdragon/Hexagon y necesitan reranking de baja latencia sin salir del SoC. La longitud de secuencia compilada es de 256 tokens y el modelo solo soporta ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder MiniLM de 2 capas (transformer) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (seq_len de compilacion) |
| Tipos de cuantizacion | W8A16 (pesos 8 bits, activaciones 16 bits) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Binarios de contexto QNN para Hexagon NPU, cargados via onnxruntime-qnn |

## Arquitectura y entrenamiento

El modelo base es `cross-encoder/ms-marco-MiniLM-L2-v2`, un cross-encoder de 2 capas basado en MiniLM que recibe un par (consulta, pasaje) y devuelve una puntuacion de relevancia. Se entrena sobre el conjunto MS MARCO para la tarea de reordenamiento de resultados de busqueda. Esta variante no reentrena el modelo: parte de la revision `1b5cd67b1520` del checkpoint original y lo cuantiza a W8A16 y compila a binarios de contexto QNN para la NPU Hexagon (HTP v68 en el hardware de referencia).

La innovacion tecnica principal es el empaquetado para ejecucion en NPU: los binarios QNN permiten inferencia en el Hexagon HTP con `onnxruntime-qnn`, con una huella de 7,0 MB y una paridad de logits frente al modelo original de MAE 0,25 en ingles. No se dispone de informacion sobre el proceso de calibracion de la cuantizacion, el dataset usado para calibrar ni el numero de tokens de entrenamiento del modelo base.

## Capacidades

- Reordenamiento de pares consulta-documento (text-ranking): puntua la relevancia de un pasaje para una consulta dada.
- Inferencia en NPU Qualcomm Hexagon mediante `onnxruntime-qnn` (backend QNN).
- Ejecucion de baja latencia en hardware de borde (QCS6490 DragonWing, Hexagon HTP v68, modo `burst`).
- Procesamiento de secuencias de hasta 256 tokens.
- Soporte exclusivo de ingles.
- No soporta generacion de texto, tool calling, agentes, vision ni audio: es un modelo discriminativo de ranking.

## Casos de uso

- Reranking en pipelines RAG en dispositivos de borde: tras una recuperacion inicial con un retriever vectorial o BM25, el modelo reordena los candidatos en la NPU local con 6,78 ms por par, evitando llamadas a la nube y reduciendo la latencia total del pipeline.
- Busqueda semantica en aplicaciones moviles con Snapdragon: integrado via `onnxruntime-qnn`, permite reordenar resultados de busqueda local (notas, documentos, contactos) sin consumir CPU ni GPU del dispositivo.
- Asistentes de voz o texto en tiempo real: con 147,58 pares/s en QCS6490, es viable reordenar decenas de candidatos dentro del presupuesto de latencia de una interaccion conversacional.
- Filtrado de candidatos en sistemas de recomendacion de contenido: puntuar pares usuario-item o consulta-item en el propio dispositivo para personalizacion con privacidad local.
- Sistemas de atencion al cliente embebidos: reranking de respuestas candidatas de una base de conocimiento en kioscos o terminales con SoC Qualcomm, sin conexion a internet.
- Evaluacion offline en hardware de bajo consumo: el binario de 7,0 MB y la ejecucion en NPU permiten desplegar el reranker en equipos con restricciones de memoria y energia, como gateways IoT o dispositivos industriales.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`):

| Componente | Hardware | Precision | Binario | Latencia / velocidad | Paridad |
|---|---|---|---|---|---|
| Reranker (seq=256) | QCS6490 DragonWing | W8A16 | 7,0 MB | 6,78 ms (147,58 pares/s) | MAE de logit en ingles 0,25 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card remite a un archivo `BENCHMARKS.md` para el desglose completo de precisiones, que no esta incluido en la informacion proporcionada.

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta en NPU Hexagon, no en GPU. El binario ocupa 7,0 MB.
- Hardware objetivo: NPU Qualcomm Hexagon HTP v68 (probado en QCS6490 DragonWing). Otros SoC con Hexagon pueden requerir recompilacion de los binarios QNN.
- GPU recomendadas: no aplica para esta variante; para el modelo base en GPU se usaria el checkpoint original `cross-encoder/ms-marco-MiniLM-L2-v2`.
- GPU de consumo: no aplica; el despliegue previsto es en NPU integrada.
- Opciones de despliegue: `onnxruntime` + `onnxruntime-qnn` con `numpy`, `tokenizers` y `huggingface-hub`. El script de ejemplo incluido es `run_bge_m3_qc.py` con flags `--bench --iters 30`.
- Latencia y throughput: 6,78 ms por par y 147,58 pares/s en QCS6490 DragonWing en modo `burst`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ms-marco-MiniLM-L2-v2-QC (este) | no disponible (MiniLM L2) | 256 tokens | NPU Hexagon (QNN) | Apache-2.0 | Hugging Face, 0 descargas |
| cross-encoder/ms-marco-MiniLM-L2-v2 (base) | no disponible (MiniLM L2) | 512 tokens (tipico en MiniLM) | CPU/GPU | Apache-2.0 | Hugging Face, modelo ampliamente usado |
| Otros rerankers MiniLM (p. ej. ms-marco-MiniLM-L6-v2) | no disponible | 512 tokens (tipico) | CPU/GPU | Apache-2.0 | Hugging Face |

La comparativa se limita a variantes del mismo family MiniLM; no se dispone de datos de rendimiento del modelo base ni de alternativas en la informacion proporcionada, por lo que no se pueden comparar metricas de calidad mas alla de la paridad de MAE 0,25 frente al original.

## Limitaciones y advertencias

- Solo soporta ingles; no es adecuado para consultas o documentos en castellano u otros idiomas.
- Longitud de contexto limitada a 256 tokens: los pasajes mas largos se truncan, lo que puede degradar la calidad del ranking.
- La cuantizacion W8A16 introduce una desviacion de MAE 0,25 en los logits respecto al modelo original; puede afectar al orden relativo en casos con puntuaciones muy proximas.
- Los binarios QNN estan compilados para Hexagon HTP v68 (QCS6490 DragonWing); su ejecucion en otros SoC Qualcomm puede no funcionar sin recompilacion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamano reportado es 0.0 GB, lo que sugiere que los artefactos pueden no estar subidos o que la metadata es incompleta; conviene verificar la disponibilidad de los binarios antes de integrarlo.
- Proyecto comunitario independiente, no afiliado ni patrocinado por Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon pertenecen a Qualcomm Incorporated.
- Licencia Apache-2.0 heredada del modelo base; permite uso comercial, pero debe conservarse el aviso NOTICE.
- No es un modelo generativo: no puede usarse para chat, generacion de codigo ni tareas de razonamiento; solo para puntuar pares.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/ms-marco-MiniLM-L2-v2-QC
- Modelo base: https://huggingface.co/cross-encoder/ms-marco-MiniLM-L2-v2
- Revision del modelo base referenciada: https://huggingface.co/cross-encoder/ms-marco-MiniLM-L2-v2/tree/1b5cd67b1520
- Repositorio de assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Archivo de benchmarks citado (no incluido en la informacion): BENCHMARKS.md dentro del repositorio del modelo
- Archivo de licencia citado: NOTICE dentro del repositorio del modelo
