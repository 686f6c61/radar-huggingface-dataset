# Xylolabs/phi-4-Tensix-BFP8

## Resumen

phi-4-Tensix-BFP8 es una version cuantizada y empaquetada en formato Tensix del modelo microsoft/phi-4, publicada por Xylolabs para su ejecucion en aceleradores NPU de Tenstorrent (Wormhole y Blackhole). El objetivo no es mejorar el modelo base, sino adaptar sus pesos a la organizacion de tiles y a los formatos de punto flotante por bloques (block floating point) que consumen las unidades Tensix mediante la cadena de herramientas tt-metal, tt-nn y tt-forge.

El repositorio ofrece dos variantes de cuantizacion: una build BFP8 (atencion y MLP en bfloat8_b, resto en bf16) de 16,544 GB con un KL medio de 0,00071 frente a BF16, y una build BFP4 (gate y up del MLP y atencion en bfloat4_b, down del MLP en bfloat8_b) de 11,563 GB con un KL medio de 0,02224. Estas metricas se calcularon sobre 16.280 posiciones de texto en ingles y coreano.

Es relevante porque demuestra una ruta practica para llevar un modelo de 14B a hardware NPU alternativo con perdida de calidad medible y documentada, algo poco frecuente en el ecosistema open source. El modelo conserva la licencia MIT del base y se ejecuta con tensix-runner, una herramienta de la propia Xylolabs.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de microsoft/phi-4) |
| Parametros totales | no disponible (el recuento de parametros no esta verificado; el repo ocupa 26,0 GB en total) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | BFP8 (bfloat8_b en atencion y MLP, bf16 en el resto); BFP4 (bfloat4_b en atencion y gate/up del MLP, bfloat8_b en down del MLP, bf16 en el resto) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors con pesos empaquetados en tiles Tensix (bfp8-packed/, bfp4-packed/); opcion de desempaquetado a rejilla BF16 safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de microsoft/phi-4, un transformer decoder-only con atencion y capas MLP densas. No se ha realizado entrenamiento adicional: el proceso aplicado por Xylolabs es una cuantizacion post-entrenamiento con empaquetado en tiles Tensix, orientada a los formatos block floating point (bfloat8_b y bfloat4_b) que ejecutan las unidades Tensix de los chips Wormhole y Blackhole.

El repositorio documenta la fidelidad numerica de cada variante mediante la divergencia KL frente a los pesos BF16 originales, evaluada sobre 16.280 posiciones de ingles y coreano (WikiText-2 test y Wikipedia en coreano, en texto plano y con plantilla de chat). Ademas, en Blackhole se verifico que 32 tokens generados con decodificacion greedy coinciden con transformers sobre los mismos pesos dentro de un paso de bfloat16, y que las capas 0, 20 y 39 coinciden con PCC >= 0,99999.

## Capacidades

- Generacion de texto en ingles, heredada de phi-4.
- Razonamiento y matematicas: capacidades del modelo base phi-4, no reevaluadas en esta ficha.
- Generacion de codigo: capacidades del modelo base, no reevaluadas en esta ficha.
- Ejecucion en NPU Tenstorrent Wormhole y Blackhole mediante tensix-runner (version e4361257 o posterior).
- Decodificacion trazada (traced decode) en Blackhole; la decodificacion con MTP no esta habilitada en las mediciones publicadas.
- Desempaquetado a BF16 safetensors para su uso con transformers o tt-transformers mediante tensix-bfp-gptq.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Inferencia en NPU Tenstorrent Blackhole: el modelo esta empaquetado en tiles Tensix y se ejecuta directamente con tensix-runner sobre TT-QuietBox 2, con 2.534 tok/s de prefill (pp512) y 18,9 tok/s de decode (tg128) en un chip p300c a batch 1.
- Despliegue en entornos con restricciones de memoria: la build BFP4 ocupa 11,563 GB frente a los 16,544 GB de la BFP8, lo que permite cargar el modelo en configuraciones de NPU con menos memoria a cambio de un KL medio de 0,02224.
- Evaluacion de cuantizacion en hardware alternativo: util para investigadores que quieran medir el impacto de block floating point (bfloat8_b y bfloat4_b) frente a BF16 en un modelo de referencia con metricas KL publicadas.
- Integracion en pipelines de transformers: tras desempaquetar con tensix_bfp.packed unpack, los pesos se pueden cargar como safetensors BF16 en transformers o tt-transformers para pruebas de paridad numerica.
- Generacion de texto en ingles en aplicaciones internas: al conservar la licencia MIT del base, es apto para prototipos y productos comerciales sin restricciones de licencia adicionales.
- Referencia para desarrolladores de kernels Tensix: el repositorio documenta la correspondencia capa a capa (PCC >= 0,99999 en capas 0, 20 y 39) y sirve como caso de prueba para validar implementaciones de atencion y MLP en tt-nn.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, un chip p300c, batch 1, decodificacion trazada, relojes de fabrica, media de 3 ejecuciones con tensix-runner 5fd3503 sobre TT-NN 0.83.0, KMD 2.12.0, firmware 19.15.0):

| Metrica | BFP8 packed |
|---|---|
| Prefill pp512 (tok/s) | 2.534 |
| Primer token con prompt de 512 tokens (ms) | 202,1 |
| Decode tg128 (tok/s) | 18,9 |
| Decode a profundidad 4096 (tok/s) | 17,7 |
| Potencia en decode (W) | 74,9 |

Fidelidad frente a BF16:

| Variante | Tamano (GB) | KL medio a BF16 |
|---|---:|---:|
| BFP4 packed | 11,563 | 0,02224 |
| BFP8 packed | 16,544 | 0,00071 |

No se han publicado resultados de benchmarks de calidad tipo MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Wormhole y Blackhole; las mediciones publicadas corresponden a un chip Blackhole de una placa p300c (TT-QuietBox 2).
- Memoria: el repo completo ocupa 26,0 GB; cada variante empaquetada ocupa 16,544 GB (BFP8) y 11,563 GB (BFP4). No se dispone de estimacion de VRAM para GPU convencional.
- GPU consumer: no disponible; el formato de pesos esta empaquetado en tiles Tensix y no es directamente ejecutable en GPU sin desempaquetar a BF16.
- Despliegue: tensix-runner (e4361257 o posterior) sobre TT-NN 0.83.0; tambien es posible desempaquetar a BF16 safetensors para transformers o tt-transformers.
- Latencia y throughput en Blackhole: 202,1 ms hasta el primer token con prompt de 512 tokens, 2.534 tok/s de prefill, 18,9 tok/s de decode a batch 1 y 74,9 W de consumo en decode.
- No se proporcionan datos de latencia o throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/phi-4-Tensix-BFP8 | no disponible (base phi-4) | no disponible | Tensix tiles BFP8/BFP4 para NPU Tenstorrent | MIT | Hugging Face, 108 descargas |
| microsoft/phi-4 | no disponible en esta ficha | no disponible en esta ficha | safetensors BF16 para GPU/CPU | MIT | Hugging Face |
| Otras cuantizaciones de phi-4 (GPTQ, AWQ, GGUF) | no disponible | no disponible | GPU/CPU | MIT (heredada) | no disponible en la informacion proporcionada |

La comparativa se limita al modelo base y a cuantizaciones genericas, ya que no se han proporcionado datos de alternativas especificas para NPU Tenstorrent.

## Limitaciones y advertencias

- Solo soporta ingles segun la model card, aunque las metricas KL se calcularon tambien sobre texto en coreano.
- La build BFP4 introduce una divergencia notablemente mayor frente a BF16 (KL medio 0,02224) que la BFP8 (0,00071); para tareas sensibles a la precision conviene usar la BFP8.
- Los pesos estan empaquetados en tiles Tensix y no se pueden cargar directamente en transformers sin ejecutar el desempaquetado a BF16.
- Requiere tensix-runner e4361257 o posterior y TT-NN 0.83.0; versiones anteriores pueden no ser compatibles.
- El rendimiento publicado corresponde a un unico chip Blackhole a batch 1 con decodificacion trazada y sin MTP; no hay datos de escalado multi-chip ni de batch mayor.
- Riesgo de alucinacion y sesgos: heredados de microsoft/phi-4; no se documentan evaluaciones de seguridad ni de sesgo en esta ficha.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- La licencia MIT se hereda del modelo base; los cambios respecto al original se listan en el fichero NOTICE del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/phi-4-Tensix-BFP8
- Modelo base: https://huggingface.co/microsoft/phi-4
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Revision de tensix-runner usada en las mediciones: https://github.com/XylolabsInc/tensix-runner/tree/5fd350392f5354d3226a7308a6cccb6106af653b
- Benchmarks del repositorio: https://huggingface.co/Xylolabs/phi-4-Tensix-BFP8/blob/main/BENCHMARKS.md
