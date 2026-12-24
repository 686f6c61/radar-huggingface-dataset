# Xylolabs/CodonFM-Encodon-5B-CDWT-v1-Tenstorrent-Tensix

## Resumen

CodonFM-Encodon-5B-CDWT-v1-Tenstorrent-Tensix es una version cuantizada del modelo de lenguaje de enmascaramiento de codones CodonFM-Encodon-5B-CDWT-v1 de NVIDIA, adaptada especificamente para ejecutarse en aceleradores Tenstorrent Tensix (Wormhole y Blackhole) mediante el stack tt-metal/ttnn. El modelo original es un encoder tipo RoPE de 24 capas, dimension oculta de 4096, 32 cabezas de atencion y capa feed-forward de 16384, con un vocabulario de solo 69 tokens correspondiente a codones y elementos especiales.

La aportacion de Xylolabs consiste en convertir los pesos lineales a formatos block-floating-point nativos de Tensix (bfloat8_b y bfloat4_b) mediante cuantizacion OBS/GPTQ, manteniendo embeddings, layer norms, sesgos, frecuencias rotatorias y la proyeccion de salida de 69 codones en FP32. El objetivo es preservar el comportamiento numerico casi identico al modelo FP32 original mientras se habilita la inferencia sobre hardware no-GPU. Es relevante para el ecosistema de IA abierta porque demuestra la viabilidad de portar modelos biomedicos de 5B parametros a arquitecturas de aceleradores de bajo consumo, con tareas de fill-mask aplicadas a secuencias de ADN/ARN.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (RoPE), 24 capas, 32 cabezas, d=4096, ffn=16384 |
| Parametros totales | ~5B (modelo base CodonFM-Encodon-5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat8_b (grid bfp8) y bfloat4_b (grid bfp4); embeddings, norms y salida en FP32 |
| Idiomas soportados | no disponible (vocabulario biologico de 69 codones) |
| Licencia | nvidia-open-model-license |
| Formato de pesos | safetensors (repo 19.4 GB, dos variantes bfp4/ y bfp8/) |

## Arquitectura y entrenamiento

El modelo base es un encoder masked-language-style sobre secuencias de codones con embeddings rotatorios (RoPE), 24 bloques transformer y vocabulario de 69 entradas. La proyeccion de salida es especifica del dominio genomico, no de texto general. La adaptacion de Xylolabs no reentrena el modelo: aplica cuantizacion post-entrenamiento con metodo OBS/GPTQ sobre todas las matrices lineales (atencion y FFN), discretizando los valores a la rejilla numerica exacta de ttlang representation bfloat8_b y bfloat4_b que maneja el hardware Tensix.

Segun la model card, la variante 8-bit presenta una divergencia KL frente a FP32 de 1,03e-08 con un 100,00 % de acuerdo Top-1 y cosine media de 1,000000; la variante 4-bit muestra KL de 3,39e-07, tambien con 100,00 % de acuerdo Top-1 y cosine de 0,999998. Ambas variantes ocupan 9,71 GB en total, incluyendo componente MLM dense (`cls.0`) cuantizado en bfloat8_b en ambos casos. No se detallan datos de entrenamiento del modelo base (numero de tokens, composicion del corpus, RLHF) en la informacion disponible.

## Capacidades

- Enmascaramiento de codones (fill-mask) sobre secuencias de ADN/ARN representadas como tokens de codones: predice el codon oculto o faltante en una posicion.
- Modelado de secuencia genomica mediante encoder bidireccional de 24 capas, util para scoring de probabilidad de secuencias.
- Inferencia numerica equivalente a FP32 segun las metricas declaradas (100 % de acuerdo Top-1 frente al original).
- Soporte de doble precision: variante bfp8 (mayor fidelidad) y bfp4 (mismo tamano de archivo, mayor agresividad cuantizativa con metricas aun precisas).
- Compatibilidad declarada con la libreria `transformers` en su interfaz (`endpoints_compatible`).
- Uso con el runtime especifico de Tensix via `tenstorrent`/`ttnn`/`tt-metal` y el runner `XylolabsInc/tensix-runner`.

No se han documentado capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio ni thinking mode, ya que la tarea es fill-mask sobre tokenizacion genomica.

## Casos de uso

- Anotacion funcional de variantes geneticas: introducir una variante (SNP) en una secuencia, enmascararla y evaluar la probabilidad del codon contextual para priorizar variantes patogenicas frente a benignas.
- Imputacion de regiones faltantes en ensamblajes genomicos: usar la tarea fill-mask sobre huecos o regiones N para proponer codones probables a partir del contexto bidireccional.
- Deteccion de frameshifts y anomalias de lectura: sustituir posiciones por mascara y comparar la distribución de prediccion frente a la secuencia real para localizar posiciones improbables.
- Modelado de secuencias regulatorias codificantes: scoring de motivos y regiones de splicing sobre secuencias codificantes con el encoder preentrenado.
- Pipeline de anotacion masiva en clusters con aceleradores Tenstorrent: ejecutar inferencia fill-mask por lotes en Wormhole/Blackhole aprovechando el formato bfloat4_b/bfloat8_b frente a soluciones basadas en GPU.
- Prototipado de editores de genoma asistidos por IA: integrar como componente de scoring en herramientas que proponen sustituciones de codones y evaluan su plausibilidad mediante probabilidad enmascarada.
- Benchmarking de despliegue: validar el pipeline de cuantizacion bfp (OBS/GPTQ) sobre modelos biologicos midiendo la fidelidad frente a la referencia FP32 en un entorno productivo.

No hay evidencia de tool calling ni capacidades de agente; los casos anteriores se apoyan exclusivamente en la tarea fill-mask y la arquitectura descrita.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica tabla de metricas es de fidelidad numerica frente a FP32:

| Build | Capa lineal | MLM dense (`cls.0`) | Tamano total (GB) | KL enmascarado vs FP32 | Acuerdo Top-1 | Cosine oculto |
|---|---|---|---:|---:|---:|---:|
| Xylolabs 8-bit | bfloat8_b (OBS/GPTQ) | bfloat8_b | 9,71 | 1,03e-08 | 100,00 % | 1,000000 |
| Xylolabs 4-bit | bfloat4_b (OBS/GPTQ) | bfloat8_b | 9,71 | 3,39e-07 | 100,00 % | 0,999998 |

## Requisitos de hardware

- Entrenado y pensado para inferencia en aceleradores Tenstorrent Tensix (Wormhole y Blackhole) mediante tt-metal/ttnn, no para GPU NVIDIA/AMD.
- Tamano en disco del repo: 19,4 GB; cada variante (bfp4 o bfp8) ocupa aproximadamente 9,71 GB.
- No se dispone de datos de VRAM porque el despliegue objetivo es SOC/ASIC Tenstorrent; la memoria relevante es la DRAM del dispositivo.
- Si cabe en GPU de consumo: no esta soportado de forma oficial al tratarse de pesos en rejilla block-floating-point especifica de Tensix. Seria necesaria una des-cuantizacion previa para ejecutar en CUDA.
- Opciones de despliegue: `tenstorrent`/`ttnn`, `tt-metal` y el runner `XylolabsInc/tensix-runner` con la guia del Model Zoo de Xylolabs. La libreria `transformers` aparece como compatibilidad de interfaz, pero el formato cuantizado no es directamente ejecutable como modelo PyTorch estandar.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/hardware | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Xylolabs CodonFM-Encodon-5B-Tenstix (este) | ~5B | no disponible | bfloat4_b/bfloat8_b Tensix | nvidia-open-model-license | HF, 0 descargas, 0 likes |
| nvidia/CodonFM-Encodon-5B-CDWT-v1 | ~5B | no disponible | FP32/BF16, GPU | nvidia-open-model-license | HF oficial (modelo base) |
| Otros genomic foundation models tipo Evo/Nucleotide Transformer | no disponible | no disponible | GPU | variable | no verificable con los datos dados |

Datos comparativos de rendimiento (MMLU, HumanEval, GSM8K o equivalentes): no disponibles; estos modelos no estan orientados a tareas generales de texto.

## Limitaciones y advertencias

- Modelo especifico de prediccion de codones: no utilizable como LLM de proposito general ni para texto en lenguaje natural.
- Metodologia de cuantizacion OBS/GPTQ: aunque las metricas KL frente a FP32 son muy bajas, la evaluacion se limita a acuerdo Top-1 y cosine; no se reportan metricas biologicas agnosticas al modelo base.
- Licencia NVIDIA Open Model License: contiene restricciones de uso comercial y de redistribucion; es necesario leer el acuerdo antes de uso productivo. Ver `NOTICE` del repo para detalles de cuantizacion.
- Divergencia respecto al modelo original de NVIDIA: esta version no esta afiliada ni respaldada por NVIDIA, y puede carecer de soporte oficial.
- Marcas y compatibilidad: no afiliada a Tenstorrent Inc.; el funcionamiento depende de versiones concretas de tt-metal/ttnn que pueden romper compatibilidad entre releases.
- Riesgo de alucinacion aplicable al dominio: aunque es un encoder fill-mask, las probabilidades de codones no sustituyen validacion experimental ni analisis bioinformatico riguroso.
- Idiomas no aplicables: el vocabulario de 69 tokens no cubre texto natural multilingue.
- Longitud de contexto no documentada: no se especifica la ventana maxima de codones soportada, lo que limita su uso en secuencias genomicas largas sin fragmentacion.
- Numero de descargas y likes nulo en el momento de escribir la ficha, lo que indica un proyecto reciente y de comunidad; sin garantia de mantenimiento continuado.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/CodonFM-Encodon-5B-CDWT-v1-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/nvidia/CodonFM-Encodon-5B-CDWT-v1
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/codonfm-encodon-5b-cdwt-v1-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Repo herramientas GPTQ Tensix: https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
