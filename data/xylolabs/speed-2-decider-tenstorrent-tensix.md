# Xylolabs/Speed-2-Decider-Tenstorrent-Tensix

## Resumen

Speed-2-Decider-Tenstorrent-Tensix es una cuantizacion del modelo base sKT-Ai-Labs/Speed-2-Decider realizada por Xylolabs, adaptada para ejecutarse en aceleradores NPU de Tenstorrent (arquitecturas Wormhole y Blackhole) mediante el stack tt-metal y TT-NN. Los pesos originales se han reasignado sin perdida a la implementacion MixtralForCausalLM de la libreria transformers, con 12 capas, 32 expertos y enrutamiento top-2, embeddings BF16 con pesos atados y un fichero de parametros de calibracion.

El modelo esta orientado a la generacion de texto con un perfil muy especifico: la toma de decisiones "tipadas" (por ejemplo, responder true/false ante una pregunta). El repositorio ofrece dos variantes packed: BFP8 (atencion y expertos enrutados en bfloat8_b, router, norms y embeddings en bf16) y BFP4 (expertos enrutados en bfloat4_b con GPTQ, atencion en bfloat8_b), con tamanos de 0,939 GB y 0,637 GB respectivamente.

Es relevante como ejemplo practico de despliegue de un modelo MoE cuantizado en hardware NPU no-GPU, con metricas de fidelidad frente a BF16 (KL divergence y acuerdo en decisiones tipadas) y datos de rendimiento y consumo en un TT-QuietBox 2 Blackhole.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE basada en Mixtral (MixtralForCausalLM), 12 capas, 32 expertos, top-2 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP8 (bfloat8_b + bf16) y BFP4 (bfloat4_b GPTQ + bfloat8_b + bf16) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors; empaquetado propietario Xylolabs (bfp8-packed, bfp4-packed) con calibracion en calibration_params.json |

## Arquitectura y entrenamiento

El modelo deriva de sKT-Ai-Labs/Speed-2-Decider (revision e2801430d4b3), sobre el que Xylolabs ha realizado una reasignacion de pesos hacia una estructura MixtralForCausalLM con 12 capas, 32 expertos y seleccion top-2, con embeddings BF16 atados. La cuantizacion emplea block floating point especifico de Tenstorrent (bfloat8_b y bfloat4_b), en el caso BFP4 combinado con GPTQ para los expertos enrutados, y un fichero de parametros de calibracion para preservar la fidelidad numerica.

No se dispone de informacion sobre los datos de entrenamiento originales, composicion del dataset, numero de tokens, ni sobre fases de RLHF o DPO. La documentacion indica que la reasignacion de pesos es sin perdida ("losslessly") y que la fidelidad frente a BF16 se midio en 8.176 posiciones (WikiText-2 test y Wikipedia en koreano) y en 20 prompts de cuatro esquemas de flujo de trabajo.

## Capacidades

- Generacion de texto en ingles con foco en decisiones tipadas (salidas estructuradas tipo true/false).
- Razonamiento acotado a tareas de decision ("Should we refund?"), con prompts que presentan opciones y el modelo devuelve una eleccion.
- Ejecucion de modelos MoE cuantizados en NPU Tenstorrent Blackhole y Wormhole.
- Compatibilidad funcional con la implementacion MixtralForCausalLM, lo que permite comparar salidas frente a transformers BF16.
- Decodificacion experimental con tracing y kernels propios (tensix-kernels), con soporte de decodificacion greedy verificada (32/32 tokens en bfp8, 30+1/32 en bfp4 frente a BF16).
- No se documentan capacidades de tool calling, agentes, vision, audio o modo de razonamiento extendido.

## Casos de uso

- Clasificacion o decision binaria estructurada en backend: el modelo responde a prompts con opciones (true/false) y su fidelidad tipada (19/20 en BFP8, 16/20 en BFP4) lo hace apto para enrutar flujos internos donde la salida debe ser determinista y acotada.
- Despliegue en hardware no-GPU: integracion en servidores con Tenstorrent Blackhole o Wormhole para inferencia de baja latencia en entornos donde no se quiere depender de GPU CUDA.
- Evaluacion comparativa de cuantizacion: uso del repositorio para medir la deriva de probabilidades (KL de 0,0074 en BFP8 y 0,0249 en BFP4) frente a BF16 en distintas tareas de decision.
- Prototipos de agentes ligeros: el modelo puede integrarse en pipelines que requieran decisiones discretas rapidas (filtrar, aprobar o rechazar) con rendimiento declarado de 658 tok/s sostenidos en Blackhole BFP8.
- Benchmarking de kernels NPU: el repositorio sirve como caso de prueba para validar kernels TT-NN y el stack tt-metal en modelos MoE cuantizados.
- Investigacion sobre block floating point: permite analizar el impacto practico de bfloat8_b y bfloat4_b sobre modelos MoE en hardware de bajo consumo (41,3 W en BFP8 con sostenido de 658 tok/s).

## Benchmarks y rendimiento

Fidelidad de cuantizacion frente a BF16 (KL sobre 8.176 posiciones; acuerdo tipado sobre 20 prompts):

| Variante | Formato | Tamano (GB) | Mean KL a BF16 | Acuerdo tipado |
|---|---|---:|---:|---:|
| Xylolabs BFP8 | bfloat8_b + bf16 | 0,939 | 0,0074 | 19/20 |
| Xylolabs BFP4 | bfloat4_b (GPTQ) + bfloat8_b + bf16 | 0,637 | 0,0249 | 16/20 |

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, p300c a 180 W, batch 1, decodificacion trazada):

| Variante | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | Sostenido tg (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| bfp8-packed | 1 | 8.426,46 | 645,21 | 577,58 | 658,35 | 41,3 | 0,063 |
| bfp4-packed | 1 | 8.901,38 | 670,34 | 574,11 | 757,06 | 47,7 | 0,063 |

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- NPU Tenstorrent Blackhole (p300c, limite de placa de 180 W) y Wormhole, ejecutando el stack tt-metal con TT-NN 0.83.0.
- Huella en disco: 0,939 GB (bfp8-packed) y 0,637 GB (bfp4-packed); el repositorio ocupa 1,6 GB.
- Consumo medido en Blackhole: 41,3 W (BFP8) y 47,7 W (BFP4) a batch 1.
- Rendimiento medido en 1 chip: prefill de 8,4k-8,9k tok/s (pp512), decode de 645-670 tok/s (tg128) y sostenido de 658-757 tok/s.
- No se documenta soporte para GPU CUDA ni para inferencia en consumer GPU; la ejecucion esta dirigida a NPU Tenstorrent mediante tensix-runner.
- Opciones de despliegue: tensix-runner y tensix-kernels (v0.4.0), imagen oTensix (speed2-decider:latest) y unpack a BF16 con tensix-bfp-gptq.
- El primer arranque compila los kernels, por lo que la latencia inicial es mayor que en ejecuciones posteriores.

## Comparativa con modelos similares

| Modelo | Tipo | Cuantizacion | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Speed-2-Decider-Tenstorrent-Tensix | MoE (Mixtral, 12 capas, 32 expertos, top-2) | BFP8 / BFP4 (GPTQ) | Tenstorrent Blackhole/Wormhole | Apache 2.0 | Hugging Face (repo publico) |
| sKT-Ai-Labs/Speed-2-Decider | Modelo base MoE | BF16 | no disponible | Apache 2.0 | Hugging Face |
| MixtralForCausalLM original (referencia) | MoE Mixtral | BF16 | GPU | dependiente del modelo Mixtral | transformers |

No se han encontrado comparativas directas con otros modelos de la misma categoria en la informacion disponible.

## Limitaciones y advertencias

- El modelo esta entrenado para ingles y para un dominio de decision muy acotado; no se documenta rendimiento general en otras tareas.
- La deriva de probabilidades en BFP4 es mayor (KL 0,0249 frente a 0,0074 en BFP8) y reduce el acuerdo tipado a 16/20, por lo que se recomienda BFP8 para cargas sensibles.
- No se documenta la longitud de contexto, los parametros totales ni el numero de tokens de entrenamiento, lo que dificulta estimar comportamiento en prompts largos.
- La ejecucion depende de un stack propietario (tensix-runner, tensix-kernels) y de versiones concretas (TT-NN 0.83.0), lo que introduce riesgo de rotura en actualizaciones.
- El proyecto se declara independiente y no afiliado ni patrocinado por Tenstorrent Inc.; las marcas Tensix, Blackhole y Wormhole pertenecen a Tenstorrent.
- Riesgo de alucinacion no evaluado en la documentacion disponible; conviene limitar las salidas a esquemas estructurados y validar en produccion.
- No se documenta soporte de tool calling ni de agentes multi-paso mas alla de las tareas de decision evaluadas.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Speed-2-Decider-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/sKT-Ai-Labs/Speed-2-Decider
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/speed-2-decider-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Kernels: https://github.com/XylolabsInc/tensix-kernels
- Herramienta de cuantizacion/unpack: https://github.com/XylolabsInc/tensix-bfp-gptq
- oTensix: https://github.com/XylolabsInc/oTensix
- Benchmarks detallados: ./BENCHMARKS.md (referenciado en la model card)
