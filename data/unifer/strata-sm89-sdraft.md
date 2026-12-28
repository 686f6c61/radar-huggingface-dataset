# unifer/strata-sm89-sdraft

## Resumen

`unifer/strata-sm89-sdraft` es un repositorio de ingenieria, no un modelo de pesos entrenado. Se trata de un arbol modificado del motor de inferencia Strata (MIT, commit base `bf17265`, rama `muse-glimmer15-sm86`) que anade "sdraft": una implementacion de decodificacion especulativa cuyo paso de aceptacion/rechazo reproduce de forma exacta la decodificacion con muestreo (no solo greedy) sobre Muse-Glimmer-1.5-30B.

El problema que resuelve es concreto: la mayoria de implementaciones de speculative decoding solo garantizan equivalencia con el decodificado serial en modo greedy, mientras que a temperaturas de chat los motores fusionados con CUDA graphs pierden exactitud por discrepancias en semantica de top-k, min_p, top-p y manejo de residuales. Este repositorio documenta los parches necesarios para que el muestreo especulativo sea matematicamente equivalente al serial (construccion de Leviathan et al. 2023) en un motor real, con resultados verificados en una gate de matematicas de 20 items.

Es relevante ahora porque incluye "recibos" (receipts) reproducibles, el diagnostico completo de un fallo de corrupcion aparente de memoria GPU que resulto ser un `sizeof(std::vector)` en el host, y un resultado negativo honesto sobre destilacion de drafters. El objetivo declarado es servir como receta reproducible para GPUs sm_89 (RTX 40-class) con 16 GB de VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Motor de inferencia Strata (C++/CUDA) con decodificacion especulativa; modelo objetivo Muse-Glimmer-1.5-30B y drafter DFlash2 |
| Parametros totales | El repositorio no es un modelo; el objetivo es Muse-Glimmer-1.5-30B (30 000 millones) y el drafter DFlash Q4_K |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible (se referencia una generacion de 5353 tokens completada correctamente) |
| Tipos de cuantizacion | GSQ-RCO GGUF IQ3_XXS para el modelo objetivo; Q4_K para el drafter; packed-int4 en el pack de pesos |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | GGUF (cuantizaciones GSQ-RCO); paquete `strata_pack` con packed-int4, mmproj y vector de refusal |

## Arquitectura y entrenamiento

El componente tecnico central es un motor de inferencia con pases fusionados y CUDA graphs ("fused CUDA-graph engine") al que se le anaden las garantias de muetreo especulativo exacto. Con distribucion objetivo `p` y distribucion del drafter `q`, se acepta el borrador con probabilidad `min(1, p/q)` y se anade el residual `(p - q)+` a la propuesta, que es la construccion estandar de speculative sampling (Leviathan et al. 2023, Chen et al. 2023). El trabajo del repositorio consiste en que un motor fusionado honre esa construccion de extremo a extremo: paridad de logits crudos, semantica de frontera identica en top-k/min_p/top-p respecto al sampler serial, residuales restringidos al soporte del sampler serial, una ruta correcta para temperatura 0 y un espejo en tiempo de recorrido para que el paso de verificacion lea el pool de candidatos del momento del borrado.

No hubo entrenamiento del modelo objetivo. Si existe un pipeline de destilacion del drafter en `tools/` (dump, project, train) que, segun el propio autor, no supero al drafter stock en la gate real y se publica como herramienta y resultado negativo (`docs/DISTILLATION.md`). La utilidad anadida es de sistemas: el knob `GLIMMER_DRAFT_TEMP` (temperatura del drafter desacoplada de la peticion, 0.35 recomendado), el modo serial forzado con `GLIMMER_NO_SAMPLED_DRAFT=1` y los checkpoints `WATCH` compilados para instrumentacion.

## Capacidades

- Decodificacion especulativa con muestreo exacto (equivalencia con decodificado serial a temperatura 1.0).
- Ruta greedy (temperatura 0) soportada, con ganancia de velocidad marginal pero nunca regresion.
- Desacoplamiento de temperatura del drafter respecto de la temperatura de la peticion.
- Servidor con endpoint compatible con OpenAI en el puerto 8090, `model: muse-glimmer`.
- Modos de ejecucion: `serial`, `sdraft`, `gate`, `serial-dump`, `sdraft-dump`.
- Herramientas de diagnostico: `GLIMMER_SDUMP*`, `GLIMMER_HEADDUMP`, `gguf_replay.py` en `tools/`.
- Instrumentacion de checkpoints activable en compilacion (`WATCH`) para aislar fallos entre dispositivos.
- No incluye capacidades multimodales en el motor descrito, aunque el pack de pesos referido incluye `mmproj`.

## Casos de uso

- Despliegue de chat con muestreo en GPU consumer: sobre una RTX 4080 de 16 GB, el modo `sdraft` pasa de 40 tok/s a 161 tok/s en decodificacion agrupada a temperatura 1.0 sin cambios en el resultado de la gate de calidad; util para servidores monousuario o de desarrollo.
- Validacion de motores de inferencia: la gate MATH-20 (18/20 idéntico, incluidos los mismos items incorrectos) sirve como test de regresion reproducible para verificar que una modificacion del sampler no altera la calidad.
- Integracion en un despliegue OpenAI-compatible existente: `scripts/serve_glimmer.sh` expone una API en el puerto 8090 con `model: muse-glimmer`, lo que permite sustituir un cliente existente sin cambiar la capa de aplicacion.
- Razonamiento largo en 16 GB: el repositorio documenta un item que en serial se truncaba o fallaba y que con `sdraft` se completa hasta 5353 tokens, escenario util para despliegues que han de sostener generaciones extensas con memoria ajustada.
- Generacion de prosa a temperatura 0.8 con desacoplamiento de temperatura del drafter: sube de 57,4 a 78,5 tok/s (+37%), adecuado para tareas de redaccion o resumen donde el modo greedy no es aceptable.
- Reproduccion de resultados en investigacion: `results/` contiene los JSON de gates y benchmarks, y `PATCHES.md` detalla el diagnostico del fallo de `sizeof` en el host; sirve como referencia auditada para quien depure un motor especulativo propio.
- Base para adaptar la receta a otras GPUs y modelos: la rama `muse-glimmer15-sm86` del motor y los scripts de build con `cmake` y `ninja` (bandera `GLIMMER_GGUF=ON`, arquitectura `sm_89`) son el punto de partida para portar el esquema a otras arquitecturas o sustituir el drafter.

## Benchmarks y rendimiento

Resultados publicados por el autor en RTX 4080 de 16 GB con Muse-Glimmer-1.5-30B GSQ-RCO IQ3_XXS y drafter DFlash Q4_K:

| Metrica | Serial | sdraft |
|---|---|---|
| Gate MATH-20, temp 1.0 | 18/20 | 18/20 (identico, mismos fallos) |
| Item de razonamiento largo | Truncado o fallo | Completa (5353 tokens) |
| Velocidad de decodificacion agrupada, temp 1.0 | 40 tok/s | 161 tok/s (4x) |
| Velocidad greedy | 253,8 tok/s | 260,6 tok/s (+2,7%) |
| Velocidad en prosa, temp 0.8 | 57,4 tok/s | 78,5 tok/s (+37%) |

No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval, GSM8K u otros estandares.

## Requisitos de hardware

- VRAM: orientado a un objetivo de 16 GB (RTX 4080); el pack de pesos completo ocupa aproximadamente 30 GiB en disco (vector de refusal, cuantizaciones GSQ-RCO, drafter, mmproj y packed-int4).
- GPU: compilacion dirigida a `sm_89` (gama RTX 40); no se documenta compatibilidad con A100, H100 ni RTX 3090.
- Cabe en GPU consumer: si, en RTX 4080 de 16 GB; el autor no declara soporte verificado para otras tarjetas.
- Sistema: x86_64 con WSL2 Ubuntu, CUDA 13 a nivel de usuario (`~/cuda13`), OpenSSL 3.4.1 (`~/openssl-local`) y un venv con las dependencias fijadas del motor.
- Despliegue: servidor propio del motor Strata con endpoint OpenAI-compatible en el puerto 8090; no se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Compilacion: `cmake` + `ninja` con `GLIMMER_GGUF=ON` y arquitectura `sm_89`.
- Rendimiento: 161 tok/s agrupados a temperatura 1.0 y 260,6 tok/s en greedy en RTX 4080; latencia no disponible.
- Limitacion de concurrencia: motor de peticion unica; el batching continuo existe aguas arriba pero no se ha probado en este arbol.

## Comparativa con modelos similares

| Proyecto | Tipo | Licencia | Objetivo de velocidad | Contexto | Convergencia exacta en muestreo | Disponibilidad |
|---|---|---|---|---|---|---|
| unifer/strata-sm89-sdraft | Arbol de motor modificado | MIT | 161 tok/s temp 1.0 en RTX 4080 | No disponible | Si, verificada con gate MATH-20 | Hugging Face y GitHub |
| Strata (alesha-pro, commit `bf17265`) | Motor base | MIT | No disponible | No disponible | No documentada en la informacion | GitHub |
| Receta Swift/Qwen (`MrFadiAi/qwen4-35b-a3b-16gb-recipe`) | Receta de servicio | No disponible | No disponible | No disponible | No documentada | GitHub y Hugging Face |
| `ISTA-DASLab/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF` | Repositorio solo de cuantizaciones | No disponible en la informacion | No aplica (pesos) | No disponible | No aplica | Hugging Face |

## Limitaciones y advertencias

- La ganancia en greedy o temperatura 0 es pequena (+2.7%): el peor caso para un drafter es la coincidencia de argmax. El beneficio real aparece en temperaturas de muestreo.
- El intento de destilacion del drafter (`tools/`) no supera al drafter stock en la gate real; se envia como herramienta y resultado negativo, no como mejora.
- Motor de peticion unica: el batching continuo existe aguas arriba pero no se ha probado en este arbol, lo que limita el uso en produccion con concurrencia.
- Requisitos de entorno muy especificos (WSL2, CUDA 13 a nivel de usuario, OpenSSL 3.4.1 y rutas fijas en `scripts/serve_glimmer.sh`); hay que editar rutas o crear enlaces simbolicos en `~/models/strata_pack` y `~/models/gsq-rco-gguf`.
- Los modelos no se distribuyen en el repositorio: hay que descargar un pack de aproximadamente 30 GiB.
- Idiomas soportados no declarados: no hay evaluacion multilingue publicada para el motor.
- No hay datos de sesgos ni evaluaciones de seguridad sobre este arbol; el pack objetivo incluye un vector de refusal, lo que implica que el comportamiento del modelo depende de los pesos y no del repositorio de motor.
- La licencia MIT cubre los cambios del proyecto (todo lo que hay en `engine/` mas alla de `bf17265`, `tools/`, `scripts/`, `docs/` y `results/`); el modelo objetivo tiene licencia Apache 2.0 y el drafter GGUF proviene del pack de alesha-pro, con sus propias condiciones.
- Licencia de uso comercial: MIT permite uso comercial para los cambios del repositorio, pero hay que verificar por separado las condiciones del modelo Muse-Glimmer-1.5-30B y del drafter DFlash antes de produccion.
- Riesgo de alucinacion: no evaluado en la informacion disponible; la gate de calidad se limita a 20 items de matematicas.

## Enlaces

- Hugging Face: https://huggingface.co/unifer/strata-sm89-sdraft
- Motor Strata (GitHub): https://github.com/alesha-pro/Strata
- Repositorio hermano (receta Swift/Qwen), GitHub: https://github.com/MrFadiAi/qwen4-35b-a3b-16gb-recipe
- Repositorio hermano (receta Swift/Qwen), Hugging Face: https://huggingface.co/unifer/qwen4-35b-a3b-16gb-recipe
- Pack de modelos Muse-Glimmer: https://huggingface.co/alesha-pro/Muse-Glimmer-1.5-30B-Uncensored-Strata
- Cuantizaciones GSQ-RCO GGUF: https://huggingface.co/ISTA-DASLab/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF
- Referencias de sampling especulativo: Leviathan et al. 2023; Chen et al. 2023 (enlaces no disponibles en la informacion proporcionada)
- Documentacion interna del repositorio: `PATCHES.md`, `docs/DISTILLATION.md`, `docs/IMATRIX_GAP.md`, `docs/RECEIPTS.md`
