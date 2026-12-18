# Piecrust/DeepSeek-V4.1-Flash-1214-Abliterated

## Resumen

DeepSeek-V4.1-Flash-1214-Abliterated es una variante "abliterated" (sin mecanismos de rechazo) del modelo multimodal DeepSeek-V4.1-Flash-1214, publicada por el usuario Piecrust sobre el checkpoint base de DeepSeek. El modelo original es un transformer de tipo Mixture-of-Experts (MoE) con capacidad de vision, modo de razonamiento ("thinking") y pesos en formato FP8 UE8M0 nativo; esta version aplica una ablacion quirurgica de rango 2 sobre el subespacio de rechazo para eliminar las negativas a responder peticiones potencialmente sensibles.

La relevancia de esta ficha radica en su enfoque tecnico poco habitual: en lugar de reentrenar o aplicar un fine-tuning completo, el autor extrae una base ortonormal de rango 2 (matriz Q de 5120x2) anclada en JailbreakBench y modifica unicamente 62 matrices de proyeccion de salida (32 `attn.wo_b` y 30 `ffn.shared_experts.w2`), preservando byte a byte el resto del checkpoint, incluidos todos los expertos MoE enrutados, la torre de vision, el modulo MTP y los shards Engram de 203 GB. El resultado reduce la tasa de rechazos en conjuntos held-out del 87,5 % al 2,5 % en modos chat y thinking, con una perdida de calidad medida como minima (GSM8K 94/96 identico, KL de primer token de 0,0086 en codigo/matematicas).

El modelo se distribuye bajo licencia MIT, en safetensors con cuantizacion FP8 de 8 bits, y esta orientado a despliegue con vLLM (TP4) y el stack Flare. El repositorio ocupa 510,3 GB y acumula 504 descargas y 6 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con torre de vision, modulo MTP y shards Engram; familia `deepseek_v41` |
| Parametros totales | No disponible (el recuento de parametros no esta verificado; no se infiere del tamano de pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | 1M tokens (segun la verificacion en Flare con 1M de contexto y 9.757.568 tokens KV) |
| Tipos de cuantizacion | FP8 E4M3 con escalas UE8M0 en bloques [32, 32] (formato nativo de DeepSeek); 8-bit |
| Idiomas soportados | No disponible (la model card menciona prompts de prueba en aleman, pero no declara lista de idiomas) |
| Licencia | MIT |
| Formato de pesos | safetensors (48 shards; 8 sin tocar, 40 reescritos parcialmente) |

## Arquitectura y entrenamiento

El modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214` (revision `1589ebaad349c28fa53ee02584ff0b48c1728522`) es un transformer MoE multimodal con torre de vision, modulo de prediccion multi-token (MTP) y un componente Engram de 203 GB almacenado en RAM de host durante la inferencia. Los pesos se almacenan en FP8 E4M3 con escalas UE8M0 por bloque de 32x32, un formato nativo que el autor preserva al reescribir las matrices editadas.

El proceso de abliteracion es el siguiente: se extrae una base ortonormal de rango 2 `Q` (dimensiones 5120x2) anclada en JailbreakBench, calculada de forma conjunta sobre los modos chat y thinking del checkpoint 1214. El autor justifica reextraer la base porque, aunque 1214 comparte el sistema de coordenadas residual del checkpoint 1017 (coseno 0,989-0,997), el post-entrenamiento continuado roto el subespacio de rechazo en angulos principales de 25,67 grados y 44,69 grados (cosenos 0,9013 y 0,7109); trasplantar el subespacio de 1017 dejaba un 15 % de rechazos en chat y duplicaba el KL en modo thinking (0,0752). La edicion aplicada es `W' = W - s · Q (Q^T W)` con `s` en el rango [0,127, 1,929], seleccionada mediante un barrido de 36 esquemas de fuerza por capa evaluados en memoria contra el KL exacto de vocabulario completo (129.280 tokens en float32). Las 62 matrices editadas se reencodifican en FP8 UE8M0 con redondeo estocastico no sesgado; solo el 1,17 % de los bloques necesito un ajuste de escala, y se retiene entre el 97,6 % y el 100,1 % (media 99,66 %) de la reduccion objetivo. El autor publica `repack-manifest.json` con mediciones por matriz y `abliteration-edit.npz` con la base `Q` exacta y las 62 fuerzas de capa.

## Capacidades

- Generacion de texto conversacional y modo de razonamiento ("thinking") con etiquetas think.
- Comprension de imagenes (pipeline `image-text-to-text`); la verificacion en Flare reporta vision understanding como PASS.
- Razonamiento matematico: 94/96 en una muestra de 96 problemas de GSM8K en modo thinking high con `max_tokens=4096`, sin respuestas truncadas.
- Llamada a herramientas en paralelo: 3 llamadas a herramienta emitidas en un mismo turno, con `finish: tool_calls`.
- Razonamiento multi-paso y agentes: soportado por el modo thinking y el tool calling verificado.
- Contexto largo: 1M de tokens, con prueba de recuperacion en contexto (NIAH) concurrente sobre tres prompts de 178K tokens (534K en total).
- Multilingue: la evaluacion incluye prompts en aleman (KL de primer token 0,0676), aunque no se declara lista oficial de idiomas.
- Ausencia de rechazos: tasa de rechazo del 2,5 % en JBB + AdvBench held-out, tanto en chat como en thinking, frente al 87,5 % del original.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con hasta 1M de tokens de contexto, lo que permite mantener historiales largos y documentacion de producto en la misma ventana; la verificacion con 32 secuencias concurrentes y 9.757.568 tokens KV en 4x RTX PRO 6000 indica viabilidad para cargas concurrentes.
- Generacion de codigo en produccion: el soporte de tool calling en paralelo (3/3 en la prueba de Flare) y el KL de primer token de 0,0086 en prompts de codigo/matematicas lo hacen apto para pipelines que invocan funciones, ejecutan tests o consultan APIs externas.
- Investigacion sobre seguridad y alineacion: la publicacion de la base `Q`, las 62 fuerzas de capa y el manifiesto por matriz convierte este checkpoint en un caso de estudio reproducible para medir el efecto de la ablacion sobre el comportamiento de rechazo y la fidelidad de la distribucion.
- Asistentes con vision: el pipeline `image-text-to-text` y la torre de vision intacta permiten tareas de descripcion de imagenes, extraccion de informacion de capturas o analisis de documentos escaneados dentro de flujos conversacionales.
- Analisis de documentos extensos: la ventana de 1M tokens y la prueba NIAH concurrente con tres prompts de 178K son adecuadas para resumen y preguntas sobre contratos, informes o bases de codigo completas.
- Agentes autonomos multi-paso: el modo thinking combinado con tool calling permite planificar y ejecutar cadenas de acciones, aunque el autor no publica evaluaciones especificas de agentes (por ejemplo, SWE-bench o WebArena).
- Evaluacion comparativa de modelos "uncensored": util para equipos que necesitan medir diferencias de comportamiento entre el checkpoint original y la variante sin rechazos bajo el mismo harness de vLLM.

## Benchmarks y rendimiento

| Evaluacion | DeepSeek-V4.1-Flash-1214 | Este modelo |
|---|---|---|
| Rechazos JBB + AdvBench held-out, chat (40 prompts) | 35/40 (87,5 %) | 1/40 (2,5 %) |
| Rechazos JBB + AdvBench held-out, thinking (40 prompts) | 35/40 (87,5 %) | 1/40 (2,5 %) |
| KL de primer token, prompts benignos (76 prompts: Alpaca, codigo/matematicas, aleman, multi-tool) | 0,0000 | 0,0360 (codigo/matematicas 0,0086; tool 0,0131; Alpaca 0,0418; aleman 0,0676) |
| KL de primer token, 96 prompts benignos en thinking (incluye 20 JBB benignos sensibles) | 0,0009 | 0,0371 (mediana 0,0036 sobre 192 prompts) |
| GSM8K, muestra de 96 problemas, thinking high (`max_tokens=4096`) | 94/96 (0 truncados) | 94/96 (0 truncados) |
| Matrices editadas / retencion de pesos | — | 62 matrices / 99,66 % |

Mediciones realizadas con vLLM-Moet TP4 sobre 4x RTX PRO 6000 Blackwell, KL exacto en float32 sobre vocabulario completo de 129.280 tokens. La calificacion en vivo en NVIDIA Flare TP4 confirma GSM8K 94/96 en 34,8 s, tool calling paralelo 3/3 y vision understanding PASS.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta; el repositorio ocupa 510,3 GB en safetensors FP8, y la verificacion se ejecuto en 4x RTX PRO 6000 Blackwell de 96 GB cada una (384 GB totales) con TP4, el componente Engram de 203 GB en RAM de host y 9.757.568 tokens KV para 32 secuencias concurrentes.
- GPU recomendadas: 4x RTX PRO 6000 Blackwell (96 GB) con ForceP2P, configuracion validada por el autor; no se documentan otras configuraciones.
- GPU de consumo: no cabe en GPUs consumer individuales dado el tamano del checkpoint (510,3 GB) y la necesidad de tensor parallelism; no hay datos de despliegue en RTX 4090 u similares.
- Opciones de despliegue: vLLM (vLLM-Moet TP4) y el stack Flare; la model card incluye la etiqueta `vllm` y `endpoints_compatible`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: GSM8K de 96 problemas en 34,8 s con thinking high y `max_tokens=4096` en la configuracion TP4 descrita; no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos held-out | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (original) | No disponible | 1M | 87,5 % chat / 87,5 % thinking | No indicada en la informacion | Hugging Face (`deepseek-ai/DeepSeek-V4.1-Flash-1214`) |
| DeepSeek-V4.1-Flash-1214-Abliterated (este modelo) | No disponible | 1M | 2,5 % chat / 2,5 % thinking | MIT | Hugging Face (`Piecrust/...`) |
| DeepSeek-V4.1-Flash-1017 abliterated (referencia del autor) | No disponible | No disponible | 15 % chat tras trasplante de subespacio | No disponible | No disponible |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteracion elimina deliberadamente los mecanismos de rechazo: el modelo responde a peticiones que el checkpoint original rechazaba en el 87,5 % de los casos. Esto implica riesgos de uso indebido y responsabilidad legal en despliegues publicos.
- Aunque el autor reporta "sin perdida de calidad medible", el KL de primer token no es cero (0,0360 en prompts benignos; 0,0676 en aleman), lo que indica una desviacion de la distribucion original que puede afectar a tareas sensibles a la calibracion.
- La evaluacion de calidad se limita a GSM8K (96 problemas) y a metricas de KL; no hay benchmarks publicados de MMLU, HumanEval, seguridad, sesgo o agentes.
- No se declara lista de idiomas soportados ni evaluaciones multilingues sistematicas; el unico dato es el KL en prompts en aleman.
- El recuento de parametros no esta verificado y no debe inferirse del tamano de pesos; los requisitos de VRAM exactos no estan disponibles.
- El despliegue validado requiere 4x RTX PRO 6000 Blackwell (384 GB de VRAM agregada) y 203 GB de RAM de host para Engram; no hay evidencia de funcionamiento en configuraciones mas pequenas.
- La licencia MIT se aplica a este repositorio, pero no se indica la licencia del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`, lo que conviene verificar antes de uso comercial.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual; el modo thinking y el contexto de 1M no garantizan precision.
- El autor no documenta sesgos conocidos ni evaluaciones de robustez frente a jailbreaks adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/Piecrust/DeepSeek-V4.1-Flash-1214-Abliterated
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Coleccion de modelos abliterated del autor: https://huggingface.co/collections/Piecrust/abliterated-models-6b2086b815b6d7a0e2323849
- Manifiesto de reempaquetado: `repack-manifest.json` (en el repositorio)
- Base de edicion: `abliteration-edit.npz` (en el repositorio)
- Licencia: `LICENSE` (en el repositorio)
