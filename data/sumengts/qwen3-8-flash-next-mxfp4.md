# sumengts/Qwen3.8-Flash-Next-MXFP4

## Resumen

Qwen3.8-Flash-Next-MXFP4 es una cuantizacion de precision mixta del modelo multimodal Qwen/Qwen3.8-Flash-Next, publicada por el usuario sumengts. El checkpoint convierte los 48 bloques de expertos MoE enrutados (512 expertos por capa, proyecciones `gate_proj`, `up_proj` y `down_proj`) a MXFP4 con formato `mxfp4-pack-quantized` y `group_size=32`, manteniendo en BF16 la atencion GDN y QSA, los routers, los expertos compartidos, las hyper-connections, los embeddings de tokens, el `lm_head`, el vision tower y la capa MTP. La tabla de embeddings PLE de la capa 2 se guarda en FP8 (`float8_e4m3fn`) con escala escalar.

El modelo hereda la arquitectura y las capacidades del base: un transformer hibrido con atencion GDN (lineal) y QSA, MoE enrutado, vision tower para entrada imagen-texto y decodificacion especulativa NEXTN/MTP. El pipeline declarado es `image-text-to-text`, por lo que cubre generacion de texto, razonamiento, codigo, matematicas y comprension de imagenes. El repo ocupa 131.4 GB, un tamano coherente con un checkpoint MoE de gran escala cuantizado a 4 bits en los expertos.

Su relevancia practica es doble: por un lado, demuestra que una cuantizacion MXFP4 calibrada con GPTQ secuencial y busqueda de exponentes E8M0 conserva casi intacto el rendimiento del BF16 en tareas de razonamiento y codigo; por otro, ofrece un camino de despliegue con SGLang (backend Humming) y vLLM con decodificacion especulativa, orientado a reducir huella de memoria y aumentar throughput en inferencia de modelos MoE grandes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con atencion GDN (lineal) y QSA, MoE enrutado, vision tower y capa MTP para decodificacion especulativa |
| Parametros totales | no disponible |
| Parametros activos | no disponible (MoE con 48 capas y 512 expertos enrutados por capa; numero de expertos activos no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (`mxfp4-pack-quantized`, `group_size=32`, E2M1 + UE8M0) en expertos MoE; FP8 (`float8_e4m3fn`, escala escalar) en tabla PLE de capa 2; BF16 en atencion, routers, expertos compartidos, hyper-connections, embeddings, `lm_head`, vision tower y MTP |
| Idiomas soportados | no disponible (los datos de calibracion incluyen instrucciones multi-turno en ingles y chino) |
| Licencia | Qwen Community License 1.0 (`qwen-community-1.0`, etiqueta `license: other`) |
| Formato de pesos | safetensors, con `compressed-tensors` (`mxfp4-pack-quantized`) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next emplea una arquitectura hibrida que combina atencion GDN (lineal, con backend de prefill y decode en FlashInfer y verify en Triton) y atencion QSA con indexer en FP8, junto con una capa MoE de 48 bloques y 512 expertos enrutados por bloque. Incluye un vision tower para entradas imagen-texto, hyper-connections, una tabla de embeddings PLE en la capa 2 y una capa MTP (multi-token prediction) que se conserva en BF16 para decodificacion especulativa NEXTN. El checkpoint mantiene en BF16 todos los componentes sensibles a la precision (routers, expertos compartidos, atencion, `lm_head`, vision tower) y solo cuantiza a MXFP4 las tres proyecciones de los expertos enrutados.

La cuantizacion se realizo con GPTQ secuencial capa por capa guiado por el Hessiano, con ordenacion de bloques por Hessiano, busqueda de exponentes E8M0 por bloque, propagacion QDQ intra e inter-capa y refinamiento por descenso de coordenadas sobre el Hessiano completo. El conjunto de calibracion consta de 1.024 secuencias de 2.048 tokens (2,10 M de tokens) muestreadas de los splits de entrenamiento en CoT matematico, codigo, instrucciones multi-turno en ingles y chino, tool calling y prosa. No se dispone de informacion sobre el numero total de tokens de entrenamiento del modelo base, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento multi-turno, con modo de pensamiento (etiquetas think) gestionado por el parser `qwen3` en SGLang y vLLM.
- Generacion de codigo, con evaluacion en HumanEval y soporte de parser de tool calls `qwen3_coder`.
- Razonamiento matematico, evaluado en GSM8K y MATH-500, con CoT y verificacion mediante `math-verify`.
- Comprension de imagenes y texto (pipeline `image-text-to-text`) gracias al vision tower en BF16.
- Tool calling y function calling nativo, con `--enable-auto-tool-choice` en vLLM y parser `qwen3_coder`.
- Soporte de agentes y razonamiento multi-paso mediante tool calling y contexto conversacional.
- Capacidades multilingues: los datos de calibracion cubren ingles y chino; no se detalla la lista completa de idiomas.
- Decodificacion especulativa NEXTN/MTP integrada (3 pasos especulativos, 4 tokens draft en SGLang; 3 tokens especulativos en vLLM).
- Despliegue con activaciones FP8 dinamicas opcionales (W4A8) bajo el backend Humming de SGLang.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con tool calling para consultar sistemas internos, usando el parser `qwen3_coder` y el modo de razonamiento para decidir acciones; la cuantizacion MXFP4 reduce el coste de servir un MoE grande.
- Generacion de codigo en produccion: con HumanEval pass@1 del 96,95 % y soporte de function calling, puede integrarse en pipelines de CI/CD para revision, generacion de tests o correccion de parches, con decodificacion especulativa para bajar latencia.
- Asistentes de razonamiento matematico: MATH-500 del 98,20 % con thinking habilitado y `max_tokens=16384`, adecuado para tutoria o resolucion de problemas con verificacion programatica.
- Analisis de documentos e imagenes: el pipeline `image-text-to-text` permite extraer informacion de capturas, diagramas o formularios y combinarla con razonamiento textual en un mismo flujo.
- Agentes autonomos multi-paso: el soporte de tool calling y el contexto conversacional permiten orquestar llamadas a APIs y razonamiento intermedio, con NEXTN para acelerar la generacion de tokens draft.
- Despliegue de bajo coste en infraestructura existente: al cuantizar los expertos a 4 bits y mantener en BF16 solo los componentes criticos, se reduce la huella de memoria frente al BF16 y se facilita servir el modelo con SGLang o vLLM en GPUs de datacenter.
- Evaluacion comparativa de tecnicas de cuantizacion: el checkpoint sirve como referencia reproducible de GPTQ con busqueda de exponentes E8M0 y propagacion QDQ para investigadores que estudian cuantizacion de MoE.

## Benchmarks y rendimiento

| Benchmark | Qwen3.8-Flash-Next (BF16) | Qwen3.8-Flash-Next-MXFP4 | Recuperacion |
|---|---:|---:|---:|
| WikiText-2 PPL (↓) | 4,5937 | 4,6176 | 99,48 % |
| GSM8K (↑) | 97,12 % | 96,97 % | 99,84 % |
| HumanEval pass@1 (↑) | 95,12 % | 96,95 % | 101,92 % |
| MATH-500 (↑) | 97,80 % | 98,20 % | 100,41 % |

Evaluado sobre splits de test completos con `temperature=0` y cache KV en FP8. El baseline BF16 usa la tabla PLE original en BF16 y el checkpoint MXFP4 su tabla PLE en FP8 escalar. MATH-500 se evaluo con thinking habilitado (`max_tokens=16384`) y correccion con `math-verify`; GSM8K y HumanEval sin thinking. No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta; el repo ocupa 131,4 GB, por lo que el checkpoint completo en disco ronda esa cifra y la VRAM necesaria depende del paralelismo y del backend de cuantizacion.
- GPU recomendadas: no disponible en la informacion proporcionada; por el tamano del checkpoint y el uso de backends FlashInfer/Triton, se orienta a GPUs de datacenter (A100, H100 o superiores), aunque no se confirma.
- Cabe en GPU consumer: no disponible; el tamano del repo hace improbable su ajuste en GPUs consumer de 24 GB sin paralelismo ni offload.
- Opciones de despliegue: SGLang con `--quantization humming`, `--ple-offload-embedding`, `--qsa-indexer-dtype fp8_e4m3`, backends FlashInfer para prefill/decode y Triton para verify, `--mamba-ssm-dtype bfloat16` y decodificacion especulativa NEXTN; vLLM con `--enable-auto-tool-choice`, parser `qwen3_coder`, parser de razonamiento `qwen3` y `--speculative-config '{"method": "mtp", "num_speculative_tokens": 3}'`.
- Latencia y throughput estimados: no disponible.
- Activaciones FP8 dinamicas opcionales (W4A8) bajo Humming mediante `SGLANG_HUMMING_INPUT_QUANT_CONFIG='{"a_dtype": "float8e4m3", "input_scale_dtype": "float32", "input_quant_mode": "dynamic_token"}'`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next (BF16) | no disponible | no disponible | WikiText-2 PPL 4,5937; GSM8K 97,12 %; HumanEval 95,12 %; MATH-500 97,80 % | Qwen Community License 1.0 | Hugging Face (Qwen/Qwen3.8-Flash-Next) |
| Qwen3.8-Flash-Next-MXFP4 | no disponible | no disponible | WikiText-2 PPL 4,6176; GSM8K 96,97 %; HumanEval 96,95 %; MATH-500 98,20 % | Qwen Community License 1.0 | Hugging Face (sumengts/Qwen3.8-Flash-Next-MXFP4) |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada. La comparativa directa relevante es frente al modelo base en BF16, donde la cuantizacion MXFP4 recupera entre el 99,48 % y el 101,92 % del rendimiento segun el benchmark.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al ser una cuantizacion del modelo base, hereda los sesgos de este, que no se documentan en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado en la model card; como todo modelo generativo de gran escala, existe riesgo en dominios abiertos.
- Limitaciones de contexto o idioma: la longitud de contexto no esta disponible; los datos de calibracion solo cubren ingles y chino, por lo que el comportamiento en otros idiomas no esta verificado.
- Restricciones de licencia: Qwen Community License 1.0, con etiqueta `license: other`; es necesario revisar el archivo LICENSE del base para condiciones de uso comercial.
- La cuantizacion MXFP4 se aplica solo a los expertos MoE enrutados; el resto de componentes permanece en BF16 o FP8, por lo que el ahorro de memoria es parcial.
- El despliegue requiere backends y flags especificos (Humming en SGLang, `--ple-offload-embedding`, `--qsa-indexer-dtype fp8_e4m3`, `--mamba-ssm-dtype bfloat16`); una configuracion incorrecta puede degradar el rendimiento o impedir la carga.
- El checkpoint tiene 0 descargas y 0 likes en el momento de la consulta y fue creado el 2026-12-24; no hay evidencia de validacion comunitaria independiente.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- Los resultados de benchmarks provienen del propio autor de la cuantizacion; no se han replicado de forma independiente en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/sumengts/Qwen3.8-Flash-Next-MXFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- SGLang Qwen3.8-Flash-Next Cookbook: https://docs.sglang.io/cookbook/autoregressive/Qwen/Qwen3.8-Flash-Next
- vLLM Qwen3.8-Flash-Next Recipe: https://recipes.vllm.ai/Qwen/Qwen3.8-Flash-Next
- math-verify: https://github.com/huggingface/Math-Verify
