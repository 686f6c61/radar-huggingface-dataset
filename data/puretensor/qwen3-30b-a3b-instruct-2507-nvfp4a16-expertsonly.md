# puretensor/Qwen3-30B-A3B-Instruct-2507-NVFP4A16-ExpertsOnly

## Resumen

Qwen3-30B-A3B-Instruct-2507-NVFP4A16-ExpertsOnly es una cuantizacion de 4 bits del modelo Qwen3-30B-A3B-Instruct-2507 de Alibaba Qwen, publicada por el usuario puretensor (PureTensor). Se trata de un modelo de mezcla de expertos (MoE) con 30.532 millones de parametros totales y 3.000 millones activos por token, del que solo se han cuantizado las capas de expertos, manteniendo atencion, routers, embeddings y cabecera de salida en BF16. El resultado es un checkpoint de 19,40 GB frente a los 61,08 GB del modelo original en BF16.

La relevancia de esta publicacion es metodologica: el autor documenta con mediciones propias que el 3% de los pesos (las proyecciones de atencion) concentra aproximadamente la mitad de la degradacion que produce la cuantizacion a 4 bits, mientras que el 97% restante (los 18.432 expertos) apenas contribuye. De ahi la decision de dejar la atencion intacta en 16 bits. El checkpoint declara una divergencia KL media de 0,0199 frente a BF16 en WikiText-2 y de 0,0153 en conversaciones, y en MMLU no se diferencia estadisticamente del original (79,90 frente a 80,12, p = 0,12).

Es una publicacion de prueba, no afiliada ni respaldada por los autores del modelo base, pensada para servir con vLLM en hardware Blackwell. La licencia es Apache 2.0, heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_moe), 48 bloques, 128 expertos por bloque, 8 activos por token |
| Parametros totales | 30.532.122.624 (30,53 mil millones) |
| Parametros activos | 3 mil millones (aproximado, segun nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | NVFP4A16: valores de 4 bits E2M1, una escala FP8 E4M3 por grupo de 16, una escala FP32 por tensor; solo expertos cuantizados, resto en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con compressed-tensors (`nvfp4-pack-quantized`), compatible con vLLM |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 48 bloques, 128 expertos por bloque y 8 expertos activos por token. Esta cuantizacion aplica GPTQ con `block_size` 128, `dampening_frac` 0.01 y `actorder` estatico sobre los 18.432 tensores de expertos, que representan el 97% de los pesos de cada bloque. Se mantienen en BF16 las proyecciones de atencion (3% de los pesos), los routers de expertos, los embeddings de tokens, la cabecera de salida, todas las normalizaciones y todas las activaciones.

El proceso de calibracion emplea 512 muestras en formato chat del dataset `mlabonne/open-perfectblend`, de hasta 2.048 tokens cada una. Cada token de calibracion se pasa por todos los expertos, y los tokens que el router no dirigio a un experto cuentan con peso 0,1 en las estadisticas de ese experto, lo que evita sesgar la calibracion hacia las rutas mayoritarias. Las herramientas usadas son llm-compressor 0.15.0, compressed-tensors 0.20.1, transformers 5.21.0 y torch 2.14.1.

La innovacion destacable es el analisis de sensibilidad por componente: el autor mide que redondear solo la atencion a 4 bits produce una KL de 0,0225 en WikiText-2, mientras que redondear solo los expertos produce 0,0205, pese a que la atencion es solo el 3% de los pesos. Ademas, redondear la atencion altera casi el 5% de las elecciones de expertos de los routers aunque los routers no se toquen. De ahi la estrategia de cuantizar unicamente los expertos.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del modelo instruct base.
- Razonamiento y conocimiento general: el checkpoint conserva el rendimiento en MMLU (79,90), ARC-Challenge (59,90), HellaSwag (60,83), Winogrande (73,16) y TruthfulQA mc2 (60,94).
- Razonamiento matematico: GSM8K servido a traves de la API de completions de vLLM con 88,25 puntos.
- Capacidad de mezcla de expertos con enrutamiento por token: 8 expertos activos de 128 por bloque, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamano.
- Compatibilidad con vLLM para servicio en produccion con kernel de FP4 weight-only para los expertos y atencion en BF16.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Servicio de chat conversacional de alto rendimiento en una sola GPU Blackwell: gracias a los 19,40 GB del checkpoint y al kernel FP4 de vLLM, el modelo cabe en una workstation con una GPU de computo 12.0 y ofrece entre 1,27x y 2,08x el throughput de BF16 segun concurrencia (1, 8 y 32 peticiones simultaneas). Es adecuado para despliegues donde el coste por token importa.
- Razonamiento matematico en produccion: con 88,25 en GSM8K servido por la API de completions, el modelo es apto para resolver problemas aritmeticos de varios pasos en pipelines automatizados de correccion o tutoria, manteniendo una fidelidad estadisticamente indistinguible del BF16 original (p = 0,53).
- Evaluacion comparativa de tecnicas de cuantizacion: el checkpoint incluye mediciones pareadas (McNemar exacto) frente a BF16 y frente a la variante totalmente cuantizada, lo que lo convierte en material de referencia para investigadores que estudien el impacto de cuantizar atencion frente a expertos en arquitecturas MoE.
- Despliegue en entornos con memoria limitada: los 19,40 GB permiten cargar el modelo donde el BF16 de 61,08 GB no cabria, con un coste de 1,3 GB adicional respecto a la variante totalmente cuantizada de 18,09 GB a cambio de mayor fidelidad.
- Tareas de conocimiento general y respuesta a preguntas: los resultados en MMLU (79,90) y TruthfulQA (60,94) lo hacen util para asistentes de documentacion tecnica o bases de conocimiento internas donde se prioriza la exactitud sobre la latencia minima.
- Clasificacion y eleccion multiple asistida: los resultados en ARC-Challenge (59,90) y Winogrande (73,16) indican capacidad para tareas de razonamiento sobre opciones multiples, integrable en pipelines de evaluacion automatica.
- Servicio con vLLM en clusteres con GPU Blackwell: el formato compressed-tensors y la compatibilidad con vLLM 0.34.0 permiten integrarlo en infraestructuras de inferencia existentes sin conversion adicional.

## Benchmarks y rendimiento

Resultados medidos por el autor con lm-evaluation-harness 0.4.13, configuracion por defecto, sin plantilla de chat, ejecutados offline en Transformers salvo GSM8K. La prueba pareada es un test exacto de McNemar sobre correccion por pregunta.

| Benchmark | BF16 | Variante totalmente cuantizada | Este checkpoint | p frente a BF16 |
|---|---:|---:|---:|---:|
| MMLU (14.042 preguntas) | 80,12 | 79,66 | 79,90 | 0,12 |
| ARC-Challenge | 60,84 | 60,07 | 59,90 | 0,20 |
| HellaSwag | 61,15 | 60,98 | 60,83 | 0,02 |
| Winogrande | 72,93 | 72,69 | 73,16 | 0,81 |
| TruthfulQA (mc2) | 61,67 | 60,53 | 60,94 | 0,02 |
| GSM8K via vLLM completions (1.319 problemas) | 88,70 | 89,46 | 88,25 | 0,53 |
| KL media frente a BF16, WikiText-2 | 0 | 0,0292 | 0,0199 | - |
| KL media frente a BF16, chat | 0 | 0,0238 | 0,0153 | - |
| Mismos expertos que BF16 | 100% | 95,3% | 96,3% | - |
| Tamano de fichero | 61,08 GB | 18,09 GB | 19,40 GB | - |

Rendimiento en vLLM 0.34.0 sobre una GPU Blackwell (compute capability 12.0), generaciones greedy de 256 tokens:

| Metrica | BF16 | Variante totalmente cuantizada | Este checkpoint |
|---|---:|---:|---:|
| Throughput, un solo stream | 1,00x | 1,42x | 1,27x |
| Throughput, 8 concurrentes | 1,00x | 2,27x | 2,08x |
| Throughput, 32 concurrentes | 1,00x | 1,86x | 1,79x |

Analisis de sensibilidad por componente (redondeo a 4 bits sin calibracion):

| Componente redondeado | Porcentaje de pesos | KL WikiText | KL chat | Mismos expertos que BF16 |
|---|---:|---:|---:|---:|
| Solo atencion | 3% | 0,0225 | 0,0283 | 95,4% |
| Solo expertos | 97% | 0,0205 | 0,0223 | 96,2% |
| Ambos | 100% | 0,0380 | 0,0427 | 94,5% |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 19,40 GB solo para pesos; con cache KV y overhead de vLLM, se recomienda al menos 24 GB para contextos moderados y 40-48 GB para contextos largos y alta concurrencia.
- GPU recomendadas: NVIDIA Blackwell (compute capability 12.0) es el hardware validado por el autor con vLLM 0.34.0. El kernel FP4 weight-only de vLLM requiere soporte de FP4 nativo, por lo que GPU Ampere o Hopper no estan validadas en la informacion proporcionada.
- Cabe en GPU de consumo: si el soporte de FP4 esta disponible en la GPU; en Blackwell de consumo (serie RTX 50) seria viable por tamano, aunque no se documenta en la informacion proporcionada.
- Opciones de despliegue: vLLM es el motor recomendado y el unico validado. La carga directa en Transformers produce salidas incorrectas sin error, segun advierte el autor. No se menciona soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: 1,27x el throughput de BF16 en un solo stream, 2,08x con 8 concurrentes y 1,79x con 32 concurrentes, medido con generaciones greedy de 256 tokens en una GPU Blackwell.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU | GSM8K | Tamano | Licencia | Motor |
|---|---|---|---|---|---|---|---|
| Este checkpoint (NVFP4A16 experts only) | 30,53B totales, 3B activos | no disponible | 79,90 | 88,25 | 19,40 GB | Apache 2.0 | vLLM |
| Qwen3-30B-A3B-Instruct-2507 BF16 (base) | 30,53B totales, 3B activos | no disponible | 80,12 | 88,70 | 61,08 GB | Apache 2.0 | Transformers, vLLM |
| Qwen3-30B-A3B-Instruct-2507-NVFP4A16 (variante totalmente cuantizada, PureTensorAI) | 30,53B totales, 3B activos | no disponible | 79,66 | 89,46 | 18,09 GB | Apache 2.0 | vLLM |

La comparativa se limita a las tres variantes documentadas por el autor. No se dispone de datos de otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Carga incorrecta en Transformers: el autor advierte explicitamente que cargar el checkpoint de la forma habitual en Transformers produce salidas incorrectas sin emitir ningun error. Es obligatorio usar vLLM.
- Publicacion de prueba: el autor la describe como test release, no afiliada ni respaldada por Alibaba Qwen. No debe tratarse como una version oficial del modelo.
- Dependencia de hardware Blackwell: el kernel FP4 weight-only de vLLM requiere compute capability 12.0; en otra hardware el rendimiento y la correccion no estan garantizados.
- Diferencias estadisticamente significativas en HellaSwag (p = 0,02) y TruthfulQA (p = 0,02) frente a BF16, aunque de magnitud pequena (0,32 y 0,73 puntos respectivamente).
- Perdida de fidelidad en el enrutamiento: el modelo elige los mismos expertos que BF16 en el 96,3% de los casos, lo que implica un 3,7% de divergencia en las rutas por token.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado en la informacion proporcionada; el rendimiento en TruthfulQA (60,94) sugiere que persiste el riesgo habitual de los modelos de lenguaje.
- Limitaciones de contexto e idioma: no disponible en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo base Qwen3-30B-A3B-Instruct-2507 antes de desplegar en produccion.
- Calibracion con una sola muestra: el autor indica que una segunda muestra de la receta hermana movio MMLU 0,04 puntos, por lo que el ruido de calibracion es bajo, pero no se han publicado intervalos de confianza sobre el resto de metricas.
- Seis pruebas pareadas sin correccion por comparaciones multiples: el autor interpreta las diferencias frente a la variante totalmente cuantizada como no fiables.

## Enlaces

- Hugging Face: https://huggingface.co/puretensor/Qwen3-30B-A3B-Instruct-2507-NVFP4A16-ExpertsOnly
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B-Instruct-2507
- Variante totalmente cuantizada del mismo autor: https://huggingface.co/PureTensorAI/Qwen3-30B-A3B-Instruct-2507-NVFP4A16
- Dataset de calibracion: https://huggingface.co/datasets/mlabonne/open-perfectblend
- Dataset de evaluacion KL: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Paper referenciado (arxiv:2406.08155): https://arxiv.org/abs/2406.08155
- Paper referenciado (arxiv:2605.23078): https://arxiv.org/abs/2605.23078
- Paper referenciado (arxiv:2606.17118): https://arxiv.org/abs/2606.17118
