# nota-ai/Amazon-Ergo-Global-Pruned-15

## Resumen

Amazon-Ergo-Global-Pruned-15 es una variante podada del modelo base Amazon-FMR/Ergo, un transformer de tipo mezcla de expertos (MoE) desarrollado por Amazon. La intervencion la firma Nota Inc. (nota-ai), que aplica su tecnica propietaria de poda no uniforme de expertos enrutados: elimina el 15% de los expertos, pasando de 16.128 a 13.712 expertos enrutados, con entre 200 y 256 expertos por capa. El checkpoint resultante conserva el formato MXFP4 y el kernel MegaMoE del original, pero reduce su tamano de 583 GiB a 503 GiB.

El modelo resuelve un problema operativo concreto: el Ergo original necesita 8 GPUs B200 para servir un contexto de 1M tokens con decodificacion especulativa DSpark, mientras que esta version podada lo consigue con solo 4 B200 en tensor-parallel de grado 4. Es relevante ahora porque demuestra que la poda selectiva de expertos permite recortar a la mitad el coste de infraestructura manteniendo una calidad media muy alta (85,64 frente a 88,18 del original en el promedio de nueve benchmarks) y mejorando el throughput por GPU entre un 1,4% y un 8% segun la concurrencia.

El modelo tiene 943.376.332.176 parametros totales (alrededor de 943 mil millones, coherente con un MoE de gran escala), soporta ingles y coreano, y se distribuye bajo la licencia Amazon Ergo Open-Weights License. No es una release oficial de Amazon ni esta respaldada por la compania.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con kernel MegaMoE; capa 0 densa, capas 1, 2, 62 y 63 con 256 expertos, resto entre 200 y 256 expertos por capa |
| Parametros totales | 943.376.332.176 |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | MXFP4 (formato nativo del checkpoint); KV cache en fp8 |
| Idiomas soportados | en, ko |
| Licencia | amazon-ergo-open-weight-license (other) |
| Formato de pesos | safetensors (MXFP4), libreria vllm |

## Arquitectura y entrenamiento

La arquitectura es un transformer de mezcla de expertos (MoE) de gran escala con 943 mil millones de parametros totales. La capa 0 es densa y las capas 1, 2, 62 y 63 conservan los 256 expertos originales; el resto de capas MoE tienen entre 200 y 256 expertos tras la poda. El checkpoint usa el formato MXFP4 y el kernel MegaMoE del modelo original, lo que permite reutilizar el mismo stack de inferencia con las modificaciones necesarias para soportar conteos de expertos por capa distintos.

Sobre el entrenamiento no se proporciona informacion en la model card: no se detalla el numero de tokens, la composicion del dataset ni si hubo fases de RLHF o DPO. La innovacion tecnica destacable es la poda no uniforme de expertos de Nota, que elimina el 15% de los expertos enrutados de forma selectiva en lugar de uniforme. Ademas, el modelo esta pensado para servirse con decodificacion especulativa DSpark (modelo borrador Amazon-FMR/Ergo-dspark, 8 tokens especulativos, muestreo probabilistico y rechazo por bloque), atencion FlashInfer con TRT-LLM attention, prefix caching, scheduling asincrono y expert parallel.

## Capacidades

- Generacion de texto conversacional en ingles y coreano.
- Razonamiento de multiples pasos con modo de pensamiento (el limite de generacion de 65.536 tokens incluye razonamiento).
- Resolucion de problemas de matematicas de competicion (evaluado en AIME 2026).
- Generacion y evaluacion de codigo (evaluado en LiveCodeBench v6).
- Razonamiento cientifico de nivel doctoral (evaluado en GPQA-Diamond).
- Seguimiento de instrucciones (IFEval, IFBench, BenchMAX IFEval-ko).
- Tool calling y function calling: el comando de servicio habilita `--enable-auto-tool-choice`, parser de herramientas `ergo` y nivel estricto de funcion.
- Soporte de agentes y razonamiento multi-paso mediante el parser de razonamiento `ergo`.
- Contexto largo de hasta 1M tokens con prefix caching.
- Capacidades multilingues limitadas a ingles y coreano.

## Casos de uso

- Atencion al cliente automatizada en ingles y coreano: el modelo gestiona conversaciones multi-turno con hasta 1M tokens de contexto, lo que permite mantener historiales largos y documentacion de soporte en la misma ventana sin truncar.
- Generacion de codigo en produccion: soporta tool calling estricto y puede integrarse en pipelines de CI/CD para revision de parches, generacion de tests o explicacion de errores, con la ventaja de que su despliegue requiere la mitad de GPUs que el original.
- Asistentes de investigacion cientifica: su rendimiento en GPQA-Diamond (88,38) lo hace util para responder preguntas tecnicas de nivel avanzado y resumir literatura especializada.
- Analisis de repositorios y documentacion extensa: con 1M de tokens de contexto y prefix caching, encaja en tareas de comprension de bases de codigo completas o expedientes largos.
- Razonamiento matematico asistido: util para tutoria, verificacion de demostraciones y resolucion de problemas de competicion, aunque con una caida notable en AIME 2026 respecto al original.
- Agentes autonomos con herramientas: el soporte de tool calling, parser de razonamiento y decodificacion especulativa permite construir agentes multi-paso con latencia reducida.
- Despliegue en infraestructura limitada: equipos que no pueden costear 8 B200 pueden servir el modelo en 4 B200 (TP4) con contexto de 1M y DSpark, manteniendo throughput por GPU igual o superior.
- Localizacion de producto para el mercado coreano: los benchmarks especificos en coreano (KoBALT, CLIcK, BenchMAX IFEval-ko) respaldan su uso en tareas de comprension y generacion en ese idioma.

## Benchmarks y rendimiento

| Benchmark | Original MXFP4 (B200 x 8) | Esta version (B200 x 4) | Delta |
|---|---|---|---|
| IFEval (ingles) | 94,82 | 93,90 | -0,92 |
| IFBench (ingles) | 68,33 | 73,33 | +5,00 |
| GPQA-Diamond (ingles) | 91,41 | 88,38 | -3,03 |
| AIME 2026 (ingles) | 100,00 | 90,00 | -10,00 |
| LiveCodeBench v6 (ingles) | 84,07 | 78,57 | -5,50 |
| BenchMAX IFEval-ko (coreano) | 95,10 | 93,24 | -1,86 |
| KoBALT (coreano) | 80,00 | 79,00 | -1,00 |
| CLIcK (coreano) | 91,68 | 88,72 | -2,96 |
| Promedio | 88,18 | 85,64 | -2,54 |

Condiciones de evaluacion: longitud maxima de generacion de 65.536 tokens (incluido razonamiento), temperatura 1,0 y top-p 0,99, segun el `generation_config.json` de Ergo.

Throughput de salida por GPU con el mismo numero de peticiones concurrentes por cada 4 GPUs:

| Peticiones concurrentes por 4 GPUs | Original MXFP4, B200 x 8 (tok/s por GPU) | Esta version, B200 x 4 (tok/s por GPU) | Delta |
|---|---|---|---|
| 8 | 193,7 | 196,5 | +1,4% |
| 16 | 260,7 | 274,6 | +5,3% |
| 32 | 344,1 | 371,8 | +8,0% |

Medido con `vllm bench serve`, entrada de 16.384 tokens y salida de 1.024 tokens, con la configuracion de servicio indicada (contexto de 1M, DSpark).

## Requisitos de hardware

- Checkpoint de 503 GiB en MXFP4; el original ocupaba 583 GiB.
- Despliegue de referencia en 4 GPUs B200 con tensor-parallel de grado 4 y expert parallel, en lugar de las 8 B200 que necesita el original.
- No cabe en GPUs de consumo: el tamano del checkpoint y el requisito de memoria hacen inviable su ejecucion en RTX 4090 o similares.
- Servidor recomendado: vLLM con la imagen oficial `vllm/vllm-openai:amazon-fmr-ergo` (vLLM `0.1.dev26190+g7fd7b0f93`) y el parche de Nota para soportar `num_experts_per_layer`.
- Backend MoE: `deep_gemm_mega_moe`. Atencion: FlashInfer con TRT-LLM attention. KV cache en fp8 con omision en capas de ventana deslizante.
- Decodificacion especulativa DSpark con modelo borrador `Amazon-FMR/Ergo-dspark` (8 tokens especulativos) y `--draft-kv-pool`.
- Throughput medido: entre 196,5 y 371,8 tok/s por GPU segun concurrencia (8 a 32 peticiones por 4 GPUs).
- Variables de entorno necesarias: `ERGO_MEGA_MOE_SHARE_SYMM_BUFFER=1`, `VLLM_USE_RUST_FRONTEND=1`, `PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True`, `NCCL_CUMEM_ENABLE=1`.
- No hay soporte de Ergo en una release estable de vLLM; es obligatorio aplicar el parche incluido en el repositorio.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Promedio benchmarks | Licencia | Hardware de referencia |
|---|---|---|---|---|---|
| Amazon-Ergo-Global-Pruned-15 (esta version) | 943.376.332.176 | 1M | 85,64 | amazon-ergo-open-weight-license | 4 x B200 (TP4) |
| Amazon-FMR/Ergo (original MXFP4) | no disponible en la informacion proporcionada | 1M | 88,18 | amazon-ergo-open-weight-license | 8 x B200 (DP2 x TP4) |

No se dispone de datos de otros modelos comparables en la informacion proporcionada; la unica comparacion documentada es contra el modelo base original.

## Limitaciones y advertencias

- La poda del 15% de expertos degrada la calidad: el promedio cae 2,54 puntos, con perdidas especialmente marcadas en AIME 2026 (-10,00) y LiveCodeBench v6 (-5,50). No es adecuado para tareas que exijan el maximo rendimiento matematico o de codigo del original.
- Solo soporta ingles y coreano; no hay capacidades multilingues mas alla de esos dos idiomas.
- Requiere un parche manual sobre una imagen concreta de vLLM; no funciona con releases estables y anade complejidad operativa y riesgo de mantenimiento.
- No es una release oficial de Amazon ni esta respaldada por la compania; es una modificacion de terceros.
- La licencia Amazon Ergo Open-Weights License incluye una politica de uso aceptable (Exhibit A) y restricciones sobre infraccion de derechos de terceros, incluida propiedad intelectual. Es necesario revisarla antes de uso comercial.
- Nota Inc. solicita contacto explicito (contact@nota.ai) para uso comercial de sus componentes comprimidos u optimizados y para acuerdos de soporte tecnico u optimizacion adicional.
- Riesgo de alucinacion inherente a los modelos de lenguaje de gran escala; no se documentan mitigaciones especificas en la model card.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la informacion proporcionada.
- El limite de generacion es de 65.536 tokens incluido el razonamiento, lo que puede ser restrictivo en tareas de razonamiento muy extensas.
- El rendimiento medido depende de la configuracion exacta (DSpark, FlashInfer, KV cache fp8, prefix caching); desviarse de ella puede alterar los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nota-ai/Amazon-Ergo-Global-Pruned-15
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo
- Modelo borrador DSpark: https://huggingface.co/Amazon-FMR/Ergo-dspark
- Licencia: https://huggingface.co/Amazon-FMR/Ergo/blob/main/LICENSE.md
- Contacto de Nota Inc.: contact@nota.ai
