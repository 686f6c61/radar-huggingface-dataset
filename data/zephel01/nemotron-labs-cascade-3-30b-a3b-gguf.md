# zephel01/Nemotron-Labs-Cascade-3-30B-A3B-GGUF

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por NVIDIA Labs, con aproximadamente 30.000 millones de parametros totales y unos 3.000 millones activos por token. Esta ficha corresponde a la cuantizacion en formato GGUF publicada por el usuario zephel01, pensada para su uso en llama.cpp y en equipos con GPU de consumo o Apple Silicon. El modelo esta orientado a tareas de codigo agentico (agentic coding) y combina capas Mamba-2 con capas de atencion y bloques MoE en una arquitectura hibrida de 52 capas.

La relevancia de esta publicacion radica en que ofrece cuantizaciones de alta calidad (con matriz de importancia propia, imatrix) para un modelo de 30B MoE que, gracias a sus solo 3B parametros activos, se ejecuta con latencias propias de un modelo mucho mas pequeno. Ademas, el autor documenta de forma exhaustiva la fidelidad de cada cuantizacion frente al modelo BF16 original mediante divergencia KL, lo que facilita la eleccion del archivo adecuado segun el presupuesto de VRAM.

El modelo soporta ingles y japones, incluye modo de razonamiento (etiquetas think) activado por defecto y utiliza el formato de tool calling de Qwen3-Coder. La licencia es OpenMDW-1.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 23 capas Mamba-2, 23 capas MoE y 6 capas de atencion (52 capas en total) |
| Parametros totales | ~30B (denominacion del modelo; recuento sin verificar) |
| Parametros activos | ~3B (6 expertos enrutados de 128 por token, mas un experto compartido) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de uso emplea `-c 32768`) |
| Tipos de cuantizacion | IQ4_NL, Q4_0, Q5_0, Q8_0 (expertos enrutados); resto de matrices en Q8_0; tensores pequenos en F32 |
| Idiomas soportados | Ingles (en), japones (ja) |
| Licencia | OpenMDW-1.1 (etiquetada como `other` en Hugging Face) |
| Formato de pesos | GGUF (llama.cpp), con matriz de importancia (imatrix) incluida |

## Arquitectura y entrenamiento

El modelo base es `nvidia/Nemotron-Labs-Cascade-3-30B-A3B`, una arquitectura hibrida de 52 capas que alterna 23 capas Mamba-2 (modelo de espacio de estados), 23 capas MoE y 6 capas de atencion clasica. Cada capa MoE dispone de 128 expertos enrutados, de los cuales se activan 6 por token, ademas de un experto compartido. Con ~30B parametros totales y ~3B activos, el modelo busca un equilibrio entre capacidad y coste computacional en inferencia.

Los detalles de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. La model card de esta cuantizacion se centra en el proceso de cuantizacion: conversion del BF16 safetensors a GGUF con `convert_hf_to_gguf.py` (llama.cpp `3ea58b1`), generacion de una imatrix propia con `llama-imatrix` sobre unos 580.000 tokens de texto mixto en ingles, japones, chino, codigo, matematicas y tool calls (1.131 fragmentos de 512 tokens), y cuantizacion final con `llama-quantize`.

Una particularidad tecnica destacable es que una de las matrices de expertos enrutados tiene filas de 1.856 pesos, que no es multiplo de 256, por lo que los tipos K-quant (Q4_K, Q5_K, Q6_K) y los IQ2/IQ3 no pueden aplicarse a los expertos. Solo funcionan tipos de bloque de 32 pesos (Q4_0, Q5_0, Q8_0, IQ4_NL, MXFP4); entre los de 4 bits, IQ4_NL resulto el mas preciso.

## Capacidades

- Generacion de texto conversacional en ingles y japones.
- Razonamiento con modo de pensamiento (etiquetas think) activado por defecto; se puede desactivar mediante `chat_template_kwargs` con `enable_thinking: false`.
- Programacion y codigo agentico (agentic coding), segun la orientacion declarada del modelo.
- Soporte de tool calling / function calling con el formato de Qwen3-Coder.
- Capacidad de revision de tareas: el autor evalua al modelo encontrando el primer paso erroneo en problemas de matematicas y razonamiento (ProcessBench, BIG-Bench Mistake).
- Razonamiento matematico y de multiples pasos, con ventanas de pensamiento de hasta 32.768 tokens en las pruebas del autor.
- Ejecucion en llama.cpp mediante builds que soporten `nemotron_h_moe`.
- No se documentan capacidades de vision ni de audio en la informacion disponible.

## Casos de uso

- Asistente de programacion agentico en local: con ~3B parametros activos y soporte de tool calling en formato Qwen3-Coder, el modelo puede integrarse en flujos de edicion de codigo con llamadas a herramientas (lectura de ficheros, ejecucion de tests) en equipos de 24 GB de VRAM.
- Revision automatica de razonamiento matematico: el modelo esta evaluado en la tarea de detectar el primer paso erroneo en soluciones de problemas (ProcessBench gsm8k y math), por lo que es adecuado para pipelines de verificacion de respuestas generadas por otros modelos.
- Atencion al cliente en japones e ingles: el soporte bilingue en y ja permite desplegar un chatbot conversacional en llama.cpp con cuantizacion IQ4_NL en un Mac o en una GPU de 24 GB.
- Generacion de codigo en pipelines de CI/CD: el tool calling y el modo de razonamiento permiten usarlo como agente que inspecciona errores de build y propone parches, siempre que se controle el limite de tokens del modo think.
- Analisis de trazas y depuracion de cadenas de razonamiento: la capacidad de encontrar el primer paso erroneo en tareas como dyck, aritmetica multi-paso o seguimiento de objetos es aplicable a la auditoria de agentes propios.
- Despliegue en Apple Silicon: las cuantizaciones de 18,9 GB (IQ4_NL o Q4_0) caben en Macs con memoria unificada de 24 GB o superior, lo que permite uso offline sin GPU dedicada.
- Prototipado de agentes multi-paso: la ventana de contexto del ejemplo de uso es de 32.768 tokens, suficiente para sesiones de agente con historial de herramientas, aunque la longitud maxima oficial no esta documentada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card proporciona, en cambio, metricas de fidelidad de las cuantizaciones frente al BF16 y una tarea de revision propia.

Calidad de cuantizacion (divergencia KL frente a BF16 sobre 5.110 posiciones; perplejidad BF16 de referencia: 14,83):

| Archivo | Tamano | KL media | KL mediana | Percentil 99 | Mismo top token | PPL |
|---|---:|---:|---:|---:|---:|---:|
| Expertos Q5_0 | 22,6 GB | 0,0158 | 0,0087 | 0,121 | 93,1% | 14,91 |
| Expertos IQ4_NL | 18,9 GB | 0,0260 | 0,0152 | 0,168 | 91,7% | 14,85 |
| Expertos Q4_0 (imatrix) | 18,9 GB | 0,0462 | 0,0283 | 0,304 | 88,9% | 14,95 |
| Expertos Q4_0 sin imatrix | 18,9 GB | 0,0501 | 0,0291 | 0,363 | 88,5% | 14,99 |
| Expertos MXFP4 (no publicado) | 18,0 GB | 0,0534 | 0,0327 | 0,359 | 87,9% | 15,10 |
| Q8_0 completo | 33,6 GB | 0,0099 | 0,0052 | 0,076 | 94,4% | 14,83 |

En GPU, llama.cpp redondea las activaciones a 8 bits, lo que afecta a la atencion del modelo: la KL media medida en una RTX 5090 sube a 0,026 (Q5_0), 0,035 (IQ4_NL) y 0,049 (Q4_0), manteniendo el mismo orden entre archivos.

Tarea de revision (200 items de ProcessBench y BIG-Bench Mistake, decoding greedy, thinking activado, hasta 32.768 tokens):

| Archivo | Precision de veredicto | Errores no detectados | Falsas alarmas | Paso erroneo exacto | Cortados a 32.768 tokens |
|---|---:|---:|---:|---:|---:|
| Expertos IQ4_NL | 81,0% | 1/100 | 5/100 | 57/100 | 47 |
| Expertos Q5_0 | 82,0% | 1/100 | 6/100 | 62/100 | 50 |
| Q8_0 completo | 80,0% | 2/100 | 4/100 | 54/100 | 63 |

Las diferencias entre archivos no son estadisticamente significativas (McNemar emparejado, p entre 0,15 y 0,85). En los 115 items que los tres archivos completaron, la precision de veredicto fue del 97,4% (IQ4_NL), 96,5% (Q5_0) y 96,5% (Q8_0).

## Requisitos de hardware

- VRAM estimada para inferencia: 18,9 GB para las cuantizaciones de 4 bits (IQ4_NL y Q4_0), 22,6 GB para Q5_0 y 33,6 GB para Q8_0, segun los tamanos de fichero publicados.
- GPU recomendadas: el autor cita GPU de 24 GB para el archivo por defecto (IQ4_NL), GPU de 24-32 GB para Q5_0 y GPU de 48 GB o mas para Q8_0. En las pruebas de velocidad se uso una RTX 5090 de 32 GB.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB (por ejemplo, RTX 4090 o RTX 3090) con la cuantizacion IQ4_NL; tambien en Macs con memoria unificada de 24 GB o superior.
- Opciones de despliegue: llama.cpp (builds con soporte de `nemotron_h_moe`), mediante `llama-server`; el autor menciona tambien su motor Abyss. No se documentan otras opciones (vLLM, Ollama, TGI) en la informacion disponible.
- Parametros de ejecucion recomendados: `llama-server -m Cascade-3-30B-A3B-E_IQ4_NL-R_Q8_0-18.9G.gguf -ngl 999 -c 32768 --jinja --temp 1.0 --top-p 0.95`.
- Latencia y throughput: la model card incluye una tabla de velocidad con `llama-bench -fa 1` en RTX 5090 (prompt 512 y prompt 2.048), pero los valores numericos no aparecen completos en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros modelos en la informacion proporcionada. Como referencia estructural, el propio modelo se compara internamente entre sus cuantizaciones (IQ4_NL, Q4_0, Q5_0, Q8_0) y con una cuantizacion Q4_0 de la comunidad, resultando IQ4_NL la opcion de 4 bits mas fiel al BF16. No se han facilitado metricas frente a modelos de otros autores.

## Limitaciones y advertencias

- La licencia OpenMDW-1.1 debe revisarse antes de uso comercial; la model card la etiqueta como `other` en Hugging Face.
- El modelo solo declara soporte para ingles y japones; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion no cuantificado en la informacion disponible; la tarea de revision muestra un 5-6% de falsas alarmas y un 1-2% de errores no detectados en los archivos evaluados.
- Con decoding greedy, el modelo puede repetir la misma comprobacion en su modo de pensamiento hasta alcanzar el limite de tokens: alrededor de una cuarta parte de las respuestas se cortaron a 32.768 tokens, especialmente en tareas dyck. Se recomienda muestreo con temperatura 1,0 y top-p 0,95 en lugar de greedy.
- La KL mide la fidelidad de la distribucion de siguiente token, no la precision en tareas agenticas largas.
- Los tipos K-quant (Q4_K_M, Q5_K, Q6_K) no son aplicables a los expertos de este modelo por la forma de sus matrices; un archivo llamado Q4_K_M acabaria en unos 6,2 bits por peso (24,5 GB) por el fallback de llama.cpp.
- El redondeo de activaciones a 8 bits en GPU degrada ligeramente la salida respecto a las metricas de pesos; la atencion del modelo es sensible a este efecto.
- El recuento de parametros de Hugging Face esta sin verificar; no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- Es necesario un build de llama.cpp que soporte `nemotron_h_moe`; versiones anteriores no cargaran el modelo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/zephel01/Nemotron-Labs-Cascade-3-30B-A3B-GGUF
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Motor Abyss del autor: https://github.com/zephel01/Abyss
- Dataset de calibracion de la imatrix: https://huggingface.co/datasets/eaddario/imatrix-calibration (referenciado en la model card)
