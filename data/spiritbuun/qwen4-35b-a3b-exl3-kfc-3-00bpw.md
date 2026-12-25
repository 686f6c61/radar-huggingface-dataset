# spiritbuun/Qwen4-35B-A3B-EXL3-KFC-3.00bpw

## Resumen

Qwen4-35B-A3B-EXL3-KFC-3.00bpw es una cuantización de 3 bits por peso (3.00 bpw) del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario spiritbuun. Emplea el método EXL3-KFC (Kronecker-Fisher Calibrated EXL3), que combina BlockLDLQ de dos lados con asignación fraccionaria óptima de bits por experto (K en {2.0, 2.5, 3.0, 3.5, 4.0, 5.0} con `mul1`), calibración logit-KL `svh` de coste cero, una tabla PLE `ng8` sin pérdida residente en RAM de host y una cabeza de borrador especulativa MTP destilada on-policy (`c93e56`, 254 MiB).

El objetivo es reducir el coste de memoria de un MoE de 35B de parámetros totales manteniendo la fidelidad de distribución respecto al modelo BF16 original. Según la model card, la variante de 3.00 bpw ocupa 12,72 GiB de VRAM de núcleo en GPU (14,74 GiB contando embeddings BF16, codificador visual BF16 y la capa MTP), con una mediana de KLD de 0,014517 y un 0,141 % de flips en tokens de alta confianza (`p≥0,90`).

Frente a cuantizaciones comunitarias comparables (EXLR8, REXL3, FITQ, TQ), el autor reporta ahorros de entre 1,7 y 3,0 GiB de VRAM para una calidad equivalente, y una equivalencia con cuantizaciones de 4 bits (UD-Q4_K_M / UD-Q4_K_XL) usando 6,3-7,3 GiB menos de VRAM. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia Qwen4, tipo `qwen4_moe`), con MTP y tabla PLE `ng8` |
| Parametros totales | No disponible con verificacion; la nomenclatura del modelo base indica 35B-A3B (35B totales, 3B activos) |
| Parametros activos | 3B segun la nomenclatura del modelo base (dato no verificado en la ficha) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | EXL3 trellis `mul1` a 3.00 bpw, con expertos MoE de bits fraccionarios (2.5 / 3.5) y asignacion mixta de K por experto; `lm_head` en K=8; `embed_tokens` y codificador visual en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repositorio de 36,7 GB); libreria `exllamav3` |

## Arquitectura y entrenamiento

El checkpoint no es un modelo entrenado desde cero, sino una cuantizacion del modelo base Qwen/Qwen4-35B-A3B. La arquitectura subyacente es un transformer de mezcla de expertos (`qwen4_moe`) con capas PLE (Per-Layer Embeddings) almacenadas en una tabla `ng8` sin perdida de 20,80 GB que permanece en RAM de host con coste cero de VRAM. Se conservan intactos en BF16 tanto los `embed_tokens` como el `model.visual` (codificador visual), y el `lm_head` se mantiene en K=8.

La capa de cuantizacion, EXL3-KFC, aplica BlockLDLQ bidireccional guiado por Kronecker-Fisher, asigna de forma globalmente optima una K fraccionaria a cada experto (politica `mul1`) y calibra con logit-KL de coste cero (`svh`). Ademas, incluye una cabeza de borrador especulativa MTP destilada on-policy (`c93e56`) de 254 MiB para decodificacion especulativa. Los detalles del dataset de calibracion no se especifican en la informacion disponible; la evaluacion se realizo sobre `sealed_v3_140`, 140 documentos retenidos de 2.048 tokens cada uno (286.580 tokens en 7 dominios).

## Capacidades

- Generacion de texto conversacional en pipeline `text-generation`.
- Razonamiento e inferencia multi-paso, al ser una cuantizacion fiel del modelo base Qwen4-35B-A3B (calidad verificada mediante KLD y flips, no mediante benchmarks de tareas).
- Capacidad multimodal potencial: se preserva el codificador visual `model.visual` en BF16, por lo que la entrada visual del modelo base permanece operativa.
- Decodificacion especulativa nativa mediante la cabeza MTP destilada (`--spec-type draft-mtp` en `buun-llama-cpp`).
- Soporte de tool calling, uso en agentes y capacidades multilingues: heredadas del modelo base, aunque no se documentan explicitamente en la ficha de esta cuantizacion.
- Compatibilidad con motores EXL3 que soporten K mixta por experto y expertos MoE de medio bit: `buun-llama-cpp`, `llamAmpere` y `REXL3`.

## Casos de uso

- Despliegue local en GPU de consumo con 16 GB de VRAM: la variante de 3.00 bpw requiere 12,72 GiB de VRAM de nucleo y 14,74 GiB en modo completo, por lo que cabe en tarjetas de 16 GB como la RTX 4080 o 4090 mientras una tabla PLE de 20,80 GB permanece en RAM de sistema.
- Inferencia de un MoE de 35B con coste de activacion de 3B: la combinacion de cuantizacion de 3 bits y activacion dispersa da throughput alto en hardware modesto, adecuado para servidores de un solo nodo.
- Generacion de codigo y razonamiento asistido en entornos sin acceso a la nube: al mantener fidelidad de distribucion respecto al BF16 (KLD mediana 0,014517), las tareas sensibles a la exactitud del original son viables.
- Servicio conversacional multiusuario con decodificacion especulativa: la cabeza MTP acelera la generacion de tokens, lo que reduce la latencia por peticion en un endpoint `llama-server`.
- Evaluacion e investigacion de tecnicas de cuantizacion: el checkpoint es un punto de referencia reproducible en la frontera de Pareto KLD frente a VRAM, con material comparativo publicado frente a EXLR8, REXL3, FITQ y TQ.
- Flujos con entrada visual: el codificador visual BF16 intacto permite reutilizar las capacidades de vision del modelo base aunque el resto de pesos este cuantizado a 3 bits.

## Benchmarks y rendimiento

Resultados de fidelidad de cuantizacion publicados en la model card (evaluacion `sealed_v3_140`, 286.580 tokens):

| Metrica | EXL3-KFC-3.00 (este) | EXLR8-3.00 | EXLR8-3.50 | FITQ-3.50 (aktor) | FITQ-4.00 (aktor) |
|---|---|---|---|---|---|
| VRAM nucleo | 12,72 GiB | 13,71 GiB | 15,58 GiB | 14,66 GiB | 16,54 GiB |
| Mediana KLD | 0,014517 | ~1,40x peor (0,0203 aprox.) | ~igual que KFC-3.00 | ~1,40x peor que KFC-3.00 | 0,011141 |
| Media KLD | 0,05495 | no disponible | no disponible | no disponible | no disponible |
| Flips p>=0.90 | 0,141 % | ~1,87x peor | no disponible | no disponible | 0,095 % |

Otros datos reportados: EXL3-KFC-3.25 (13,86 GiB) mejora un 24 % en mediana KLD a EXLR8-3.50 (0,011656 frente a 0,014483); EXL3-KFC-3.50 (14,86 GiB) obtiene 0,009935 de mediana KLD y 0,065 % de flips. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: 12,72 GiB de nucleo (decodificador de texto de 40 capas mas `lm_head`); 14,74 GiB en modo completo con embeddings BF16, codificador visual BF16 y MTP de 254 MiB.
- RAM de host: aproximadamente 21 GiB para la tabla PLE `ng8` descargada (`ngram_embedding.safetensors`, 20,80 GB), con coste cero de VRAM.
- Disco: 15,85 GB de pesos, 36,65 GB incluyendo la tabla PLE.
- GPU: cabe en tarjetas de consumo de 16 GB (RTX 4080, RTX 4090) en modo completo; en GPUs de 24 GB o superiores sobra margen para contexto y KV cache. No hay datos de rendimiento especificos para A100/H100 en la informacion disponible.
- Despliegue: `buun-llama-cpp` (comando de ejemplo con `-ngl 99 -fa on --spec-type draft-mtp`), `llamAmpere` y `REXL3`. ExLlamaV3 v1.7.4 en stock requiere anadir dispatch de K mixta por experto en `BlockSparseMLP` para cargar estos pesos a plena velocidad.
- Latencia y throughput: no disponibles en la informacion proporcionada; la decodificacion especulativa MTP esta pensada para reducir la latencia por token.

## Comparativa con modelos similares

| Modelo | VRAM nucleo | Mediana KLD | Flips p>=0.90 | Licencia | Notas |
|---|---|---|---|---|---|
| EXL3-KFC-3.00 (este) | 12,72 GiB | 0,014517 | 0,141 % | Apache-2.0 | 3.00 bpw, K mixta por experto |
| EXLR8-3.00 | 13,71 GiB | ~1,40x peor | ~1,87x peor | no disponible | Cuantizacion comunitaria EXL3 de referencia |
| FITQ-3.50 (aktor) | 14,66 GiB | ~1,40x peor | no disponible | no disponible | W*A8 nativo en buun-llama |
| FITQ-4.00 (aktor) | 16,54 GiB | 0,011141 | 0,095 % | no disponible | Mejor fidelidad, 1,68 GiB mas de VRAM |
| REXL3-3.89 (SAGE) | 16,38 GiB | peor que KFC-3.25 | no disponible | no disponible | Superado con -2,52 GiB |
| UD-Q4_K_M / UD-Q4_K_XL (Unsloth) | +6,3 a 7,3 GiB | no disponible | no disponible | no disponible | Calidad equivalente segun el autor |

## Limitaciones y advertencias

- Sesgos: los del modelo base Qwen4-35B-A3B; no se documentan analisis de sesgo especificos de esta cuantizacion.
- Alucinacion: persiste la del modelo base; la cuantizacion anade un 0,141 % de flips en tokens de alta confianza (p>=0,90), lo que puede alterar respuestas donde el BF16 tenia alta certeza.
- Compatibilidad de motor restringida: requiere soporte de K mixta por experto y expertos MoE de medio bit (2.5/3.5). ExLlamaV3 stock v1.7.4 no carga estos pesos a plena velocidad sin parchear `BlockSparseMLP`; ollama, llama.cpp estandar y TGI no estan soportados segun la informacion disponible.
- Contexto e idiomas: sin datos publicados en la ficha; no se puede asumir el contexto maximo del modelo base sin verificacion.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar la licencia y condiciones del modelo base Qwen4-35B-A3B antes de produccion.
- Dependencia de RAM de host: sin ~21 GiB de RAM para la tabla PLE `ng8` el modelo no funciona en la configuracion prevista.
- El recuento de parametros no esta verificado y no debe usarse para inferir VRAM o tamano de pesos.

## Enlaces

- Hugging Face: https://huggingface.co/spiritbuun/Qwen4-35B-A3B-EXL3-KFC-3.00bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Tier 3.25 bpw: https://huggingface.co/spiritbuun/Qwen4-35B-A3B-EXL3-KFC-3.25bpw
- Tier 3.50 bpw: https://huggingface.co/spiritbuun/Qwen4-35B-A3B-EXL3-KFC-3.50bpw
- Motor buun-llama-cpp: https://github.com/spiritbuun/buun-llama-cpp
- Motor llamAmpere: https://github.com/JakeATX/llamAmpere
- Motor REXL3: https://github.com/REXL3/REXL3
