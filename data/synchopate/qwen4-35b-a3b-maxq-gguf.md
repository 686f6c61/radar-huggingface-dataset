# Synchopate/Qwen4-35B-A3B-MaxQ-GGUF

## Resumen

Synchopate/Qwen4-35B-A3B-MaxQ-GGUF es una coleccion de cuantizaciones GGUF del modelo Qwen/Qwen4-35B-A3B, un transformer multimodal de tipo Mixture of Experts desarrollado por Alibaba (Qwen). El repositorio lo mantiene el usuario Synchopate y su objetivo es claro: hacer que un modelo MoE de gran tamano pueda ejecutarse en estaciones de trabajo de CPU con 16, 24, 32 o 64 GB de RAM, Macs Apple Silicon de 16 GB y GPUs de 12 GB o mas, sin necesidad de hardware de datacenter.

La aportacion tecnica principal es el empaquetado "AllInOne" en un unico fichero GGUF, que resuelve el cuello de botella de la tabla Per-Layer Embedding (PLE) del modelo base (160M x 128), imposible de cuantizar con los K-quants estandar de tipo QK_K=256. Para ello emplean tipos ggml propios (SignedQ2_0, VQ3_64) y pesos de Multi-Token Prediction (MTP) horneados en el bloque 40, lo que permite decodificacion especulativa sin fichero separado.

El resultado son variantes que van desde los 17,43 GB (16 GB tier) hasta los 49,11 GB (Q8-Smart, 64 GB tier), con soporte de vision mediante proyectores mmproj, licencia Apache 2.0 y compatibilidad con llama.cpp, LM Studio, Ollama y la distribucion propia llama-modchip v3.3.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) multimodal con Per-Layer Embeddings (PLE) y Multi-Token Prediction (MTP) |
| Parametros totales | 20.480.458.752 (~20,48B segun safetensors del modelo base) |
| Parametros activos | no disponible (el nombre comercial indica "A3B", ~3B activos, pero no se confirma en la informacion) |
| Longitud de contexto | Verificado NIAH a 10.477 tokens; contexto maximo no disponible |
| Tipos de cuantizacion | Q8-Smart, MaxQ-32GB, MaxQ-16GB, MaxQ-24GB (VQ3_64); PLE en SignedQ2_0 (Q2_0, tipo 42) y MXFP4; engramas MXFP4, VQ3_64 y SignedQ2_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (single-file AllInOne y modulares con `--ple`); proyectores mmproj en BF16 y F16 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo Mixture of Experts con atencion estandar y una innovacion estructural clave: una tabla de Per-Layer Embedding (PLE) de 160M entradas por 128 dimensiones que se consulta en cada capa. Ademas incorpora un bloque NextN de Multi-Token Prediction en la capa 40 (blk.40), que actua como cabezal de borrador para decodificacion especulativa. El repositorio ha actualizado estos pesos MTP a la version del 7 de diciembre (commit e45bb9529f2e de Qwen/Qwen4-35B-A3B), mejorando la aceptacion del borrador en los tokens 2 y 3 entre un 15% y un 22% con `--spec-type routecrack2` o `--spec-type draft-mtp` y `--spec-draft-n-max 3`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni las fases de RLHF o DPO del modelo base. La contribucion del autor del repositorio es exclusivamente de cuantizacion y empaquetado: introduce tipos ggml personalizados (SignedQ2_0, VQ3_64) para comprimir la PLE y el tronco, hornea el MTP en el fichero principal para eliminar el fichero `-md` separado y reduce duplicaciones de tensores `token_embd` y `output.weight`, ahorrando entre 0,8 y 1,1 GB de RAM. La decodificacion especulativa RouteCrack 2.0 se activa automaticamente en los AllInOne.

## Capacidades

- Generacion de texto y razonamiento general en un modelo MoE de ~20B parametros totales con ~3B activos.
- Capacidades multimodales de vision mediante los proyectores `mmproj-Qwen4-35B-A3B-BF16.gguf` (902,8 MB) y `mmproj-Qwen4-35B-A3B-F16.gguf` (899,3 MB), con encoder `qwen3vl_merger` de 334 tensores.
- Decodificacion especulativa integrada mediante MTP horneado y RouteCrack 2.0, con ganancia declarada del 15-22% en velocidad.
- Inferencia en CPU pura verificada a 32,37 tok/s en la variante MaxQ-16GB-AllInOne.
- Soporte de contexto largo verificado con prueba NIAH de 10.477 tokens (resultado PASS).
- Compatibilidad con LM Studio, Ollama, llama.cpp stock (b12981+) y llama-modchip v3.3.0+.
- Soporte de tool calling, agentes y modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en estaciones de trabajo sin GPU: la variante MaxQ-16GB-AllInOne (17,43 GB en disco, 13,36-14,31 GiB de RAM pico a 10K de contexto) permite ejecutar un MoE multimodal en un portatil de 16 GB o un Mac mini M4, algo inviable con cuantizaciones estandar.
- Asistente local con vision en equipos Apple Silicon: combinando el tronco AllInOne con el proyector `mmproj-F16` se obtiene un pipeline de imagen + texto completamente offline, util para analisis documental o accesibilidad.
- Servicio de inferencia en CPU para entornos air-gapped: con llama.cpp stock b12981+ y el fichero AllInOne se puede levantar un `llama-server` sin dependencias de CUDA ni de parches, apropiado para entornos con requisitos de aislamiento de red.
- Prototipado rapido en GPU de 12 GB: la variante de 16 GB cabe en tarjetas consumer de 12 GB o mas, permitiendo validar flujos multimodales antes de escalar a hardware mayor.
- Investigacion sobre cuantizacion extrema: los engramas SignedQ2_0 (5,760 GB, -50% frente a IQ4_NL) y VQ3_64 (7,680 GB, -33,3%) son material de estudio para quienes trabajan en compresion de tablas de embedding de gran cardinalidad.
- Evaluacion comparativa de decodificacion especulativa: el MTP horneado y RouteCrack 2.0 permiten medir ganancias de aceptacion de borrador en CPU frente a configuraciones sin MTP, con ahorro de 0,8-1,1 GB de RAM.
- Despliegue en 64 GB para maxima calidad: la variante Q8-Smart-AllInOne (49,11 GB, 85,33% en MMLU-300) sirve para tareas que requieren la mayor fidelidad posible del modelo base en un solo fichero.

## Benchmarks y rendimiento

| Variante | Tamano disco | PPL WT2 | MMLU-300 | Blind | RAM pico | Notas |
|---|---|---|---|---|---|---|
| Q8-Smart-AllInOne | 49,11 GB (45,74 GiB) | 6,0275 | 256/300 (85,33%) | 213/250 | 38,49 GiB | Tier 64 GB |
| MaxQ-32GB-AllInOne | 26,89 GB (25,05 GiB) | 6,1797 | 249/300 (83,00%) | no disponible | no disponible | Tier 32 GB |
| MaxQ-16GB-AllInOne | 17,43 GB (16,23 GiB) | no disponible | no disponible | no disponible | 13,36-14,31 GiB a 10K | 32,37 tok/s en CPU; NIAH PASS a 10.477 tokens |

No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, MMLU completo, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 13,36-14,31 GiB pico para MaxQ-16GB-AllInOne a 10K de contexto; 38,49 GiB pico para Q8-Smart-AllInOne.
- Perfiles objetivo declarados: 16 GB, 24 GB, 32 GB y 64 GB de RAM en CPU; Macs Apple Silicon de 16 GB; GPUs de 12 GB o mas.
- GPU recomendadas: no se especifican modelos concretos (A100, H100, RTX 4090); el foco del repositorio es CPU-first, con soporte de Metal y Vulkan via llama.cpp.
- Cabe en GPU consumer: si, la variante de 16 GB esta pensada para GPUs de 12 GB o mas.
- Opciones de despliegue: llama.cpp stock b12981+, llama-modchip v3.3.0+ (necesario para VQ3_64), LM Studio, Ollama (solo AllInOne, no modulares), llama-server y llama-cli.
- Throughput: 32,37 tok/s en CPU pura para MaxQ-16GB-AllInOne; ganancia del 15-22% con MTP actualizado y RouteCrack 2.0. No se proporcionan latencias de primera token ni throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Synchopate Qwen4-35B-A3B-MaxQ-GGUF | ~20,48B (MoE) | verificado 10.477 tok | Apache 2.0 | GGUF single-file | Vision via mmproj; CPU-first |
| Qwen/Qwen4-35B-A3B (base) | ~20,48B (MoE) | no disponible | Apache 2.0 | safetensors | Modelo original, requiere GPU |
| Unsloth UD-Q4_K_XL / UD-IQ2_XXS | mismo base | no disponible | Apache 2.0 | GGUF | Referencia comparativa del autor; sin MTP horneado y con PLE menos comprimida (+11,36 GB y +5,57 GB respectivamente) |

No se dispone de datos de benchmarks de terceros para comparar directamente con otras cuantizaciones del mismo modelo base.

## Limitaciones y advertencias

- La variante MaxQ-24GB y el engrama VQ3_64 usan un tipo de tensor propietario (GGML_TYPE_VQ3_64, slot ABI 45) que exige llama-modchip v3.3.0+; no funcionan en llama.cpp stock, LM Studio ni Ollama.
- Los troncos modulares requieren el flag `--ple <engram.gguf>` en llama-server o llama-cli y no son compatibles con `ollama run` ni LM Studio.
- Los ficheros descargados antes del 7 de diciembre de 2026 necesitan parcheo manual del MTP mediante `update_mtp_dec07.py` para aprovechar la mejora de decodificacion especulativa.
- No hay informacion sobre sesgos, tasas de alucinacion ni evaluaciones de seguridad del modelo base en la documentacion disponible.
- El soporte de idiomas no esta documentado; no se puede garantizar calidad multilingue sin validacion propia.
- El contexto maximo real no se especifica; solo se verifica NIAH a 10.477 tokens, por lo que contextos mayores no estan garantizados.
- El repositorio tiene solo 2 likes frente a 11.351 descargas, lo que sugiere baja validacion comunitaria; conviene verificar la integridad de los pesos antes de usos en produccion.
- Aunque la licencia es Apache 2.0, el uso comercial de las cuantizaciones modificadas (tipos ggml propios) deberia revisarse contra los terminos del modelo base y de llama-modchip.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Synchopate/Qwen4-35B-A3B-MaxQ-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio llama-modchip: https://github.com/synchopate/llama-modchip
- Release llama-modchip v3.3.0: https://github.com/synchopate/llama-modchip/releases/tag/v3.3.0
- Script de actualizacion MTP: https://huggingface.co/Synchopate/Qwen4-35B-A3B-MaxQ-GGUF/resolve/main/MTP/update_mtp_dec07.py
- llama.cpp (base de llama-modchip): https://github.com/ggml-org/llama.cpp
