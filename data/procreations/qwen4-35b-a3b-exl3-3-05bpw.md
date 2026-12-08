# ProCreations/Qwen4-35B-A3B-EXL3-3.05bpw

## Resumen

Qwen4-35B-A3B-EXL3-3.05bpw es una cuantizacion de alta fidelidad del modelo Qwen/Qwen4-35B-A3B, publicada por ProCreations bajo licencia Apache 2.0. Se trata de una compresion en formato EXL3 (ExLlamaV3) a 3.05 bits por peso que reduce el peso en VRAM de los 72,7 GB del BF16 original a 17,25 GB, manteniendo una divergencia KL muy contenida frente a la referencia. El modelo base es un transformer MoE con 8.616.189.568 parametros reales en safetensors y una tabla de embeddings n-gram PLE de 128 dimensiones que se mantiene fuera de la VRAM.

La relevancia de esta ficha reside en que permite ejecutar un modelo de la familia Qwen4 con arquitectura MoE (256 expertos enrutados, top-8) en GPUs de consumo alto o en una sola GPU profesional, con una penalizacion de calidad medible y acotada. El autor documenta una receta de cuantizacion con Hessianos Fisher/KL del lado de salida (YAQA) y calibracion multi-dominio autodestilada, lo que se traduce en una precision del 58,33% en una suite de 48 prompts verificables, frente al 60,42% del BF16.

Esta ficha describe exclusivamente el checkpoint cuantizado; los datos de arquitectura del modelo base se infieren de la model card y de los tags, y se marcan como no disponibles cuando no se han podido confirmar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con 30 capas Gated DeltaNet y 10 capas Qwen Sparse Attention, 256 expertos enrutados top-8, 4 hyper-connections |
| Parametros totales | 8.616.189.568 (dato real de safetensors) |
| Parametros activos | no disponible (top-8 de 256 expertos enrutados; el numero exacto de parametros activos no se especifica) |
| Longitud de contexto | no disponible en la model card; el ejemplo de uso configura max_num_tokens=65536 |
| Tipos de cuantizacion | EXL3 a 3.05 bpw (pesos); tabla PLE n-gram a 6 bits; head_bits=8 para lm_head |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (EXL3 / ExLlamaV3); tabla n-gram en ngram_embedding.safetensors aparte |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE hibrida con 30 capas Gated DeltaNet y 10 capas Qwen Sparse Attention, 256 expertos enrutados con activacion top-8, cuatro hyper-connections y una tabla de embeddings n-gram PLE de 128 dimensiones. El checkpoint aqui descrito no reentrena el modelo: aplica una cuantizacion EXL3 sobre los pesos en BF16 mediante ExLlamaV3 en su rama `dev`, que incorpora soporte nativo para `Qwen4MoeForConditionalGeneration`.

La receta de cuantizacion combina tres tecnicas: Hessianos Fisher/KL del lado de salida calculados con `yaqa_hessians.py` (`-s out -r 96 -n 2`) para minimizar la divergencia KL downstream en lugar del MSE de pesos; calibracion multi-dominio con 300 secuencias empaquetadas de 2048 tokens (~614K tokens), compuestas por un 40% de trazas de razonamiento y codigo autodestiladas del propio BF16 y un 60% de corpus disjuntos de codigo agentico, ingenieria de software, razonamiento matematico e instruction-following; y proteccion de precision con 8 bits en `lm_head` y bits altos en la espina GDN/QSA, routers, expertos compartidos y hyper-connections. La tabla PLE n-gram se pre-cuantiza a 6 bits con `rfn=0.01668`.

## Capacidades

- Generacion de texto y razonamiento general, con paridad de longitud de tokens de 1.010x frente a BF16 en la suite de evaluacion del autor.
- Codigo agentico y software engineering: el checkpoint se calibro especificamente con corpus de codigo agentico y evalua KLD en dominios `agentic_coding` y `coding`.
- Razonamiento matematico: dominio `math_reasoning` incluido en calibracion y evaluacion, con prompts de enteros exactos en la suite verificable.
- Instruction-following: dominio `general_if` presente en la evaluacion de divergencia.
- Contexto largo: evaluacion especifica en `8K long_context`; el ejemplo de uso reserva 65.536 tokens de cache.
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible.
- Capacidades multimodales, de audio o de vision: no disponibles.
- Modo thinking o etiquetas think: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en una sola GPU de 24 GB: con 17,25 GB de pesos en VRAM y la tabla PLE en RAM o disco, el modelo cabe en tarjetas como RTX 4090 o L40S, permitiendo servir un MoE de la familia Qwen4 sin infraestructura multi-GPU.
- Asistente de codigo agentico en local: la calibracion incluye codigo agentico y software engineering, y el checkpoint mantiene un KLD de 0,02018 en ese dominio, adecuado para agentes que editan repositorios y ejecutan herramientas en entornos controlados.
- Razonamiento matematico en pipelines de validacion: la suite de 48 prompts incluye 12 problemas de enteros exactos, lo que permite usar el modelo en generacion de soluciones verificables con tests automaticos.
- Atencion al cliente con contexto largo: la ventana configurable de hasta 65.536 tokens en el ejemplo de uso permite conversaciones multi-turno con historial extenso y documentos adjuntos.
- Generacion de codigo en produccion con ExLlamaV3: el formato EXL3 y la API de ExLlamaV3 permiten integrar el modelo en servicios de inferencia con cache gestionada y control de tokens maximos.
- Experimentacion e investigacion en cuantizacion: el checkpoint sirve como referencia para comparar recetas EXL3, FP8 y NVFP4 sobre el mismo modelo base, con metricas KLD publicadas por dominio.
- Despliegue en estaciones de trabajo con RAM abundante: al mantener la tabla PLE de 15,68 GB en host, se libera VRAM para cache KV y se habilita contexto largo en GPUs de gama alta de consumo.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card, evaluados sobre divergencia KL en cinco dominios retenidos y una suite de 48 prompts verificables. Se comparan el BF16 de referencia, el FP8 oficial, el NVFP4 de RadixArk y varias cuantizaciones EXL3 del mismo autor.

| Checkpoint | Pesos (VRAM) | PLE n-gram (RAM/Disco) | KLD agentico | KLD coding | KLD math | KLD general | KLD 8K | Media 4 dominios | Precision 48 prompts | Longitud vs BF16 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen4-35B-A3B BF16 | 72,7 GB | 41,0 GB | 0,00000 | 0,00000 | 0,00000 | 0,00000 | 0,00000 | 0,00000 | 60,42% (29/48) | 1,000x |
| Qwen4-35B-A3B FP8 oficial | 39,7 GB | 20,5 GB | 0,01487 | 0,01617 | 0,01253 | 0,04396 | 0,01056 | 0,02188 | 58,33% (28/48) | 1,048x |
| RadixArk NVFP4 | 26,4 GB | 20,5 GB | 0,02920 | 0,03105 | 0,02366 | 0,08090 | 0,02084 | 0,04120 | 58,33% (28/48) | 1,042x |
| EXL3 3.05bpw (este) | 17,3 GB | 15,7 GB | 0,02018 | 0,02207 | 0,01749 | 0,08008 | 0,01451 | 0,03495 | 58,33% (28/48) | 1,010x |
| EXL3 4.5bpw | 23,3 GB | 15,7 GB | 0,01220 | 0,01355 | 0,01043 | 0,05079 | 0,00881 | 0,02174 | 64,58% (31/48) | 1,087x |
| EXL3 5.05bpw | 25,4 GB | 20,8 GB | 0,01125 | 0,01202 | 0,00959 | 0,04637 | 0,00758 | 0,01981 | 56,25% (27/48) | 1,026x |
| EXL3 6.05bpw | 29,4 GB | 20,8 GB | 0,01018 | 0,01050 | 0,00892 | 0,04103 | 0,00719 | 0,01766 | 58,33% (28/48) | 1,051x |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: 17,25 GB (16,06 GiB) de pesos en GPU; la tabla PLE n-gram de 15,68 GB (14,60 GiB) reside en disco o RAM del host y no consume VRAM.
- VRAM adicional para cache KV: el ejemplo de uso reserva 65.536 tokens de cache, por lo que se recomienda margen adicional segun la longitud efectiva de contexto.
- GPU recomendadas: RTX 4090 (24 GB) o L40S para el checkpoint completo en una sola tarjeta; A100 y H100 para mayor contexto y concurrencia.
- Cabe en GPU de consumo: si, en tarjetas con al menos 20-24 GB de VRAM (RTX 4090, RTX 5090 si dispone de esa capacidad), asumiendo la tabla PLE en RAM.
- Opciones de despliegue: ExLlamaV3 (formato nativo EXL3); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles; el autor no publica metricas de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ProCreations/Qwen4-35B-A3B-EXL3-3.05bpw (este) | 8,62B en safetensors (MoE top-8) | no disponible (ejemplo con 65.536 tokens) | EXL3 / safetensors | apache-2.0 | Hugging Face, 210 descargas |
| Qwen/Qwen4-35B-A3B (BF16) | mismo modelo base | no disponible | safetensors BF16 | apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B-FP8 | mismo modelo base | no disponible | FP8 | apache-2.0 | Hugging Face |
| RadixArk/Qwen4-35B-A3B-NVFP4 | mismo modelo base | no disponible | NVFP4 | no disponible | Hugging Face |

La comparativa se limita a variantes del mismo modelo base porque no se dispone de datos de modelos alternativos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de calidad medible: la media KLD de 4 dominios es 0,03495 frente a 0 del BF16, y el KLD general (0,08008) es el mas alto de la tabla, superior al del FP8 oficial (0,04396).
- Precision en la suite de 48 prompts: 58,33% frente al 60,42% del BF16, una diferencia de un prompt; la muestra es pequena y no permite conclusiones robustas.
- Longitud de generacion: 1,010x respecto a BF16, lo que puede alterar presupuestos de tokens en produccion.
- Dependencia de ExLlamaV3 en rama `dev`: el soporte de `Qwen4MoeForConditionalGeneration` es nativo pero de desarrollo, con riesgo de cambios de API.
- La tabla PLE n-gram debe servirse desde RAM o disco; si se pierde o no se monta correctamente, el modelo no funciona como se espera.
- Idiomas soportados no documentados: no se puede garantizar calidad multilingue fuera de los dominios de calibracion.
- Riesgo de alucinacion: inherente a los modelos generativos; la cuantizacion agresiva a 3,05 bpw puede amplificarlo en dominios no cubiertos por la calibracion.
- Sesgos: no documentados por el autor; se heredan los del modelo base Qwen4-35B-A3B.
- Uso comercial: permitido por Apache 2.0, pero conviene verificar las condiciones del modelo base y de ExLlamaV3.
- No se han publicado benchmarks estandar (MMLU, HumanEval, GSM8K) que permitan validacion independiente.

## Enlaces

- Hugging Face del checkpoint: https://huggingface.co/ProCreations/Qwen4-35B-A3B-EXL3-3.05bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante EXL3 4.5bpw: https://huggingface.co/ProCreations/Qwen4-35B-A3B-EXL3-4.5bpw
- Variante EXL3 5.05bpw: https://huggingface.co/ProCreations/Qwen4-35B-A3B-EXL3-5.05bpw
- Variante EXL3 6.05bpw: https://huggingface.co/ProCreations/Qwen4-35B-A3B-EXL3-6.05bpw
- Paper, blog, repositorio o demo: no disponibles en la informacion proporcionada.
