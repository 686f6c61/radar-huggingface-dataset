# Xylolabs/Qwen2.5-14B-Instruct-QC

## Resumen

Qwen2.5-14B-Instruct-QC es una distribucion cuantizada del modelo Qwen/Qwen2.5-14B-Instruct preparada por Xylolabs para ejecutarse sobre la NPU Hexagon de Qualcomm mediante binarios de contexto QNN y el ejecutor onnxruntime-qnn. El modelo base es un decodificador transformer de 48 capas y 14.7B parametros con atencion GQA, y esta version conserva su comportamiento de chat instructivo manteniendo los pesos en formato W4A16 con cache KV en UINT8.

Su relevancia radica en que permite desplegar un modelo de 14B en hardware de borde con NPU dedicada (por ejemplo, la plataforma QCS6490 DragonWing) con una huella de memoria muy reducida: los binarios ocupan entre 6.96 GB y 7.66 GB segun el modo de decodificacion autoregresiva, y el proceso consume unos 619 MB de RSS. Esto lo convierte en una opcion practica para escenarios de inferencia local en dispositivos con recursos limitados, donde no es viable cargar el modelo original en FP16/BF16.

La ficha se centra en la version cuantizada publicada por Xylolabs; los datos de arquitectura y capacidades del modelo base se derivan de la relacion declarada con Qwen2.5-14B-Instruct.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con GQA, 48 capas |
| Parametros totales | 14.7B |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1024 tokens (ctx_len configurado en los binarios QNN) |
| Tipos de cuantizacion | W4A16 con cache KV en UINT8 |
| Idiomas soportados | Ingles, chino, coreano (segun metadatos del repo) |
| Licencia | Apache-2.0 |
| Formato de pesos | Binarios de contexto QNN (QNN context binaries) para Hexagon NPU, ejecutados con onnxruntime-qnn; repo de 16.2 GB |

## Arquitectura y entrenamiento

El modelo base Qwen2.5-14B-Instruct es un transformer decoder-only denso de 48 capas y 14.7B parametros que emplea atencion de consultas agrupadas (GQA) para reducir el coste de la cache KV durante la generacion. La version publicada por Xylolabs no reentrena el modelo: toma los pesos del checkpoint `cf98f3b3bbb4` de Qwen y los compila a binarios de contexto QNN para la NPU Hexagon, con cuantizacion W4A16 (pesos en 4 bits, activaciones en 16 bits) y cache KV en UINT8.

La innovacion tecnica principal de esta distribucion es el empaquetado para inferencia en NPU: los binarios se organizan en 6-PD Multi-PD (multiples particiones de decodificacion) y se ejecutan en modo `burst` sobre Hexagon HTP v68. El contexto se limita a 1024 tokens, lo que reduce el coste de memoria de la cache KV y hace viable el despliegue en plataformas de borde. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens vistos ni si el modelo base uso RLHF o DPO, ya que la model card de esta version no los detalla.

## Capacidades

- Generacion de texto en modo instructivo (chat), heredada de Qwen2.5-14B-Instruct.
- Razonamiento, codigo y matematicas propias de un modelo de 14B de la familia Qwen2.5.
- Soporte multilingue limitado a los idiomas declarados en el repo: ingles, chino y coreano.
- Ejecucion en NPU Hexagon de Qualcomm mediante onnxruntime-qnn, con inferencia local en dispositivo.
- Decodificacion autoregresiva en dos modos documentados: AR=1 y AR=64.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible de esta version cuantizada.

## Casos de uso

- Inferencia local en dispositivos de borde: el modelo se ejecuta sobre la NPU Hexagon de plataformas como QCS6490 DragonWing con 6.96-7.66 GB de binarios y 619 MB de RSS, adecuado para asistentes embebidos sin conexion a la nube.
- Asistentes de chat en dispositivos industriales o IoT: con contexto de 1024 tokens y generacion de 1.42 tokens/s en `tg32`, sirve para interacciones cortas de consulta-respuesta en entornos con conectividad limitada.
- Clasificacion y resumen de texto en el borde: el modelo puede procesar prompts de hasta 1024 tokens para tareas de extraccion de informacion o resumen en local, evitando enviar datos sensibles a servidores externos.
- Prototipado de pipelines onnxruntime-qnn: util para desarrolladores que quieran validar flujos de inferencia QNN con un modelo de 14B antes de integrarlo en productos finales.
- Evaluacion de cuantizacion W4A16 en NPU: sirve como referencia para medir el impacto de la cuantizacion de 4 bits en calidad y latencia sobre Hexagon HTP v68.
- Despliegue en entornos con restricciones de memoria: la combinacion de W4A16, cache KV UINT8 y contexto de 1024 tokens permite ejecutar un 14B donde un FP16 no cabria.
- Generacion de texto multilingue (ingles, chino, coreano) en aplicaciones locales de traduccion o atencion al cliente de alcance limitado.

## Benchmarks y rendimiento

Datos medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`):

| Hardware | Precision | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
| --- | --- | ---: | ---: | ---: | --- |
| QCS6490 DragonWing | W4A16 + UINT8 KV | 7.66 GB / 6.96 GB | 33.29 | 1.42 | 619 MB / 51.2 °C |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los unicos datos de rendimiento son los de throughput y memoria anteriores.

## Requisitos de hardware

- VRAM/RAM estimada: los binarios QNN ocupan 7.66 GB (AR=1) o 6.96 GB (AR=64); el proceso consume unos 619 MB de RSS en la plataforma medida.
- GPU/NPU recomendadas: NPU Hexagon HTP v68 (plataforma QCS6490 DragonWing). No se documenta soporte para GPU NVIDIA, AMD ni Apple Silicon en esta version.
- Cabe en hardware de borde con NPU Qualcomm; no esta pensado para GPU consumer.
- Opciones de despliegue: onnxruntime con el proveedor onnxruntime-qnn, mas numpy, tokenizers y huggingface-hub para descargar los pesos. El script de ejemplo es `run_qnn_llm.py`.
- Latencia y throughput: 33.29 tokens/s en prefill de 128 tokens (`pp128`) y 1.42 tokens/s en generacion de 32 tokens (`tg32`) sobre QCS6490 DragonWing en modo `burst`.
- Temperatura medida en la plataforma de prueba: 51.2 °C.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-14B-Instruct-QC | 14.7B | 1024 tokens | Binarios QNN, NPU Hexagon | Apache-2.0 | Hugging Face |
| Qwen/Qwen2.5-14B-Instruct | 14.7B | No disponible en esta ficha | Safetensors, GPU/CPU | Apache-2.0 | Hugging Face |
| Qwen2.5-14B-Instruct en GGUF (cuantizaciones comunitarias) | 14.7B | No disponible en esta ficha | GGUF, CPU/GPU | Apache-2.0 (heredada) | Hugging Face |

La comparativa se limita al modelo base y a distribuciones cuantizadas del mismo; no se dispone de datos de benchmarks de calidad para comparar el rendimiento de la version QNN frente a las alternativas.

## Limitaciones y advertencias

- Contexto limitado a 1024 tokens, muy inferior al contexto nativo del modelo base; no apto para tareas que requieran ventanas largas.
- Throughput de generacion bajo (1.42 tokens/s en `tg32`), lo que restringe su uso a interacciones cortas o tareas por lotes en el borde.
- Solo soporta ingles, chino y coreano segun los metadatos; el resto de idiomas no esta declarado.
- Dependencia de hardware Qualcomm Hexagon; no es portable a GPU o CPU sin reconvertir el modelo.
- La cuantizacion W4A16 puede degradar la calidad respecto al modelo base en tareas de razonamiento o codigo; no se han publicado evaluaciones de calidad.
- Riesgo de alucinacion inherente al modelo base, no mitigado por la cuantizacion.
- Licencia Apache-2.0 heredada del modelo base; se debe consultar el archivo NOTICE para atribuciones.
- Proyecto comunitario independiente, no afiliado ni respaldado por Qualcomm Incorporated; Qualcomm, Dragonwing y Hexagon son marcas registradas de Qualcomm.
- No se documenta soporte de tool calling, agentes ni modo de razonamiento extendido en esta version.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-QC
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
- Checkpoint base referenciado: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct/tree/cf98f3b3bbb457ad9e2bb7baf9a0125b6b88caa8
- Repositorio del proyecto Tensix BFP GPTQ (assets y referencia): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md (referenciado en la model card del repositorio)
- Licencia: LICENSE (en el repositorio)
- Aviso de atribuciones: NOTICE (en el repositorio)
