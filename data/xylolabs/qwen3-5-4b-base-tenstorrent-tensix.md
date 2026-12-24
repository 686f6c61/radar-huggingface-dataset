# Xylolabs/Qwen3.5-4B-Base-Tenstorrent-Tensix

## Resumen
`Xylolabs/Qwen3.5-4B-Base-Tenstorrent-Tensix` es una redistribucion de los pesos de `Qwen/Qwen3.5-4B-Base` cuantizados especificamente para el acelerador Tensix de Tenstorrent (familia Blackhole), en los formatos de bloque `bfloat4_b` y `bfloat8_b`. El trabajo lo publica Xylolabs, un proyecto comunitario independiente no afiliado a Tenstorrent Inc., y se distribuye en dos carpetas separadas por precision (`bfp4-packed/` y `bfp8-packed/`).

El objetivo no es otro que hacer viable la inferencia de un modelo de 4.000 millones de parametros sobre hardware Tenstorrent sin GPU propietaria, mediante cuantizacion de bloque en punto flotante compatible con la pila `tt-metal`/`ttnn` y con el runtime `tensix-runner`. El repositorio pesa 9,3 GB e incluye pesos en `safetensors` junto con las tiles empaquetadas.

Es relevante para desarrolladores que evaluan hardware alternativo a Nvidia: la model card reporta metricas reales de `pp512` y `tg128` en 1, 2 y 4 chips Blackhole `p300c` (180 W TDP) y una divergencia media KL frente a BF16 de 0,03398 con `bfloat4_b` y 0,00072 con `bfloat8_b`. El modelo base conserva la licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: Gated DeltaNet (DeltaNet) combinada con atencion y capas MLP cuantizadas en bloque; modelo base hibrido multimodal con fusion temprana |
| Parametros totales | 4.000 millones (nombre del modelo base: Qwen3.5-4B-Base) |
| Parametros activos | no disponible (la model card del modelo base menciona Mixture-of-Experts disperso, pero no desglosa parametros activos para esta variante) |
| Longitud de contexto | no disponible (no se indica en la informacion proporcionada; la model card evalua `d4096`, 4.096 tokens) |
| Tipos de cuantizacion | `bfloat4_b` (bloque, carpeta `bfp4-packed/`) y `bfloat8_b` (bloque, carpeta `bfp8-packed/`); resto de tensores en BF16/FP32. DeltaNet `a`/`b` se mantienen en `bfloat8_b` incluso en la variante 4 bits |
| Idiomas soportados | no disponible en la ficha del modelo cuantizado; la model card del modelo base declara soporte de 201 idiomas y dialectos, y las pruebas KL se calcularon sobre texto en ingles y coreano |
| Licencia | Apache 2.0 (segun el modelo base, con `NOTICE` de cambios) |
| Formato de pesos | `safetensors` con tiles empaquetadas (tambien descomprimibles a BF16 con `tensix_bfp.packed unpack`) |

## Arquitectura y entrenamiento
El modelo parte de `Qwen/Qwen3.5-4B-Base`, un modelo preentrenado con arquitectura hibrida: capas Gated DeltaNet (un mecanismo de atencion lineal con estado recurrente) combinadas con atencion convencional y MLP, y con una descripcion del modelo base que menciona Mixture-of-Experts disperso para reducir latencia y coste de inferencia. La model card del base indica fusion temprana de tokens multimodales, codigos de control preparados para PEFT estilo LoRA y un pipeline de RL escalado en entornos multiagente. No se detallan el numero de tokens de entrenamiento, la composicion del corpus ni si se aplico RLHF o DPO; esos datos no estan disponibles en la informacion proporcionada.

Sobre ese base, Xylolabs aplica cuantizacion en bloque de punto flotante orientada al formato de tiles de Tensix. En `bfp4-packed/` se cuantizan atencion, MLP y DeltaNet (salvo las matrices `a`/`b`, que permanecen en `bfloat8_b`) a `bfloat4_b`, dejando el resto de tensores en BF16/FP32; el paquete ocupa 5,476 GB y la KL media frente a BF16 es 0,03398. En `bfp8-packed/` todo atencion, DeltaNet y MLP pasa a `bfloat8_b`; el paquete ocupa 7,258 GB con KL media de 0,00072. Las mediciones se hicieron sobre 8.188 posiciones de texto plano en ingles y coreano. La decodificacion voraz coincide en 32 de 32 casos con Transformers en configuraciones TP2/TP4 y 1 chip con `bfp4-packed`, y en 31+1/32 con `bfp8-packed`, con un PCC minimo por capa de 0,999962.

## Capacidades
- Generacion de texto autoregresiva en el modelo base, ejecutable sobre Tenstorrent Blackhole mediante `tensix-runner` (`v0.2.0` o posterior) con `ttnn 0.83.0`.
- Razonamiento, codigo, matematicas y comprension visual heredados del base Qwen3.5, con fusion temprana multimodal tokens.
- Capacidad multimodal declarada por el pipeline `image-text-to-text` y por la model card del base; las pruebas de rendimiento publicadas aqui son solo de texto.
- Multilingue: el base declara 201 idiomas y dialectos; los controles de calidad KL se validaron en ingles y coreano.
- Soporte de PEFT/LoRA sobre el base gracias a los codigos de control entrenados, segun la documentacion del modelo original.
- No hay en la informacion proporcionada referencias a tool calling, modo thinking ni etiquetas think en esta variante cuantizada.

## Casos de uso
- Inferencia sobre hardware Tenstorrent: desplegar un modelo de 4B en TT-QuietBox 2 (1, 2 o 4 chips Blackhole `p300c`, 180 W TDP) usando `tensix-runner run ... "prompt"`, util cuando no se dispone de GPU Nvidia.
- Evaluacion de cuantizacion en bloque: comparar `bfp4-packed` (5,476 GB, KL 0,03398) frente a `bfp8-packed` (7,258 GB, KL 0,00072) para decidir la relacion entre huella de memoria y fidelidad numerica.
- Punto de partida para fine-tuning ligero: cargar las tiles desempaquetadas a BF16 con `python -m tensix_bfp.packed unpack` y aplicar LoRA sobre el base con el chat template oficial, aprovechando los codigos de control ya entrenados.
- Experimentos de investigacion sobre atencion lineal: el componente DeltaNet permite estudiar comportamiento de contexto largo frente a atencion cuadratica en un modelo de 4B.
- Prototipado multimodal en servidor propio: el pipeline `image-text-to-text` del base habilita descripcion de imagenes y respuesta sobre texto asociado en entornos con memoria restringida.
- Servicio energeticamente acotado: con 95,10 tok/s sostenidos y 0,764 J/tok en `bfp4-packed` a 1 chip (72,5 W), es adecuado para despliegues de baja latencia con presupuesto termico estricto.
- Escalado en paralelo de tuberia: con TP4 en `bfp4-packed` se alcanzan 177,85 tok/s sostenidos y 5.439 tokens/s en `pp512`, util para lotes de prefill grandes en pipelines offline.

## Benchmarks y rendimiento
Metricas de decode de la model card en Blackhole `p300c` (180 W TDP, relojes de serie, batch 1, decode de texto trazado, MTP desactivado, `ttnn 0.83.0`, TP2/TP4 con `FABRIC_1D_RING`):

| Carpeta | Chips | pp512 (tok/s) | tg128 (tok/s) | d4096 (tok/s) | Sostenido (tok/s) | Consumo (W) | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 1.666,29 | 70,47 | 87,13 | 95,10 | 72,5 | 0,764 |
| `bfp4-packed/` | 2 | 3.908,79 | 116,80 | 115,53 | 127,38 | 117,2 | 0,920 |
| `bfp4-packed/` | 4 | 5.439,18 | 159,89 | 155,81 | 177,85 | 212,4 | 1,194 |
| `bfp8-packed/` | 1 | 3.022,34 | 69,03 | 67,80 | 69,34 | 73,2 | 1,056 |
| `bfp8-packed/` | 2 | 4.787,49 | 100,29 | 98,40 | 109,26 | 128,1 | 1,173 |
| `bfp8-packed/` | 4 | 4.614,22 | 139,96 | 135,85 | 153,21 | 227,9 | 1,488 |

Fidelidad numerica: KL media frente a BF16 de 0,03398 (`bfp4-packed`) y 0,00072 (`bfp8-packed`) sobre 8.188 posiciones de ingles y coreano; coincidencia exacta de decodificacion voraz con Transformers en 32/32 casos (TP2/TP4 y 1 chip con `bfp4-packed`) y 31+1/32 con `bfp8-packed`. PCC minimo por capa: 0,999962. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM/DRAM: `bfp4-packed` ocupa 5,476 GB empaquetado y `bfp8-packed` 7,258 GB; el repositorio completo son 9,3 GB en disco.
- GPU recomendadas: no aplica; el objetivo es hardware Tenstorrent Tensix (Blackhole `p300c`, TT-QuietBox 2). La model card del base indica compatibilidad de los pesos originales con Hugging Face Transformers, vLLM y SGLang, pero las tiles cuantizadas solo se cargan con `tensix-runner`.
- Cabe en GPU de consumo: no disponible para esta distribucion cuantizada; los pesos en formato Tensix no son consumibles por CUDA sin desempaquetado previo a BF16.
- Opciones de despliegue: `tensix-runner` (`v0.2.0` o posterior) para ejecucion directa; `python -m tensix_bfp.packed unpack` desde `tensix-bfp-gptq` para obtener tensores BF16 y cargar el modelo con Transformers, vLLM o SGLang. No se mencionan llama.cpp, Ollama ni TGI.
- Rendimiento y latencia: ver tabla de benchmarks; mejor sostenido con `bfp4-packed` a 4 chips (177,85 tok/s), y mejor consumo por token con `bfp4-packed` a 1 chip (0,764 J/tok a 72,5 W).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo | Rendimiento publicado |
|---|---|---|---|---|---|---|
| Qwen3.5-4B-Base-Tenstorrent-Tensix | 4B | no disponible | `bfloat4_b`, `bfloat8_b` en bloque | Apache 2.0 | Tenstorrent Blackhole/Tensix | 177,85 tok/s sostenido (TP4 `bfp4`); KL 0,03398 |
| Qwen/Qwen3.5-4B-Base (original) | 4B | no disponible | BF16/FP32 | Apache 2.0 | GPU (Transformers, vLLM, SGLang) | no disponible en la informacion proporcionada |
| Otras cuantizaciones GGUF/AWQ de 4B | 4B | no disponible | Q4/Q8 (no disponible) | depende del base | CPU/GPU | no disponible en la informacion proporcionada |

No se dispone de datos comparativos de terceros en la informacion proporcionada; la unica comparativa objetiva disponible es entre las dos carpetas del propio repositorio (`bfp4-packed` frente a `bfp8-packed`).

## Limitaciones y advertencias
- Solo ejecutable en hardware Tenstorrent Tensix con `tensix-runner >= 0.2.0` y `ttnn 0.83.0`; fuera de esa pila hay que desempaquetar a BF16, lo que elimina la ventaja de memoria.
- La cuantizacion introduce error numerico: KL 0,03398 con `bfloat4_b` frente a 0,00072 con `bfloat8_b`; en `bfp8-packed` hubo un caso de desacuerdo voraz respecto a Transformers (31+1/32).
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Las mediciones se limitan a batch 1, decode de texto trazado y MTP desactivado; no cubren cargas con batching alto ni el modo multimodal.
- La calidad linguistica solo se verifico en ingles y coreano (8.188 posiciones); no hay validacion publicada para castellano.
- El modelo base es una variante preentrenada; la model card del base advierte que su uso previsto es fine-tuning, aprendizaje en contexto e investigacion, no interaccion directa, por lo que puede requerir ajuste antes de uso en produccion.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada; no hay evaluaciones de seguridad ni de sesgo para esta variante.
- Licencia Apache 2.0: permite uso comercial, pero deben conservarse `LICENSE` y `NOTICE` del repositorio.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-4B-Base-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- README del base (commit referenciado): https://huggingface.co/Qwen/Qwen3.5-4B-Base/blob/1001bb4d826a52d1f399e183466143f4da7b741b/README.md
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.5-4b-base-tenstorrent-tensix/
- Runtime: https://github.com/XylolabsInc/tensix-runner
- Herramienta de cuantizacion/desempaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
