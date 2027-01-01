# Quat3rnion/Agnes-3.1-Pro-Halogen-Loom

## Resumen

Agnes-3.1-Pro-Halogen-Loom es un paquete de pesos cuantizados y preparados para ejecutar el modelo base Agnes-AI/Agnes-3.1-Pro en hardware AMD Strix Halo (gfx1151, 128 GB de memoria unificada) mediante el servidor Halogen Flash 0.27.1. Lo publica el usuario Quat3rnion y no es un modelo entrenado desde cero, sino una adaptacion de despliegue: redistribuye los pesos en un diseño deduplicado, con cuantizacion hibrida W4-N16K16, FP8 y BF16, y anade un borrador especulativo DFlash2 derivado de incoai/Qwen3.8-Flash-Next-DFlash2.

El modelo base es un transformer MoE de 56 capas con 512 expertos enrutados por capa, combinando capas GDN, QSA y un bloque compartido. El paquete reduce el peso en disco a 169,31 GB y la huella residente a 66,90 GB, lo que deja 43,10 GB libres dentro del pool de 110 GB de Halogen. Su relevancia actual radica en que demuestra inferencia de un MoE de gran tamano en una APU con memoria unificada, con decodificacion especulativa activa y verificacion frente a una referencia PyTorch BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas GDN, QSA y bloque compartido; borrador especulativo DFlash2 bidireccional de 5 capas |
| Parametros totales | No disponible (peso en disco de 169,31 GB; huella residente de 66,90 GB) |
| Parametros activos | No disponible (512 expertos enrutados por capa en 48 capas unicas) |
| Longitud de contexto | 131.072 tokens (context_capacity configurado en Halogen) |
| Tipos de cuantizacion | NemoChonk W4-N16K16 (Sylvester H_128 + INT4 MSE de 5 puntos), FP8-blk64 (E4M3FN), BF16 y F32; tambien se citan W4A4 y W4A8 en las etiquetas |
| Idiomas soportados | No disponible |
| Licencia | Qwen Community License 1.0 (pesos derivados); el borrador DFlash2 es Apache-2.0 |
| Formato de pesos | safetensors (15 ficheros en `parameter/`; programa Loom 0.3.0 en repositorio externo) |

## Arquitectura y entrenamiento

El modelo base Agnes-3.1-Pro tiene 56 capas, de las cuales 48 son unicas y 8 (capas 24 a 31) son copias exactas de las capas 20 a 23. Cada capa unica incluye proyecciones GDN (`qkv/z`, `out`), QSA (`q/k/v`, `o`, `iqk`), un bloque compartido (`gate_up`, `down`), routers y compuertas, normas, convoluciones 1D y una tabla PLE de n-gramas en la capa 1. Sobre esa base se anaden 512 expertos MoE enrutados por capa.

La cuantizacion se eligio mediante ablaciones de extremo a extremo sobre 56 capas en gfx1151. Los expertos usan W4-N16K16 con `gate_up` a 4,0625 bits por peso y `down` a 4,125 bits por peso; las salidas residuales y `lm_head` usan FP8-blk64; los routers y las compuertas permanecen en BF16. Los 276 tensores duplicados de las capas 24 a 31 se eliminan del disco (10,73 GB) y se reutilizan en tiempo de ejecucion en el IR de Loom. El borrador DFlash2 de 5 capas, con derivaciones en las capas 5, 15, 33, 43 y 53, se empaqueta en 536 MB con cuantizacion hibrida y se combina con una compuerta de confianza acumulada top-16 (tau_c1 = 0,25, tau_c2 = 0,45, tau_c4 = 0,75). No se dispone de datos sobre el corpus de entrenamiento del modelo base, el numero de tokens ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto, codigo y razonamiento matematico, evaluada en el informe del autor con conjuntos de prosa, codigo y matematicas.
- Decodificacion especulativa con borrador DFlash2 y profundidad de borrador configurable (`d=0`, `3` y `5`).
- Recuperacion de agujas en contextos largos: 4 de 4 aciertos exactos en pruebas de 4K a 32K tokens.
- Reutilizacion de prefijos y cache en disco con paridad SHA-256.
- Capacidad de ejecucion multiusuario: 4 ranuras KV concurrentes (`HALOGEN_KV_SLOTS=4`).
- No se documentan tool calling, function calling, capacidades de agente, vision, audio ni modo de pensamiento explicito con etiquetas think.

## Casos de uso

- Asistente de programacion en local: el modelo mantiene 131.072 tokens de contexto y alcanza 39,30 tok/s en decodificacion de codigo con `d=3` sobre una sola APU Strix Halo, suficiente para autocompletado e iteracion interactiva sin GPU dedicada.
- Servicio de razonamiento matematico en estacion de trabajo: con 32,07 tok/s en tareas de razonamiento matematico y verificacion exacta frente a la referencia BF16 (Top-1 del 92,68% en prompts de chat), es adecuado para resolucion paso a paso con un margen de error medido.
- Procesamiento de documentos largos con recuperacion: el prefill alcanza 498,5 tok/s a 32K tokens y la recuperacion de agujas es exacta en 4K, 8K, 16K y 32K, lo que permite resumir y consultar contratos, informes o bases de conocimiento extensas.
- Atendimiento de varios usuarios a la vez: 4 ranuras KV con 44,41 tok/s agregados en cuatro flujos concurrentes permiten servir a un pequeno equipo de desarrollo desde un unico nodo.
- Reanudacion rapida tras reinicio: la cache en disco restaura 7.582 tokens en 63 ms con paridad SHA-256, util en entornos con arranques frecuentes o contenedores efimeros.
- Evaluacion de cuantizacion en hardware AMD: las metricas de perplejidad y KL frente a la referencia BF16 (delta de perplejidad de +0,725% en prosa y -12,23% en chat) sirven como banco de pruebas para validar recetas W4/FP8 en gfx1151.
- Despliegue en memoria unificada: la huella residente de 66,90 GB deja 43,10 GB libres en el pool de 110 GB, lo que permite convivir con el borrador y la cache KV en el mismo equipo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor publica metricas de fidelidad y de rendimiento en gfx1151:

| Metrica | Resultado |
|---|---|
| Perplejidad en prosa, codigo y matematicas (413 pasos) | 2,4629 a 2,4808 (delta +0,725%) |
| Top-1 / Top-5 en ese conjunto | 91,77% / 99,27% |
| KL top-16 mediana / media / p95 | 0,01400 / 0,07532 / 0,34064 |
| Perplejidad en prompts de chat (328 pasos) | 5,7641 a 5,0593 (delta -12,23%) |
| Top-1 / Top-5 en chat | 92,68% / 99,09% |
| KL top-16 mediana / media / p95 | 0,01100 / 0,12676 / 0,57867 |
| Decodificacion C=1, d=3 | 39,30 tok/s codigo, 32,07 tok/s matematicas, 29,61 tok/s prosa |
| Decodificacion C=4 agregada | 44,41 tok/s (+91,8% frente a la configuracion inicial DualPerm-4b) |
| Prefill en frio a 4K / 8K / 16K / 32K | 575,2 / 572,8 / 551,7 / 498,5 tok/s |
| Aceptacion del borrador | 68,5% con d=3 |

## Requisitos de hardware

- Memoria unificada de 128 GB en AMD Strix Halo (gfx1151); el paquete residente ocupa 66,90 GB de un pool de 110 GB.
- Los pesos completos en disco suman 169,31 GB (157,68 GiB), por lo que se necesita almacenamiento NVMe para la tabla PLE de 102,40 GB, que se lee de forma indirecta desde disco.
- No cabe en GPU de consumo con VRAM dedicada de 24 GB ni en GPUs de centro de datos como A100 o H100 con 80 GB, dado el requisito de memoria unificada y de servidor Halogen especifico para gfx1151.
- Opciones de despliegue: imagen `ghcr.io/peonist-ai/halogen-flash-server:0.27.1` con el programa Loom 0.3.0 del repositorio peonist-ai/textiles; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento medido: 39,30 tok/s en decodificacion de codigo a C=1, 44,41 tok/s agregados a C=4 y entre 498,5 y 575,2 tok/s de prefill en contextos de 4K a 32K.
- La restauracion de cache en disco tarda 63 ms para 7.582 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Agnes-3.1-Pro-Halogen-Loom | No disponible (66,90 GB residentes; 169,31 GB en disco) | 131.072 | 39,30 tok/s C=1; 44,41 tok/s C=4 | Qwen Community License 1.0 | Hugging Face; requiere Halogen en gfx1151 |
| Agnes-AI/Agnes-3.1-Pro | No disponible | No disponible | No disponible | Qwen Community License 1.0 | Hugging Face |
| incoai/Qwen3.8-Flash-Next-DFlash2 | Borrador de 5 capas | No disponible | No disponible | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos frente a otros modelos de la misma categoria, por lo que la comparativa se limita a los artefactos referenciados por el autor.

## Limitaciones y advertencias

- El paquete solo contiene pesos preparados y requiere el programa Loom 0.3.0 y el servidor Halogen 0.27.1; no es un formato portable a vLLM, llama.cpp ni Ollama.
- Exclusivo de AMD Strix Halo (gfx1151): no hay soporte documentado para CUDA ni para otras arquitecturas.
- La licencia Qwen Community License 1.0 impone condiciones adicionales a las de Apache-2.0 y debe revisarse antes de uso comercial; el borrador DFlash2 es Apache-2.0.
- La tabla PLE de 102,40 GB se transmite desde NVMe en tiempo de ejecucion, lo que introduce dependencia de la velocidad del disco y de la memoria no residente.
- El delta de perplejidad de +0,725% en prosa, codigo y matematicas indica una degradacion pequena pero presente frente a la referencia BF16; en chat la perplejidad mejora (-12,23%), pero la mediana de KL top-16 de 0,011 y el p95 de 0,579 muestran colas no despreciables.
- No se documentan sesgos, cobertura de idiomas ni evaluaciones de seguridad.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- El repositorio no registra descargas ni likes en el momento de la consulta, lo que limita la validacion comunitaria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Quat3rnion/Agnes-3.1-Pro-Halogen-Loom
- Modelo base: https://huggingface.co/Agnes-AI/Agnes-3.1-Pro
- Borrador DFlash2: https://huggingface.co/incoai/Qwen3.8-Flash-Next-DFlash2
- Programa Loom: https://github.com/peonist-ai/textiles/tree/main/programs/Quat3rnion/agnes-3-1-pro
- Licencia: https://huggingface.co/Quat3rnion/Agnes-3.1-Pro-Halogen-Loom/blob/main/LICENSE
