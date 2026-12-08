# wolfiesch/Qwen4-35B-A3B-omp-v3-mtp-GGUF

## Resumen

Qwen4-35B-A3B OMP v3 Tuned MTP Draft Head es un cabezal de prediccion multi-token (MTP) afinado, publicado por el usuario wolfiesch, que sustituye al cabezal MTP original del modelo base Qwen/Qwen4-35B-A3B. No es un modelo generativo autonomo: es un modelo borrador (draft model) de 0,86B de parametros destinado a decodificacion especulativa, afinado contra los estados ocultos de una LoRA concreta (wolfiesch/Qwen4-35B-A3B-omp-v3-lora) que opera con el agente de codificacion oh-my-pi (OMP).

Su relevancia es practica: al verificar la decodificacion especulativa cada token contra el modelo troncal, la salida generada es matematicamente identica (se verificaron 60/60 completaciones greedy identicas), de modo que solo cambia la velocidad de decodificacion. El cabezal mejora la tasa de aceptacion del borrador de 0,5114 a 0,7528 en la evaluacion en vivo con llama.cpp sobre Q4_K_M, lo que se traduce en un incremento de rendimiento de aproximadamente el 24% frente a la media del cabezal original.

El modelo se distribuye en formato GGUF (Q4_K_M, Q8_0 y BF16) para llama.cpp y como safetensors BF16 con los 31 tensores mtp.* para motores de inferencia en GPU. La licencia es Apache-2.0, igual que el modelo base. El repositorio ocupa 8,8 GB e incluye todos los artefactos del cabezal borrador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabezal MTP (multi-token prediction) sobre transformer MoE Qwen4; fusion, mixers de hiper-conexion, self-attention y experto compartido |
| Parametros totales | 858,6M en el cabezal MTP (1.875.743.488 segun safetensors del repo, incluyendo artefactos); 0,86B de pesos mtp.* |
| Parametros activos | 51,5M entrenables (parametros no-expertos); expertos enrutados y router congelados |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q8_0, BF16 (GGUF); BF16 safetensors |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) y safetensors BF16 (31 tensores mtp.*) |

## Arquitectura y entrenamiento

El cabezal MTP es un modulo de prediccion multi-token que se acopla al modelo troncal Qwen4-35B-A3B (arquitectura MoE) para proponer varios tokens por paso de decodificacion, que el tronco verifica despues. El cabezal contiene 31 tensores mtp.* (0,86B de parametros) e incluye fusion, mixers de hiper-conexion, self-attention y un experto compartido. En el ajuste se entrenaron unicamente los parametros no-expertos (51,5M de 858,6M), manteniendo congelados los expertos enrutados y el router.

El entrenamiento partio de estados ocultos pre-mixer y logits del tronco extraidos de los pesos bf16 fusionados de v3t-mask. Se usaron 470 trayectorias de codificacion de OMP depuradas de datos privados (389 base + 81 de evaluacion v3t-mask; 248 de entrenamiento, 74 de validacion y 148 de test, divididas de forma determinista por tarea; 696.545 tokens generados) y se verifico que no hubiera filtraciones de privacidad ni errores de estructura. El ajuste se realizo con `train.py --train nonexpert --lr 2e-5 --kl 0.5`, duro 1,58 horas y costo 9,15 USD en una H200, con el mejor checkpoint en la epoca 3 segun tokens por ronda de validacion. La innovacion clave es la decodificacion especulativa con verificacion exacta: al validarse cada token contra el tronco, la salida no cambia y solo mejora la velocidad.

## Capacidades

- Decodificacion especulativa como modelo borrador: propone tokens que el tronco Qwen4-35B-A3B verifica, acelerando la decodificacion sin alterar la salida.
- Compatibilidad con llama.cpp (Linux CUDA/ROCm/Vulkan/CPU, Windows, macOS Metal) a partir de la build b12973, que incluye soporte qwen4_moe y draft-mtp.
- Compatibilidad con motores de inferencia en GPU mediante el fichero safetensors BF16 con los tensores mtp.*.
- Diseno orientado a cargas de codificacion agentica (agentic coding) y al agente oh-my-pi (OMP).
- No realiza generacion de texto por si mismo: depende del modelo troncal Qwen4-35B-A3B y de la LoRA omp-v3 emparejada.
- No soporta tool calling, vision, audio ni modo thinking de forma autonoma; esas capacidades pertenecen al modelo troncal.
- Idioma de entrenamiento: ingles.

## Casos de uso

- Aceleracion de agentes de codificacion en local: combinado con Qwen4-35B-A3B Q4_K_M y la LoRA omp-v3, reduce el tiempo de pared de sesiones de codificacion de un solo usuario entre 1,7x y 2,5x, gracias a la menor cantidad de tokens borrador y a la mayor tasa de aceptacion.
- Servidores llama.cpp en estaciones de trabajo: con el fichero Q8_0 (1,9 GB) se obtiene alta precision del borrador en GPUs de estacion de trabajo, manteniendo la salida greedy identica al tronco.
- Despliegue en macOS con Metal: el GGUF Q4_K_M (1,3 GB) funciona en Apple Silicon; en un M5 Pro de 64 GB se midieron 51,47 tok/s frente a 41,37 tok/s de media del cabezal original.
- Inferencia en GPU con motores propios: el fichero mtp-v3t-mask.safetensors (1,6 GB, BF16) permite integrar el cabezal en servidores GPU personalizados o generar cuantizaciones propias.
- Reduccion de coste en pipelines de generacion larga: al disminuir los tokens borrador por ronda (de 7.969 a 6.202 en la prueba en vivo), baja el computo de verificacion y el coste por token generado en produccion.
- Evaluacion y benchmarking de decodificacion especulativa: sirve como referencia reproducible para medir tasas de aceptacion y ganancias de rendimiento con draft-mtp en llama.cpp.
- Entornos sin GPU dedicada: al ejecutarse en llama.cpp sobre CPU, permite usar decodificacion especulativa en equipos sin acelerador, aunque el tronco de 35B condiciona los requisitos de memoria.

## Benchmarks y rendimiento

Evaluacion offline retenida (148 secuencias de test, estados del tronco bf16 fusionados v3t-mask):

| Metrica | Cabezal MTP original | Cabezal afinado v3t-mask | Ganancia (IC bootstrap 95%) |
|---|---|---|---|
| Acuerdo paso 1 / paso 2 / paso 3 | 0,853 / 0,538 / 0,299 | 0,853 / 0,809 / 0,754 | +0,1 / +27,1 / +45,5 pts |
| Aceptacion simulada (n_max=3) | 0,4731 | 0,6539 | +18,07 pts [+17,46, +18,64] |
| Tokens simulados por ronda de borrador | 2,419 | 2,962 | +22,4% (+0,542 tok/ronda) |

Benchmark en vivo con llama.cpp Q4_K_M (Apple M5 Pro 64 GB, LoRA v3t-mask activa, 60 turnos de agente retenidos, orden A-B-A, decodificacion greedy, `--spec-draft-n-max 3`, 6.800 tokens generados por brazo):

| Ejecucion | Texto greedy identico | Aceptados / borradorados | Aceptacion | Rendimiento de decodificacion |
|---|---|---|---|---|
| shipped1 (antes) | 60 / 60 | 4.075 / 7.969 | 0,5114 | 46,05 tok/s |
| matched (este cabezal) | 60 / 60 | 4.669 / 6.202 | 0,7528 (+24,15 pts [+22,1, +26,3]) | 51,47 tok/s |
| shipped2 (despues) | 60 / 60 | 4.075 / 7.969 | 0,5114 | 36,68 tok/s |

Resultados adicionales: 22,2% menos tokens borrador (7.969 a 6.202) con salida greedy identica; +24,4% de velocidad de decodificacion frente a la media A-B-A del cabezal original (41,37 tok/s). El modelo base emparejado con la LoRA alcanza 372/500 = 74,4% en SWE-bench Verified.

## Requisitos de hardware

- VRAM del cabezal borrador: 1,3 GB (Q4_K_M), 1,9 GB (Q8_0) y 3,6 GB (BF16) en GGUF; 1,6 GB en safetensors BF16.
- Requisitos del tronco: el modelo Qwen4-35B-A3B (MoE de 35B totales, 3B activos) domina el consumo de memoria; el cabezal anade una fraccion pequena sobre ese total.
- GPU recomendadas: H200 para entrenamiento (1,58 h, 9,15 USD); para inferencia, cualquier GPU compatible con llama.cpp (CUDA, ROCm, Vulkan) o Apple Silicon con Metal. En la prueba en vivo se uso un Apple M5 Pro de 64 GB.
- Cabe en GPU de consumo: el cabezal si; el tronco Q4_K_M requiere comprobar la memoria disponible segun el backend y la configuracion de offload.
- Opciones de despliegue: llama.cpp (build b12973 o superior, con qwen4_moe y draft-mtp), llama-server con `--spec-type draft-mtp --spec-draft-n-max 3 --jinja`, y motores de GPU mediante el safetensors BF16.
- Rendimiento medido: 51,47 tok/s de decodificacion en M5 Pro 64 GB con Q4_K_M; la profundidad de borrador mas rapida medida fue n_max=3.
- Nota termica: la ejecucion shipped2 mostro 36,68 tok/s frente a 46,05 tok/s de shipped1, lo que indica sensibilidad al estado termico del equipo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B OMP v3 MTP (este) | 0,86B en cabezal MTP; 51,5M entrenables | no disponible | Aceptacion 0,7528 en vivo; 51,47 tok/s en M5 Pro | apache-2.0 | Hugging Face (GGUF y safetensors) |
| Cabezal MTP original de Qwen4-35B-A3B | 0,86B | no disponible | Aceptacion 0,5114 en vivo; 41,37 tok/s de media A-B-A | apache-2.0 | Incluido con el modelo base |
| Cabezal MTP de ggml-org (mtp-Qwen4-35B-A3B-Q4_K_M.gguf) | no disponible | no disponible | no disponible | no disponible | GGUF en el ecosistema ggml-org |

## Limitaciones y advertencias

- No es un modelo generativo autonomo: requiere el tronco Qwen4-35B-A3B y, para obtener las ganancias reportadas, la LoRA omp-v3 emparejada.
- Las mejoras de aceptacion y velocidad se midieron con esa combinacion concreta (tronco + LoRA + OMP); con otros ajustes o prompts los resultados pueden diferir.
- Solo se declara soporte de ingles; no hay datos sobre otros idiomas.
- Longitud de contexto no disponible en la informacion proporcionada.
- Requiere llama.cpp b12973 o superior con soporte qwen4_moe y draft-mtp; versiones anteriores no cargaran el cabezal.
- El rendimiento depende del estado termico del equipo: la propia model card muestra una caida de 46,05 a 36,68 tok/s entre ejecuciones del mismo cabezal.
- El entrenamiento uso 470 trayectorias de codificacion depuradas; el dominio esta acotado a codificacion agentica y puede no generalizar a otras tareas.
- Riesgo de alucinacion: no aplica al cabezal en si, porque la verificacion contra el tronco garantiza salida identica; el riesgo es el del modelo troncal.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia Apache-2.0, permisiva para uso comercial, sujeta a los terminos del modelo base.

## Enlaces

- Hugging Face del cabezal: https://huggingface.co/wolfiesch/Qwen4-35B-A3B-omp-v3-mtp-GGUF
- LoRA emparejada: https://huggingface.co/wolfiesch/Qwen4-35B-A3B-omp-v3-lora
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio con codigo, pipeline de exportacion y writeup: https://github.com/wolfiesch/omp-lora
- Agente oh-my-pi (OMP): https://github.com/can1357/oh-my-pi
