# ProCreations/Qwen4-35B-A3B-EXL3-3.05bpw

## Resumen

Qwen4-35B-A3B-EXL3-3.05bpw es una cuantizacion de alta fidelidad del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario ProCreations. Utiliza el formato EXL3 (ExLlamaV3) a 3,05 bits por peso, lo que reduce el peso de los pesos del modelo en VRAM a 17,25 GB (16,06 GiB), frente a los 72,7 GB del checkpoint BF16 original. El modelo base es un transformer MoE con 256 expertos enrutados (top-8), 30 capas Gated DeltaNet y 10 capas Qwen Sparse Attention, ademas de una tabla de embeddings n-gram PLE de 128 dimensiones que se mantiene fuera de la VRAM.

La relevancia de esta ficha radica en que permite ejecutar un modelo de la familia Qwen4 con capacidades de razonamiento, codigo y agentes en GPUs de consumo, manteniendo una divergencia KL baja respecto al BF16 original en dominios como codigo agentico, matematicas e instrucciones generales. La receta de cuantizacion emplea Hessians Fisher/KL del lado de salida (YAQA) y calibracion multi-dominio con autodestilacion en BF16, lo que la diferencia de cuantizaciones ingenuas por MSE.

El modelo se distribuye bajo licencia Apache 2.0 y esta pensado para su uso con ExLlamaV3, no con llama.cpp ni vLLM. La actualizacion del 9 de diciembre de 2026 incorpora los pesos MTP de Qwen del 7 de diciembre, mejorando la aceptacion de borradores en decodificacion especulativa del 61,5 % al 80,4 %.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido: 30 capas Gated DeltaNet + 10 capas Qwen Sparse Attention, 256 expertos enrutados (top-8), 4 hyper-connections, tabla PLE n-gram de 128 dimensiones |
| Parametros totales | 8.616.189.568 (segun safetensors del repo cuantizado); el modelo base se denomina 35B-A3B |
| Parametros activos | 3B (segun nomenclatura A3B del modelo base) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de uso configura max_num_tokens=65536) |
| Tipos de cuantizacion | EXL3 a 3,05 bpw; tabla PLE n-gram pre-cuantizada a 6 bits; head_bits=8 para lm_head; proteccion de alta precision en GDN/QSA, routers, expertos compartidos y hyper-connections |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3 / ExLlamaV3) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B combina 30 capas Gated DeltaNet con 10 capas Qwen Sparse Attention, 256 expertos enrutados con activacion top-8, 4 streams de hyper-connections y una tabla de embeddings n-gram PLE de 128 dimensiones. Esta arquitectura hibrida mezcla mecanismos de atencion lineal y dispersa para reducir el coste computacional en contextos largos, manteniendo la capacidad de un MoE de gran numero de parametros totales con solo 3B activos por token.

La cuantizacion EXL3 a 3,05 bpw se ha realizado con ExLlamaV3 en su rama `dev`, que incluye soporte nativo para `Qwen4MoeForConditionalGeneration`. La receta incluye 260 tensores Hessian Fisher/KL del lado de salida calculados con `yaqa_hessians.py` (`-s out -r 96 -n 2`), de modo que la asignacion de bits y la optimizacion de trellis minimizan la divergencia KL de salida en lugar del error cuadratico medio de los pesos. La calibracion combina 300 secuencias empaquetadas de 2048 tokens (unas 614 000 tokens), con aproximadamente un 40 % de trazas de razonamiento y codigo autodestiladas del propio modelo en BF16 y un 60 % de corpus disjuntos de codigo agentico, ingenieria de software, razonamiento matematico e instrucciones. El modulo MTP cuantizado se actualizo el 9 de diciembre de 2026 a los pesos MTP de Qwen del 7 de diciembre (commit `e45bb952`), con `-mb 6 -hq 2`, sin tocar las capas base 0-39.

## Capacidades

- Generacion de texto y razonamiento general, incluyendo instrucciones conversacionales.
- Razonamiento matematico con respuestas de integros exactos (evaluado en el conjunto de 48 prompts del autor).
- Generacion de codigo, incluyendo codigo Python ejecutable.
- Codigo agentico y flujos de ingenieria de software con multiples pasos.
- Decodificacion especulativa mediante modulo MTP cuantizado, con aceptacion de borradores del 80,4 % medida sobre EXL3-4.5bpw con num_draft_tokens=3.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de codigo en local: el modelo puede generar y completar funciones Python ejecutables en un entorno ExLlamaV3 con 17,25 GB de VRAM, lo que permite integrarlo en editores o pipelines de revision de codigo en una unica GPU de consumo.
- Razonamiento matematico verificable: util para generar soluciones paso a paso con respuesta final exacta, aprovechando la baja divergencia KL en el dominio de math_reasoning (0,01749 frente a BF16).
- Automatizacion de tareas agenticas de software: el modelo mantiene un KLD de 0,02018 en codigo agentico, adecuado para bucles de planificacion y ejecucion con multiples pasos sobre repositorios.
- Despliegue en estaciones de trabajo con GPU de 24 GB: al ocupar 17,25 GB en VRAM, deja margen para cache KV y permite servir un modelo MoE de 35B totales en una RTX 4090 o similar.
- Prototipado de asistentes conversacionales con contexto largo: el ejemplo oficial configura 65 536 tokens de cache, lo que permite conversaciones multi-turno extensas o analisis de documentos largos.
- Evaluacion comparativa de cuantizaciones: util como referencia de EXL3 a 3,05 bpw para medir perdida de calidad frente a FP8, NVFP4 o BF16 en tareas de codigo, matematicas e instrucciones.
- Investigacion sobre decodificacion especulativa: el modulo MTP actualizado permite estudiar la aceptacion de borradores y el rendimiento de generacion en entornos ExLlamaV3.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre conjuntos retenidos de divergencia KL en cinco dominios y una suite de 48 prompts verificables. La tabla compara el checkpoint cuantizado con BF16, FP8 oficial y NVFP4.

| Checkpoint | Pesos (VRAM) | PLE n-gram (RAM/Disco) | KLD agentico | KLD codigo | KLD matematicas | KLD general | KLD contexto 8K | Media KLD 4 dominios | Precision 48 prompts | Longitud de tokens vs BF16 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen/Qwen4-35B-A3B (BF16) | 72,7 GB | 41,0 GB | 0,00000 | 0,00000 | 0,00000 | 0,00000 | 0,00000 | 0,00000 | 60,42 % (29/48) | 1,000x |
| Qwen/Qwen4-35B-A3B-FP8 | 39,7 GB | 20,5 GB | 0,01487 | 0,01617 | 0,01253 | 0,04396 | 0,01056 | 0,02188 | 58,33 % (28/48) | 1,048x |
| RadixArk/Qwen4-35B-A3B-NVFP4 | 26,4 GB | 20,5 GB | 0,02920 | 0,03105 | 0,02366 | 0,08090 | 0,02084 | 0,04120 | 58,33 % (28/48) | 1,042x |
| ProCreations/Qwen4-35B-A3B-EXL3-3.05bpw | 17,3 GB | 15,7 GB | 0,02018 | 0,02207 | 0,01749 | 0,08008 | 0,01451 | 0,03495 | 58,33 % (28/48) | 1,010x |
| ProCreations/Qwen4-35B-A3B-EXL3-4.5bpw | 23,3 GB | 15,7 GB | 0,01220 | 0,01355 | 0,01043 | 0,05079 | 0,00881 | 0,02174 | 64,58 % (31/48) | 1,087x |
| ProCreations/Qwen4-35B-A3B-EXL3-5.05bpw | 25,4 GB | 20,8 GB | 0,01125 | 0,01202 | 0,00959 | 0,04637 | 0,00758 | 0,01981 | 56,25 % (27/48) | 1,026x |
| ProCreations/Qwen4-35B-A3B-EXL3-6.05bpw | 29,4 GB | 20,8 GB | 0,01018 | 0,01050 | 0,00892 | 0,04103 | 0,00719 | 0,01766 | 58,33 % (28/48) | 1,051x |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM para pesos: 17,25 GB (16,06 GiB) a 3,05 bpw. La tabla PLE n-gram de 15,68 GB (14,60 GiB) reside en disco o RAM de host, no en VRAM.
- Espacio en disco: 32,93 GB en total.
- GPU recomendadas: cabe en GPUs de consumo con 24 GB (RTX 4090, RTX 3090) dejando margen para cache KV; en GPUs profesionales A100 40 GB, H100 o superiores hay holgura para contextos mayores.
- Cabe en GPU de consumo: si, en RTX 4090 y RTX 3090 de 24 GB; en GPUs de 16 GB no cabe con los pesos completos en VRAM.
- Opciones de despliegue: exclusivamente ExLlamaV3 (formato EXL3). No es compatible con llama.cpp, Ollama, vLLM ni TGI sin conversion.
- Latencia y throughput: no disponibles en la informacion proporcionada. La decodificacion especulativa via MTP puede mejorar el throughput; el autor reporta una aceptacion de borradores del 80,4 % con num_draft_tokens=3 sobre EXL3-4.5bpw.

## Comparativa con modelos similares

| Modelo | Parametros | Pesos (VRAM) | Contexto | Licencia | Formato | KLD medio 4 dominios |
|---|---|---:|---|---|---|---:|
| ProCreations/Qwen4-35B-A3B-EXL3-3.05bpw | 8,6B (35B-A3B) | 17,3 GB | no disponible | Apache 2.0 | EXL3 / safetensors | 0,03495 |
| Qwen/Qwen4-35B-A3B-FP8 | 35B-A3B | 39,7 GB | no disponible | Apache 2.0 | FP8 | 0,02188 |
| RadixArk/Qwen4-35B-A3B-NVFP4 | 35B-A3B | 26,4 GB | no disponible | no disponible | NVFP4 | 0,04120 |
| ProCreations/Qwen4-35B-A3B-EXL3-4.5bpw | 35B-A3B | 23,3 GB | no disponible | Apache 2.0 | EXL3 / safetensors | 0,02174 |

La comparativa se limita a variantes del mismo modelo base, ya que no se dispone de datos de modelos alternativos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Cuantizacion agresiva a 3,05 bpw: la divergencia KL en el dominio general (0,08008) es superior a la de FP8 (0,04396) y similar a NVFP4 (0,08090); puede degradar respuestas de instrucciones generales.
- Precision en la suite de 48 prompts: 58,33 %, por debajo del 60,42 % del BF16 y del 64,58 % de la variante EXL3-4.5bpw.
- Dependencia exclusiva de ExLlamaV3: no hay soporte para llama.cpp, Ollama, vLLM ni TGI, lo que limita el despliegue en infraestructuras estandar.
- La tabla PLE n-gram requiere 15,68 GB adicionales en disco o RAM de host; omitirla o servirla mal puede degradar el rendimiento.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado en la informacion proporcionada; aplican los riesgos habituales de los modelos generativos.
- Idiomas soportados: no disponibles; no se puede garantizar calidad multilingue.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y los pesos MTP actualizados deben verificarse contra los terminos de Qwen.
- El modulo MTP se actualizo a pesos del 7 de diciembre de 2026; versiones anteriores del repositorio pueden tener peor aceptacion de borradores.
- No se han publicado resultados en benchmarks estandar, por lo que la evaluacion de calidad se limita a la suite propia del autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ProCreations/Qwen4-35B-A3B-EXL3-3.05bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante EXL3-4.5bpw: https://huggingface.co/ProCreations/Qwen4-35B-A3B-EXL3-4.5bpw
- Variante EXL3-5.05bpw: https://huggingface.co/ProCreations/Qwen4-35B-A3B-EXL3-5.05bpw
- Variante EXL3-6.05bpw: https://huggingface.co/ProCreations/Qwen4-35B-A3B-EXL3-6.05bpw
- Cuantizacion NVFP4 de referencia: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Version FP8 oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- ExLlamaV3: no disponible en la informacion proporcionada.
