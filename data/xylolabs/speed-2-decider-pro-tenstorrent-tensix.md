# Xylolabs/Speed-2-Decider-Pro-Tenstorrent-Tensix

## Resumen
Speed-2-Decider-Pro-Tenstorrent-Tensix es una version cuantizada del modelo sKT-Ai-Labs/Speed-2-Decider-Pro preparada por Xylolabs para ejecutarse en aceleradores Tenstorrent Tensix (Wormhole y Blackhole). El modelo base se ha remapeado sin perdidas a la arquitectura MixtralForCausalLM, una red de mezcla de expertos (MoE) con 12 capas, 32 expertos y enrutamiento top-2, con embeddings en BF16 sin atar (tie_word_embeddings = false).

El valor principal de esta ficha es que ofrece pesos listos para el stack tt-metal/ttnn con cuantizacion de punto flotante por bloques (block-floating-point): formato bfloat8_b para atencion y expertos enrutados, y bfloat4_b mediante GPTQ para los expertos enrutados en la variante mas compacta. El repositorio ocupa 2,1 GB e incluye dos carpetas de pesos empaquetados (bfp8-packed de 1,208 GB y bfp4-packed de 0,906 GB) junto con un calibration_params.json para el proceso de cuantizacion.

Es relevante porque demuestra un flujo reproducible de cuantizacion especifica para hardware NPU de Tenstorrent, con metricas de degradacion medidas (KL frente a BF16 y acuerdo en decisiones tipadas), lo que permite evaluar el compromiso entre tamaño y fidelidad antes de desplegar en produccion sobre Blackhole o Wormhole.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MixtralForCausalLM (MoE transformer), 12 capas, 32 expertos, top-2 |
| Parametros totales | no disponible |
| Parametros activos | top-2 de 32 expertos por capa (numero exacto de parametros activos no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP8 (bfloat8_b en atencion y expertos enrutados; router, normas y embeddings en bf16) y BFP4 (bfloat4_b GPTQ en expertos enrutados, atencion en bfloat8_b, resto bf16) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en carpetas bfp8-packed y bfp4-packed; desempaquetado a BF16 mediante tensix-bfp-gptq |

## Arquitectura y entrenamiento
El modelo base sKT-Ai-Labs/Speed-2-Decider-Pro se remapea de forma sin perdidas a MixtralForCausalLM con 12 capas, 32 expertos y seleccion top-2, manteniendo los embeddings en BF16 y sin atar (tie_word_embeddings = false). Sobre esa base, Xylolabs aplica cuantizacion de punto flotante por bloques orientada a Tenstorrent Tensix: en la variante BFP8 la atencion y los expertos enrutados usan bfloat8_b mientras que router, normas y embeddings permanecen en bf16; en la variante BFP4 los expertos enrutados pasan a bfloat4_b mediante GPTQ, la atencion se mantiene en bfloat8_b y el resto en bf16.

No se proporciona informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base recibio RLHF o DPO. La cuantizacion se documenta con un calibration_params.json y con metricas de fidelidad medidas frente a BF16: en BFP8, KL media de 0,0073 sobre 8.176 posiciones (WikiText-2 test y Wikipedia en coreano) y acuerdo de decision tipada de 20/20; en BFP4, KL media de 0,0244 y acuerdo de 20/20. En validacion de generacion greedy-32 frente a transformers sobre Blackhole p300c, BFP8 obtiene 28+2/32 coincidencias con PCC minima por capa de 0,999962, y BFP4 obtiene 32/32 con PCC minima por capa de 0,999963.

## Capacidades
- Generacion de texto en ingles con el pipeline text-generation.
- Clasificacion y decision tipada: la model card demuestra el uso con esquemas de workflow que ofrecen opciones (por ejemplo, true/false a una pregunta).
- Ejecucion sobre NPU Tenstorrent Tensix (Wormhole, Blackhole) mediante tt-metal/ttnn y tensix-runner.
- Cuantizacion en dos niveles de precision (BFP8 y BFP4) seleccionables segun el compromiso entre tamano y fidelidad.
- Desempaquetado a BF16 con tensix-bfp-gptq para reproducir o comparar frente a transformers.
- Soporte de trazas (--trace) en tensix-runner para inspeccion de ejecucion.
- Idiomas: unicamente ingles segun los metadatos; no se declaran capacidades multilingues ni de vision o audio.

## Casos de uso
- Decision binaria o categorica en flujos automatizados: el modelo se ha evaluado especificamente en decisiones tipadas con esquemas de workflow (por ejemplo, responder "true"/"false" a una pregunta como "Should we refund?"), por lo que encaja en tareas de routing o triage donde la salida debe ceñirse a un conjunto cerrado de opciones.
- Clasificacion en produccion sobre hardware Tenstorrent: si ya se dispone de Blackhole o Wormhole, esta version evita portar el modelo manualmente y permite ejecutar inferencia a casi 700 tok/s en decodificacion con un consumo de unos 40 W.
- Prototipado en entornos con restricciones de memoria: bfp4-packed ocupa 0,906 GB y conserva 20/20 de acuerdo en decisiones tipadas, lo que lo hace adecuado para pruebas con presupuesto de memoria reducido antes de pasar a BFP8.
- Validacion de calidad de cuantizacion: el repositorio incluye KL y acuerdo tipado, asi que sirve como caso de estudio para equipos que quieran reproducir la metodologia con tensix-bfp-gptq sobre sus propios modelos.
- Integracion en agentes de codigo: la guia incluye un prompt para que un agente de codigo descargue y ejecute el modelo con tensix-runner, util para automatizar el arranque en entornos de desarrollo.
- Investigacion sobre cuantizacion BFP de bajo nivel: disponer de BFP8 y BFP4 con metricas comparables permite estudiar el impacto de bfloat4_b GPTQ frente a bfloat8_b en una arquitectura MoE Mixtral con 32 expertos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad clasicos (MMLU, HumanEval, GSM8K u otros). La model card si incluye las siguientes metricas de fidelidad y rendimiento específicas de la cuantizacion y del hardware:

| Carpeta | Formato | Tamano empaquetado (GB) | KL media frente a BF16 | Acuerdo en decision tipada |
|---|---|---:|---:|---:|
| bfp8-packed | Atencion y expertos bfloat8_b; router, normas y embeddings bf16 | 1,208 | 0,0073 | 20/20 |
| bfp4-packed | Expertos bfloat4_b GPTQ; atencion bfloat8_b; resto bf16 | 0,906 | 0,0244 | 20/20 |

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, 1 chip):

| Carpeta | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | tg sostenido (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|
| bfp8-packed | 8.345,09 | 662,56 | 579,51 | 736,76 | 40,5 | 0,055 |
| bfp4-packed | 8.554,41 | 667,32 | 560,48 | 742,06 | 41,4 | 0,056 |

Mediciones realizadas en Blackhole p300c con limite de placa de 180 W, batch 1 y decode trazado simple, con tensix-runner del 2026-12-20 y tensix-kernels sobre TT-NN 0.83.0. La KL se mide sobre 8.176 posiciones de WikiText-2 test y Wikipedia en coreano; el acuerdo tipado cubre 20 prompts de cuatro esquemas de workflow upstream.

## Requisitos de hardware
- Hardware objetivo: NPU Tenstorrent Tensix en generaciones Wormhole y Blackhole; las metricas publicadas corresponden a Blackhole (TT-QuietBox 2 y placa p300c).
- Tamaño de los pesos: 1,208 GB empaquetado en BFP8 y 0,906 GB en BFP4, mas el repositorio completo de 2,1 GB.
- VRAM estimada en GPU convencional: no disponible (el modelo esta empaquetado para el formato BFP de Tensix, no para un runtime CUDA estandar).
- GPU recomendadas: no disponible; no se documenta ejecucion en A100, H100, RTX 4090 ni otras GPU en la informacion proporcionada.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue documentadas: tensix-runner (CLI con --trace y --kernels), oTensix (otensix run speed2-decider:pro) y desempaquetado a BF16 con tensix-bfp-gptq para uso con transformers.
- Latencia y throughput: en Blackhole, prefill de 8.345 a 8.554 tok/s para 512 tokens, decodificacion de 662 a 667 tok/s con 128 tokens generados y de 560 a 580 tok/s con contexto de 4096, con consumo de 40,5 a 41,4 W.
- Nota: la primera ejecucion compila los kernels, por lo que el arranque inicial es mas lento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Speed-2-Decider-Pro-Tenstorrent-Tensix (BFP8) | 12 capas, 32 expertos, top-2 (total no disponible) | no disponible | BFP8 | Apache 2.0 | Tenstorrent Tensix |
| Speed-2-Decider-Pro-Tenstorrent-Tensix (BFP4) | 12 capas, 32 expertos, top-2 (total no disponible) | no disponible | BFP4 (GPTQ en expertos) | Apache 2.0 | Tenstorrent Tensix |
| sKT-Ai-Labs/Speed-2-Decider-Pro (base) | no disponible | no disponible | BF16 (original) | no disponible | GPU generica / CPU |
| Mixtral (referencia de arquitectura) | MoE con 32 expertos, top-2 | no disponible | no disponible | no disponible | GPU generica |

No se dispone de datos de rendimiento de modelos alternativos en la informacion proporcionada, por lo que la comparativa se limita a formato, licencia y hardware objetivo.

## Limitaciones y advertencias
- Solo ingles: los metadatos declaran el idioma en, sin soporte multilingue documentado; la evaluacion KL incluye Wikipedia en coreano, pero no se afirma capacidad de generacion en coreano.
- Degradacion por cuantizacion: BFP4 introduce una KL media 3,3 veces mayor que BFP8 (0,0244 frente a 0,0073), con deriva menor pero medible en probabilidades.
- Alucinacion: no hay benchmarks de calidad generativa ni de veracidad en la informacion disponible; el modelo esta evaluado con decisiones tipadas de opciones cerradas, no con generacion abierta extensa.
- Longitud de contexto desconocida: no se especifica ventana de contexto, lo que impide planificar cargas con prompts largos.
- Dependencia de hardware: los pesos estan empaquetados para Tenstorrent Tensix con tt-metal/ttnn (probado sobre TT-NN 0.83.0); su uso en GPU convencional exige desempaquetar a BF16 y perder las ventajas de tamano.
- Versionado de dependencias: las metricas se obtuvieron con tensix-runner del 2026-12-20 y tensix-kernels v0.4.0; cambios de version pueden alterar el rendimiento.
- Proyecto comunitario: no esta afiliado ni respaldado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Adopcion temprana: el repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que la validacion externa es practicamente inexistente.
- Licencia Apache 2.0 con cambios documentados en NOTICE; no se detallan restricciones adicionales para uso comercial.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/sKT-Ai-Labs/Speed-2-Decider-Pro
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/speed-2-decider-pro-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Metricas detalladas (BENCHMARKS.md): disponible en el repositorio del modelo en Hugging Face
