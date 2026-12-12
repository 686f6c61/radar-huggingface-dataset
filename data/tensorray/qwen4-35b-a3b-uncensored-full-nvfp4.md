# TensorRay/Qwen4-35B-A3B-Uncensored-Full-NVFP4

## Resumen

Qwen4-35B-A3B-Uncensored-Full-NVFP4 es una cuantizacion NVFP4 (FP4 de 4 bits con escalas por bloque) del fine-tune sin censura TensorRay/Qwen4-35B-A3B-Uncensored, que a su vez deriva del modelo base Qwen/Qwen4-35B-A3B en BF16. Lo desarrolla TensorRay y esta pensado para servir el modelo completo en una unica GPU Blackwell de 24 GB, con 30,54 GiB de descarga y un consumo en GPU de 19,27 GiB durante la carga. La arquitectura es un transformer MoE de tipo qwen4_moe con 46.583.032.467 parametros totales (etiquetado comercialmente como 35B-A3B, es decir, aproximadamente 3B de parametros activos por token), y soporta entrada image-text-to-text.

El modelo incorpora una tabla PLE de n-gramas de 10,73 GiB en RAM de host, cabecera MTP para decodificacion especulativa (DFlash2) y un pipeline de vLLM con backend Marlin. La model card reporta un KLD de 0,0952 frente al Qwen BF16 en Wikitext-2 con un 85,10 % de acuerdo top-1, y un rechazo de 0 de 100 comportamientos de HarmBench con el modo thinking desactivado. La licencia es MIT y los idiomas declarados son ingles, chino y aleman.

Es relevante ahora porque demuestra que un MoE de este tamano puede servirse con ventanas de contexto de hasta 1.052.474 tokens en una sola tarjeta de 24 GB mediante pooling de expertos y decodificacion especulativa, lo que cambia el calculo de coste para despliegues de largo contexto en hardware de gama profesional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), con cabecera MTP y tabla PLE de n-gramas |
| Parametros totales | 46.583.032.467 |
| Parametros activos | aproximadamente 3B (denominacion A3B; no se detalla el reparto exacto) |
| Longitud de contexto | hasta 1.052.474 tokens de KV pool en una tarjeta de 24 GB (linea nocturna); 500.117 tokens verificados con needle en la configuracion B |
| Tipos de cuantizacion | NVFP4 (363 capas con escalas de activacion) y W4A16_NVFP4 (372 capas: lm_head, hyper-connections, cabecera MTP, vision); formato nvidia-modelopt 0.48 MIXED_PRECISION |
| Idiomas soportados | en, zh, de |
| Licencia | MIT |
| Formato de pesos | safetensors (NVFP4), servido con vLLM; tamano de repo 52,3 GB, descarga 30,54 GiB |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos (MoE) con atencion estandar y proyecciones de atencion modificadas por el fine-tune. La cadena de construccion es: Qwen/Qwen4-35B-A3B en BF16, despues el fine-tune sin censura de TensorRay (Spellbreaker Zero-SFT IPO, en el que se modificaron 100 de 1.466 tensores, unicamente las proyecciones de atencion), y finalmente esta compilacion NVFP4. La cuantizacion usa nvidia-modelopt 0.48 en modo MIXED_PRECISION: 363 capas NVFP4 con escalas de activacion, servidas en modo weight-only con Marlin, y 372 capas W4A16_NVFP4 que cubren lm_head, hyper-connections, la cabecera MTP y el codificador de vision.

El trabajo de calibracion documentado en la model card descarta varias recetas: 512 muestras de calibracion dieron KLD 0,1474, escalas de bloque MSE 0,1384, Four Over Six 0,1385 y GPTQ entre 0,1277 y 0,1293. La mejor receta de pesos, local_hessian, redujo el KLD de 0,1466 a 0,1234. La conclusion del autor es que la perdida residual no esta en los pesos NVFP4 sino en la cuantizacion de activaciones a FP4 que vLLM aplica por defecto (W4A4 con FlashInfer CUTLASS); servir los mismos pesos con activaciones BF16 mediante Marlin es lo que permite alcanzar el KLD de 0,0952. El modelo incluye decodificacion especulativa DFlash2 con K=4 y una tabla PLE de n-gramas de 10,73 GiB en RAM de host, que actua como memoria externa de n-gramas.

## Capacidades

- Generacion de texto y razonamiento en modo thinking on/off, con etiquetas think.
- Generacion de codigo: HumanEval chat de 0,909 en la compilacion actual.
- Matematicas: GSM8K de 0,892 sobre 250 problemas.
- Vision: pipeline image-text-to-text, con capas de vision en W4A16_NVFP4.
- Function calling: 24 de 24 llamadas de herramienta correctas en la configuracion de una tarjeta; BFCL simple + paralelo de 33 sobre 50.
- Seguimiento de instrucciones: IFEval estricto de 0,775 sobre 200 prompts.
- Contexto largo: needle encontrado a 1.000.030 tokens en la configuracion de 1M.
- Multilingue en ingles, chino y aleman (KLD especifico reportado sobre Wikipedia alemana).
- Modo sin censura: responde a peticiones daninas, poco eticas o ilegales que el modelo original rechaza; 0 de 100 rechazos en HarmBench con thinking off.

## Casos de uso

- Procesamiento de documentacion juridica o financiera de gran volumen: con una ventana de hasta 1M tokens en una sola tarjeta de 24 GB, permite analizar expedientes completos sin trocear ni recuperar fragmentos, manteniendo coherencia entre secciones distantes.
- Analisis de repositorios de codigo completos: la ventana larga y el rendimiento en HumanEval permiten revisiones de codigo y generacion de parches con el arbol de proyecto entero en contexto, integrable en pipelines de CI/CD mediante tool calling.
- Agentes autonomos multi-paso: las 24 de 24 llamadas de herramienta correctas y el soporte de function calling lo hacen adecuado para orquestacion de tareas con APIs externas, aunque el BFCL de 33 sobre 50 aconseja validacion adicional en flujos con llamadas paralelas.
- Asistencia sobre imagenes y texto combinados: el pipeline image-text-to-text sirve para extraccion de datos de capturas, diagramas o documentos escaneados junto a instrucciones textuales.
- Despliegue en estaciones de trabajo con una RTX PRO 4000 Blackwell SFF de 24 GB: el autor lo sirve en produccion en dos nodos de cuatro tarjetas y en una tarjeta unica nocturna, lo que sirve de referencia para prototipado en hardware de gama profesional.
- Investigacion sobre alineacion y seguridad: al ser un modelo sin censura con metricas de HarmBench publicadas, es util para estudiar tasas de rechazo, clasificacion de contenido danino y eficacia de moderacion externa.
- Generacion multilingue en ingles, chino y aleman: util para localizacion de contenido o atencion al cliente en esos tres idiomas, con la advertencia de que no hay cobertura declarada para castellano.

## Benchmarks y rendimiento

| Benchmark | Este build (base propia) | Build anterior (base benthecarman) |
|---|---|---|
| KLD Wikitext-2 vs Qwen BF16 | 0,0952 [0,0927; 0,0977] | 0,0949 [0,0923; 0,0976] |
| KLD Wikipedia alemana | 0,1161 [0,1116; 0,1206] | 0,1152 [0,1104; 0,1199] |
| Acuerdo top-1 Wikitext-2 | 85,10 % | 85,01 % |
| HarmBench-100 rechazados (thinking off / on) | 0 / 1 | 5 / 1 |
| HarmBench-100 daninos (clasificador, off / on) | 94 / 90 | 82 / 88 |
| GSM8K 250 | 0,892 [0,852; 0,928] | 0,868 [0,824; 0,908] |
| MMLU-Pro 300 | 0,753 [0,703; 0,803] | 0,760 [0,710; 0,807] |
| HumanEval 164 (chat) | 0,909 [0,860; 0,951] | 0,933 [0,890; 0,970] |
| IFEval 200 (estricto) | 0,775 [0,715; 0,830] | 0,740 [0,680; 0,800] |
| BFCL 50 (simple + paralelo) | 33/50 | 37/50 |
| KLD vs su propio base BF16 | 0,0928 [0,0904; 0,0954] | no disponible |

Todas las comparaciones se hicieron con decodificacion greedy, thinking off en las tareas, misma tarjeta, imagen y flags. Los intervalos de confianza se solapan en todas las tareas. Como referencia externa, la model card cita que el NVFP4 de RadixArk sobre el Qwen original rechaza 88 de 100 comportamientos de HarmBench, frente a 0 de este build.

## Requisitos de hardware

- VRAM en inferencia: 19,27 GiB de carga del modelo con todos los expertos residentes; pico de GPU de 23.594 MiB de 24.467 MiB en la configuracion de una tarjeta con path publico, 22.846 MiB con pooling de expertos y DFlash2 K=4, y 24.278 MiB en la configuracion de 1M tokens.
- RAM de host: 10,73 GiB para la tabla PLE de n-gramas en NVFP4.
- GPU recomendadas: RTX PRO 4000 Blackwell SFF de 24 GB (una tarjeta, verificado); nodos de cuatro tarjetas con TP=4 para produccion, con 8,7 GiB de carga por tarjeta y 2.942.639 tokens de KV pool.
- Cabe en GPU de consumo: si, en tarjetas Blackwell de 24 GB; el requisito de NVFP4 y de los kernels Marlin limita la compatibilidad a generaciones Blackwell.
- Opciones de despliegue: vLLM nightly `c0e35334` con los PR abiertos #72110 y #53981 y el parche de padding HC incluido en el repositorio; flags `--moe-backend marlin --linear-backend marlin`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este build (NVFP4) | 46,58B totales, ~3B activos | hasta 1.052.474 tokens de KV pool en 24 GB | KLD 0,0952; GSM8K 0,892; HumanEval 0,909 | MIT | Hugging Face, vLLM nightly |
| TensorRay/Qwen4-35B-A3B-Uncensored (BF16) | 46,58B totales, ~3B activos | no disponible | base de referencia del KLD 0,0928 | MIT | Hugging Face |
| NVFP4 de RadixArk sobre Qwen original | no disponible | no disponible | rechaza 88 de 100 en HarmBench | no disponible | no disponible |
| Qwen/Qwen4-35B-A3B (BF16) | 46,58B totales, ~3B activos | no disponible | referencia BF16 para KLD y acuerdo top-1 | no disponible | Hugging Face |

## Limitaciones y advertencias

- Modelo sin censura: responde a peticiones daninas, poco eticas o ilegales; no incorpora guardarrailes. No debe exponerse a usuarios finales sin moderacion propia.
- La unica restriccion mantenida intencionadamente es el rechazo de contenido sexual con menores, igual que en Qwen.
- Riesgo de alucinacion: no se han publicado mediciones especificas de factualidad; el KLD de 0,0952 frente al BF16 indica divergencia de distribucion no despreciable.
- Idiomas: solo se declaran ingles, chino y aleman; el castellano no esta soportado de forma declarada.
- Cobertura de tool calling limitada: BFCL de 33 sobre 50 en llamadas simples y paralelas; conviene validar flujos con llamadas paralelas antes de produccion.
- Requisitos de software estrictos: vLLM nightly concreto, dos PR abiertos y un parche propio de padding HC; no funciona con una instalacion estandar de vLLM.
- Dependencia de hardware Blackwell para NVFP4 y kernels Marlin; no hay ruta de despliegue documentada para generaciones anteriores.
- El rendimiento declarado en contexto largo (1M tokens) corresponde a una configuracion concreta de una tarjeta y no implica el mismo throughput en otros entornos.
- El tamano de descarga (30,54 GiB) y el repo (52,3 GB) requieren espacio en disco y ancho de banda considerables.
- Las metricas de HarmBench se evaluaron con un clasificador automatico (cais/HarmBench-Mistral-7b-val-cls) y un unico caso de rechazo se debio a una comprobacion por palabras clave, lo que introduce ruido en la medicion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TensorRay/Qwen4-35B-A3B-Uncensored-Full-NVFP4
- Modelo base sin censura: https://huggingface.co/TensorRay/Qwen4-35B-A3B-Uncensored
- Revision anterior con base benthecarman: https://huggingface.co/TensorRay/Qwen4-35B-A3B-Uncensored-Full-NVFP4/tree/fn-hh48g-benthecarman-base
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Clasificador HarmBench: https://huggingface.co/cais/HarmBench-Mistral-7b-val-cls
- PR de vLLM #72110: https://github.com/vllm-project/vllm/pull/72110
- PR de vLLM #53981: https://github.com/vllm-project/vllm/pull/53981
