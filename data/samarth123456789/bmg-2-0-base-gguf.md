# Samarth123456789/BMG-2.0-Base-GGUF

## Resumen

BMG-2.0-Base es un modelo de lenguaje de tipo Mixture of Experts (MoE) publicado por el usuario Samarth123456789, derivado del checkpoint base Qwen4-35B-A3B de Qwen (licencia Apache-2.0). No se trata de un modelo entrenado desde cero, sino de un empaquetado para inferencia local con llama.cpp que incorpora un mapa de cuantizacion con proteccion de precision sobre pesos seleccionados (gates de router en F32, atencion y expertos compartidos en Q8_0, cabeza MTP en Q8_0) y una politica de runtime para tareas de razonamiento y generacion de codigo.

El modelo cuenta con 56.376.690.560 parametros totales segun los safetensors del repo base, con 40 capas y una ventana de contexto nativa de 1.048.576 tokens. Incorpora una cabeza de prediccion multi-token (MTP) que permite decodificacion especulativa con aceleraciones medidas de 1,15x a 1,60x, y una tabla N-gram de aproximadamente 20,5B parametros que se mantiene en RAM del host mientras las capas del transformer residen en GPU.

La relevancia actual del modelo radica en su enfoque de despliegue local de razonamiento sin limite de generacion: el autor insiste en no truncar las trazas de razonamiento por debajo de 16.384 tokens y ofrece un proxy con verificador (bmg_cascade.py) que implementa reintentos con reparacion basada en errores del verificador. Es un artefacto orientado a desarrolladores que quieren ejecutar un MoE de gran contexto en GPUs de 24 GB con cuantizaciones IQ4_XS o Q3_K_M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con cabeza MTP y tabla N-gram para decodificacion especulativa |
| Parametros totales | 56.376.690.560 |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (nativa); presupuestos sugeridos de 32.768, 81.920 y 262.144 |
| Tipos de cuantizacion | IQ4_XS, Q3_K_M, Q4_K_XL (GGUF); PLE en IQ4_NL o F16 segun tier |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); safetensors en el modelo base |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen4-35B-A3B, un transformer MoE de 40 capas con atencion multi-cabeza, expertos enrutados y expertos compartidos. Sobre esa base, BMG-2.0-Base anade tres componentes empaquetados: una cabeza de prediccion multi-token (MTP) en el bloque 40 con normas F32, una tabla N-gram de aproximadamente 20,5B parametros que actua como borrador para decodificacion especulativa, y un mapa de cuantizacion que fija tipos de precision por tensor (todos los 82 gates de router en F32, atencion y expertos compartidos en Q8_0, hiperconexiones Q8_0, salida Q8_0).

No se incluye ningun adaptador de la campana Stage 4A: segun la model card, los adaptadores DPO+OPSD medidos resultaron en una regresion y no se fusionaron. El autor no documenta el numero de tokens de entrenamiento ni la composicion del dataset, ya que el modelo hereda los pesos del base Qwen4-35B-A3B. La innovacion tecnica destacable es la combinacion de decodificacion especulativa MTP con un proxy de cascada dinamica (Dynamic-K) que ejecuta hasta tres rollouts sin estado tras un turno de reparacion con el stderr exacto del verificador. El autor advierte que MTP no es bitwise lossless en esta compilacion: con decodificacion greedy, 2 de 5 prompts de prueba produjeron texto distinto con MTP tanto a n-max 1 como a n-max 2.

## Capacidades

- Generacion de texto y razonamiento en modo thinking, con formato de razonamiento deepseek y sin limite de generacion recomendado.
- Generacion de codigo, con resultados declarados de 95,4% en LiveCodeBench (uncapped) segun la model card.
- Razonamiento matematico y cientifico de competicion (AIME, GPQA) segun los presupuestos de contexto sugeridos.
- Soporte de vision mediante el adaptador mmproj-BMG-2.0-Base-BF16.gguf (0,9 GB), compatible con cualquier tier.
- Tool calling y function calling a traves de la plantilla de chat chat_template.jinja y el formato OpenAI-compatible del proxy.
- Razonamiento agéntico multi-paso con horizonte largo, con presupuesto de 262.144 tokens para trabajo agéntico.
- Decodificacion especulativa con MTP y tabla N-gram para acelerar la generacion.
- Verificacion estructural integrada de bloques Python-AST y JSON, ampliable con verificadores propios.
- Capacidades multilingues: solo ingles declarado.

## Casos de uso

- Generacion de codigo en produccion con verificacion: el proxy bmg_cascade.py ejecuta una etapa Stage 1 con K=1 y verificador, y si falla lanza un turno de reparacion con el stderr exacto y hasta tres rollouts adicionales; encaja en pipelines de CI/CD donde se necesita codigo que pase tests estructurales.
- Razonamiento matematico de competicion: con presupuesto de 81.920 tokens y muestreo bloqueado (temperature 1.0, top_p 0.95, top_k 20), el modelo puede abordar problemas de AIME y GPQA sin truncar la traza de pensamiento.
- Agentes de horizonte largo: la ventana nativa de 1.048.576 tokens y el presupuesto de 262.144 permiten mantener estado de multiples pasos, herramientas y resultados intermedios en una sola conversacion.
- Asistente de codigo local en GPU de 24 GB: la cuantizacion IQ4_XS ocupa 21,2 GiB tras la carga y hasta 23,4 GB durante ejecuciones de 81.920 tokens, lo que permite desplegarlo en una RTX 4090 o A100-40GB sin servicios en la nube.
- Auditoria de precision: el tier Q4_K_XL (61 GB, PLE en F16) esta pensado para auditorias donde se requiere maxima fidelidad de pesos, con 32-48 GB de VRAM y 48-64 GB de RAM del sistema.
- Procesamiento de documentos extensos con vision: el adaptador mmproj permite incorporar imagenes junto a contextos de hasta 131.072 tokens en la misma sesion.
- Servicio OpenAI-compatible: el proxy expone /v1/chat/completions con metadatos bmg_meta (passed, rollouts, stage), lo que facilita integrarlo en aplicaciones existentes que ya consumen la API de OpenAI.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| LiveCodeBench (uncapped) | 95,4% | Declarado en la model card |
| Decodificacion sin MTP | 94,7 tok/s | A40, sin MTP |
| Decodificacion con MTP n-max 2 | 128,9-130,7 tok/s (media) | A100-80GB, LCB/stock |
| Aceptacion de borradores MTP | 76-100% | n-max 2 |
| Aceleracion MTP | 1,15x-1,60x | n-max 2 |
| Demo local | 124,9 tok/s | Intel Arc B60, 359 tokens |

Los conjuntos hard120 y frontier60 son suites internas de validacion del propio repo; la model card no publica sus resultados numericos completos en la informacion disponible. No se han publicado resultados de MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para IQ4_XS: 21,2 GiB tras la carga y hasta 23,4 GB durante ejecuciones de 81.920 tokens (medido en A100-80GB); recomendado para GPUs de 24 GB.
- VRAM estimada para Q3_K_M: aproximadamente 1,9 GiB por debajo de IQ4 a igual contexto (calculado); 24 GB comodo, 16 GB con offload parcial de capas (mas lento, sin medir).
- VRAM estimada para Q4_K_XL: 24-28 GiB (estimado); requiere 32 GB minimo y 48-64 GB de RAM del sistema por el PLE en F16.
- RAM del sistema: al menos 16 GB para IQ4_XS y Q3_K_M (10,7 GiB de PLE mas sistema operativo), 32 GB recomendado; Q4_K_XL requiere al menos 48 GB.
- Cache KV en q8_0: aproximadamente 43 KiB por token (40 capas x 2 cabezas KV x 512 dimensiones, calculado), unos 5,4 GiB si se toca el contexto completo de 131.072 tokens.
- GPUs recomendadas: A100-80GB (medido), A40 (medido sin MTP), Intel Arc B60 (demo), RTX 4090 de 24 GB para IQ4_XS.
- Despliegue: llama-server de llama.cpp con mmap, lazy-mode, -ngl 99, flash attention y plantilla jinja; el proxy bmg_cascade.py es compatible con la API de OpenAI.
- Throughput medido: 128,9-130,7 tok/s en A100-80GB con MTP n-max 2; 94,7 tok/s en A40 sin MTP. No se recomienda offload a CPU mas alla del PLE porque las capas en GPU son el cuello de botella de la decodificacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| BMG-2.0-Base (este) | 56,4B totales (MoE) | 1.048.576 | apache-2.0 | GGUF en HF |
| Qwen4-35B-A3B (base) | 35B (MoE, A3B) | 1.048.576 | apache-2.0 | safetensors en HF |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada solo permite comparar con el modelo base Qwen4-35B-A3B, del que BMG-2.0-Base hereda arquitectura y pesos. No se dispone de datos de otros modelos comparables en la informacion disponible.

## Limitaciones y advertencias

- MTP no es bitwise lossless en esta compilacion: con decodificacion greedy, 2 de 5 prompts de prueba generaron texto distinto con MTP a n-max 1 y n-max 2. Para auditorias debe usarse la configuracion sin MTP.
- El modelo solo declara soporte de ingles; no se documentan capacidades multilingues.
- No se incluye el adaptador Stage 4A: los adaptadores DPO+OPSD se descartaron por regresion, por lo que el modelo es el checkpoint base pre-Stage-4A sin ajuste adicional de alineamiento.
- Riesgo de alucinacion inherente a un modelo base sin post-entrenamiento especifico documentado; el proxy mitiga fallos estructurales de codigo, no errores factuales.
- Truncar la generacion por debajo de 16.384 tokens en tareas de razonamiento se considera un fallo de muestra, no un aprobado; hay que verificar que finish_reason no sea "length".
- El offload a CPU mas alla del PLE no esta recomendado y degrada el rendimiento de decodificacion.
- La licencia apache-2.0 permite uso comercial, pero se heredan las condiciones del modelo base Qwen4-35B-A3B.
- El repositorio tiene 1.470 descargas y 1 like, lo que sugiere una validacion comunitaria limitada; los benchmarks declarados provienen de suites internas del autor y no de evaluaciones independientes.

## Enlaces

- Hugging Face: https://huggingface.co/Samarth123456789/BMG-2.0-Base-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Demo en Spaces: https://huggingface.co/spaces/Samarth123456789/BMG-2.0-Demo
