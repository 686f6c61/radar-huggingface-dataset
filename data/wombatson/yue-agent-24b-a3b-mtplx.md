# Wombatson/yue-agent-24b-a3b-MTPLX

## Resumen

yue-agent-24b-a3b-MTPLX es una version podada y destilada de Qwen/Qwen4-35B-A3B orientada a tareas de agente en cantonés, chino y inglés. El autor (Wombatson) aplica poda REAP hasta dejar 160 expertos, un ajuste LoRA de destilación para el dominio Cantonés/Inglés y un empaquetado especifico para Apple Silicon con un techo de memoria unificada de 24 GB. Se distribuye mediante el motor MTPLX, que aporta kernels Hadamard `lut4_lm` y decodificacion especulativa con dos cabezales: el MTP integrado (`blk.40`) y un borrador DFlash2 de RadixArk.

El modelo resuelve un problema concreto: ejecutar un MoE de ~35B de parametros totales con ~3B activos (segun la nomenclatura `a3b` del base) en un Mac de 24 GB de memoria unificada, manteniendo el soporte de tool calling y razonamiento multi-paso heredado de los datasets de entrenamiento. La cuantizacion es mixta: expertos enrutados en 4 bits con grupo 32 (Lloyd-Max sobre transformada de Hadamard), proyecciones sensibles en 8 bits y proyecciones de hiperconexion/PLE en BF16, con la tabla de n-gramas PLE en 4 bits transmitida en streaming desde SSD.

Es relevante ahora porque demuestra una via practica de inferencia local para agentes bilingües cantonés/inglés en hardware de consumo, con aceleraciones medidas de hasta 1,81x en JSON de agente en inglés y 1,75x en Python sobre el Mac M6 de 24 GB, a cambio de perder las funciones de vision y de quedar atado al runtime MTPLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4MoeForConditionalGeneration (MoE disperso, 40 capas, atencion hibrida lineal/QSA + tabla de n-gramas PLE) |
| Parametros totales | No disponible de forma verificada; el nombre del repo indica 24B y el base se denomina Qwen4-35B-A3B (el recuento de parametros no esta verificado) |
| Parametros activos | No disponible de forma verificada (la nomenclatura `a3b` sugiere ~3B activos; sin verificar) |
| Longitud de contexto | 4096 tokens en los ejemplos de despliegue del autor (ventana configurada con `--context-window 4096`); maximo del base: no disponible |
| Tipos de cuantizacion | Mixta: expertos enrutados 4-bit/grupo 32 (lut4_lm Hadamard Lloyd-Max), proyecciones sensibles 8-bit/grupo 64 afin, hiperconexion y normas BF16, tabla PLE 4-bit/grupo 32 |
| Idiomas soportados | Cantonés (yue), chino (zh), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 28,3 GB; descarga total ~26 GiB); empaquetado MTPLX con sidecars `mtp.safetensors`, `ngram-table.safetensors` y carpeta `block_drafter/` |

## Arquitectura y entrenamiento

La arquitectura base es `Qwen4MoeForConditionalGeneration`: un transformer MoE de 40 capas con 160 expertos, 8 expertos activos por token, atencion hibrida que combina capas lineales con capas QSA y una tabla de n-gramas PLE. El autor aplica poda REAP sobre el modelo Qwen/Qwen4-35B-A3B y despues una destilacion con LoRA. Los pesos cuantizados usan una estrategia por capas: los 120 proyectos de expertos enrutados pasan a 4 bits con grupo 32 y transformada de Hadamard; QSA, expertos compartidos, embeddings y LM head se mantienen en 8 bits; las proyecciones de hiperconexion y las normas quedan en BF16.

El ajuste se realizo sobre una mezcla de datasets orientada a agentes, llamadas a herramientas y razonamiento: `NousResearch/hermes-function-calling-v1`, `nvidia/Nemotron-Agentic-v1`, `nvidia/Nemotron-Terminal-Corpus`, `zake7749/Qwen4-Max-Agentic-Trajectories`, `BlueIsGreen/Edge-Agent-Reasoning-WebSearch-260K`, `Qwen/WebWorldData`, `nvidia/Nemotron-Math-Proofs-v3-SFT`, `allenai/Dolci-Think-SFT-7B` y varios conjuntos de destilacion de razonamiento y programacion agentica. Para el multilingüismo cantonés/chino se usan `hon9kon9ize/yue-alpaca-chat`, `yentinglin/TaiwanChat` y `lianghsun/tw-instruct-500k`. No se documenta si hubo RLHF o DPO posterior, ni el numero total de tokens de entrenamiento.

La innovacion operativa es el empaquetado MTPLX: se incluye el cabezal MTP propio del modelo (`blk.40`) y un borrador de bloques DFlash2 de RadixArk para decodificacion especulativa paralela, ademas de una tabla PLE de 11,9 GiB que se transmite directamente desde SSD con 0 GiB de RAM cableada. El peso residente en texto queda en ~13,7 GiB, sin torre de vision, para caber bajo el limite Metal de 24 GB.

## Capacidades

- Generacion de texto en cantonés, chino e ingles, con enfasis en prosa cantonés mediante decodificacion autoregresiva.
- Razonamiento multi-paso y trazas intermedios (`think`), heredados de los datasets de razonamiento y destilacion.
- Tool calling / function calling, entrenado sobre `hermes-function-calling-v1`.
- Agentes de terminal y uso de herramientas: el entrenamiento incluye `Nemotron-Terminal-Corpus` y `Nemotron-Agentic-v1`.
- Generacion de codigo y salida JSON estructurada para agentes, con las mayores aceleraciones especulativas medidas.
- Razonamiento matematico y demostraciones, con `Nemotron-Math-Proofs-v3-SFT`.
- Capacidad de busesqueda web simulada en trayectorias de agente (`Edge-Agent-Reasoning-WebSearch-260K`, `WebWorldData`).
- Cambio de codigo (code-switching) entre cantonés y inglés tecnico.
- Sin vision: la torre multimodal se omite en este empaquetado.
- Decodificacion especulativa con dos mecanismos alternativos (MTP `blk.40` y DFlash2), conmutables en el motor MTPLX.

## Casos de uso

- Atencion al cliente en cantonés: se usa en decodificacion autoregresiva (`--speculation off --no-mtp`), que el autor recomienda para prosa cantonés pura por su tasa de aceptacion especulativa mas baja; el modelo maneja conversaciones multi-turno dentro de la ventana de 4096 tokens configurada.
- Agente de terminal autonomo: el entrenamiento con `Nemotron-Terminal-Corpus` y `Nemotron-Agentic-v1` permite tareas de edicion de ficheros y ejecucion de comandos en flujos multi-paso, usando el modo DFlash2 `M=4` (69,7 tok/s medidos en JSON de agente en ingles).
- Generacion y refactorizacion de codigo en local: Python rinde 67,04 tok/s con DFlash2 `M=4` frente a 38,35 tok/s en autoregresivo, lo que hace viable el ciclo editar-ejecutar en un portatil Apple Silicon de 24 GB.
- Integracion con APIs de herramientas mediante function calling: el ajuste sobre `hermes-function-calling-v1` y el borrador DFlash2 optimizado para JSON permiten emitir llamadas estructuradas en pipelines CI/CD sin servicio en la nube.
- Copiloto tecnico bilingüe en Hong Kong: el modelo soporta cambios de codigo entre cantonés e ingles tecnico (49,03 tok/s con DFlash2 `M=4`), util en equipos que documentan en cantonés y programan en ingles.
- Investigacion sobre cuantizacion y decodificacion especulativa: el empaquetado expone de forma reproducible kernels Hadamard `lut4_lm`, sidecar MTP y borrador DFlash2, lo que permite medir tasas de aceptacion por dominio e idioma.
- Asistencia a problemas matematicos y demostraciones: la inclusion de `Nemotron-Math-Proofs-v3-SFT` y de conjuntos de razonamiento destilado permite razonamiento extendido con etiquetas think, siempre que el contexto se mantenga dentro de los 4096 tokens configurados.

## Benchmarks y rendimiento

Mediciones publicadas por el autor en Apple M6 Mac mini con 24 GB de memoria unificada, en modo sin perdida y con `--ngram-table ssd`. Las cifras son velocidad de decodificacion en tokens por segundo, no puntuaciones de calidad.

| Prompt | Baseline (AR) | MTP `blk.40` | DFlash2 (auto [4,8]) | DFlash2 (M=4) |
|---|---:|---:|---:|---:|
| Cantones / chino tradicional de HK | 38,98 tok/s | 32,03 tok/s (AL 1,29; 14,1 %) | 30,02 tok/s (AL 1,24; 7,6 %) | 32,03 tok/s (AL 1,26; 8,7 %) |
| JSON agentico en ingles | 38,61 tok/s | 60,06 tok/s (AL 2,52; 67,1 %) | 69,72 tok/s (AL 2,75; 58,4 %) | 69,74 tok/s (1,81x) |
| Programacion en Python | 38,35 tok/s | 54,12 tok/s (AL 2,21; 61,5 %) | 65,91 tok/s (AL 2,56; 52,0 %) | 67,04 tok/s (1,75x) |
| Code-switching cantonés + ingles | 38,33 tok/s | 42,24 tok/s (AL 1,71; 32,3 %) | 48,88 tok/s (AL 1,89; 29,8 %) | 49,03 tok/s (1,28x) |
| Media de decodificacion | 38,57 tok/s | 47,11 tok/s (1,22x) | 53,63 tok/s (1,39x) | 54,46 tok/s (1,41x) |

AL indica factor de aceptacion del mecanismo especulativo y el porcentaje la fraccion de tokens aceptados. No se publican resultados de MMLU, HumanEval, GSM8K ni evaluaciones equivalentes en la informacion disponible.

## Requisitos de hardware

- Memoria unificada: 24 GB o superior en Apple Silicon; el peso residente en modo texto es de ~13,7 GiB y la descarga total ronda los 26 GiB.
- Tabla PLE: 11,9 GiB en disco, transmitida en streaming con `--ngram-table ssd`, sin RAM cableada asociada.
- Sidecars: `mtp.safetensors` ocupa 373 MiB y el borrador DFlash2 en `block_drafter/` ocupa 754 MiB (auto-cuantizado en carga por MTPLX).
- No se contempla GPU NVIDIA en este empaquetado: los kernels Hadamard `lut4_lm` y el esquema de sidecars requieren el motor MTPLX sobre MLX.
- Despliegue: exclusivamente `mtplx serve`; no es compatible con `mlx-lm` independiente ni con Unsloth Desktop. Para Unsloth Desktop, `mlx-vlm` u oMLX el autor remite al repo hermano `yue-agent-22b-a3b-MLX-4bit`.
- En Macs de 24 GB hay que forzar `--speculation block-drafter` de forma explicita, porque `--speculation auto` solo activa DFlash2 con 36 GB o mas de RAM.
- Rendimiento esperado: entre 38 y 70 tok/s segun modo de especulacion y dominio, medido en M6 Mac mini de 24 GB; latencia de primer token no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Ejecucion local |
|---|---|---|---|---|
| Wombatson/yue-agent-24b-a3b-MTPLX | ~24B declarados en el nombre (no verificado), 160 expertos, 8 activos, 40 capas | 4096 en los ejemplos del autor | Apache-2.0 | Apple Silicon 24 GB con MTPLX |
| Qwen/Qwen4-35B-A3B (base) | 35B totales con ~3B activos segun nomenclatura (no verificado) | No disponible | No disponible en esta ficha | Requiere mayor huella de memoria; sin empaquetado MTPLX |
| RadixArk/Qwen4-35B-A3B-Dflash2 | Borrador de bloques, 754 MiB en BF16 en este repo | No aplica | Apache-2.0 | Se usa como componente dentro de MTPLX |
| Wombatson/yue-agent-22b-a3b-MLX-4bit | Variante 4-bit del mismo ajuste | No disponible | No disponible en esta ficha | Para Unsloth Desktop, `mlx-vlm` y oMLX |

No se dispone de datos de benchmarks de calidad para comparar el ajuste con los modelos base o con alternativas de la misma categoria; las unicas cifras comparativas son las de velocidad del propio autor frente a su modo autoregresivo.

## Limitaciones y advertencias

- Solo es ejecutable con el motor `mtplx`; usar `mlx-lm`, TGI, vLLM, Ollama o llama.cpp no es viable con este empaquetado.
- La decodificacion especulativa degrada el rendimiento en cantonés puro: DFlash2 auto baja a 30,02 tok/s frente a 38,98 tok/s en autoregresivo, con aceptacion del 7,6 %.
- La ventana de contexto usada en los ejemplos es de 4096 tokens; el maximo soportado por el base no se documenta, lo que limita tareas con historicos largos.
- Sin vision: la torre multimodal se omite de forma deliberada, por lo que tareas de imagen no son posibles.
- La cobertura multilingüe se restringe a cantonés, chino e ingles; cualquier otro idioma queda fuera del ajuste documentado.
- Riesgo de alucinacion: no se publican evaluaciones de fidelidad ni tasas de alucinacion, y el modelo se ha destilado sobre datos sinteticos de razonamiento y trayectorias de agente.
- Los datos de rendimiento proceden de una unica plataforma (Apple M6 Mac mini de 24 GB) y de cuatro prompts; no hay mediciones en otros chips.
- El recuento de parametros no esta verificado por Hugging Face, y el nombre del repo (24b) difiere del base (35B), por lo que el tamano real debe tomarse con cautela.
- El repo tiene 42 descargas y 0 likes, sin evaluaciones independientes publicadas; el empaquetado y las mediciones provienen solo del autor (unico punto de referencia).
- Licencia Apache-2.0 heredada del base y del borrador DFlash2, sin restricciones adicionales documentadas para uso comercial; conviene verificar igualmente los terminos del modelo base Qwen4-35B-A3B antes de distribuirlo.
- Los datasets de destilacion incluyen fuentes de terceros con terminos propios; el autor no documenta revision legal de la mezcla de SFT.

## Enlaces

- Repo Hugging Face: https://huggingface.co/Wombatson/yue-agent-24b-a3b-MTPLX
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Borrador DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor de inferencia MTPLX: https://github.com/youssofal/mtplx
