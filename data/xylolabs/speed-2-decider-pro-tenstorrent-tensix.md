# Xylolabs/Speed-2-Decider-Pro-Tenstorrent-Tensix

## Resumen

Speed-2-Decider-Pro-Tenstorrent-Tensix es una version cuantizada del modelo sKT-Ai-Labs/Speed-2-Decider-Pro, publicada por Xylolabs para ejecutarse en aceleradores Tenstorrent Tensix (Wormhole y Blackhole) mediante la pila tt-metal y TT-NN. El modelo esta orientado a la toma de decisiones tipificadas (salidas del tipo verdadero/falso o esquemas de flujo de trabajo) y se presenta como un checkpoint de generacion de texto en ingles con arquitectura Mixtral.

Xylolabs remapea sin perdida los pesos del modelo base a `MixtralForCausalLM` con 12 capas, 32 expertos y enrutamiento top-2, con embeddings BF16 no atados (`tie_word_embeddings = false`). La cuantizacion emplea formatos de bloque de punto flotante propietarios de Tenstorrent: `bfloat8_b` y `bfloat4_b` (GPTQ para los expertos enrutados en la variante BFP4), acompanados de un `calibration_params.json`.

Su relevancia actual reside en ser uno de los primeros checkpoints publicados que demuestra una ejecucion eficiente de un modelo MoE cuantizado sobre hardware Tensix, con metricas de rendimiento y fidelidad concretas publicadas por el autor (KL de 0,0073 en BFP8 y 0,0244 en BFP4, y acuerdo de decision de 20/20 en ambos casos). El repositorio ocupa 2,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixtral (MoE, `MixtralForCausalLM`), 12 capas, 32 expertos, top-2 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP8 (`bfloat8_b` en atencion y expertos enrutados, resto `bf16`) y BFP4 (`bfloat4_b` GPTQ en expertos enrutados, atencion `bfloat8_b`, resto `bf16`) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados (`bfp8-packed/`, `bfp4-packed/`), descomprimibles a BF16 con `tensix-bfp-gptq` |

## Arquitectura y entrenamiento

El checkpoint es una derivacion cuantizada del modelo base sKT-Ai-Labs/Speed-2-Decider-Pro (revision `e2be3b3df203`). La arquitectura corresponde a un transformer de mezcla de expertos `MixtralForCausalLM` con 12 capas, 32 expertos por capa y enrutamiento top-2. Los embeddings estan en BF16 y no estan atados a la proyeccion de salida. Xylolabs remapeo los pesos del modelo base de forma sin perdida ("losslessly") a esta configuracion, lo que implica que no hay un entrenamiento adicional del backbone, sino un proceso de conversion y cuantizacion.

La cuantizacion se realiza con el metodo de bloque de punto flotante de Tenstorrent (`tensix-bfp-gptq`), apoyado en un fichero `calibration_params.json` generado durante el proceso. En la variante BFP4, los expertos enrutados se cuantizan con GPTQ a `bfloat4_b`, mientras que la atencion se mantiene en `bfloat8_b` y el resto (router, normas, embeddings) en `bf16`. La fidelidad de la cuantizacion se midio con divergencia KL sobre 8.176 posiciones de WikiText-2 y Wikipedia en coreano, y con una tasa de acuerdo de decision tipificada de 20/20 prompts distribuidos en cuatro esquemas de flujo de trabajo del modelo base.

## Capacidades

- Generacion de texto en ingles con salida estructurada orientada a decisiones tipificadas (verdadero/falso, esquemas de flujo de trabajo).
- Soporte de razonamiento de decision: el autor evalua "typed-decision agreement" sobre esquemas de flujo de trabajo, lo que sugiere capacidad de seguir formatos de salida restringidos.
- Arquitectura MoE top-2 que activa un subconjunto de expertos por token.
- Ejecucion en aceleradores Tenstorrent Wormhole y Blackhole mediante `tensix-runner` y kernels propios (`tensix-kernels`) sobre tt-metal/TT-NN.
- Compatibilidad de formato de pesos (`MixtralForCausalLM`) para carga en el ecosistema `transformers` tras descompresion a BF16.
- Capacidades multilingues: solo ingles.
- Tool calling, agentes, vision, audio: no disponible en la informacion proporcionada.

## Casos de uso

- Clasificacion binaria de decisiones operativas: con un prompt del estilo "Should we refund?" y opciones `true`/`false`, el modelo devuelve una decision tipificada; es el caso de uso explicito que aparece en la guia de arranque del autor y se apoya en la metrica de acuerdo de decision 20/20.
- Enrutado de flujos de trabajo: el modelo base expone cuatro esquemas de flujo de trabajo segun la evaluacion del autor, por lo que esta variante se puede emplear para elegir la siguiente accion en un pipeline de automatizacion de procesos empresariales.
- Inferencia de bajo consumo en hardware Tensix: con 40,5-41,4 W y 0,055-0,056 J/token en Blackhole p300c, el modelo encaja en despliegues de borde o en nodos con limite de potencia donde el consumo energetico por token es un criterio de diseno.
- Servicio de generacion de texto en Inglés con throughput alto: los 736,76 tok/s sostenidos en `tg` y 8.345 tok/s en prefill `pp512` (BFP8, un chip Blackhole) permiten servir peticiones concurrentes de baja latencia en una flota de chips Tensix.
- Evaluacion comparativa de cuantizacion sobre NPU: la pareja de carpetas BFP8/BFP4 con KL y acuerdo de decision permite usar el modelo como banco de pruebas para medir el impacto real de la cuantizacion de bloque de punto flotante en tareas de decision.
- Investigacion sobre MoE cuantizado en hardware no GPU: sirve como referencia reproducible para estudiar el rendimiento de `MixtralForCausalLM` sobre tt-metal/TT-NN 0.83.0 con kernels concretos (`tensix-runner` 2026-12-20 y `tensix-kernels` 2026-12-17).
- Integracion en un agente de codigo: la guia del autor proporciona un prompt especifico para que un agente de programacion descargue y ejecute el modelo en `tensix-runner`, lo que facilita la automatizacion de pruebas de despliegue.

## Benchmarks y rendimiento

### Fidelidad de cuantizacion frente a BF16

| Carpeta | Formatos | Tamano empaquetado (GB) | KL media a BF16 | Acuerdo de decision tipificada |
|---|---|---:|---:|---:|
| BFP8 (`bfp8-packed/`) | Atencion y expertos enrutados `bfloat8_b`; router, normas y embeddings `bf16` | 1,208 | 0,0073 | 20/20 |
| BFP4 (`bfp4-packed/`) | Expertos enrutados `bfloat4_b` (GPTQ); atencion `bfloat8_b`; resto `bf16` | 0,906 | 0,0244 | 20/20 |

La KL se calcula sobre 8.176 posiciones de WikiText-2 test y Wikipedia en coreano; el acuerdo de decision cubre 20 prompts en los cuatro esquemas de flujo de trabajo del modelo base.

### Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2)

| Carpeta | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | Tg sostenido (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| BFP8 (`bfp8-packed/`) | 1 | 8.345,09 | 662,56 | 579,51 | 736,76 | 40,5 | 0,055 |
| BFP4 (`bfp4-packed/`) | 1 | 8.554,41 | 667,32 | 560,48 | 742,06 | 41,4 | 0,056 |

Condiciones: Blackhole p300c con limite de placa de 180 W, batch 1, decodificacion trazada simple. Comparativa greedy-32 frente a `transformers`: BFP8 con 28+2/32 coincidencias y PCC minimo por capa de 0,999962; BFP4 con 32/32 y PCC minimo de 0,999963. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware principal: Tenstorrent Wormhole y Blackhole (Tensix NPU). El rendimiento publicado corresponde a un unico chip Blackhole p300c con limite de placa de 180 W.
- VRAM no aplica: el modelo no esta disenado para GPU; se ejecuta sobre memoria Tensix con `tt-metal` y `TT-NN 0.83.0`.
- Tamano en disco del checkpoint empaquetado: 1,208 GB en BFP8 y 0,906 GB en BFP4; el repositorio completo ocupa 2,1 GB.
- No cabe en GPU de consumo en su formato nativo; es posible descomprimir a BF16 con `tensix-bfp-gptq` para cargarlo en `transformers`, pero el tamano en BF16 no se indica en la informacion disponible.
- Despliegue: `tensix-runner` (con `tensix-kernels`), que a su vez depende de tt-metal y TT-NN. No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 8.345-8.554 tok/s en prefill pp512, 662-667 tok/s en decode tg128, 736-742 tok/s sostenidos y 0,055-0,056 J/token en un chip Blackhole.
- Consumo: 40,5-41,4 W medidos en el escenario publicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Hardware objetivo | Licencia | Rendimiento publicado |
|---|---|---|---|---|---|---|
| Speed-2-Decider-Pro-Tenstorrent-Tensix (BFP8) | 12 capas, 32 expertos, top-2 (totales no disponible) | no disponible | BFP8 / BFP4 | Tenstorrent Wormhole, Blackhole | Apache 2.0 | KL 0,0073; 8.345 tok/s pp512; 736,76 tok/s tg; 0,055 J/tok |
| sKT-Ai-Labs/Speed-2-Decider-Pro (base) | no disponible | no disponible | BF16 (origen) | GPU/CPU convencional | Apache 2.0 (heredada) | no disponible |
| Mixtral estandar (referencia de arquitectura) | no disponible en la informacion | no disponible | no disponible | GPU convencional | Apache 2.0 | no disponible |

No se dispone en la informacion proporcionada de comparativas con alternativas de la misma categoria de hardware ni de metricas estandar que permitan contrastar el rendimiento del modelo fuera del ecosistema Tensix.

## Limitaciones y advertencias

- Solo soporta ingles; cualquier uso multilingue queda fuera del alcance declarado.
- La ventana de contexto no se especifica en la informacion disponible, por lo que no se puede garantizar el comportamiento en conversaciones largas.
- La cuantizacion introduce deriva de probabilidades: KL media de 0,0073 en BFP8 y 0,0244 en BFP4. Aunque el acuerdo de decision tipificada es 20/20 en la muestra evaluada, la muestra es pequena (20 prompts) y no permite extrapolar robustez general.
- La evaluacion de fidelidad se realizo con decodificacion greedy-32, por lo que el comportamiento con muestreo aleatorio o temperaturas altas no esta caracterizado.
- Dependencia estricta de versiones: los resultados se midieron con tt-metal/TT-NN 0.83.0, `tensix-runner` de 2026-12-20 y `tensix-kernels` de 2026-12-17; otros entornos pueden no reproducir las cifras.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base es de terceros (sKT-Ai-Labs) y el aviso de marcas indica que el proyecto no esta afiliado ni respaldado por Tenstorrent Inc.
- Riesgo de alucinacion no evaluado en la informacion disponible; al tratarse de un modelo orientado a decisiones tipificadas, no hay datos sobre su comportamiento fuera de los cuatro esquemas de flujo de trabajo evaluados.
- El remapeo a `MixtralForCausalLM` debe respetarse: `tie_word_embeddings = false` y embeddings en BF16, por lo que herramientas que asuman embeddings atados pueden cargar el modelo incorrectamente.
- No hay datos publicados sobre soporte de tool calling, agentes o capacidades multimodales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/sKT-Ai-Labs/Speed-2-Decider-Pro
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/speed-2-decider-pro-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Kernels: https://github.com/XylolabsInc/tensix-kernels
- Herramienta de cuantizacion/desempaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- Metricas completas: BENCHMARKS.md (en el repositorio del modelo)
- Licencia: LICENSE (en el repositorio del modelo)
- Avisos: NOTICE (en el repositorio del modelo)
