# piconanduinopi/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-IQ1_M-Basalt

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-IQ1_M-Basalt es un pack cuantizado de un solo fichero en formato Basalt (version 2), publicado por el usuario piconanduinopi, que empaqueta la variante uncensored/abliterated del modelo DeepSeek-V4.1-Flash-1214 de DeepSeek. La edicion de rechazo direccional (refusal-direction) y la cuantizacion GSQ-RCO IQ1_M provienen de AtomicChat, a partir de su repositorio GGUF; este repositorio es una reconversion para el motor Lapilli V100, un port de Basalt orientado a GPUs Tesla V100 (sm_70).

El problema que resuelve es el despliegue de un modelo de gran escala con mezcla de expertos (384 expertos enrutados por capa, 6 activos por token mas un experto compartido, 40 capas, anchura de embedding 5120) en hardware con VRAM limitada: el pack ocupa 217,061 GiB e incluye el proyector de vision BF16 y la tabla Engram IQ4_NL, con colocacion hibrida de expertos y tabla en RAM del sistema y 5,4 GiB en GPU.

Su relevancia ahora es acotada pero tecnica: demuestra una via de ejecucion de un modelo con contexto nominal de hasta 1.048.576 tokens (probado a 262.144) sobre una unica V100 de 32 GB, con API compatible OpenAI y Anthropic, a cambio de una cuantizacion agresiva y con perdida (IQ1_M) y de un fine-tune comunitario abliterado que requiere evaluacion previa a cualquier uso con usuarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `deepseek41` (DeepSeek-V4.1-Flash), transformer con mezcla de expertos y tabla Engram |
| Parametros totales | no disponible (no se publica el recuento total; 384 expertos enrutados por capa y 6 activos por token) |
| Parametros activos | 6 expertos enrutados por token mas 1 experto compartido por capa (recuento de parametros no disponible) |
| Longitud de contexto | 1.048.576 tokens maximo en el pack; probado a 262.144 |
| Tipos de cuantizacion | GSQ-RCO IQ1_M (mezcla de tensores IQ1_M, IQ1_S, IQ2_XXS, IQ4_NL, Q5_K y Q8_0); tabla Engram en IQ4_NL; proyector de vision en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT (modelo base) |
| Formato de pesos | Basalt single-file pack, version 2 (13 secciones, 233.067.363.485 bytes / 217,061 GiB) |

Otras especificaciones del pack: capas 40; anchura de embedding 5120; atencion con 64 cabezas, 1 cabeza KV, dimension de cabeza 512 y Q-LoRA de rango 1280; proyector de vision BF16 de 32 bloques y 0,97 GB embebido como `vision/mmproj`; tabla Engram de 2 capas x 24 columnas hash, 103 GiB en IQ4_NL embebida como `engram`; drafter no incluido (solo prompt-lookup drafting).

## Arquitectura y entrenamiento

La arquitectura es el modelo `deepseek41` (DeepSeek-V4.1-Flash) en configuracion de mezcla de expertos: 40 capas con 384 expertos enrutados por capa, de los que se activan 6 por token, mas un experto compartido. La atencion emplea 64 cabezas de consulta y una unica cabeza KV (atencion multi-query), con dimension de cabeza 512 y adaptadores Q-LoRA de rango 1280. El modelo incluye un proyector de vision BF16 de 32 bloques (0,97 GB) para entrada imagen-texto y una tabla Engram de 2 capas y 24 columnas hash, cuantizada a IQ4_NL, que anade memoria asociativa externa al calculo.

Sobre el entrenamiento del modelo base no se publica informacion en la documentacion disponible: no hay datos de volumen de tokens, composicion del dataset ni uso de RLHF o DPO. Lo que si se documenta es la cadena de postprocesado: AtomicChat aplica una edicion de rechazo direccional (abliteration, refusal-direction) para eliminar la direccion de rechazo y cuantiza con GSQ-RCO en IQ1_M; piconanduinopi reconvierte el GGUF resultante, junto con el `mmproj` BF16, a un pack Basalt mediante el conversor `lapilli-v100` v0.18 (`de0874866`, `tools/convert/convert.py`). No se trata de una recuantizacion nueva, sino de un reempaquetado del GGUF IQ1_M de AtomicChat. En la documentacion se menciona un borrador BF16 DSpark que el conversor no acepto, por lo que el pack no incluye decodificacion especulativa con drafter dedicado y se limita al prompt-lookup drafting.

## Capacidades

- Generacion de texto y razonamiento multi-paso en un unico modelo con 6 expertos activos por token.
- Modo de razonamiento ampliado: el parametro `reasoning_effort: xhigh` esta soportado y, segun las mediciones del autor, el modelo consume la mayor parte del presupuesto de salida en razonamiento (por ejemplo, 130 tokens de razonamiento antes de la respuesta).
- Entrada multimodal imagen-texto (pipeline `image-text-to-text`) gracias al proyector de vision BF16 embebido, con vision en modo dinamico.
- Generacion de codigo: se han reportado ejecuciones con prompts de codigo de 488-512 tokens de salida.
- Instrucciones y formato de rechazo alterados: la edicion abliterated reduce la probabilidad de respuestas de rechazo.
- Servidor con API compatible OpenAI y Anthropic en `http://127.0.0.1:7713/v1`, con alias de modelo `ds1214-uncensored-lapilli` y variantes de contexto/compaccion del lado del cliente (por ejemplo `ds1214-uncensored-lapilli-ctx-262144-compact-25`).
- Contexto largo de hasta 262.144 tokens en la configuracion probada y 1.048.576 tokens maximo declarado en el pack.
- Soporte de tool calling y function calling: no se documenta explicitamente en la informacion disponible.

## Casos de uso

- Despliegue de contexto largo en investigación: procesamiento de documentos de hasta 262.144 tokens (medido con prefill de 913,3 tok/s en 15.016 tokens) en una sola V100 de 32 GB, util para analisis de repositorios, expedientes o transcripciones extensas donde no hay presupuesto para GPUs de 80 GB.
- Analisis de imagenes en entornos con hardware antiguo: el proyector de vision BF16 embebido permite consultas imagen-texto sobre V100 (sm_70) sin fichero `mmproj` separado, apto para clasificacion y descripcion de imagenes en lotes.
- Generacion de codigo asistida en local: con 488-512 tokens de salida por peticion y API compatible OpenAI, puede conectarse a clientes de edicion y autocompletado sin exponer datos a servicios externos.
- Evaluacion de fine-tunes abliterados: el pack sirve como material de partida para estudiar el efecto de la edicion refusal-direction sobre tasas de rechazo, sesgo y calidad, dado que la documentacion advierte explicitamente de que debe evaluarse antes de exponerse a usuarios.
- Investigacion de cuantizacion extrema: comparar la perdida de calidad entre IQ1_M/IQ1_S/IQ2_XXS y los tensores Q5_K/Q8_0 del pack, o medir el impacto de la tabla Engram en IQ4_NL sobre tareas de memoria asociativa.
- Servidor local de pruebas con API dual: el servidor expone tanto la API de OpenAI como la de Anthropic, lo que permite probar integraciones de agentes o clientes que hablan ambos protocolos con un alias de modelo y compaction del lado del cliente.
- Estudios de rendimiento con colocación híbrida: perfil de latencia y throughput en un entorno de un solo slot (`max-running 1`), donde el prefill escala de 47,8 tok/s con 65 tokens a 913,3 tok/s con 15.016 tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La documentacion incluye unicamente mediciones de rendimiento del servidor Lapilli v0.18 con este pack, temperatura 0,6 y `reasoning_effort: xhigh`, medidas a traves del endpoint OpenAI:

| Tokens de prompt | Prefill (en frio) | TTFT (en frio) | Primer token de respuesta | Decodificacion (en frio) | Decodificacion (prompt en cache) | Tokens de salida |
|---:|---:|---:|---:|---:|---:|---:|
| 65 | 47,8 tok/s (1,36 s) | 2,34 s | 5,92 s | 30,4 tok/s | 33,7 tok/s | 209 |
| 64 (codigo) | 42,1 tok/s (1,52 s) | 2,50 s | 11,34 s | 30,5 tok/s | 30,3 tok/s | 488-512 |
| 4.056 | 552,6 tok/s (7,34 s) | 8,39 s | 12,85 s | 29,9 tok/s | 35,1 tok/s | 167 |
| 15.016 | 913,3 tok/s (16,44 s) | ~17,5 s en reposo | 158,99 s* | 26,1 tok/s | 37,7 tok/s | 132 |

\* En la ejecucion en frio de 15.016 tokens el TTFT real fue de 154,4 s porque otra peticion ocupaba el unico slot; el prefill del motor fue de 16,44 s (913,3 tok/s), por lo que el TTFT en reposo es de aproximadamente 17,5 s. El TTFT con prompt en cache es de 1,0-1,1 s. El autor indica que la cifra anterior de 18,6 tok/s correspondia a una muestra de 4 tokens y queda sustituida por esta tabla. La decodificacion en caliente se mantiene en 30-38 tok/s.

Entorno de medicion: 1 x NVIDIA Tesla V100-SXM2-32GB (sm_70), CUDA 12.9, driver 13.0, 342 GiB de RAM del sistema, pack en NVMe, Lapilli v100 v0.18 con `kv fp8`, `max-context 262144`, `ple-io ram`, `vision dynamic` y `max-running 1`.

## Requisitos de hardware

- VRAM: 5,4 GiB residentes en GPU en la configuracion probada, con todos los expertos (106,7 GiB) y la tabla Engram (103 GiB) en RAM del sistema. Se recomienda `--vram-reserve-mib 700` y `--ram-reserve-mib 16384`.
- RAM del sistema: 342 GiB en el entorno de pruebas; el pack de 217,061 GiB exige almacenamiento NVMe y una cantidad de RAM del mismo orden de magnitud para mantener expertos y Engram en memoria.
- GPU recomendadas: Tesla V100-SXM2-32GB (unica configuracion probada, compilacion sm_70 del motor Lapilli). No hay datos publicados para A100, H100 u otras.
- GPU de consumo: no se documenta soporte ni resultados en GPUs consumer (RTX 4090 u otras); el cuello de botella es la RAM del sistema, no la VRAM.
- Opciones de despliegue: motor Lapilli v100 v0.18 (`basalt serve`), con API OpenAI y Anthropic en el puerto 7713. No se documentan despliegues con vLLM, llama.cpp, Ollama o TGI para este formato Basalt.
- Latencia y throughput: TTFT en reposo de ~2,3 s con prompts cortos y ~17,5 s con 15.016 tokens; decodificacion en caliente de 30-38 tok/s con un solo slot (`max-running 1`).
- El pack incluye ya el proyector de vision y la tabla Engram: no requiere ficheros adicionales.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones completas de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa figura como no disponible. La unica comparacion documentada es con el origen de este pack:

| Modelo | Formato | Tamanio | Contexto | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| DeepSeek-V4.1-Flash-1214 (base) | safetensors (no confirmado en la informacion) | no disponible | no disponible | MIT | repositorio de DeepSeek |
| AtomicChat DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF (IQ1_M, 7 particiones + mmproj BF16) | GGUF | no disponible | no disponible | MIT | Hugging Face |
| Este pack (Basalt IQ1_M, V100) | Basalt v2, fichero unico | 217,061 GiB | 1.048.576 max / 262.144 probado | MIT | Hugging Face, 0 descargas, 2 likes |

## Limitaciones y advertencias

- Es un fine-tune comunitario uncensored/abliterated (edicion refusal-direction de AtomicChat): la documentacion del autor advierte de que debe evaluarse antes de exponerlo a usuarios, por riesgo de salidas inapropiadas o de sesgo no mitigado.
- La cuantizacion IQ1_M es con perdida: la propia ficha indica que el pack es un reempaquetado del GGUF IQ1_M de AtomicChat, no una recuantizacion, por lo que la degradacion de calidad respecto al BF16 original no se ha cuantificado.
- Riesgo de alucionacion: no hay datos de evaluacion de fidelidad ni de tasas de error; el modo `xhigh` consume gran parte del presupuesto de salida en razonamiento, lo que reduce la longitud util de respuesta.
- Contexto: el pack declara 1.048.576 tokens maximos, pero solo se ha probado a 262.144; con `max-running 1` la concurrencia es nula y cualquier peticion adicional espera al slot unico (se documenta un TTFT de 154,4 s por esta causa).
- Licencia MIT del modelo base, pero la ficha no detalla condiciones adicionales de la edicion abliterated ni de la cadena GGUF intermedia; no hay idiomas declarados en los metadatos.
- No se ha publicado el recuento de parametros totales ni activos, ni datos de entrenamiento, ni resultados de benchmarks; cualquier cifra de calidad seria una suposicion.
- El pack no incluye drafter especulativo (el DSpark BF16 fue rechazado por el conversor), por lo que el rendimiento depende solo del prompt-lookup drafting y de la colocacion hibrida en RAM.
- Requisitos de despliegue atipicos: 217,061 GiB de disco, ~103 GiB de tabla Engram y ~106,7 GiB de expertos en RAM, con 342 GiB de RAM en el entorno de pruebas; no apto para maquinas de escritorio estandar.
- Dependencia de un motor poco extendido (Lapilli V100 v0.18, compilacion sm_70) y de la version del conversor `de0874866`; no hay ruta documentada hacia vLLM, llama.cpp o TGI.

## Enlaces

- Repositorio Hugging Face del pack: https://huggingface.co/piconanduinopi/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-IQ1_M-Basalt
- Repositorio GGUF de origen (AtomicChat): https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Motor y conversor Lapilli V100: https://github.com/chris83-dev/lapilli-v100
