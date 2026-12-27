# Xylolabs/Llama-3.2-3B-Instruct-NVFP4

## Resumen

Llama-3.2-3B-Instruct-NVFP4 es una version cuantizada en formato NVFP4 (4 bits) del modelo instructivo meta-llama/Llama-3.2-3B-Instruct, publicada por Xylolabs. El modelo base lo desarrollo Meta dentro de la coleccion Llama 3.2, una familia de modelos de texto multilingues de 1B y 3B parametros orientada a dialogos, recuperacion agentica y tareas de resumen. La cuantizacion convierte los pesos de las 196 capas de atencion y MLP a 4 bits, manteniendo los embeddings (que tambien actuan como capa de salida) en BF16.

El objetivo de esta variante es ejecutar un modelo instructivo de 3B parametros con un peso en disco de 2,37 GB en hardware NVIDIA que soporte el formato NVFP4 (por ejemplo, una NVIDIA DGX Spark), reduciendo el consumo de memoria respecto al BF16 con una perdida de calidad medida en divergencia KL y acuerdo top-1 frente a la referencia BF16. Resulta relevante porque permite desplegar un modelo conversacional de contexto largo en entornos con memoria muy limitada, usando vLLM como motor de inferencia.

La arquitectura es un transformer autorregresivo con Grouped-Query Attention (GQA) y embeddings compartidos, entrenado por Meta con hasta 9 billones de tokens de datos publicos en linea, con corte de conocimiento en diciembre de 2023 y ajuste mediante SFT y RLHF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autorregresivo con Grouped-Query Attention (GQA) y embeddings compartidos; cuantizacion NVFP4 (W4A16) en las 196 capas de atencion y MLP |
| Parametros totales | 3,21B (modelo base Llama 3.2 3B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128k en el modelo base; la variante cuantizada oficial de Llama 3.2 se documenta con 8k |
| Tipos de cuantizacion | NVFP4 (pesos de 4 bits, activaciones en BF16, W4A16); embeddings y capa de salida en BF16 |
| Idiomas soportados | Oficialmente ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes |
| Licencia | Llama 3.2 Community License (licencia comercial personalizada) |
| Formato de pesos | safetensors (repo de 2,4 GB; pesos cuantizados de 2,37 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer autorregresivo de Meta con Grouped-Query Attention y embeddings compartidos entre la capa de entrada y la de salida. Se entreno con hasta 9 billones de tokens procedentes de una mezcla de datos publicos en linea, con corte de conocimiento en diciembre de 2023, y se alineo mediante supervisado (SFT) y aprendizaje por refuerzo con retroalimentacion humana (RLHF). La version 3B tiene 3,21B parametros.

La variante de Xylolabs aplica cuantizacion NVFP4 generada con ModelOpt: las 196 capas de atencion y MLP contienen pesos de 4 bits, mientras que los embeddings (que comparten funcion con la capa de salida) permanecen en BF16. El archivo redondea unicamente los pesos; el autor indica que, si ademas se usan activaciones de 4 bits, la perplejidad empeora (16,9 y 29,5 frente a 16,3 y 27,2 con pesos redondeados solo).

## Capacidades

- Generacion de texto y conversacion multi-turno en modo instructivo.
- Razonamiento, codigo y matematicas basicas heredadas del modelo base Llama 3.2 3B Instruct.
- Capacidades multilingues en ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes.
- Uso en tareas de recuperacion agentica y resumen, segun la documentacion del modelo base.
- Soporte de `text-generation-inference` y de endpoints compatibles, segun las etiquetas del repositorio.
- Integracion con vLLM mediante el flag de cuantizacion `modelopt_fp4`.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Asistente conversacional en produccion sobre hardware con memoria reducida: el modelo ocupa 2,37 GB en pesos NVFP4, lo que permite servirlo en una unica GPU de gama media o en una DGX Spark con vLLM.
- Generacion de codigo y documentacion tecnica: el modelo base esta ajustado para tareas de programacion y dialogos, y puede integrarse en pipelines de asistencia al desarrollo donde el coste de inferencia sea critico.
- Resumen de documentos largos: el modelo base admite hasta 128k tokens de contexto, adecuado para resumen de informes o hilos de correo (sujeto a los limites de memoria en la variante cuantizada).
- Atencion al cliente automatizada multilingue: soporta espanol, ingles, frances, aleman, italiano, portugues, hindi y tailandes, lo que permite atender usuarios en varios idiomas con un solo modelo.
- Sistemas de recuperacion agentica (RAG): la model card del modelo base menciona explicitamente la recuperacion agentica como caso de uso previsto, y el modelo puede servir como generador en pipelines RAG.
- Evaluacion comparativa de cuantizaciones: los datos de KL y top-1 frente a BF16 permiten usar este modelo como referencia en estudios de compresion de modelos.
- Prototipado local en estaciones de trabajo: la reduccion de pesos facilita ejecutar pruebas de calidad de un modelo instructivo de 3B sin depender de GPUs de gran memoria.

## Benchmarks y rendimiento

Los datos publicados en la model card son metricas de fidelidad frente a BF16, no benchmarks de tareas estandar.

| Metrica | Valor |
|---|---|
| Tamano de los pesos | 2,37 GB |
| Divergencia KL WikiText-2 | 0,02592 |
| Divergencia KL Chat | 0,03742 |
| Divergencia KL Held-out | 0,03789 |
| Divergencia KL media | 0,03374 |
| Acuerdo top-1 con BF16 | 91,37% |
| Respuestas correctas | 6/7 (BF16: 6/7) |
| Perplejidad WikiText-2 (DGX Spark) | 16,3 (BF16: 16,0) |
| Perplejidad Held-out (DGX Spark) | 27,2 (BF16: 26,3) |

Evaluacion realizada sobre 80 ventanas de WikiText-2, 39 de chat y 40 held-out de 512 tokens. Si se cuantizan tambien las activaciones a 4 bits, la perplejidad sube a 16,9 en WikiText-2 y 29,5 en held-out.

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM minima estimada para inferencia: alrededor de 2,4-3 GB solo para los pesos en NVFP4; con cache KV y activaciones el consumo real sera mayor segun la longitud de contexto.
- El autor documenta ejecucion en una NVIDIA DGX Spark con vLLM 0.34.0 y `--gpu-memory-utilization 0.8`.
- No se indica soporte para GPUs consumer (RTX 4090 y similares); el formato NVFP4 depende de hardware NVIDIA compatible con ese formato de cuantizacion.
- Opciones de despliegue documentadas: vLLM con `--quantization modelopt_fp4`. No se documenta soporte de llama.cpp, Ollama ni TGI para este archivo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-3B-Instruct-NVFP4 (este) | 3,21B | 128k (base) / 8k (variante cuantizada oficial) | NVFP4 (W4A16), 2,37 GB | Llama 3.2 Community License | Hugging Face (0 descargas, 0 likes en el momento de la ficha) |
| meta-llama/Llama-3.2-3B-Instruct (BF16) | 3,21B | 128k | BF16 sin cuantizar | Llama 3.2 Community License | Hugging Face oficial de Meta |
| Llama-3.2-3B-Instruct oficial cuantizado | 3,21B | 8k | Cuantizacion QAT de Meta | Llama 3.2 Community License | Hugging Face oficial de Meta |
| Otras variantes cuantizadas de terceros (GGUF, AWQ) | 3,21B | Variable | Varios | Llama 3.2 Community License | No disponible en la informacion proporcionada |

## Limitaciones y advertencias

- La cuantizacion a 4 bits introduce perdida de calidad medible: KL media de 0,03374 y acuerdo top-1 del 91,37% frente a BF16.
- El repositorio registra 0 descargas y 0 likes, por lo que la validacion por la comunidad es practicamente nula.
- Solo se documenta soporte en vLLM con `--quantization modelopt_fp4`; otros motores no estan verificados.
- La cuantizacion solo redondea pesos; no usar activaciones de 4 bits si se quiere mantener la perplejidad documentada (empeora de 16,3 a 16,9 en WikiText-2).
- El modelo base es estatico, con corte de conocimiento en diciembre de 2023; no conoce eventos posteriores.
- Riesgo de alucinacion inherente a los modelos de 3B parametros ajustados por instruccion.
- El uso comercial esta sujeto a la Llama 3.2 Community License y a la Acceptable Use Policy de Meta.
- No se documentan sesgos especificos ni evaluaciones de seguridad para esta variante cuantizada.
- La model card no ofrece informacion sobre el idioma espanol en la variante cuantizada ni evaluaciones en tareas estandar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-NVFP4
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia Llama 3.2 Community License: https://github.com/meta-llama/llama-models/blob/main/models/llama3_2/LICENSE
- Documentacion de recetas Llama: https://github.com/meta-llama/llama-recipes
- Repositorio de codigo del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md del repositorio: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-NVFP4/blob/main/accuracy-by-size.csv
- Papers referenciados en las etiquetas: arxiv:2204.05149 y arxiv:2405.16406
