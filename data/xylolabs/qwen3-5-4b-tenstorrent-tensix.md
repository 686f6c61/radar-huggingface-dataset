# Xylolabs/Qwen3.5-4B-Tenstorrent-Tensix

## Resumen

Qwen3.5-4B-Tenstorrent-Tensix es un paquete de pesos cuantizados de Qwen/Qwen3.5-4B, publicado por Xylolabs, listo para ejecutarse en aceleradores Tenstorrent con arquitectura Tensix (serie Wormhole/Blackhole) mediante el stack `tt-metal`/`ttnn` y el runtime `tensix-runner`. No es un modelo nuevo ni un ajuste fino: se trata de una conversión del modelo base a formatos de bloque de coma flotante (`bfloat4_b` y `bfloat8_b`) almacenados como teselas nativas de Tensix, con el resto de tensores en BF16/FP32.

La relevancia practica es que permite desplegar un modelo multimodal de 4B con ventana de contexto larga sobre hardware Tenstorrent sin GPU de NVIDIA, con dos compromisos distintos de precision/tamano: BFP4 (5,47 GB empaquetado, KL media de 0,04447) y BFP8 (7,26 GB, KL media de 0,00084) frente al modelo base en BF16. El repositorio ocupa 9,3 GB en total e incluye ambos conjuntos de pesos.

El modelo base Qwen3.5-4B tiene pipeline `image-text-to-text` (generacion de texto a partir de imagen y texto) y arquitectura hibrida con capas DeltaNet ademas de atencion estandar, segun se deduce de las carpetas cuantizadas que menciona la model card ("Attention, DeltaNet, and MLP"). Los detalles exactos de arquitectura y entrenamiento del modelo base no estan incluidos en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con capas DeltaNet y atencion estandar (herencia del base Qwen3.5-4B); no se detallan mas capas en la informacion disponible |
| Parametros totales | 4B (derivados del nombre del modelo base Qwen/Qwen3.5-4B; no se publica el desglose exacto) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible (no se cita en la model card; los benchmarks usan `pp512`, `tg128` y `d4096`) |
| Tipos de cuantizacion | `bfloat4_b` (BFP4) y `bfloat8_b` (BFP8) en capas de atencion, DeltaNet y MLP; resto en BF16/FP32 |
| Idiomas soportados | No disponible oficialmente; los benchmarks KL cubren posiciones en ingles y coreano |
| Licencia | Apache 2.0 (segun el modelo base; cambios documentados en `NOTICE`) |
| Formato de pesos | safetensors, organizados en carpetas `bfp4-packed/` y `bfp8-packed/` con teselas Tensix; se descomprimen a BF16 con `tensix_bfp.packed unpack` |

## Arquitectura y entrenamiento

El paquete no entrena ningun modelo: parte de Qwen/Qwen3.5-4B y aplica una cuantizacion GPTQ sobre pesos en bloques de coma flotante propio de Tenstorrent (`bfloat4_b`, `bfloat8_b`), integrada en el proyecto `tensix-bfp-gptq`. Solo se cuantizan los tensores de atencion, DeltaNet y MLP; el resto permanece en BF16/FP32. Los pesos resultantes se almacenan como teselas de 32x32 propias de la arquitectura Tensix, de modo que el dispositivo los consume directamente sin reformateo en tiempo de ejecucion.

La validacion de fidelidad se mide con divergencia KL frente al modelo base sobre 16.312 posiciones en ingles y coreano, tanto en texto plano como con plantilla de chat: KL media de 0,04447 para BFP4 y 0,00084 para BFP8. La ejecucion se apoya en `tt-metal`/`ttnn` (version 0.83.0 en las pruebas) y `tt-forge`, con decodificacion trazada y MTP (multi-token prediction) desactivada para las cifras del modelo Blackhole. No se proporciona informacion sobre los datos de entrenamiento del modelo base ni sobre etapas de RLHF/DPO.

## Capacidades

- Generacion de texto condicionada por imagen y texto (pipeline `image-text-to-text`), heredada del modelo base Qwen3.5-4B.
- Razonamiento multimodal: entrada combinada de imagen y prompt en texto.
- Cuantizacion selectiva con doble perfil: BFP4 para maximizar velocidad y reduccion de memoria; BFP8 para priorizar fidelidad numerica.
- Ejecucion en aceleradores Tenstorrent Blackhole (probado en TT-QuietBox 2 con `p300c`, 180 W TDP) con escalado multi-chip (1, 2 y 4 chips).
- Uso mediante runtime `tensix-runner v0.2.0` o superior; descompresion a BF16 con `tensix_bfp.packed unpack`.
- No se ha documentado en la informacion disponible soporte de tool calling, function calling, modo thinking, audio o capacidades de agente. La model card no menciona agentes; solo describe la ejecucion del modelo en `tensix-runner`.

## Casos de uso

- Orquestacion de agentes de codigo que lanzan la inferencia en Tenstorrent: la model card proporciona un prompt listo para que un agente de programacion ejecute el modelo en `tensix-runner` siguiendo la seccion "Slowstart for humans".
- Validacion de fidelidad numerica de cuantizacion BFP: usar el reparto KL publicado (0,04447 BFP4 frente a 0,00084 BFP8 sobre 16.312 posiciones) para decidir el perfil segun tolerancia, por ejemplo en evaluaciones internas de modelos cuantizados.
- Verificacion automatica de imagenes en pipelines de documentos: el pipeline `image-text-to-text` permite pasar imagenes y prompts para describir o etiquetar contenido, integrándose en el servidor `tensix-runner`.
- Despliegue en infraestructura Tenstorrent Blackhole multi-chip: los datos de rendimiento a 1, 2 y 4 chips (por ejemplo 92,52 tok/s en regimen estable con BFP4 y 1 chip) sirven para dimensionar nodos TT-QuietBox 2.
- Inferencia en contextos de ventana larga indirectamente: los benchmarks `tg128` y `d4096` muestran degradacion controlada al pasar de 128 a 4.096 tokens de contexto, util para tareas de resumen o QA sobre entradas extensas, aunque no se declara la ventana maxima del base.
- Evaluacion comparativa de precisión: comparar BFP4 y BFP8 en tareas bilingues ingles/coreano para decidir el perfil de despliegue en producción.

## Benchmarks y rendimiento

Datos publicados en la model card sobre Tenstorrent Blackhole `p300c` (TT-QuietBox 2, 180 W TDP, relojes de fabrica, batch 1, decodificacion trazada, MTP desactivado, `ttnn 0.83.0`):

| Perfil | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Steady (tok/s) | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 3.759,64 | 87,10 | 83,13 | 92,52 | 69,6 | 0,752 |
| `bfp4-packed/` | 2 | 5.591,09 | 118,94 | 116,12 | 131,61 | 119,4 | 0,907 |
| `bfp4-packed/` | 4 | 5.188,80 | 160,00 | 156,02 | 178,04 | 207,0 | 1,163 |
| `bfp8-packed/` | 1 | 2.408,79 | 62,07 | 62,98 | 73,94 | 68,9 | 0,933 |
| `bfp8-packed/` | 2 | 4.652,04 | 97,05 | 96,27 | 109,86 | 124,3 | 1,131 |
| `bfp8-packed/` | 4 | 3.520,26 | 132,74 | 134,11 | 152,71 | 227,6 | 1,490 |

Fidelidad frente al modelo base (KL media sobre 16.312 posiciones, ingles y coreano):

| Perfil | Tamano empaquetado (GB) | KL media |
|---|---:|---:|
| BFP4 (`bfp4-packed/`) | 5,474 | 0,04447 |
| BFP8 (`bfp8-packed/`) | 7,258 | 0,00084 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: aceleradores Tenstorrent con arquitectura Tensix (Blackhole, probado en TT-QuietBox 2 con `p300c`, 180 W TDP). No hay soporte documentado para GPU NVIDIA, AMD ni CPU.
- Memoria: los conjuntos empaquetados ocupan 5,474 GB (BFP4) y 7,258 GB (BFP8) en disco; el repo total mide 9,3 GB. La memoria de dispositivo necesaria no se detalla en la informacion disponible, pero los datos de 1, 2 y 4 chips indican que el modelo encaja en una tarjeta Blackhole.
- Escalado multi-chip: los datos de 2 y 4 chips muestran hasta 178,04 tok/s en regimen estable con BFP4 y 4 chips, y 131,61 tok/s con 2 chips.
- Consumo: 69,6 W en regimen estable con BFP4 a 1 chip; 207,0 W con 4 chips. Eficiencia de 0,752 J/tok en BFP4 con 1 chip frente a 0,933 J/tok en BFP8.
- Software: `tensix-runner v0.2.0` o posterior; `ttnn 0.83.0` en las pruebas; `tensix_bfp.packed unpack` para descomprimir a BF16. Tambien existe una guia de ejecucion en el Model Zoo.
- No aplica despliegue con vLLM, llama.cpp, Ollama ni TGI: el formato es especifico de Tensix y requiere el stack de Tenstorrent.
- No se detalla latencia individual ni throughput con otras configuraciones fuera de los valores de la tabla anterior.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Destino hardware | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-4B-Tenstorrent-Tensix (BFP4) | 4B | No disponible | Tenstorrent Blackhole/Wormhole | safetensors Tensix (bfloat4_b) | Apache 2.0 | Hugging Face, repo de Xylolabs |
| Xylolabs/Qwen3.5-4B-Tenstorrent-Tensix (BFP8) | 4B | No disponible | Tenstorrent Blackhole/Wormhole | safetensors Tensix (bfloat8_b) | Apache 2.0 | Hugging Face, repo de Xylolabs |
| Qwen/Qwen3.5-4B (modelo base) | 4B | No disponible | GPU/CPU genericos | safetensors | Apache 2.0 | Hugging Face |

No se dispone de datos de otros modelos cuantizados para Tenstorrent con los que realizar una comparativa numerica de rendimiento; la informacion proporcionada no incluye alternativas.

## Limitaciones y advertencias

- Perdida de precision en BFP4: KL media de 0,04447 frente al modelo base, mas de 50 veces la de BFP8 (0,00084). En tareas sensibles a la fidelidad numerica, como codigo o matematicas, conviene usar BFP8.
- No se han publicado evaluaciones de sesgo, seguridad ni tasas de alucinacion en la informacion disponible; el riesgo de alucinacion es el inherente al modelo base Qwen3.5-4B, que no se detalla aqui.
- La cobertura de idiomas de la validacion se limita a ingles y coreano en los benchmarks KL; no se documenta el soporte del castellano ni de otros idiomas.
- La longitud de contexto maxima del modelo base no se declara; los benchmarks solo miden hasta 4.096 tokens (`d4096`).
- Dependencia estricta del ecosistema Tenstorrent: sin `tensix-runner`, `tt-metal`/`ttnn` y hardware Tensix, los pesos no son utilizables. El formato de teselas Tensix no es portable a otros backends.
- El proyecto es comunitario e independiente; no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc. Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent.
- Licencia Apache 2.0 con cambios documentados en `NOTICE`; es necesario citar a Qwen/Qwen3.5-4B y revisar el `NOTICE` antes de redistribuir.
- Las cifras de rendimiento corresponden a configuraciones concretas (batch 1, MTP desactivado, `ttnn 0.83.0`, versiones de fuente concretas); otros ajustes pueden variar los resultados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-4B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.5-4b-tenstorrent-tensix/
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Herramienta tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md y NOTICE: incluidos en el repositorio de Hugging Face; no se proporciona URL directa en la informacion disponible.
