# tenet-lab/Tenet-Qwen4-35B-A3B-Terse-Unslop-v4-GGUF

## Resumen

Tenet-Qwen4-35B-A3B-Terse-Unslop-v4-GGUF es una cuantizacion GGUF de un fine-tune del modelo MoE Qwen4-35B-A3B publicado por tenet-lab. El modelo base pertenece a la familia Qwen4 de Alibaba, con arquitectura Mixture-of-Experts de 35B parametros totales y 3B activos por token, y el fine-tune introduce una calibracion de activaciones orientada a respuestas concisas ("Terse") y a reducir rechazos excesivos ("Unslop"), con enfasis declarado en tareas de AppSec y DevSecOps.

La distribucion emplea un esquema particular de "GPU Backbone + CPU PLE/Engram Split": el shard principal (20,60 GiB en Q4_K_M) se carga en VRAM y un segundo shard (10,73 GiB en IQ4_NL) con la tabla dispersa de embeddings por capa se mantiene en RAM del host, lo que permite ejecutar un modelo de 35B en GPUs de gama alta de consumo. El repo incluye tambien una cuantizacion mas agresiva CKA-IQ3_M y el proyector multimodal `mmproj` para entrada de imagen.

Su relevancia actual radica en combinar un MoE grande con cuantizacion calibrada por activaciones y un reparto GPU/CPU que reduce el requisito de VRAM a unos 21 GiB, ademas de un ajuste fino que prioriza salidas directas y baja tasa de falsos rechazos, un patron habitual en pipelines de analisis de seguridad y agentes automatizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), con MTP (`blk.40`) y proyector multimodal (PLE/Engram) |
| Parametros totales | 56.376.690.560 (metadatos del Hub); el nombre comercial indica 35B-A3B |
| Parametros activos | 3B (segun denominacion A3B) |
| Longitud de contexto | No disponible de forma explicita; el ejemplo de arranque usa `-c 16384` |
| Tipos de cuantizacion | CKA-Q4_K_M (31,33 GiB en total), CKA-IQ3_M, IQ4_NL (shard PLE), Q8_0 (shexp MTP) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), con `mmproj` para vision |

## Arquitectura y entrenamiento

El modelo base es `Qwen/Qwen4-35B-A3B`, un transformer MoE de la familia Qwen4 con 35B parametros totales y 3B activos por token, lo que reduce el coste computacional por token frente a un modelo denso de tamano equivalente. Sobre esa base, tenet-lab aplica un fine-tune "Terse-Unslop" orientado a respuestas mas concisas y a la calibracion de falsos rechazos, junto con una cuantizacion GGUF calibrada por activaciones (CKA) que, segun el autor, preserva mejor el comportamiento del modelo frente a cuantizaciones estandar.

La innovacion tecnica principal es el reparto GPU/CPU: el shard 1 (20,60 GiB, Q4_K_M) contiene los 40 bloques MoE y el bloque MTP `blk.40` en Q8_0 y se carga en VRAM; el shard 2 (10,73 GiB, IQ4_NL) contiene la tabla dispersa de embeddings por capa (`per_layer_token_embd`) y se mantiene en RAM del host mediante `-ot per_layer_token_embd=CPU`. El repo incluye tambien el proyector `mmproj` para entrada de imagen. No se publican datos sobre numero de tokens de entrenamiento, composicion del dataset ni si se empleo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional y razonamiento con modo de pensamiento activable (`--reasoning on` / `--reasoning off`), con recomendaciones de muestreo especificas para cada modo.
- Generacion de codigo y resolucion de problemas matematicos, segun los benchmarks declarados (HumanEval Pass@1 91,67% y GSM8K 100%).
- Capacidad multimodal de entrada imagen-texto (`pipeline_tag: image-text-to-text`, proyector `mmproj` incluido).
- Enfoque declarado en tareas de AppSec y DevSecOps, con calibracion de falsos rechazos ("low-overrefusal", "false-refusal-calibration").
- Soporte de decodificacion especulativa mediante MTP (`blk.40`).
- Compatibilidad con llama.cpp, Ollama y LM Studio.
- Soporte de tool calling y agentes: no disponible de forma explicita en la informacion proporcionada.

## Casos de uso

- Analisis de seguridad de codigo (AppSec): el modelo esta ajustado explicitamente para tareas de seguridad y con baja tasa de rechazo, por lo que puede revisar fragmentos de codigo y señalar patrones de riesgo sin bloquear peticiones legitimas de analisis.
- Asistente de desarrollo en local: al caber en una GPU de consumo con el reparto GPU/CPU, puede usarse como copiloto de codigo en estaciones de trabajo sin acceso a la nube.
- Generacion de codigo en pipelines de CI/CD: su rendimiento en HumanEval (91,67% Pass@1) y el soporte de llama.cpp permiten integrarlo en validaciones automatizadas de parches o generacion de tests.
- Razonamiento matematico y resolucion de problemas: el 100% declarado en GSM8K 0-shot lo hace adecuado para tareas de calculo paso a paso con modo de pensamiento activado.
- Procesamiento de documentos con imagenes: gracias al proyector `mmproj`, puede extraer informacion de capturas, diagramas o documentos escaneados en flujos de analisis.
- Despliegue en entornos air-gapped: el formato GGUF y la ejecucion local con llama.cpp permiten operar sin conexion en entornos con requisitos de confidencialidad.
- Agentes conversacionales con contexto medio: el ejemplo de arranque con 16k de contexto y el modo de razonamiento permiten gestionar conversaciones multi-turno en atencion tecnica o soporte interno.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados) con cuantizacion CKA-Q4_K_M en `llama-server` con CUDA:

| Benchmark | Metrica | Valor |
|---|---|---|
| GSM8K | Accuracy (0-shot) | 100,00% |
| HumanEval | Pass@1 | 91,67% |
| WikiText-2 | Perplejidad | 2,4406 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos ni datos de MMLU, GPQA u otros benchmarks mencionados en la model card.

## Requisitos de hardware

- VRAM estimada: aproximadamente 20,60 GiB para el shard principal en Q4_K_M; el shard PLE de 10,73 GiB se mantiene en RAM del host. Total en disco: 31,33 GiB para CKA-Q4_K_M (mas `mmproj`), y el repo completo ocupa 62,9 GB.
- GPU recomendadas: GPUs con 24 GiB o mas de VRAM (RTX 3090, RTX 4090, A100, H100) para cargar el shard principal completo; el reparto GPU/CPU permite ajustar `-ngl` segun la VRAM disponible.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GiB) con el reparto GPU/CPU descrito; en GPUs de 16 GiB requeriria descargar mas capas a CPU o usar CKA-IQ3_M.
- Opciones de despliegue: llama.cpp (`llama-server`, version >= #33626), Ollama, LM Studio.
- Latencia y throughput: no disponibles. El autor recomienda `-fa on` (flash attention) y `-ngl 99` para maximizar el rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tenet-Qwen4-35B-A3B-Terse-Unslop-v4-GGUF | 35B totales / 3B activos | No disponible (ejemplo con 16k) | Apache-2.0 | GGUF | Fine-tune Terse-Unslop con reparto GPU/CPU |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | No disponible | Apache-2.0 | safetensors | Modelo base sin fine-tune ni cuantizacion CKA |
| Tenet-Qwen4-16B-A3B-Compact-Terse-Unslop-v4-GGUF | 16B (segun nombre) | No disponible | Apache-2.0 | GGUF | Variante compacta de 10,1 GiB para GPUs de 4-16 GB |
| Tenet-Qwen4-12B-A3B-UltraCompact-Terse-Unslop-v4-GGUF | 12B (segun nombre) | No disponible | Apache-2.0 | GGUF | Variante ultracompacta de 7,8 GiB |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Los benchmarks declarados (GSM8K 100%, HumanEval 91,67%) no estan verificados (`verified: false`) y proceden del propio autor; deben tratarse con cautela.
- El ajuste "Unslop" reduce rechazos, lo que puede aumentar el riesgo de respuestas a peticiones sensibles que otros modelos filtrarian; en produccion conviene añadir capas de moderacion externas.
- No se especifican los idiomas soportados; el comportamiento multilingue no esta documentado.
- La longitud de contexto no se declara de forma explicita; el ejemplo de arranque usa 16k, y el autor advierte de bucles de hasta 64k tokens en GPQA/MMLU-Pro si se configura `repeat_penalty > 1.0` con razonamiento activado.
- El reparto GPU/CPU depende de flags especificos de llama.cpp (`-ot per_layer_token_embd=CPU`) y de una version concreta (>= #33626); versiones antiguas pueden no funcionar correctamente.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y los datos de entrenamiento del fine-tune no se detallan.
- El repo incluye enlaces promocionales y de pago (AppSec Pro Pack, creditos Foundry); no afectan a la licencia pero conviene tenerlos en cuenta al evaluar la documentacion.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de fidelidad o tasa de alucinacion.

## Enlaces

- Hugging Face: https://huggingface.co/tenet-lab/Tenet-Qwen4-35B-A3B-Terse-Unslop-v4-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Paper v4 (DOI): https://doi.org/10.5281/zenodo.24945467
- Systems Report (DOI): https://doi.org/10.5281/zenodo.24845085
- Web del proyecto: https://tenet-lab.org
- Coleccion HF Tenet v4: https://huggingface.co/collections/tenet-lab/tenet-v4-compact-moe-edge-cka-gguf-and-air-gapped-appsec-6b19215fdd229aa9a132f55c
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- PyPI: https://pypi.org/project/tenet-lab/
