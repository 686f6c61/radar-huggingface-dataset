# Xylolabs/gemma-4-31B-Tenstorrent-Tensix-BFP8

## Resumen

Gemma 4 31B Tenstorrent Tensix BFP8 es una cuantización del modelo multimodal google/gemma-4-31B realizada por Xylolabs, orientada específicamente a la inferencia sobre aceleradores Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). No se trata de un modelo nuevo entrenado desde cero, sino de una conversión de pesos que aplica block floating point (BFP8 y BFP4) mediante un pipeline propio de GPTQ, manteniendo el resto de tensores en bf16. El objetivo es hacer viable el despliegue del Gemma 4 de 31B en NPUs de Tenstorrent con pérdida de calidad mínima y un consumo energético contenido.

El modelo base, google/gemma-4-31B, es un transformer multimodal de tipo image-text-to-text con unos 32.680 millones de parámetros reales según los safetensors publicados. Esta variante conserva la licencia Apache 2.0 del original y se distribuye en carpetas separadas por formato (bfp4, bfp4-packed, bfp8, bfp8-packed), con el repositorio completo ocupando 178,6 GB.

Su relevancia actual radica en que demuestra un flujo de cuantización reproducible para hardware no-GPU: los pesos se empaquetan como tiles de Tensix y se ejecutan con tensix-runner sobre TT-NN, con métricas publicadas de divergencia KL frente a BF16 y de throughput en un TT-QuietBox 2. Es, por tanto, una pieza pensada para equipos que ya operan infraestructura Tenstorrent y quieren servir un modelo de 31B en local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), base google/gemma-4-31B |
| Parametros totales | 32.682.375.020 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (MLP bfloat4_b, atencion bfloat8_b, resto bf16); BFP8 (atencion y MLP bfloat8_b, resto bf16); variantes packed en tiles Tensix |
| Idiomas soportados | no disponible (la evaluacion KL cubre ingles y coreano) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (carpetas bfp4/, bfp4-packed/, bfp8/, bfp8-packed/) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Gemma 4 de 31B de Google, un transformer multimodal que procesa texto e imagen. Esta publicacion no entrena el modelo: parte de los pesos oficiales y aplica cuantizacion post-entrenamiento con block floating point. En BFP8 se cuantizan a bfloat8_b tanto los bloques de atencion como los de MLP, dejando el resto de tensores en bf16; en BFP4 se baja el MLP a bfloat4_b manteniendo la atencion en bfloat8_b. Cada carpeta incluye metadatos (quant4.json) que describen el formato por capa, y las variantes packed almacenan los mismos valores como bytes de tile de Tensix para carga directa con tensix-runner.

La innovacion tecnica principal es el pipeline tensix-bfp-gptq, que produce pesos compatibles con tt-metal/ttnn y tt-forge. La calidad se mide como divergencia KL media sobre 8.184 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), con un limite de KL media de 1,5 veces la referencia Q4_K_M. El modelo base, al ser la version pretrained, no incorpora plantilla de chat ni ajuste por RLHF/DPO en esta distribucion.

## Capacidades

- Generacion de texto autoregresiva (modelo pretrained: continua texto, no conversa por defecto).
- Procesamiento de imagen y texto (pipeline image-text-to-text), aunque la torre de vision no se ejecuta aun en el dispositivo Tensix.
- Razonamiento y conocimiento general heredados del Gemma 4 de 31B.
- Generacion de codigo y matematicas (capacidades del modelo base; no se aportan benchmarks especificos en esta ficha).
- Capacidades multilingues del modelo base; la evaluacion de cuantizacion cubre ingles y coreano.
- No se documenta soporte de tool calling, function calling ni modo thinking en la informacion disponible.
- No se documenta soporte de audio.

## Casos de uso

- Inferencia local sobre NPUs Tenstorrent: desplegar el Gemma 4 de 31B en Wormhole o Blackhole usando las carpetas packed y tensix-runner, sin depender de GPUs.
- Servicio de generacion de texto en ingles y coreano: la evaluacion KL se hizo sobre esos idiomas, por lo que son los escenarios con calidad medida.
- Prototipado de pipelines multimodales en CPU/GPU con transformers: cargando la carpeta bfp8 en bf16 se puede validar el comportamiento antes de pasar al dispositivo.
- Investigacion en cuantizacion: comparar BFP4 frente a BFP8 con las metricas KL publicadas (0,02813 y 0,00154) para estudiar el impacto del block floating point.
- Despliegue con restricciones energeticas: en Blackhole, BFP4 consume 71,7 W en decodificacion frente a 128,7 W de BFP8, util para entornos con presupuesto de potencia ajustado.
- Evaluacion de hardware: usar los datos de prefill (1.079-1.232 tok/s en pp512) y decodificacion (9,8-12,2 tok/s en tg128) para dimensionar cargas batch 1 en TT-QuietBox 2.
- Baseline de comparacion para futuras cuantizaciones en Tensix: el repositorio incluye BENCHMARKS.md con todos los formatos y rivales.

## Benchmarks y rendimiento

Calidad (divergencia KL media frente a BF16, 8.184 posiciones, ingles y coreano):

| Carpeta | Formato | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---:|---:|
| bfp4/ | MLP bfloat4_b, atencion bfloat8_b, resto bf16 | 23,534 | 0,02813 |
| bfp4-packed/ | Igual, en tiles Tensix | 27,537 | 0,02813 |
| bfp8/ | Atencion y MLP bfloat8_b, resto bf16 | 33,938 | 0,00154 |
| bfp8-packed/ | Igual, en tiles Tensix | 37,941 | 0,00154 |

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, batch 1, decodificacion trazada, relojes de stock, media de 3 ejecuciones):

| Carpeta | Prefill pp512 (tok/s) | Primer token, prompt de 512 (ms) | Decode tg128 (tok/s) | Decode a profundidad 4096 (tok/s) | Potencia de decode (W) |
|---|---:|---:|---:|---:|---:|
| bfp4/ | 1.079 | 474,5 | 9,8 | 9,4 | 71,7 |
| bfp8/ | 1.232 | 415,5 | 12,2 | 11,6 | 128,7 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix (Wormhole y Blackhole), con TT-NN 0.83.0, KMD 2.12.0 y firmware 19.15.0 segun las pruebas publicadas.
- VRAM equivalente en dispositivo: los pesos empaquetados ocupan entre 27,5 GB (bfp4-packed) y 37,9 GB (bfp8-packed); en formato no empaquetado, entre 23,5 GB y 33,9 GB.
- GPU: no se documenta soporte GPU especifico; la carga en transformers con device_map="auto" permite ejecucion en GPU convencional en bf16, pero no hay cifras publicadas.
- Consumer GPU: no disponible; el tamano de pesos empaquetados excede lo habitual en GPUs de consumo.
- Despliegue: tensix-runner (obligatorio e4361257 o posterior) sobre tt-metal/ttnn; tambien carga con transformers para validacion en bf16.
- Latencia y throughput: ver tabla de benchmarks (primer token 415-475 ms con prompt de 512; decode 9,8-12,2 tok/s).
- Vision: la torre de vision no se ejecuta aun en el dispositivo; solo se admiten prompts de texto en Tensix.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs gemma-4-31B-Tenstorrent-Tensix BFP8 | 32,68 B | no disponible | BFP4/BFP8 Tensix | Apache 2.0 | Hugging Face, 148 descargas |
| google/gemma-4-31B (base) | 32,68 B | no disponible | bf16 | Apache 2.0 | Hugging Face |
| Referencia Q4_K_M (mencionada en la model card) | no disponible | no disponible | Q4_K_M | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo pretrained: no incluye plantilla de chat y no esta ajustado para conversacion.
- La torre de vision no funciona en el dispositivo Tensix; solo texto.
- La evaluacion de calidad se limita a ingles y coreano; el comportamiento en otros idiomas no esta medido.
- BFP4 introduce una divergencia KL mayor (0,02813) que BFP8 (0,00154); para tareas sensibles conviene BFP8.
- Requiere tensix-runner e4361257 o posterior y versiones concretas de TT-NN, KMD y firmware; incompatibilidades de version pueden impedir la carga.
- Las cifras de rendimiento son de batch 1 y decodificacion simple (sin MTP); no reflejan escenarios de alto throughput.
- Riesgo de alucinacion y sesgos heredados del modelo base; no se documentan mitigaciones adicionales.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar los terminos del modelo base google/gemma-4-31B.
- El repositorio pesa 178,6 GB; la descarga selectiva por carpeta es recomendable.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-31B-Tenstorrent-Tensix-BFP8
- Modelo base: https://huggingface.co/google/gemma-4-31B
- Codigo tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Documentacion Tenstorrent: https://docs.tenstorrent.com
- Benchmarks completos: BENCHMARKS.md en el repositorio del modelo
- Paper referenciado: arxiv:2607.02770
