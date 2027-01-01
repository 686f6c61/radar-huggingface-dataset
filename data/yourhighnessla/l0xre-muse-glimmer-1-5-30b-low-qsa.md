# YourHighnessLA/L0xRE-Muse-Glimmer-1.5-30B-Low-QSA

## Resumen

L0xRE-Muse-Glimmer-1.5-30B-Low-QSA es una cuantizacion GGUF de Muse Glimmer 1.5 30B publicada por YourHighnessLA bajo el runtime propietario L0xRE-NEXT v0.3.3 (V3). El artefacto empaqueta el modelo objetivo en un unico fichero de 10,02 GiB (8,99 GiB de trunk y cabeza en GPU, 1,03 GiB de `token_embd.weight` en CPU) con un esquema de cuantizacion hibrido PAIR1-W18/W16 de 1/8 bpw y un promedio de 2,6491 bpw en el trunk, orientado a un perfil de 12 GB de VRAM.

El modelo esta disenado para ejecutarse en GPUs de consumo: el perfil `glimmer-low` soporta tarjetas de 12 GB o superiores, incluido `--fanout 4` en una RTX 3060 de 12 GB con `-ub 512`, y un servicio de 16 slots preparado para fanout en GPUs de 24 GB o mas. Incluye un draft especulativo DFlash2 en INT4-Q4_K (`n_max=7`, arboles de cuatro ramas) y un proyector de vision bajo demanda, lo que anade decodificacion especulativa y capacidad multimodal sobre el modelo base.

Su relevancia actual radica en que compite en el tramo de ~10 GB de pesos en GPU contra cuantizaciones de Unsloth e ISTA-DASLab, con resultados publicados en el benchmark N/150 sobre una RTX 4090 y velocidades sostenidas de 236,0 tok/s (low) y 193,3 tok/s (xhigh).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformer con trunk ESCHA `escha_version=2` y proyector de vision; modelo base Muse Glimmer 1.5 30B) |
| Parametros totales | 7.041.373.709 (metadatos del Hub); etiqueta nominal 30B en el nombre del modelo |
| Parametros activos | no disponible |
| Longitud de contexto | 512k (etiqueta `512k-context`); benchmarks ejecutados con `-c 131072` |
| Tipos de cuantizacion | GGUF PAIR1-W18/W16, 1/8 bpw, promedio de trunk 2,6491 bpw; draft DFlash2 en INT4-Q4_K-v2; KV en GPU `q8_0` |
| Idiomas soportados | no disponible |
| Licencia | other (no se detallan terminos en la informacion disponible) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La informacion disponible describe el artefacto como una cuantizacion QSA de nivel 12 GB del modelo Muse Glimmer 1.5 30B, con un trunk ESCHA `escha_version=2` cuantizado con PAIR1-W18/W16. El runtime separa el `token_embd.weight` de 1,03 GiB en CPU RAM y mantiene 8,99 GiB de trunk y cabeza en GPU, lo que reduce la huella de VRAM frente a cuantizaciones donde las tablas de embeddings residen integramente en GPU. El modelo incorpora un draft especulativo DFlash2 en INT4-Q4_K-v2 con `n_max=7` y arboles de cuatro ramas, y un proyector de vision activado bajo demanda.

No se proporcionan en la informacion disponible datos sobre el corpus de entrenamiento, el numero de tokens, la composicion del dataset ni si se aplico RLHF o DPO. La innovacion tecnica destacable reside en el stack de cuantizacion y servido: cuantizacion ESCHA de 1/8 bpw con paridad verificada frente a BF16 (WikiText-2 65K, KLD medio 0,04771; Top-1 91,69%; PPL 8,5610; Mixed 65K KLD medio 0,03042; Top-1 94,44%; PPL 3,9813), paridad exacta de PPL en runtime C++ (`8,5490`, |ΔPPL| = 0,0120) y decodificacion especulativa con aceptacion DFlash2 del 55,27% (low) y 44,70% (xhigh).

## Capacidades

- Generacion de texto conversacional y razonamiento en dos niveles de esfuerzo (`low` y `xhigh`).
- Decodificacion especulativa integrada mediante DFlash2, con arboles de cuatro ramas y `n_max=7`.
- Capacidad multimodal con proyector de vision bajo demanda (verificacion `vision smoke PASS`).
- Contexto largo: la etiqueta indica 512k, con verificaciones de aguja en chat de 17.243 tokens y aguja en texto plano superadas.
- Capacidades de agente y CLI: el benchmark N/150 incluye categorias `CLI`, `HA` y `Non-CLI`, con 33/110 y 103/110 respectivamente en el perfil `low`.
- Integracion compatible con endpoints (`endpoints_compatible` en los tags del Hub).
- Verificacion anti-bucle: 36/36 sin bucles en la prueba `loop_gate_v3_low.json`.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponible.

## Casos de uso

- Asistencia conversacional en estaciones de trabajo con 12 GB de VRAM: el perfil `glimmer-low` permite ejecutar el modelo en una RTX 3060 de 12 GB con `-ub 512` y `--fanout 4`, alcanzando 131,3 t/s agregados en codigo, lo que lo hace apto para asistentes interactivos locales.
- Servicio multiusuario en GPU de 24 GB: el perfil por defecto de 16 slots preparado para fanout y los 236,0 tok/s sostenidos en RTX 4090 permiten atender varias sesiones concurrentes con KV `q8_0` en GPU.
- Analisis de documentos extensos: la ventana declarada de 512k y las pruebas de aguja superadas con 17.243 tokens habilitan resumen y preguntas sobre contratos, informes o expedientes largos sin troceado agresivo.
- Automatizacion de tareas de linea de comandos: la categoria `CLI` evaluada en N/150 (33/110 en `low`) indica uso viable como asistente de shell y generador de scripts en flujos de operaciones.
- Pipelines con entrada visual: el proyector de vision bajo demanda permite procesar capturas, diagramas o documentos escaneados sin cargar el proyector hasta que se necesita, ahorrando VRAM en el resto de peticiones.
- Razonamiento de mayor esfuerzo en entornos de investigacion: el modo `xhigh` alcanza 134/150 en N/150 con 193,3 tok/s sostenidos, adecuado para tareas de evaluacion y generacion de codigo donde prima la precision sobre el coste en tokens.
- Despliegue en entornos con RAM de CPU disponible: al mantener `token_embd.weight` (1,03 GiB) en CPU, encaja en configuraciones donde la VRAM es el cuello de botella y la memoria del sistema es abundante.

## Benchmarks y rendimiento

Los datos publicados corresponden al benchmark Club 3090 / BenchLocal 0.11.0 (150 escenarios), ejecutado en una RTX 4090 de 24 GB con CUDA 13.3, runtime L0xRE v0.3.3 `sm_89`, KV `q8_0` en GPU con `-c 131072`, `temp=1.0` y draft DFlash2 INT4-Q4_K-v2 identico.

Esfuerzo `low` (7 variantes):

| Modelo | GB en fichero | GB en GPU | Pass@1 | Pass@3 | Core6 /90 | Total tok | Tok/P@1 | tok/s medios | Acept. DFlash2 | Tiempo |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Unsloth UD-Q3_K_XL | 14,12 | 13,35 | 136/150 (90,7%) | 139/150 | 86 | 63.331 | 465,7 | 179,8 | 53,19% | 812 s |
| L0xRE V3-Low | 10,75 | 9,65 | 133/150 (88,7%) | 139/150 | 84 | 57.083 | 429,2 | 236,0 | 55,27% | 725 s |
| L0xRE V3-Mid-v2 | 14,55 | 13,12 | 131/150 (87,3%) | 139/150 | 86 | 57.032 | 435,4 | 204,5 | 55,70% | 856 s |
| ISTA IQ3_S | 13,44 | 10,75 | 131/150 (87,3%) | 138/150 | 82 | 60.612 | 462,7 | 179,5 | 55,26% | 776 s |
| ISTA IQ3_XXS | 12,63 | 9,94 | 131/150 (87,3%) | 137/150 | 83 | 62.612 | 478,0 | 175,9 | 55,73% | 805 s |
| ISTA IQ2_S | 11,81 | 9,12 | 130/150 (86,7%) | 137/150 | 86 | 58.493 | 449,9 | 166,7 | 53,56% | 788 s |
| Unsloth UD-IQ2_XXS | 10,74 | 10,15 | 130/150 (86,7%) | 137/150 | 83 | 62.928 | 484,1 | 166,5 | 53,28% | 806 s |

Esfuerzo `xhigh` (5 variantes):

| Modelo | GB en fichero | GB en GPU | Pass@1 | Pass@3 | Δ vs low | Core6 /90 | Total tok | tok/s medios | Acept. DFlash2 | Tiempo |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| L0xRE V3-Low | 10,75 | 9,65 | 134/150 (89,3%) | 137/150 | +1 | 88 | 231.818 | 193,3 | 43,44% | 1.691 s |
| ISTA IQ3_XXS | 12,63 | 9,94 | 131/150 (87,3%) | 140/150 | +0 | 87 | 221.154 | 144,1 | 43,71% | 2.041 s |
| L0xRE V3-Mid-v2 | 14,55 | 13,12 | 129/150 (86,0%) | 138/150 | -2 | 88 | 217.510 | 170,6 | 44,70% | 1.792 s |
| Unsloth UD-Q3_K_XL | 14,12 | 13,35 | 129/150 (86,0%) | 137/150 | -7 | 87 | 212.463 | 155,3 | 44,40% | 1.883 s |
| Unsloth UD-IQ2_XXS | 10,74 | 10,15 | 127/150 (84,7%) | 135/150 | -3 | 88 | 216.294 | 140,4 | 43,87% | 2.104 s |

Otras metricas publicadas: 17.243 tokens en prueba de aguja en chat (PASS), aguja en texto plano (PASS), verificacion de vision (PASS), 0 bucles en 36/36 pruebas. En `sm_86`/`sm_89`: RTX 3060 con codigo 79,2 t/s y `--fanout 4` 131,3 t/s agregados (+13,1% frente a V2-Low); RTX 4090 `mprof N=4` 406,3 t/s y `--fanout 4` 357,8 t/s agregados (+6,5% frente a V2-Low).

## Requisitos de hardware

- VRAM estimada: 8,99 GiB para trunk y cabeza en GPU, mas 1,03 GiB de `token_embd.weight` en CPU RAM; en RTX 4090 el consumo medido es de 12.726 MiB (low) y 16.034 MiB para la variante Mid-v2.
- GPU recomendadas: RTX 4090 (24 GB) para el perfil completo con 16 slots; RTX 3060 12 GB para el perfil `glimmer-low` con `-ub 512`.
- Compatibilidad consumer: si, en GPUs de 12 GB o superiores; el repo declara soporte explicito de `sm_86` y `sm_89`.
- Opciones de despliegue: runtime L0xRE-NEXT v0.3.3 o superior (requerido por el artefacto V3, `v0.3.2+` segun la seccion de artefactos) con perfil `glimmer-low`; compatibilidad con otros motores GGUF como llama.cpp, Ollama, vLLM o TGI: no disponible.
- Latencia y throughput: 236,0 tok/s en `low` y 193,3 tok/s en `xhigh` sobre RTX 4090; 131,3 t/s agregados en RTX 3060 con `--fanout 4`; 406,3 t/s en `mprof N=4` sobre RTX 4090.
- Almacenamiento: el repositorio ocupa 38,7 GB; el fichero principal del modelo mide 10.754.622.272 bytes y el draft DFlash2 1.780.146.592 bytes.

## Comparativa con modelos similares

| Modelo | GB en GPU | Pass@1 (low) | Pass@1 (xhigh) | tok/s (low / xhigh) | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| L0xRE V3-Low (este) | 9,65 | 133/150 | 134/150 | 236,0 / 193,3 | other | GGUF en Hugging Face |
| Unsloth UD-Q3_K_XL | 13,35 | 136/150 | 129/150 | 179,8 / 155,3 | no disponible | GGUF en Hugging Face |
| ISTA IQ3_XXS | 9,94 | 131/150 | 131/150 | 175,9 / 144,1 | no disponible | GGUF en Hugging Face |
| ISTA IQ2_S | 9,12 | 130/150 | no evaluado en xhigh | 166,7 / no disponible | no disponible | GGUF en Hugging Face |

La comparativa se realiza a igualdad de GB de pesos en GPU, no de tamano de fichero, porque la ubicacion del `token_embd.weight` varia entre editores (2,69 GB en BF16 para ISTA, 1,03-1,33 GB en L0xRE y 0,58-0,76 GB en Unsloth).

## Limitaciones y advertencias

- Licencia `other`: no se detallan los terminos en la informacion disponible, por lo que el uso comercial requiere revisar el texto de licencia del repositorio antes de desplegar.
- Dependencia de un runtime propietario: el artefacto V3 exige L0xRE-NEXT v0.3.2 o superior; no hay informacion sobre su funcionamiento en motores GGUF estandar.
- Los parametros de pesos del Hub (7.041.373.709) no coinciden con la etiqueta nominal 30B del nombre; conviene verificar el modelo base antes de asumir un tamano concreto.
- Idiomas soportados no disponibles: no se puede garantizar calidad multilingue fuera del idioma de evaluacion.
- Riesgo de alucinacion no cuantificado en la informacion disponible; las metricas publicadas son de tareas y agujas, no de fidelidad factual.
- Las pruebas de contexto largo se verificaron con agujas de 17.243 tokens y benchmarks con `-c 131072`, no a los 512k declarados en la etiqueta.
- El rendimiento depende del draft DFlash2: la aceptacion baja del 55,27% en `low` al 44,70% en `xhigh`, lo que reduce la ganancia especulativa en razonamiento profundo.
- Las cifras de rendimiento proceden del autor del modelo y de su propio runtime; no se han publicado replicaciones independientes en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/YourHighnessLA/L0xRE-Muse-Glimmer-1.5-30B-Low-QSA
- Metodologia y tablas completas del benchmark N/150: https://github.com/seanyourhighness/L0xRE-Runtime/blob/main/docs/BENCHMARKS-N150.md
- Repositorio del runtime: https://github.com/seanyourhighness/L0xRE-Runtime
- Otros enlaces (papers, blogs, demos): no disponible
