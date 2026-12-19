# Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Tenstorrent-Tensix

## Resumen

NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Tenstorrent-Tensix es una cuantizacion del modelo base nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16, publicada por Xylolabs como proyecto comunitario independiente. El modelo esta empaquetado en tiles Tensix para aceleradores NPU de Tenstorrent (Wormhole y Blackhole), con pesos en formatos block-floating-point (`bfloat4_b` y `bfloat8_b`) y `bf16`/`fp32` para las capas no cuantizadas.

Se trata de un modelo MoE (Mixture of Experts) con 30.000 millones de parametros totales y 3.000 millones activos por token, segun la nomenclatura 30B-A3B del modelo base. La cuantizacion reduce el repositorio a 19,554 GB empaquetados, con una divergencia KL media de 0,0328 frente al modelo BF16 original, medida sobre 8.188 posiciones de WikiText-2 y Wikipedia en coreano.

Su relevancia radica en que permite ejecutar un modelo MoE de 30B en silicio de Tenstorrent con decodificacion trazada y soporte multi-chip (TP2 y TP4), ofreciendo una alternativa de inferencia local sobre hardware no-GPU con metricas de rendimiento y consumo energetico publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts); el modelo base combina atencion y capas Mamba-2 segun la model card |
| Parametros totales | 30B (segun nomenclatura 30B-A3B del modelo base) |
| Parametros activos | 3B (segun nomenclatura 30B-A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Block-floating-point: `bfloat4_b` (expertos enrutados), `bfloat8_b` (atencion, Mamba-2 y experto compartido), `bf16`/`fp32` (resto) |
| Idiomas soportados | en, es, fr, de, it, ja |
| Licencia | openmdw-1.1 (scripts auxiliares bajo Apache 2.0) |
| Formato de pesos | Tiles Tensix empaquetados (`bfp4-packed/`); unpack a BF16 mediante tensix-bfp-gptq |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 30B parametros totales con 3B activos por token. La model card del modelo cuantizado menciona explicitamente capas de atencion, capas Mamba-2 y un experto compartido, lo que indica una arquitectura hibrida que combina atencion con state space models (Mamba-2) y enrutamiento de expertos. Los tensores MTP (multi-token prediction) opcionales se han excluido en esta version (`num_nextn_predict_layers = 0`).

La cuantizacion aplicada es block-floating-point GPTQ: los expertos enrutados se cuantizan a `bfloat4_b` (4 bits con bloque de exponente compartido), mientras que atencion, Mamba-2 y el experto compartido se mantienen en `bfloat8_b`, y el resto en `bf16`/`fp32`. La divergencia KL media de 0,0328 sobre 8.188 posiciones de WikiText-2 y Wikipedia en coreano cuantifica la perdida de fidelidad respecto al modelo BF16. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base a partir de la informacion proporcionada.

## Capacidades

- Generacion de texto en seis idiomas: ingles, espanol, frances, aleman, italiano y japones.
- Razonamiento y generacion de codigo segun las capacidades heredadas del modelo base Nemotron 3.5 Lightning.
- Soporte de arquitectura MoE con enrutamiento de expertos, lo que reduce el coste computacional por token a 3B parametros activos.
- Ejecucion sobre NPU de Tenstorrent (Wormhole y Blackhole) mediante `tensix-runner` y kernels `tensix-kernels`.
- Soporte multi-chip con tensor parallelism (TP2 y TP4) en Blackhole.
- Decodificacion trazada (traced decode) con coincidencia greedy-32 respecto a transformers: 31+1/32 en 1 chip, 30+2/32 en TP2 y TP4, con PCC minimo por capa >= 0,999979.
- No se menciona soporte de tool calling, function calling, agentes, vision, audio ni modo thinking en la informacion disponible.

## Casos de uso

- Inferencia local en hardware Tenstorrent: despliegue del modelo en TT-QuietBox 2 (Blackhole p300c) para generacion de texto en entornos sin GPU NVIDIA, aprovechando el consumo medido de 67,4 W en 1 chip (0,690 J/tok) y 199,9 W en 4 chips (1,388 J/tok).
- Servicio de generacion de texto multilingue: el modelo cubre seis idiomas (en, es, fr, de, it, ja), adecuado para aplicaciones de traduccion, resumen o generacion de contenido en esos idiomas con un unico modelo.
- Prototipado de bajo consumo energetico: la eficiencia de 0,690 J/tok en 1 chip permite evaluar cargas de inferencia en escenarios donde el presupuesto de energia es critico, como edge computing o centros de datos con restricciones termicas.
- Investigacion en cuantizacion block-floating-point: el repositorio incluye herramientas `tensix-bfp-gptq` para unpack a BF16 y comparar fidelidad (KL 0,0328), util para estudiar tecnicas de cuantizacion 4-bit en arquitecturas MoE.
- Escalado multi-chip con tensor parallelism: el soporte TP2 y TP4 permite aumentar throughput de 91,09 tg128 (1 chip) a 130,11 tg128 (4 chips), adecuado para servir cargas concurrentes en un cluster de NPUs.
- Evaluacion de arquitecturas hibridas atencion + Mamba-2: investigadores pueden ejecutar el modelo en Tenstorrent para estudiar el comportamiento de state space models frente a atencion en tareas de generacion de texto.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole (TT-QuietBox 2, p300c 180 W TDP, batch 1, traced decode sin MTP):

| Carpeta | Chips | pp512 | tg128 | d4096 | Steady | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 854,89 | 91,09 | 89,80 | 97,74 | 67,4 | 0,690 |
| `bfp4-packed/` | 2 | 1.022,35 | 110,59 | 110,94 | 116,21 | 113,5 | 0,977 |
| `bfp4-packed/` | 4 | 1.071,31 | 130,11 | 128,05 | 144,01 | 199,9 | 1,388 |

Calidad de cuantizacion:

| Metrica | Valor |
|---|---|
| Mean KL (8.188 posiciones, WikiText-2 + Wikipedia coreano) | 0,0328 |
| Tamano empaquetado | 19,554 GB |
| Greedy-32 match vs transformers (1 chip) | 31+1/32 |
| Greedy-32 match vs transformers (TP2 y TP4) | 30+2/32 |
| PCC minimo por capa | >= 0,999979 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU de Tenstorrent, familias Wormhole y Blackhole (probado en Blackhole p300c, TT-QuietBox 2).
- VRAM: no aplica directamente; el modelo se ejecuta en memoria de la NPU Tensix. Tamano empaquetado: 19,554 GB.
- Consumo medido: 67,4 W (1 chip), 113,5 W (2 chips), 199,9 W (4 chips) en Blackhole p300c.
- No cabe en GPU consumer: el formato de pesos es especifico de tiles Tensix (`bfp4-packed/`) y requiere unpack a BF16 mediante `tensix-bfp-gptq` para usarse en otro hardware.
- Opciones de despliegue: `tensix-runner` (repositorio XylolabsInc/tensix-runner) con `tensix-kernels`, sobre TT-NN 0.83.0.
- Throughput: 91,09 tg128 en 1 chip, 110,59 en 2 chips, 130,11 en 4 chips; prefill pp512 de 854,89 a 1.071,31 segun numero de chips.
- Eficiencia: 0,690 J/tok (1 chip), 0,977 J/tok (2 chips), 1,388 J/tok (4 chips).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Tenstorrent-Tensix | 30B totales / 3B activos | no disponible | Tiles Tensix BFP4/BFP8 | openmdw-1.1 | Tenstorrent Wormhole/Blackhole |
| nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 | 30B totales / 3B activos | no disponible | BF16 safetensors | openmdw-1.1 | GPU NVIDIA |
| Modelos MoE 30B-A3B de otros fabricantes | 30B / 3B activos | no disponible | safetensors/GGUF | variable | GPU / CPU |

La comparativa con modelos de terceros no esta disponible en la informacion proporcionada. El modelo base BF16 es la referencia directa de fidelidad (KL 0,0328).

## Limitaciones y advertencias

- La cuantizacion a `bfloat4_b` en expertos enrutados introduce una divergencia KL media de 0,0328 frente al modelo BF16; en tareas sensibles a precision puede degradarse la calidad.
- Los tensores MTP estan excluidos (`num_nextn_predict_layers = 0`), por lo que no se dispone de decodificacion especulativa multi-token en esta version.
- El formato de pesos es especifico de Tenstorrent Tensix; no es directamente ejecutable en GPU sin unpack previo a BF16 con `tensix-bfp-gptq`.
- La licencia OpenMDW-1.1 impone condiciones que deben revisarse antes de uso comercial; los scripts auxiliares estan bajo Apache 2.0.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion, longitud de contexto maxima ni restricciones especificas de idioma mas alla de los seis idiomas listados.
- Las metricas de rendimiento se han medido con batch 1 y decodificacion trazada; el throughput en cargas concurrentes o con batch mayor no esta documentado.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Benchmarks detallados: BENCHMARKS.md en el repositorio del modelo
