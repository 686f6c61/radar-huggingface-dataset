# nxtlvltech/NemoChonk-Nano-95B-A7B-Engram-L1-Graft-V3

## Resumen

NemoChonk-Nano-95B-A7B-Engram-L1-Graft-V3 es un adaptador de tipo "engram graft" publicado por el usuario nxtlvltech (Mark Abass) que inyecta una tabla de memoria externa de DeepSeek-V4.1 en la capa 1 de un modelo base denominado NemoChonk-Nano-95B-A7B (arquitectura MoE con 95.000 millones de parametros totales y 7.000 millones activos, segun la nomenclatura del identificador). El adaptador pesa 72,05 MiB en BF16 y no redistribuye pesos del modelo base ni del donante: solo contiene proyecciones y compuertas dispersas entrenadas en regimen clean-room bajo licencia Apache-2.0.

El objetivo del adaptador es aumentar la precision factual del modelo base mediante recuperacion de memoria externa en tiempo de inferencia, con una compuerta calibrada que decide cuando activar la inyeccion. El repositorio incluye herramientas propias: un runner nativo en C++ con SYCL para GPU Intel Arc, un generador de manifiestos en Python y un modulo de referencia en PyTorch compatible con CUDA, ROCm, XPU, MPS y CPU.

Su relevancia actual es limitada pero tecnica: propone un mecanismo de aumento de memoria (memory-augmented) desacoplado del modelo base, con un interruptor exacto (alpha = 0.0) que permite desactivar la inyeccion sin alterar los logits, y publica evaluaciones con control de contaminacion sobre 420 elementos retenidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador de inyeccion residual en capa 1 sobre modelo base MoE (NemoChonk-Nano-95B-A7B, arquitectura residual de 3 flujos mHC, d_model = 3072) |
| Parametros totales | 75.547.568 bytes en el adaptador (72,05 MiB, BF16); el modelo base no se incluye en el repositorio |
| Parametros activos | No disponible para el adaptador; el modelo base se denomina A7B (7.000 millones activos segun nomenclatura) |
| Longitud de contexto | 262.144 tokens en el ejemplo de despliegue con bline-server (--context 262144) |
| Tipos de cuantizacion | El adaptador se distribuye en BF16; el modelo base de ejemplo usa MXFP4-Q8; el runner soporta KV en int4 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 (adaptador clean-room; el modelo base y las tablas donantes tienen licencias propias) |
| Formato de pesos | safetensors (adaptador de 72,05 MiB con sha256 a4b95bbabaaa4d95b4cba3642d9ec34ac1f1c7d3381f53ec331beeb3f335601c) y bundle basalt_pr3932 de 144,5 MiB |

## Arquitectura y entrenamiento

El adaptador es una proyeccion residual de capa 1 en BF16 que conecta la tabla Engram congelada de DeepSeek-V4.1 (384.006.168 filas en FP8 E4M3FN + UE8M0, con d_engram = 6144) con el modelo base NemoChonk-Nano-95B-A7B (d_model = 3072). La inyeccion se realiza exclusivamente en el flujo planar dominante s2 de la arquitectura mHC, sin modificar los flujos s0 ni s1. El puente de tokens es un sufijo UTF-8 causal determinista que traduce tokens de bytes Tekken a ventanas UTF-8 confirmadas para la tokenizacion del donante, con hashing de capa 1 de 24 cabezas sobre n-gramas de 2, 3 y 4.

La compuerta dispersa es fail-closed y esta calibrada con tau = 0,705, gamma = 0,7256 y gate_bias = -0,0107. El entrenamiento parte de un warm-start de la version V2 y combina tres senales: KL frente a los logits base (0,12), entropia cruzada enfocada en incertidumbre y contraste en espacio de logits con SHUFFLED_HASH no saturado. El autor reporta una tasa de activacion del 0,000% con hashes aleatorizados en los conjuntos de QA y codigo, lo que corresponde a una selectividad de entre 41.606x y 106.936x, y 0 de 180 cambios de salida con hashes aleatorizados en el runner C++.

## Capacidades

- Generacion de texto en ingles con el modelo base NemoChonk-Nano-95B-A7B.
- Aumento de recuperacion factual mediante la tabla Engram de capa 1 de DeepSeek-V4.1, con compuerta dispersa calibrada.
- Interruptor exacto de desactivacion (--engram-graft-alpha 0.0) con delta maximo de logits de 0.0 y salidas identicas en 10 de 10 secuencias evaluadas.
- Ejecucion en runner nativo C++ con SYCL sobre Intel Arc Pro B70 y B60, con sobrecoste declarado de 75,9 MiB por tarjeta y 0,52 ms por paso.
- Modulo de referencia en PyTorch para CUDA, ROCm, Intel XPU, Apple MPS y CPU, con busqueda O(1) mediante os.pread y menos de 50 MB de RAM de host.
- Decodificacion especulativa mediante un modelo drafter separado (NemoChonk-Nano-95B-A7B-B-Line-DBlaze-V2) en la configuracion de ejemplo.
- No se documentan capacidades de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Preguntas factuales de dominio cerrado: el adaptador inyecta memoria externa en la capa 1 y mejora el Entity EM del 89,17% al 92,50% en el conjunto de 120 preguntas de QA retenidas, por lo que resulta adecuado para asistentes que responden sobre una base de conocimiento fija y verificable.
- Despliegue en GPU Intel Arc: el runner bline-server con SYCL permite servir el modelo en Intel Arc Pro B70 y B60 con un sobrecoste de 75,9 MiB por tarjeta, lo que encaja en entornos con hardware Intel y sin acceso a NVIDIA.
- Servicio de chat con contexto largo: la configuracion de ejemplo usa --context 262144 y KV en int4, adecuada para conversaciones multi-turno o analisis de documentos extensos en ingles.
- Evaluacion de mecanismos de memoria aumentada: el modulo run_engram_pytorch.py permite reproducir la verificacion de delta cero y la busqueda O(1) en cualquier GPU o CPU, util para investigacion sobre inyeccion de memoria externa en modelos MoE.
- Generacion de codigo y consultas de CAD 3D: el conjunto Gate 4A.1 de 60 elementos evalua codigo y CAD, aunque los resultados completos no estan disponibles en la informacion proporcionada.
- Inferencia con decodificacion especulativa: el uso conjunto con el drafter DBlaze-V2 reduce la latencia en el runner C++, adecuado para servicios de baja latencia en produccion.
- Control de calidad con interruptor exacto: la opcion alpha = 0.0 permite comparar salidas con y sin memoria sin diferencias numericas, util en pruebas A/B y auditorias de regresion.

## Benchmarks y rendimiento

Evaluacion en PyTorch BF16 con tres brazos (Base, V3 +Engram y V3 +SHUFFLED_HASH) sobre 420 elementos retenidos sin solapamiento exacto, de 8-gramas ni de 5-gramas en QA:

| Conjunto | Metrica | Base | V3 +Engram | V3 +SHUFFLED_HASH | Selectividad |
|---|---|---:|---:|---:|---:|
| Gate 1 (alpha = 0.0, 10 seq) | max abs(dlogit) / Greedy | 0.0 / 10/10 | 0.0 / 10/10 | no aplica | PASS |
| Gate 3A (120 QA factual) | Strict Prefix EM / Entity EM | 73,33% / 89,17% | 81,67% (12W/2L, p=0,0129) / 92,50% (5W/1L) | 73,33% / 89,17% | 106.936x |
| Gate 3A (120 QA factual) | Token F1 / Answer NLL (335 tok) | 0,7324 / 0,6084 | 0,8287 / 0,5475 (-10,01%) | 0,7324 / 0,6084 | 106.936x |
| Gate 3B (120 prosa factual, 30.542 tok) | PPL / Top-1 | 6,4043 / 55,92% | 6,3140 (-1,41%) / 55,94% | 6,4041 / 55,93% | 362x |
| Gate 4A.1 (60 codigo y CAD 3D) | Strict Prefix EM / Entity EM | 50,00% / 53,33% | no disponible | no disponible | no disponible |

El autor declara un 0,000% de tasa de activacion con hashes aleatorizados en los conjuntos de QA y codigo, y 0 de 180 cambios de salida con hashes aleatorizados en el runner C++ nativo.

## Requisitos de hardware

- El adaptador ocupa 72,05 MiB en BF16 y el bundle basalt_pr3932 ocupa 144,5 MiB; el modelo base NemoChonk-Nano-95B-A7B (95B totales, 7B activos) debe aportarse por separado y no se incluye en el repositorio.
- El runner nativo SYCL esta orientado a Intel Arc Pro B70 y B60, con un sobrecoste declarado de 75,9 MiB por tarjeta y 0,52 ms por paso.
- El modulo de referencia PyTorch funciona en CUDA, ROCm, Intel XPU, Apple MPS y CPU, con menos de 50 MB de RAM de host para la busqueda de capa 1.
- La configuracion de ejemplo usa --tp 2 (dos tarjetas), KV en int4 y contexto de 262.144 tokens; no se especifica la VRAM total necesaria para el modelo base.
- No se dispone de datos sobre si el modelo completo cabe en GPU de consumo (RTX 4090 u otras) con las cuantizaciones indicadas.
- Opciones de despliegue documentadas: bline-server (C++ con SYCL) y run_engram_pytorch.py (PyTorch). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- No se publican cifras de latencia ni throughput mas alla del sobrecoste de 0,52 ms por paso del runner SYCL.

## Comparativa con modelos similares

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas. El adaptador depende de un modelo base propietario del mismo autor (NemoChonk-Nano-95B-A7B) y de tablas Engram de DeepSeek-V4.1, por lo que no es directamente intercambiable con otros modelos de la misma categoria.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Engram-L1-Graft-V3 (adaptador) | 75,5 M en adaptador; base 95B/A7B | 262.144 en configuracion de ejemplo | Apache-2.0 (adaptador) | Hugging Face, 0 descargas |
| NemoChonk-Nano-95B-A7B-B-Line-MXFP4-Q8 (modelo base de ejemplo) | 95B totales / 7B activos | no disponible | no disponible | Hugging Face (referenciado) |
| NemoChonk-Nano-95B-A7B-B-Line-DBlaze-V2 (drafter) | no disponible | no disponible | no disponible | Hugging Face (referenciado) |

## Limitaciones y advertencias

- El repositorio no incluye los pesos del modelo base ni las tablas Engram de DeepSeek-V4.1; sin ambos el adaptador no es funcional.
- El modelo solo soporta ingles (en); no hay datos de rendimiento en otros idiomas.
- La evaluacion se limita a 420 elementos retenidos y a conjuntos de QA factual, prosa factual y codigo/CAD; no se cubren tareas de razonamiento matematico, agentes ni tool calling.
- El adaptador depende de la tokenizacion Tekken del modelo base y del formato exacto de las tablas del donante; cambios en cualquiera de los dos pueden invalidar el puente UTF-8 y el hashing.
- La licencia Apache-2.0 cubre solo el adaptador clean-room; el uso del modelo base y de las tablas donantes queda sujeto a sus licencias respectivas, no detalladas en la informacion disponible.
- El repositorio registra 0 descargas y 0 likes, y fue creado y actualizado el 22 de diciembre de 2026; no hay evidencia de uso en produccion ni de validacion independiente.
- Los resultados de benchmarks son autoinformados por el autor y no se ha localizado replicacion externa.
- El runner nativo SYCL esta orientado a hardware Intel Arc; en otras GPU se depende del modulo PyTorch de referencia, sin cifras de rendimiento publicadas.
- No se documentan sesgos conocidos ni tasas de alucinacion especificas.

## Enlaces

- Hugging Face: https://huggingface.co/nxtlvltech/NemoChonk-Nano-95B-A7B-Engram-L1-Graft-V3
- Modelo base referenciado: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Modelo base de ejemplo (MXFP4-Q8): https://huggingface.co/nxtlvltech/NemoChonk-Nano-95B-A7B-B-Line-MXFP4-Q8
- Runner B-Line: https://github.com/nxtlvlyt/b-line
