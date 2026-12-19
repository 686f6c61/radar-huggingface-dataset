# Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Tensix-BFP4-Experts

## Resumen

NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Tensix-BFP4-Experts es una cuantizacion de los pesos del modelo base nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16, publicada por Xylolabs y empaquetada especificamente para las NPU Tensix de Tenstorrent (Wormhole y Blackhole). El modelo base es un transformer de tipo Mixture-of-Experts (MoE) con 30B de parametros totales y 3B activos por token, segun la nomenclatura del propio identificador.

La relevancia de esta variante radica en que no es una cuantizacion generica para GPU, sino un formato de bloque (block floating point) disenado para el flujo de compilacion de Tenstorrent: tt-metal, tt-nn y tt-forge. Los expertos enrutados se almacenan en `bfloat4_b`, mientras que la atencion, Mamba-2 y el experto compartido usan `bfloat8_b`, y el resto de tensores permanecen en `bf16`/`fp32`. El repositorio ocupa 19.6 GB y se distribuye como tiles Tensix empaquetados en `bfp4-packed/`.

Se trata de un proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc., pensado para ejecutar inferencia de un MoE de 30B en hardware de IA no convencional con un consumo y una huella de memoria reducidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con capas Mamba-2 y atencion; pesos empaquetados en tiles Tensix (block floating point) |
| Parametros totales | 30B (segun nomenclatura del modelo; recuento sin verificar) |
| Parametros activos | 3B (segun nomenclatura del modelo; recuento sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `bfloat4_b` (expertos enrutados), `bfloat8_b` (atencion, Mamba-2, experto compartido), `bf16`/`fp32` (resto) |
| Idiomas soportados | en, es, fr, de, it, ja |
| Licencia | openmdw-1.1 (codigo auxiliar bajo Apache 2.0) |
| Formato de pesos | safetensors empaquetados como tiles Tensix en `bfp4-packed/`; descompresion a BF16 mediante tensix-bfp-gptq |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Mixture-of-Experts con 30B de parametros totales y 3B activos, que combina capas de atencion con capas Mamba-2, segun se desprende de la descripcion del empaquetado (los tensores de atencion, Mamba-2 y del experto compartido se cuantizan a `bfloat8_b`). Los tensores MTP (multi-token prediction) opcionales se excluyen de esta exportacion, con `num_nextn_predict_layers = 0`.

La innovacion de esta ficha es el formato de cuantizacion: un esquema de block floating point (`bfloat4_b` y `bfloat8_b`) aplicado de forma selectiva por tipo de tensor y empaquetado en tiles nativos de Tensix. El autor reporta una divergencia media de KL de 0.0328 medida sobre 8.188 posiciones de WikiText-2 test y Wikipedia en coreano, lo que cuantifica la perdida de fidelidad respecto al modelo BF16. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto autoregresiva en seis idiomas (ingles, espanol, frances, aleman, italiano y japones).
- Razonamiento y generacion de codigo propias de un modelo de 30B con 3B activos, aunque no hay evaluaciones publicadas en esta ficha.
- Ejecucion en NPU Tenstorrent Tensix (Wormhole y Blackhole) mediante tensix-runner y tensix-kernels sobre TT-NN 0.83.0.
- Decodificacion trazada (traced decode) con coincidencia greedy-32 respecto a transformers (31+1/32 en 1 chip, 30+2/32 en TP2 y TP4, PCC minimo por capa >= 0.999979).
- Soporte de tensor paralelismo (TP2, TP4) en configuraciones multi-chip.
- No se documentan capacidades de vision, audio, tool calling ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Inferencia en hardware Tenstorrent: despliegue del modelo en TT-QuietBox 2 (Blackhole p300c) para servir generacion de texto con bajo consumo energetico (0,690 J/token en 1 chip, 1,388 J/token en 4 chips), aprovechando el empaquetado nativo de tiles.
- Prototipado de modelos MoE en NPU: evaluacion de arquitecturas MoE de 30B en aceleradores no GPU, usando la coincidencia greedy-32 con transformers como referencia de correccion numerica.
- Servicio multilingue de generacion de texto en seis idiomas europeos y japones, con un modelo de huella reducida (19,6 GB empaquetado) respecto al BF16 completo.
- Investigacion en cuantizacion block floating point: comparacion de la divergencia KL (0,0328) frente a otros esquemas de cuantizacion y estudio de la sensibilidad por tipo de tensor (expertos vs atencion vs Mamba-2).
- Despliegue en entornos con restricciones de memoria y potencia: el formato BFP4 reduce el peso a 19,554 GB empaquetados, adecuado para nodos con TDP limitado (180 W por chip en Blackhole p300c).
- Validacion de pipelines de compilacion tt-forge/tt-metal: uso del modelo como carga de prueba para verificar kernels y trazado de decodificacion en nuevas versiones de TT-NN.
- Generacion de texto en lote pequeno (batch 1) para aplicaciones interactivas donde el throughput de 91-130 tokens/s (tg128) es suficiente.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, Blackhole p300c, 180 W TDP, batch 1, decodificacion trazada sin MTP):

| Chips | pp512 | tg128 | d4096 | Steady | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|
| 1 | 854,89 | 91,09 | 89,80 | 97,74 | 67,4 | 0,690 |
| 2 | 1.022,35 | 110,59 | 110,94 | 116,21 | 113,5 | 0,977 |
| 4 | 1.071,31 | 130,11 | 128,05 | 144,01 | 199,9 | 1,388 |

Fidelidad de la cuantizacion: KL media de 0,0328 sobre 8.188 posiciones de WikiText-2 test y Wikipedia en coreano. Coincidencia greedy-32 con transformers: 31+1/32 en 1 chip, 30+2/32 en TP2 y TP4, PCC minimo por capa >= 0,999979. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix (Wormhole y Blackhole), no GPU convencional.
- Huella de pesos: 19,554 GB empaquetados en `bfp4-packed/`; el repositorio completo ocupa 19,6 GB.
- Configuraciones medidas: 1, 2 y 4 chips Blackhole p300c (TT-QuietBox 2), con 67,4 W, 113,5 W y 199,9 W respectivamente.
- No cabe en GPU consumer: el formato esta disenado para tiles Tensix y no se distribuye en GGUF ni en safetensors estandar para CUDA.
- Despliegue: tensix-runner (commit `ce67aea`/`fd4b99b`/`61c7a31`) con tensix-kernels (`02d7470`/`2dae43e`) sobre TT-NN 0.83.0.
- Descompresion a BF16: `python -m tensix_bfp.packed unpack` mediante tensix-bfp-gptq.
- Latencia y throughput: tg128 de 91,09 tokens/s (1 chip), 110,59 (2 chips) y 130,11 (4 chips); pp512 de 854,89 a 1.071,31 tokens/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware |
|---|---|---|---|---|---|
| Este modelo (BFP4 Experts) | 30B totales / 3B activos | no disponible | Tiles Tensix BFP4/BFP8 | openmdw-1.1 | NPU Tensix |
| NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 | 30B totales / 3B activos | no disponible | safetensors BF16 | openmdw-1.1 | GPU/NPU generica |
| Alternativas de 30B MoE en GPU | no disponible | no disponible | GGUF/safetensors | no disponible | GPU |

La unica comparativa directa disponible es con el modelo base BF16 del que deriva; no se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; las marcas Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Dependencia de hardware especifico: el formato de tiles Tensix no es portable a GPU CUDA ni a CPU sin descompresion previa a BF16.
- Divergencia de cuantizacion: KL media de 0,0328 frente al BF16; puede afectar a tareas sensibles a precision numerica.
- Sin benchmarks de calidad publicados: no hay datos de MMLU, HumanEval ni GSM8K para esta variante.
- Exclusion de tensores MTP (`num_nextn_predict_layers = 0`): no se dispone de decodificacion especulativa en esta exportacion.
- Recuento de parametros sin verificar: el tamano de 30B/3B proviene de la nomenclatura del modelo, no de un recuento confirmado.
- Licencia openmdw-1.1: las condiciones de uso comercial deben verificarse en el fichero LICENSE del repositorio; el codigo auxiliar es Apache 2.0.
- Riesgo de alucinacion y sesgos no evaluados en la informacion disponible.
- Longitud de contexto no documentada, lo que impide planificar cargas de contexto largo.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Tensix-BFP4-Experts
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- BENCHMARKS.md (referenciado en la model card): ./BENCHMARKS.md
