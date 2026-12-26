# Xylolabs/Spark-X2.6-4B-Tensix-BFP8

## Resumen

Xylolabs/Spark-X2.6-4B-Tensix-BFP8 es una cuantizacion en formato de coma flotante por bloques (block floating point) del modelo base XHToken/Spark-X2.6-4B, preparada por Xylolabs para ejecutarse en aceleradores Tenstorrent Tensix (arquitecturas Wormhole y Blackhole) mediante la pila de software tt-metal/ttnn y el runner propio tensix-runner. El modelo realiza generacion de texto en ingles y chino y se distribuye bajo licencia Apache 2.0.

La diferencia clave respecto al modelo base es el formato numerico: los pesos de las capas MLP y de atencion se almacenan en bfloat8_b (un formato de bloque de 8 bits con exponente compartido por bloque), mientras que el resto de tensores permanece en bf16. Segun la model card, esta cuantizacion introduce una divergencia de solo 0,00091 KL medio frente a BF16 en 16.288 posiciones de texto en ingles y coreano, lo que la hace practicamente indistinguible del modelo original en calidad de salida.

El interes actual radica en que es un ejemplo de cuantizacion especifica para silicio no GPU, orientada a reducir la huella de memoria (4,685 GB empaquetados en bfp8 frente a los 16,4 GB del repositorio completo) manteniendo el rendimiento. El repo incluye ademas una variante BFP4 mas agresiva (2,798 GB) con peor fidelidad. No obstante, la propuesta tiene un alcance muy de nicho: no esta pensada para consumo en GPU y la documentacion disponible no detalla la arquitectura interna del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de generacion de texto, transformer segun convencion; no se especifica en la card) |
| Parametros totales | no disponible (el nombre indica 4B, pero el autor no declara el recuento) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat8_b (bfp8) y bfloat4_b (bfp4); pesos en bloque de coma flotante, resto de tensores en bf16 |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, con carpetas separadas por formato (bfp8/, bfp4/) |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna del modelo base XHToken/Spark-X2.6-4B, ni tokens de entrenamiento, ni composicion del dataset, ni procesos de RLHF o DPO. Lo unico que se especifica es que se trata de una cuantizacion aplicada sobre dicho modelo base (relacion `quantized`), no de un entrenamiento propio.

La innovacion tecnica destacable reside en el esquema de cuantizacion: se aplica block floating point (bfloat8_b) a las matrices de MLP y de atencion, manteniendo el resto en bf16. El resultado se empaqueta en la carpeta `bfp8/` con 4,685 GB, frente a los 2,798 GB de la variante BFP4, que aplica bfloat4_b a esas mismas capas. Las metricas de fidelidad publicadas comparan ambas variantes frente al modelo en BF16 sobre 16.288 posiciones de texto de WikiText-2 y Wikipedia en coreano: KL medio de 0,00091 para bfp8 y 0,06221 para bfp4.

## Capacidades

- Generacion de texto en ingles y chino.
- Inferencia en aceleradores Tenstorrent Tensix (Wormhole y Blackhole) a traves de tt-metal, ttnn y tt-forge.
- Ejecucion mediante tensix-runner con soporte de modo trazado (traced decode) y coincidencia exacta greedy entre modo eager y trazado (32/32 segun la card).
- No se documentan capacidades de codigo, matematicas, vision, tool calling, function calling, agentes, razonamiento multi-paso ni modo thinking.
- No se documentan capacidades multilingues mas alla de en y zh.

## Casos de uso

- Evaluacion de hardware Tenstorrent: ejecutar el modelo sobre Wormhole o Blackhole para medir rendimiento real de una carga de generacion de texto en silicio NPU, usando tensix-runner como punto de entrada.
- Despliegue de bajo consumo energetico: la medicion en un chip Blackhole p300c reporta 63,2 W de consumo de placa y 1,307 J/token en decode, lo que resulta adecuado para escenarios con restricciones de energia donde no encaja una GPU convencional.
- Prototipado de pipelines de cuantizacion block floating point: la comparacion entre bfp8 (0,00091 KL) y bfp4 (0,06221 KL) permite estudiar el compromiso entre ahorro de memoria y degradacion de la distribucion de salida.
- Inferencia de texto en ingles y chino en entornos multi-tenant: la ventana de contexto no esta publicada, pero el modelo soporta ambos idiomas para tareas de generacion y resumen donde se valide previamente la longitud de secuencia real.
- Integracion en investigacion de compiladores y kernels: al apoyarse en tt-metal/ttnn y tt-forge, sirve como banco de pruebas para kernels de atencion y MLP cuantizados en Tensix.
- Comparativa de fidelidad frente a BF16: el documento BENCHMARKS.md y las metricas KL publicadas permiten usar el modelo como referencia para validar nuevas tecnicas de cuantizacion en la misma arquitectura de hardware.

## Benchmarks y rendimiento

La model card no publica resultados de MMLU, HumanEval, GSM8K ni benchmarks academicos de calidad. Si publica metricas de fidelidad de cuantizacion y de rendimiento en hardware Tenstorrent:

| Metrica | Valor |
|---|---|
| KL medio bfp8 vs BF16 (16.288 posiciones, WikiText-2 y Wikipedia coreana) | 0,00091 |
| KL medio bfp4 vs BF16 (mismo conjunto) | 0,06221 |
| Prefill pp512 en 1 chip Blackhole p300c | 4.096,63 tok/s |
| Decode tg128 d0 | 47,06 tok/s |
| Decode tg128 d4096 | 45,09 tok/s |
| Decode tg512 | 48,33 tok/s |
| Consumo de placa | 63,2 W |
| Energia por token | 1,307 J/tok |

Las cifras de velocidad se midieron en un chip Blackhole p300c (QuietBox 2), con el codigo fuente de tensix-runner y tensix-kernels del 21 de diciembre de 2026, decodificacion trazada de un solo usuario y mediana de tres ejecuciones.

## Requisitos de hardware

- Hardware objetivo: aceleradores Tenstorrent Tensix, concretamente Wormhole y Blackhole. No es un modelo destinado a GPU.
- VRAM estimada: no aplica al no ser un despliegue en GPU; el peso empaquetado en bfp8 ocupa 4,685 GB y en bfp4 2,798 GB. El repositorio completo ocupa 16,4 GB porque contiene ambas variantes.
- GPU recomendadas: no disponibles; el modelo no esta pensado para GPU segun la documentacion.
- Compatibilidad con GPU de consumo: no documentada.
- Opciones de despliegue: tensix-runner (con tt-metal, ttnn y tt-forge); tambien se distribuye con estructura compatible con la libreria transformers y safetensors, pero sin garantias de ejecucion en GPU indicadas por el autor.
- Latencia y throughput: segun la tabla anterior, 47,06 tok/s en decode tg128 d0 y 4.096,63 tok/s en prefill pp512 sobre un chip Blackhole p300c.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Spark-X2.6-4B-Tensix-BFP8 | no disponible (nombre indica 4B) | no disponible | 0,00091 KL vs BF16; 47,06 tok/s decode en Blackhole p300c | Apache 2.0 | Hugging Face, repo de 16,4 GB |
| Xylolabs Spark-X2.6-4B Tensix BFP4 | no disponible | no disponible | 0,06221 KL vs BF16; tamano empaquetado 2,798 GB | Apache 2.0 | Misma card, carpeta bfp4/ |
| XHToken/Spark-X2.6-4B (base, BF16) | no disponible | no disponible | Referencia de fidelidad; no se publican benchmarks en esta card | Apache 2.0 | Hugging Face |

No se dispone de modelos comparables de otras familias con datos verificables en la informacion proporcionada; la comparativa se limita a las variantes del mismo modelo.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, datos de entrenamiento ni evaluaciones de seguridad.
- Riesgo de alucinacion no cuantificado: no hay benchmarks de calidad ni de fidelidad factual.
- Contexto maximo no publicado: no se puede planificar el uso en tareas de contexto largo sin validarlo.
- Solo ingles y chino; no hay soporte declarado de castellano.
- La ejecucion esta orientada a hardware Tenstorrent (Wormhole, Blackhole): no hay garantia de despliegue en GPU ni en CPU con las herramientas habituales (vLLM, llama.cpp, Ollama, TGI).
- La variante bfp4 tiene una divergencia KL de 0,06221, muy superior a la de bfp8 (0,00091); conviene usar bfp8 salvo que la memoria sea critica.
- El proyecto es una iniciativa comunitaria independiente, no afiliada ni respaldada por Tenstorrent Inc.; Tensix, Blackhole y Wormhole son marcas de Tenstorrent.
- Los cambios respecto al modelo base se documentan en NOTICE; la licencia Apache 2.0 se hereda del modelo base.
- El recuento de parametros del repositorio no esta verificado y no debe usarse para inferir tamano de pesos o VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Spark-X2.6-4B-Tensix-BFP8
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/spark-x2.6-4b-tenstorrent-tensix/
- Documento de benchmarks del repo: BENCHMARKS.md (en el propio repositorio de Hugging Face)
