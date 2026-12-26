# reah74/Muse-Glimmer-1.5-30B-Uncensored-STQ-Basalt-16GB

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-STQ-Basalt-16GB es un paquete cuantizado en formato Basalt v2 (single-file STQ-Trellis PAIR1) del modelo multimodal Muse-Glimmer 1.5 30B Uncensored, publicado por el usuario reah74. Su objetivo es hacer viable la inferencia de un modelo de 30.000 millones de parametros con vision y contexto de 128.000 tokens en una unica GPU de 16 GB de VRAM, mediante cuantizacion de precision mixta y decodificacion especulativa DFlash2.

El paquete se distribuye en tres variantes (A, B y C) con tasas de bits por peso (bpw) efectivas entre 2,53 y 3,09, y tamanos de archivo de 12,2 a 13,9 GiB. Incluye un drafter DFlash2 cuantizado de forma independiente desde el asistente BF16 original de Meta, lo que permite acelerar la decodificacion sin reentrenar el modelo principal.

Es relevante porque combina tres piezas poco habituales en un mismo artefacto: cuantizacion trellis de muy baja precision (STQ PAIR1), planificacion de precision mixta inspirada en RCO y decodificacion especulativa, todo empaquetado para un motor de inferencia concreto (Basalt). El modelo base esta liberado bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (texto + vision), con drafter DFlash2 para decodificacion especulativa |
| Parametros totales | 30.000 millones (segun nombre del modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens en texto; 64.000 tokens recomendado en vision con DFlash2 en 16 GB |
| Tipos de cuantizacion | STQ PAIR1 (Hadamard/trellis) de precision mixta; variantes RCO-IQ3_XXS (2,53311 bpw), RCO-IQ3_S (2,76505 bpw) y STQ 3.00bpw-Attn3.50 (3,09155 bpw). Componentes no STQ en GGUF, incluidas embeddings y cabeza de salida en NVFP4 |
| Idiomas soportados | Ingles (en) y coreano (ko) |
| Licencia | Apache-2.0 |
| Formato de pesos | Basalt v2 single-file (`.basalt`), con componentes GGUF internos |

## Arquitectura y entrenamiento

El modelo base es Muse-Glimmer 1.5 30B Uncensored, un transformer denso de 30.000 millones de parametros con codificador de vision, derivado de Meta Muse Glimmer 1.5 30B y ajustado por OpenUncensored para eliminar filtros de rechazo. La arquitectura de texto consta de 52 capas con proyecciones fusionadas de atencion (Q/gate/K/V), salida de atencion y FFN (gate, up y down), lo que suma 260 proyecciones densas cuantizadas en este paquete.

La cuantizacion se aplica directamente sobre los pesos BF16 en Safetensors del modelo sin censurar, mediante STQ PAIR1 con transformada de Hadamard y cuantizacion trellis. Las variantes A y B usan tablas de asignacion de importancia RCO publicas (de ISTA-DASLab) mapeadas a tasas discretas de STQ en pasos nominales de 0,125 bpw, con pendiente 0,75, offsets de 0,36 y 0,34 y una tasa minima de 2,125 bpw para evitar el precipicio de calidad de PAIR1. La variante C reproduce el calendario de tasas de 260 tensores de la referencia STQ 3.00bpw-Attn3.50, con atencion a ~3,50 bpw. El autor advierte explicitamente de que estos paquetes no son archivos GSQ-RCO GGUF ni implementaciones exactas de GSQ-RCO.

El drafter DFlash2 se cuantizo de forma independiente desde el asistente BF16 original de Meta, en lugar de reempaquetar el asistente NVFP4 usado en compilaciones anteriores. Los componentes no STQ (1028 tensores GGUF, incluidas embeddings NVFP4, cabeza de salida, normas y codificador de vision, mas el tokenizer) se mantienen sin cambios respecto a la referencia. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento en ingles y coreano.
- Comprension de imagenes y texto (pipeline `image-text-to-text`) mediante el codificador de vision incluido.
- Contexto largo de hasta 128.000 tokens en texto, con KV cache en INT8.
- Decodificacion especulativa con drafter DFlash2, que acelera la generacion en el motor Basalt.
- Modelo "uncensored": el ajuste del modelo base elimina los mecanismos de rechazo, por lo que responde a solicitudes que otros modelos alineados declinarian.
- No se dispone de informacion sobre soporte de tool calling, function calling, uso como agente o modo de razonamiento explicito (etiquetas think) en la informacion proporcionada.

## Casos de uso

- Analisis de documentos largos con imagenes intercaladas: el modelo puede procesar hasta 128.000 tokens de texto y, con contexto de vision reducido a 64.000, resumir informes, contratos o articulos que incluyan figuras, tablas escaneadas o capturas, todo en una unica GPU de 16 GB.
- Asistente de vision en estacion de trabajo local: con la variante B (12,2 GiB de archivo) cabe en GPUs consumer de 16 GB como RTX 4080 o RTX 4090, permitiendo prototipado de aplicaciones de imagen-texto sin depender de la nube.
- Generacion de texto en ingles y coreano: util para localizacion o atencion al cliente bilingue en esos dos idiomas, con la ventaja de que el modelo base no aplica rechazos que interrumpan conversaciones legitimas sobre temas sensibles.
- Investigacion sobre cuantizacion de baja precision: los tres paquetes con tasas de 2,53, 2,77 y 3,09 bpw y sus metricas NMSE permiten estudiar el compromiso entre fidelidad de pesos, VRAM y velocidad de decodificacion en un modelo de 30B.
- Evaluacion de decodificacion especulativa: el drafter DFlash2 incluido permite medir ganancias de throughput (125 a 192 tok/s en el banco de pruebas del autor) frente a decodificacion autoregresiva estandar en el motor Basalt.
- Despliegue en entornos con restricciones de memoria: la variante B, con 12,71 GiB de pico a 128K, deja margen en tarjetas de 16 GB para el sistema operativo y otras tareas, siendo adecuada para servidores de inferencia compartidos.
- Fine-tuning o destilacion sobre dominio: al estar bajo Apache-2.0 y en formato abierto, el paquete sirve como punto de partida para experimentos de adaptacion en tareas de vision-lenguaje.

## Benchmarks y rendimiento

El autor publica mediciones de VRAM y velocidad de decodificacion en un banco de pruebas de texto con contexto de 128K, con el nuevo drafter y una ejecucion por variante:

| Variante | STQ bpw real | Tamano de archivo | Pico de VRAM a 128K | Decodificacion a 128K | Vision dinamica + especulativa a 16 GB |
|---|---:|---:|---:|---:|---|
| B — RCO-IQ3_XXS | 2,53311 | 12,222 GiB | 12,71 GiB | 192,4 tok/s | 128K superado |
| A — RCO-IQ3_S | 2,76505 | 12,902 GiB | 13,38 GiB | 125,5 tok/s | 128K superado |
| C — STQ 3.00bpw-Attn3.50 | 3,09155 | 13,857 GiB | 14,37 GiB | 148,6 tok/s | 64K superado; 128K fallido |

Desglose de componentes y error de reconstruccion:

| Componente | A | B | C |
|---|---:|---:|---:|
| Datos y vectores STQ | 8,100 GiB | 7,421 GiB | 9,057 GiB |
| Otros pesos de texto | ~1,412 GiB | ~1,412 GiB | ~1,412 GiB |
| Vision, drafter, tokenizer y overhead | ~3,390 GiB | ~3,390 GiB | ~3,390 GiB |
| Tamano total | 12,902 GiB | 12,222 GiB | 13,857 GiB |
| NMSE mediano de desquantizacion frente a BF16 sin censurar (25 tensores muestreados) | 0,01806 | 0,02977 | 0,01292 |

El autor advierte de que estas cifras no son velocidades garantizadas ni rankings exhaustivos de inteligencia, y que las pruebas de vision usan un contexto maximo configurado con una peticion corta con imagen, no un contexto completamente ocupado. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 12,71 GiB (variante B) y 14,37 GiB (variante C) de pico con contexto de 128K en texto; las tres variantes estan disenadas para caber en 16 GB.
- GPU recomendadas: el autor valida sobre una GPU de 16 GB; por tamano de memoria, encajan tarjetas consumer como RTX 4080, RTX 4090 o RTX 5080 de 16 GB, y GPUs de datacenter como A100 40GB, H100 o L40S con amplio margen.
- Cabe en GPU consumer: si, en tarjetas de 16 GB; no cabe en GPUs de 8 o 12 GB.
- Opciones de despliegue: el paquete usa el motor Basalt (MIT), con formato PAIR1 y codebook de Sushi (MIT) y atribucion trellis de ExLlamaV3 (MIT). El autor indica que no fue necesario ningun fork ni parche del motor en la compilacion probada. No se menciona soporte para vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: 192,4 tok/s (B), 125,5 tok/s (A) y 148,6 tok/s (C) en decodificacion a 128K con DFlash2, en una unica ejecucion por variante.
- Restriccion de vision: con DFlash2 y vision dinamica, 128K solo cabe en las variantes A y B; la variante C requiere bajar a 64K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Rendimiento | Licencia |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-STQ-Basalt-16GB (este) | 30B denso | 128K texto / 64K vision en 16 GB | STQ PAIR1 Basalt, 2,53-3,09 bpw | 125-192 tok/s a 128K en 16 GB | Apache-2.0 |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored | 30B denso | No disponible | BF16 Safetensors | No disponible | Apache-2.0 |
| ISTA-DASLab/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF | 30B denso | No disponible | GSQ-RCO GGUF | No disponible | Apache-2.0 |
| florian862-art/Muse-Glimmer-1.5-30B-STQ-Basalt | 30B denso | No disponible | STQ Basalt de referencia | No disponible | Apache-2.0 |

La comparativa se limita a variantes del mismo modelo base, ya que la informacion disponible no incluye datos de benchmarks ni especificaciones de modelos de otros desarrolladores. Frente al BF16 original, este paquete reduce el tamano de ~60 GB a 12-14 GiB a costa de precision; frente a las alternativas GGUF GSQ-RCO, usa un formato y motor distintos (Basalt en lugar de llama.cpp) y advierte de que no es una implementacion exacta de GSQ-RCO.

## Limitaciones y advertencias

- El modelo base es "uncensored": no aplica filtros de rechazo, por lo que puede generar contenido sensible o inapropiado sin aviso; requiere moderacion en produccion.
- Riesgo de alucinacion inherente a modelos de lenguaje de 30B; la cuantizacion agresiva (2,53 bpw en la variante B) puede incrementar errores de reconstruccion (NMSE 0,02977 frente a 0,01292 en C).
- Idiomas limitados a ingles y coreano; no hay soporte declarado de espanol.
- La variante C no soporta vision dinamica a 128K con DFlash2 en 16 GB; hay que reducir a 64K.
- Las mediciones de velocidad y VRAM son de una unica ejecucion por variante en el banco de pruebas del autor y no constituyen garantias.
- Dependencia del motor Basalt: el formato `.basalt` no es portable a otros motores sin conversion, y no se documenta soporte en vLLM, llama.cpp u Ollama.
- Las variantes A y B usan tablas de asignacion RCO como senal de importancia, pero no son archivos GSQ-RCO GGUF ni implementaciones exactas de GSQ-RCO; no deben compararse como equivalentes.
- El paquete es una cuantizacion no oficial (el autor lo declara explicitamente); la calidad final depende del modelo base sin censurar de OpenUncensored y de la referencia STQ de terceros.
- Licencia Apache-2.0 en todos los componentes citados, incluido el modelo base de Meta; no obstante, el uso comercial del ajuste "uncensored" conlleva responsabilidad legal y reputacional sobre el contenido generado.

## Enlaces

- Hugging Face: https://huggingface.co/reah74/Muse-Glimmer-1.5-30B-Uncensored-STQ-Basalt-16GB
- Variante A (RCO-IQ3_S-STQ-DFlashBF16): https://huggingface.co/reah74/Muse-Glimmer-1.5-30B-Uncensored-STQ-Basalt-16GB/resolve/main/Muse-Glimmer-1.5-30B-Uncensored-RCO-IQ3_S-STQ-DFlashBF16.basalt
- Variante B (RCO-IQ3_XXS-STQ-DFlashBF16): https://huggingface.co/reah74/Muse-Glimmer-1.5-30B-Uncensored-STQ-Basalt-16GB/resolve/main/Muse-Glimmer-1.5-30B-Uncensored-RCO-IQ3_XXS-STQ-DFlashBF16.basalt
- Variante C (STQ-3.00bpw-Attn3.50-DFlashBF16): https://huggingface.co/reah74/Muse-Glimmer-1.5-30B-Uncensored-STQ-Basalt-16GB/resolve/main/Muse-Glimmer-1.5-30B-Uncensored-STQ-3.00bpw-Attn3.50-DFlashBF16.basalt
- Modelo base sin censurar: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Modelo original de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Checkpoint NVFP4 de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Asistente BF16 de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Asistente NVFP4 de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant
- Referencia de asignacion RCO (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF/tree/main/tensor-allocation
- Referencia STQ Basalt: https://huggingface.co/florian862-art/Muse-Glimmer-1.5-30B-STQ-Basalt
- Motor de inferencia Basalt: https://github.com/jesdga95/basalt
- Formato PAIR1 y codebook Sushi: https://github.com/beamivalice/sushi
- Atribucion trellis ExLlamaV3: https://github.com/turboderp-org/exllamav3
