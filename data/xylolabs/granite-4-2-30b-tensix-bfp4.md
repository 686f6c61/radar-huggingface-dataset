# Xylolabs/granite-4.2-30b-Tensix-BFP4

## Resumen

Xylolabs/granite-4.2-30b-Tensix-BFP4 es una version cuantizada de ibm-granite/granite-4.2-30b, publicada por Xylolabs, orientada a la ejecucion de inferencia sobre aceleradores Tenstorrent Tensix (Wormhole y Blackhole). El modelo conserva la arquitectura de tipo transformer del modelo base de IBM, pero sus pesos se han reformateado a un formato de bloque en coma flotante BFP4 (bfloat4_b) específico para las unidades Tensix, con el objetivo de reducir la huella de memoria y aprovechar las capacidades de computo matricial de estos NPU.

El repositorio ocupa 17,7 GB en formato empaquetado y se distribuye en safetensors, con la libreria transformers como interfaz declarada. La cuantizacion afecta principalmente a capas de atencion y MLP, que usan bfloat4_b, mientras que el resto de componentes permanecen en BF16. Xylolabs reporta una divergencia media de KL de 0,09391 frente al modelo BF16 de referencia sobre 16.216 posiciones de contexto en ingles y coreano.

El modelo es relevante para desarrolladores que trabajan con hardware Tenstorrent y buscan desplegar un modelo de 30.000 millones de parametros en configuraciones de 1, 2 o 4 chips Blackhole con licencia Apache 2.0. No obstante, su ecosistema de ejecucion es muy especifico: requiere `tensix-runner` (v0.4.0 o superior) y no es directamente ejecutable en GPUs convencionales sin un proceso previo de desempaquetado a BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base ibm-granite/granite-4.2-30b) |
| Parametros totales | No disponible de forma verificada (el recuento de parametros del repo no esta verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Bloque en coma flotante BFP4: bfloat4_b en atencion y MLP; resto en BF16; empaquetado descomprimible a BF16 |
| Idiomas soportados | en, de, es, fr, ja, pt, ar, cs, it, ko, nl, zh (12 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors empaquetados en `bfp4-packed/` (17,658 GB); se pueden desempaquetar a BF16 |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento del transformer ibm-granite/granite-4.2-30b. La innovacion tecnica de esta variante es el formato BFP4 con bloque de exponente compartido (bfloat4_b) aplicado a las matrices de atencion y MLP, disenado para las unidades Tensix de Tenstorrent. El resto de tensores se mantiene en BF16, lo que permite una reduccion de tamano significativa sin eliminar la precision en los componentes mas sensibles.

Xylolabs no detalla en la model card los datos de entrenamiento del modelo base ni si el proceso de cuantizacion incluyo calibracion especifica. La unica metrica de fidelidad publicada es la divergencia KL media de 0,09391 frente a BF16 sobre 16.216 posiciones de WikiText-2 y Wikipedia en coreano, en texto plano y con plantilla de chat. El proyecto incluye scripts propios (`pack_tensix.py` y `verify_grid.py`) bajo la misma licencia Apache 2.0.

## Capacidades

- Generacion de texto en 12 idiomas, con soporte declarado para ingles, aleman, español, frances, japones, portugues, arabe, checo, italiano, coreano, neerlandes y chino.
- Ejecucion de inferencia de tipo chat (la model card menciona plantilla de chat en las pruebas de KL).
- Compatibilidad con decodificacion trazada en `tensix-runner` con opcion `--trace`.
- Desempaquetado a BF16 mediante `python -m tensix_bfp.packed unpack`.
- Soporte de multi-chip (TP2 y TP4) con `FABRIC_1D_RING` en Blackhole.
- No se documentan capacidades de tool calling, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Inferencia de chat en hardware Tenstorrent: servir el modelo como `granite4.2:30b` con `oTensix` sobre un chip Blackhole, usando los pesos BFP4 para reducir memoria y aprovechar la ruta de ejecucion nativa Tensix.
- Evaluacion de NPUs Tenstorrent en entornos de investigacion: comparar metricas de KL, throughput y eficiencia energetica (J/tok) entre configuraciones de 1, 2 y 4 chips para planificar despliegues.
- Procesamiento de texto multilingue en local: el modelo cubre 12 idiomas, incluido español y arabe, lo que permite tareas de resumen, clasificacion o generacion en entornos sin acceso a la nube.
- Ejecucion en configuraciones de bajo consumo: con 65,2 W y 6,410 J/tok en un chip Blackhole, es adecuado para inferencia en clústeres locales con restricciones energéticas.
- Experimentacion con cuantizacion BFP4: analizar el impacto de bfloat4_b en atencion y MLP frente a BF16 usando la utilidad de desempaquetado y los scripts de verificacion de Xylolabs.
- Servicio backend para integraciones con agentes: dado que la model card incluye un flujo de ejecucion para agentes de codigo que invoca `tensix-runner`, el modelo puede integrarse en pipelines automatizados que corren sobre hardware Tensix.
- Prototipado de chatbot de dominio especifico con contexto de chat: la evaluacion KL con plantilla de chat indica que el modelo mantiene comportamiento de conversacion tras la cuantizacion.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole p300c (batch 1, decodificacion trazada, MTP desactivado, ttnn 0.83.0; TP2/TP4 con `tensix-runner` del 19-12-2026 a 180 W TDP):

| Carpeta | Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Sostenido (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 1.338,00 | 10,20 | 9,80 | 10,17 | 65,2 | 6,410 |
| `bfp4-packed/` | 2 | 1.905,20 | 13,38 | 12,73 | 13,31 | 103,4 | 7,772 |
| `bfp4-packed/` | 4 | 1.924,94 | 14,16 | 13,44 | 14,09 | 183,7 | 13,030 |

No se han publicado resultados de benchmarks de calidad tipo MMLU, HumanEval o GSM8K en la informacion disponible. La unica metrica de fidelidad publicada es la divergencia KL media de 0,09391 frente a BF16.

## Requisitos de hardware

- Hardware objetivo: Tenstorrent Tensix, especificamente Blackhole (p300c) y Wormhole.
- Configuraciones probadas: 1, 2 y 4 chips Blackhole; TP2 y TP4 sobre `tensix-runner` (fuente del 19-12-2026) a 180 W TDP.
- Un chip Blackhole: 65,2 W, 10,17 tok/s sostenidos, 6,410 J/tok.
- Dos chips Blackhole: 103,4 W, 13,31 tok/s sostenidos.
- Cuatro chips Blackhole: 183,7 W, 14,09 tok/s sostenidos.
- No es ejecutable directamente en GPUs consumer (RTX 4090, etc.) sin desempaquetar los pesos a BF16 y usar un runtime distinto al nativo.
- Software necesario: `tensix-runner` v0.4.0 o superior, `oTensix`, `tensix-bfp-gptq` para el desempaquetado, ttnn 0.83.0.
- La primera ejecucion compila los kernels y tarda mas.
- No hay estimaciones de latencia o throughput para GPUs en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/granite-4.2-30b-Tensix-BFP4 | No verificado (base de 30B) | No disponible | Safetensors BFP4 empaquetado (17,7 GB) | Apache 2.0 | Hugging Face, 15 descargas |
| ibm-granite/granite-4.2-30b | 30B (segun nombre) | No disponible | BF16 (modelo base) | Apache 2.0 | Hugging Face (modelo base) |
| Xylolabs/granite-4.2-30b-Tenstorrent-Tensix | No verificado | No disponible | Safetensors (variante mencionada en la card) | Apache 2.0 | Hugging Face (referenciada en la card) |
| Otros modelos del mismo tamano | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Dependencia critica de hardware Tenstorrent (Wormhole, Blackhole); no se puede desplegar en GPUs convencionales sin un proceso de desempaquetado y otro runtime.
- El recuento de parametros no esta verificado en el repositorio, por lo que no se debe inferir tamano ni VRAM a partir de el.
- La cuantizacion introduce una divergencia KL media de 0,09391 respecto a BF16; puede haber degradacion en tareas sensibles a precision.
- El proyecto es una iniciativa comunitaria independiente, no afiliada ni respaldada por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- No se documentan resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) que permitan comparar calidad con otras cuantizaciones.
- El modelo solo genera texto; no hay evidencia de soporte para vision, audio, tool calling ni agentes multi-paso en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero deben respetarse las condiciones de atribucion y el NOTICE del repositorio.
- El numero de descargas (15) y likes (0) sugiere una adopcion muy baja, por lo que la comunidad de soporte es limitada.
- No se especifica la longitud de contexto, lo que impide valorar su idoneidad para tareas de contexto largo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/granite-4.2-30b-Tensix-BFP4
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-30b
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/granite-4.2-30b-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Cuantizacion BFP GPTQ: https://github.com/XylolabsInc/tensix-bfp-gptq
- oTensix: https://github.com/XylolabsInc/oTensix
- Card referenciada en la model card: https://huggingface.co/Xylolabs/granite-4.2-30b-Tenstorrent-Tensix
- Benchmarks: ./BENCHMARKS.md (referenciado en la model card)
