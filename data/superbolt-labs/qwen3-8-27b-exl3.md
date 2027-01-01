# superbolt-labs/Qwen3.8-27B-EXL3

## Resumen

Qwen3.8-27B-EXL3 es una cuantizacion EXL3-SC (self-calibrated, QTIP lattice) de Qwen/Qwen3.8-27B, un modelo denso de 27B parametros con 64 capas y arquitectura hibrida de atencion/SSM (16 capas con atencion completa GQA y 48 capas lineales/SSM). La publica superbolt-labs bajo licencia Apache 2.0, y el repositorio incluye cuatro ramas (`revision`) con niveles de cuantizacion de 2,50 a 4,00 bits por peso (bpw).

El objetivo es reducir el peso del modelo BF16 de referencia (47,72 GiB de VRAM) hasta un rango de 8,02 a 12,27 GiB activos en GPU, manteniendo una divergencia KL baja respecto a la referencia: 0,00596 Mean KLD en la rama principal a 4,00 bpw y perplejidad en dominio de 1,6978 frente a 1,6867 del BF16. Esto permite ejecutar un modelo de 27B con ventanas de contexto nativas de hasta 256K tokens en GPU de consumo.

Es relevante porque combina una arquitectura hibrida optimizada para KV cache reducida (34,00 KiB por token en Q8_0 KV) con un formato de cuantizacion verificado por KLD, y dispone de soporte en ExLlamaV3, TabbyAPI, vLLM (plugin comunitario) y SGLang (plugin comunitario). El repositorio acumula 142 descargas y 0 likes en el momento de la consulta, con ultima actualizacion el 28 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 64 capas, 16 capas de atencion completa GQA y 48 capas lineales/SSM |
| Parametros totales | 27B (7.463.956.864 parametros segun metadatos del Hub; 27B segun model card) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 256K tokens (limite nativo por peticion); capacidad de KV agrupada de 308K a 677K tokens segun rama |
| Tipos de cuantizacion | EXL3-SC a 2,50, 3,00, 3,50 y 4,00 bpw (cuantizacion de 4 bits en la rama principal) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (EXL3, libreria exllamav3) |

## Arquitectura y entrenamiento

El modelo subyacente, Qwen/Qwen3.8-27B, es un transformer denso de 27B parametros con 64 capas y una arquitectura hibrida: 16 capas emplean atencion completa con GQA y 48 capas son lineales/SSM con estado recurrente fijo. Esta combinacion reduce drasticamente el coste de KV cache: solo las 16 capas de atencion completa generan cache por token (34,00 KiB/tok en Q8_0, 64,00 KiB/tok en BF16 y 18,00 KiB/tok en Q4_0), mientras que las 48 capas SSM mantienen un estado recurrente fijo independiente de la longitud del contexto.

La cuantizacion EXL3-SC aplica reticulas QTIP (lattice quantization) con calibracion automatica (self-calibrated) y se distribuye en cuatro ramas de precision. La verificacion se realiza con `exllamav3/eval/qbench.py` frente a una referencia BF16 de 47,72 GiB de VRAM (perplejidad de referencia 1,6867, ruido de suelo BF16 de 0,00009 KLD). No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset ni sobre el uso de RLHF, DPO u otras tecnicas de alineacion del modelo base.

## Capacidades

- Generacion de texto conversacional y de proposito general (pipeline `text-generation`, etiqueta `conversational`).
- Soporte de contexto largo nativo de hasta 256K tokens por peticion, con capacidad de KV agrupada de 308K a 677K tokens segun la rama y el tipo de KV.
- Arquitectura hibrida atencion/SSM orientada a reducir el consumo de memoria en contextos largos.
- No se dispone de informacion sobre tool calling, function calling, capacidades de agente, vision, audio, modo thinking ni idiomas concretos en la informacion proporcionada.
- El modelo base Qwen3.8-27B no incluye detalles de capacidades en el material del repositorio de cuantizacion; consultar la model card del modelo base para mayor detalle.

## Casos de uso

- **Analisis de documentos extensos**: la ventana nativa de 256K tokens permite ingestas completas de informes, contratos o bases de codigo sin fragmentacion agresiva, con 34,00 KiB/token de KV en Q8_0.
- **Servicio conversacional multi-turno en GPU de consumo**: la rama de 4,00 bpw ocupa 12,27 GiB, por lo que un turno de chat largo cabe en una RTX 4090 de 24 GB dejando 10,2 GB para KV (308K tokens agrupados en Q8_0).
- **Despliegue en paralelo con vLLM**: mediante el plugin `yeasah/vllm-exl3-plugin` con `--kv-cache-dtype fp8`, orientado a entornos NVIDIA sm_80+ con batching continuo.
- **Inferencia de baja latencia con ExLlamaV3/TabbyAPI**: es el motor nativo del formato EXL3 y soporta el arranque directo de la rama elegida mediante `--revision`.
- **SGLang con `trellis-serve`**: servidor con `--quantization exl3` y `--kv-cache-dtype fp8_e4m3`, util cuando ya existe una infraestructura de serving en SGLang.
- **Seleccion de precision segun presupuesto de VRAM**: la rama de 2,50 bpw ocupa 8,02 GiB y permite ejecutar el modelo en GPU de 12-16 GB, a cambio de una perplejidad en dominio de 1,7729 (frente a 1,6978 en 4,00 bpw).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta metricas de calidad de cuantizacion frente a la referencia BF16:

| Rama | BPW | VRAM GPU | Mean KLD | Median KLD | PPL en dominio | Nivel |
|---|---:|---:|---:|---:|---:|---|
| main (4,00bpw_sc) | 4,00 | 12,27 GiB | 0,00596 | 0,00167 | 1,6978 | PLATINUM |
| 3,50bpw | 3,50 | 10,86 GiB | 0,01079 | 0,00306 | 1,7046 | PLATINUM |
| 3,00bpw | 3,00 | 9,44 GiB | 0,02118 | 0,00608 | 1,7259 | PLATINUM |
| 2,50bpw | 2,50 | 8,02 GiB | 0,04561 | 0,01326 | 1,7729 | GOLD |

Referencia BF16: 47,72 GiB de VRAM, perplejidad de referencia 1,6867, ruido de suelo BF16 de 0,00009 KLD.

## Requisitos de hardware

- **VRAM para inferencia (pesos activos)**: 8,02 GiB (2,50 bpw), 9,44 GiB (3,00 bpw), 10,86 GiB (3,50 bpw) y 12,27 GiB (4,00 bpw). Requiere anadir el KV cache segun la longitud de contexto y el numero de flujos concurrentes.
- **KV cache**: 16 capas con atencion completa GQA; 34,00 KiB/token en Q8_0, 64,00 KiB/token en BF16 y 18,00 KiB/token en Q4_0.
- **Capacidad de KV agrupada**: 10,2 GB (308K) / 18,2 GB (549K) en la rama de 4,00 bpw con GPU de 24 GB y 32 GB respectivamente, en Q8.
- **GPU recomendadas**: cualquier GPU NVIDIA que soporte ExLlamaV3 o cuantizacion EXL3; el plugin de vLLM requiere NVIDIA sm_80 o superior. No se especifican modelos concretos en la informacion disponible.
- **Consumer GPU**: el modelo cabe en GPU de consumo. En una RTX 4090 de 24 GB, la rama de 4,00 bpw deja aproximadamente 12 GB libres para KV; la rama de 2,50 bpw cabe en GPU de 12-16 GB con margen limitado.
- **Opciones de despliegue**: ExLlamaV3 (nativo), TabbyAPI (nativo), vLLM con `yeasah/vllm-exl3-plugin`, SGLang con `sybil-solutions/trellis-serve` (Docker), y descarga mediante `huggingface_hub` con `hf_xet`.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | VRAM (cuantizado) | Valoracion cuantitativa |
|---|---|---|---|---|---|---|
| Qwen3.8-27B-EXL3 (4,00 bpw) | 27B denso | 256K | apache-2.0 | EXL3 / safetensors | 12,27 GiB | Mean KLD 0,00596, PPL 1,6978 |
| Qwen3.8-27B-EXL3 (2,50 bpw) | 27B denso | 256K | apache-2.0 | EXL3 / safetensors | 8,02 GiB | Mean KLD 0,04561, PPL 1,7729 |
| Qwen3.8-27B-GGUF (SuperBolt) | 27B denso | 256K | apache-2.0 (segun el repo de la familia) | GGUF | no disponible | Solo se indica que hay 10 niveles `SB-IQ1_M` a `SB-Q8_0` con imatrix |
| Qwen/Qwen3.8-27B BF16 | 27B denso | 256K | apache-2.0 (no confirmado en esta consulta) | BF16 | 47,72 GiB | Referencia PPL 1,6867 |

No se dispone de informacion sobre otros modelos comparables (por ejemplo de otros fabricantes o del mismo tamano) en los datos proporcionados.

## Limitaciones y advertencias

- **Sesgos**: no se documenta informacion sobre sesgos del modelo base ni de la cuantizacion en el material disponible.
- **Riesgo de alucinacion**: el modelo base conversacional puede alucinar; la cuantizacion anade una perdida inevitable de fidelidad (Mean KLD de 0,00596 en 4,00 bpw y hasta 0,04561 en 2,50 bpw), por lo que el riesgo se incrementa en las ramas de menor precision.
- **Calidad inferior en ramas bajas**: la rama de 2,50 bpw se etiqueta como GOLD frente a las tres ramas superiores (PLATINUM), con perplejidad en dominio de 1,7729.
- **Compatibilidad de motores**: el formato EXL3 requiere ExLlamaV3 o plugins comunitarios (no son motores oficiales del proyecto); la verificacion y el soporte de vLLM y SGLang dependen de esos plugins de terceros.
- **Hardware**: el plugin de vLLM requiere NVIDIA sm_80 o superior; no se documenta soporte en ROCm, Metal u otros backends.
- **Contexto**: aunque hay capacidad agrupada de hasta 677K tokens, la ventana nativa por peticion esta limitada a 256K tokens.
- **Idiomas**: no se dispone de la lista de idiomas soportados en la informacion proporcionada.
- **Licencia**: apache-2.0 en este repositorio; verificar la licencia del modelo base Qwen/Qwen3.8-27B antes de uso comercial si se requiere atribucion adicional.
- **Metricas**: la verificacion KLD se realizo sobre el conjunto de evaluacion de `qbench.py`; no equivale a evaluacion en tareas downstream (MMLU, HumanEval, etc.).
- **Adopcion limitada**: 142 descargas y 0 likes; no hay evidencia de uso amplio en produccion en el material disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/superbolt-labs/Qwen3.8-27B-EXL3
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Coleccion de la familia Qwen3.8-27B de SuperBolt Labs: https://huggingface.co/collections/superbolt-labs/qwen38-27b-6b23acbd00fbf0c875b62ad4
- Repositorio GGUF de la familia: https://huggingface.co/superbolt-labs/Qwen3.8-27B-GGUF
- Repositorio EXL3 de la familia: https://huggingface.co/superbolt-labs/Qwen3.8-27B-EXL3
- Plugin de vLLM para EXL3: https://github.com/yeasah/vllm-exl3-plugin
- Plugin/servidor SGLang para EXL3: https://github.com/sybil-solutions/trellis-serve
