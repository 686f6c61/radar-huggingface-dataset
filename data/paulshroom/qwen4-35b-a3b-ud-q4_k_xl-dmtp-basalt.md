# PaulShroom/Qwen4-35B-A3B-UD-Q4_K_XL-DMTP-Basalt

## Resumen

Pack de motor Basalt para Qwen4-35B-A3B, un modelo de lenguaje de tipo mixture-of-experts del que no se detallan mas parametros activos en la informacion disponible. Lo publica el usuario PaulShroom el 31 de diciembre de 2026 y deriva de los pesos GGUF UD-Q4_K_XL (Dynamic 3.5) de Unsloth y del checkpoint BF16 oficial de Qwen. El pack incorpora la cadena completa de decodificacion especulativa: MTP, DFlash 2 y DMTP en un unico archivo de 36,9 GiB, siendo el primer pack Basalt conocido para este modelo con los tres drafters ensamblados.

El valor practico reside en la aceleracion de la inferencia sin degradar la salida greedy: el autor reporta identidad bit a bit a temperatura 0 y entre 105 y 323 tokens por segundo en prompts agenticos de 62 a 90 mil tokens sobre una RTX 5090 Laptop. Incluye tambien el proyectador de vision FP16, por lo que soporta entradas multimodales. El repositorio es de uso bajo licencia Apache-2.0 y esta pensado para despliegue con el motor Basalt v0.12.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) heredada de Qwen4-35B-A3B; el pack anade cabezales drafters MTP, DFlash 2 y DMTP |
| Parametros totales | 35B (segun el nombre del modelo base; desglose no disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | 300.000 tokens configurados en las pruebas del autor (`max-context: 300000`) |
| Tipos de cuantizacion | Pesos en UD-Q4_K_XL (Dynamic 3.5); expertos del MTP en Q2_0; KV cache int8; mmproj en FP16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Basalt (`.basalt`, 20 secciones, 36,9 GiB); origen GGUF sharded |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE; el pack no reentrena los pesos, sino que los reempaqueta desde los shards GGUF UD-Q4_K_XL de Unsloth (dos shards, verificados por SHA-256) y anade el proyectador de vision FP16 `mmproj-F16.gguf`. Sobre esa base se ensamblan tres drafters de decodificacion especulativa: MTP extraido del checkpoint BF16 oficial mediante `mtp_fetch.py --hidden 2048` (31 tensores, 1,72 GiB, geometria de 256 expertos con feed-forward 512 y oculto 2048, expertos cuantizados a Q2_0), DFlash 2 de RadixArk y DMTP de Piggy12.

La innovacion tecnica del pack es la integracion completa de la cadena de drafters en un solo fichero con seleccion por servicio (`--drafter dmtp|dflash2|mtp`). El drafter por defecto es DMTP, que combina el primer token de MTP con el bloque de DFlash 2, genera 7 propuestas y trabaja con ventanas de 8 filas. La cabecera draft cubre 24.512 tokens sobre los 24.000 del vocabulario draft del motor, y la capa MTP consume unos 330 MiB de VRAM. El autor descarta el bloque `blk.40` del GGUF porque el conversor qwen4exp lo elimina y el motor no lee drafters de bloques GGUF. La verificacion `convert.py --verify` frente al GGUF fuente reporta 1.022 tensores con 0 diferencias. No se dispone de datos sobre tokens de entrenamiento, composicion del dataset ni alineamiento RLHF/DPO.

## Capacidades

- Generacion de texto y razonamiento de proposito general heredados de Qwen4-35B-A3B.
- Soporte de vision mediante el proyectador FP16 incluido en el pack (`vision: dynamic`).
- Decodificacion especulativa con tres drafters seleccionables (MTP, DFlash 2, DMTP) que aceleran la generacion sin alterar la salida greedy a temperatura 0.
- Carga de contextos largos: pruebas realizadas con prompts de hasta 62-90K tokens y configuracion de hasta 300.000 tokens.
- Compatible con el motor Basalt v0.12.0 (secciones: pesos dense, expertos, GGUF, tokenizer, vision, MTP, DFlash 2 y DMTP).
- Capacidades de tool calling, funcionamiento agentico, multilingues y modo de razonamiento explicitas: no disponibles en la informacion del repositorio.

## Casos de uso

- Servicio de generacion de texto autoalojado: con 36,9 GiB de pesos en Q4 y KV en int8, se puede desplegar en una GPU de 48 GB para servir un modelo MoE de 35B con buena latencia.
- Asistentes sobre repositorios grandes: la ventana configurada de 300.000 tokens permite incluir ficheros y trazas extensas en un solo contexto, util para analisis de codigo y revisiones automaticas.
- Flujos agenticos de varios pasos: los prompts agenticos de 62-90K tokens probados por el autor son representativos de cadenas de herramientas reales, donde la decodificacion especulativa mantiene tasas de 150-270 tokens por segundo.
- Analisis de imagenes y documentos escaneados: el proyectador de vision FP16 integrado permite entrada multimodal sin un servicio adicional, por ejemplo para extraer datos de capturas o diagramas.
- Procesamiento por lotes de textos largos: trabajos de resumen o extraccion sobre documentos extensos se benefician de la combinacion de contexto largo y generacion acelerada por DMTP.
- Investigacion sobre decodificacion especulativa: al exponer los tres drafters mediante `--drafter`, el pack sirve como banco de pruebas para comparar MTP, DFlash 2 y DMTP sobre los mismos pesos y prompts.
- Generacion en local con presupuesto de VRAM limitado: la cuantizacion Q4_K_XL y la cache int8 hacen viable el modelo en GPU de consumo, aunque el pack esta orientado al motor Basalt.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor si publica mediciones de velocidad de inferencia en este hardware: RTX 5090 Laptop (24.463 MiB de VRAM, driver 621.47, 175 W), Intel Core Ultra 9 275HX, 32 GB de RAM, Windows 11 Pro, Basalt v0.12.0, `kv: int8`, `resident-budget-gib: 8`, `max-running: 1`.

| Carga de trabajo | Decodificacion | Aceptacion del drafter |
|---|---|---|
| Prompts agenticos reales, 62-90K tokens (temp 0) | 105-323 tok/s, tipico 150-270 | 35,9-77,8%, tipico 46-64% |
| Prompt de conteo, 512 tokens (temp 0, en caliente) | 418-468 tok/s | 96,5% |
| Referencia: conversion solo con DFlash 2, mismos pesos | 200-275 tok/s | 53-72% (prompts de 184-186K tokens) |

El autor advierte que la comparacion A/B controlada entre DMTP, DFlash 2 y MTP esta pendiente y que las comparaciones entre filas son indicativas. A temperatura 0 la salida greedy es identica en bit a bit con y sin drafting.

## Requisitos de hardware

- VRAM estimada: 36,9 GiB de pesos mas unos 330 MiB para la capa MTP, mas cache KV int8 para el contexto configurado; con `resident-budget-gib: 8` el motor necesita presupuesto adicional de memoria.
- GPU recomendadas: A100 80 GB, H100, L40S 48 GB; en consumo, la RTX 5090 Laptop de 24.463 MiB ejecuta el pack con el presupuesto residente reducido que usó el autor, pero no hay datos de configuraciones con menos VRAM.
- Cabe en GPU de consumo: si, segun la medicion del autor en una RTX 5090 Laptop con 31,5 GiB de RAM de sistema como apoyo.
- Opciones de despliegue: motor Basalt v0.12.0 (unico formato del pack); la seleccion de drafter se hace por servicio con `--drafter dmtp|dflash2|mtp`. Otras opciones como vLLM, llama.cpp o Ollama no estan soportadas por el formato `.basalt`.
- Latencia y throughput: 105-323 tok/s en prompts de 62-90K tokens y 418-468 tok/s en prompts cortos, ambos con temp 0 en la hardware citada.
- Nota del autor: los packs autoconvertidos desde GGUF son mas lentos que los packs NVFP4 oficiales del motor, porque usan la ruta MMQ/q8_1 en lugar de los tensor cores FP4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este pack (Qwen4-35B-A3B UD-Q4_K_XL Basalt, MTP+DFlash 2+DMTP) | 35B totales, activos no disponibles | 300.000 configurados | 105-323 tok/s agentico; 418-468 tok/s corto | Apache-2.0 | Hugging Face (PaulShroom), 0 descargas |
| Conversion Basalt UD-Q4_K_XL de la comunidad | 35B totales | no disponible | solo DFlash 2, sin datos | Apache-2.0 (derivada) | Comunidad, condiciones no detalladas |
| Nuevo (repositorio DMTP publico) | no disponible | no disponible | no disponible | no disponible | Publica solo pesos del drafter |
| Packs NVFP4 oficiales de Basalt | 35B totales | no disponible | mas rapidos que este pack segun el autor | Apache-2.0 (derivada) | Oficiales del motor |

No hay datos de benchmarks comparativos entre estas variantes en la informacion disponible, salvo que este pack es el primero conhecido con la cadena completa de tres drafters.

## Limitaciones y advertencias

- Requiere el motor Basalt v0.12.0 y su formato propietario `.basalt`; no es un GGUF directo utilizable en llama.cpp u Ollama.
- Los packs autoconvertidos desde GGUF son mas lentos que los packs NVFP4 oficiales del mismo motor (ruta MMQ/q8_1 frente a tensor cores FP4).
- El rendimiento reportado procede de una sola configuracion de hardware (RTX 5090 Laptop, 175 W) y una sola maquina; no hay datos reproducidos por terceros.
- La comparacion A/B controlada entre DMTP, DFlash 2 y MTP esta pendiente segun el propio autor; las cifras entre filas son indicativas.
- El repositorio tiene 0 descargas y 0 likes, con creacion y actualizacion el mismo dia (31 de diciembre de 2026): no hay validacion externa.
- Sesgos, riesgo de alucinacion, idiomas y capacidades agenticas no se documentan en la informacion disponible; se heredan del modelo base Qwen4-35B-A3B sin datos especificos.
- La cuantizacion UD-Q4_K_XL y la de expertos Q2_0 en el MTP implican perdida de precision frente al checkpoint BF16, no cuantificada en la info disponible.
- La licencia Apache-2.0 se declara en el repo y en todas las fuentes verificadas por el autor, pero la disponibilidad y condiciones exactas de los repositorios de drafters comunitarios (RadixArk, Piggy12) no estan detalladas.

## Enlaces

- Hugging Face: https://huggingface.co/PaulShroom/Qwen4-35B-A3B-UD-Q4_K_XL-DMTP-Basalt
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Drafter DFlash 2 (RadixArk): https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Drafter DMTP (Piggy12): https://huggingface.co/Piggy12/Qwen4-35B-A3B-dmtp
- Motor Basalt: https://github.com/jesdga/basalt
