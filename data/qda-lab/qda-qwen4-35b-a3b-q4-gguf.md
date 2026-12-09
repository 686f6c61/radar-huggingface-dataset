# qda-lab/QDA-Qwen4-35B-A3B-Q4-GGUF

## Resumen

QDA-Qwen4-35B-A3B-Q4-GGUF es una cuantizacion GGUF del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario qda-lab para su uso con llama.cpp. Se trata de una mezcla de cuantizaciones (predominantemente Q4_K y Q5_K, con presencia de IQ4_NL, Q6_K, Q8_0 y BF16 en tensores sensibles) que ocupa 36,2 GB en disco, el mismo tamano que la variante UD-Q4_K_XL de unsloth. El modelo base es un transformer de tipo mezcla de expertos (MoE) con 56.376.690.560 parametros totales, de los cuales estan activos 35B segun la nomenclatura del nombre (A3B indica aproximadamente 3B activos). La licencia es Apache-2.0.

La relevancia de esta publicacion reside en que demuestra que una cuantizacion de 4 bits cuidadosamente disenada puede igualar el rendimiento del modelo en BF16 en benchmarks de razonamiento, matematicas y codigo, con diferencias dentro del ruido entre ejecuciones. El autor reporta resultados en AIME 2025, HMMT Feb 2026, GPQA-Diamond, IFBench, IFEval, MMLU-Pro y LiveCodeBench v6, comparando contra BF16 y contra la cuantizacion de unsloth.

El modelo conserva la cabeza de prediccion multi-token (MTP) del modelo base, lo que permite decodificacion especulativa, y soporta modo de razonamiento (thinking). Requiere una version de llama.cpp con soporte para Qwen4 (master ≥ 74e7f44) y, para entrada de imagenes, el mmproj del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con atencion lineal y MTP, segun el modelo base Qwen4-35B-A3B |
| Parametros totales | 56.376.690.560 |
| Parametros activos | 35B (indicado en el nombre como 35B-A3B; aproximadamente 3B activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mezcla por tensor: 38 % IQ4_NL, 23 % Q4_K, 23 % Q5_K, 13 % Q6_K, 3 % Q8_0, 0,1 % BF16 (normas y routers de expertos en F32) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), fichero unico de 36,2 GB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con atencion lineal (linear-attention projections), modulos QSA (indexer) y PLE (key y value projections), ademas de una cabeza de prediccion multi-token (MTP) de 30 tensores en el bloque `blk.40` con 0,86 B de pesos. La cuantizacion preserva esta cabeza MTP en Q5_K, lo que habilita decodificacion especulativa en llama.cpp. Los routers de expertos se mantienen en F32 y las proyecciones de atencion, atencion lineal, expertos compartidos y mezcladores de hiperconexion en Q8_0, mientras que los expertos enrutados usan Q4_K y Q5_K (con las proyecciones down en Q5_K y Q6_K). El indexer QSA y las proyecciones PLE key/value se mantienen en BF16.

El proceso de cuantizacion combina GPTQ (damping 0.1, orden de activacion estatico, recorte con imatrix) para resolver los codigos de los tensores de expertos enrutados directamente sobre las rejillas de llama.cpp, y busqueda MSE de escalas de bloque para la tabla n-gram de PLE. El resto de tensores se escriben desde el modelo bf16 con el cuantizador propio de llama.cpp. La calibracion publica (`qwen4-calib-v1.1.jsonl`, 3.583 filas) incluye 2.254 trazas de razonamiento generadas por el propio Qwen4-35B-A3B, 992 rollouts multi-turno de agente de terminal sobre tareas disjuntas de Terminal-Bench 4.1 y 337 filas de texto de calibracion por defecto de QDA. Se eliminaron 270 filas contaminantes mediante `contamination-index.json` y se muestrearon 512 muestras de 4.096 tokens con semilla 1. El modelo se construyo sobre 3 GPU H200.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-paso en modo thinking (el razonamiento termina en la etiqueta think).
- Razonamiento matematico avanzado, con resultados reportados en AIME 2025 y HMMT Feb 2026.
- Resolucion de problemas cientificos de nivel experto (GPQA-Diamond).
- Generacion y razonamiento sobre codigo (LiveCodeBench v6).
- Seguimiento de instrucciones (IFEval, IFBench).
- Conocimiento general y razonamiento (MMLU-Pro).
- Decodificacion especulativa mediante la cabeza MTP incluida en el fichero.
- Soporte de imagenes si se usa el mmproj del modelo base (la cuantizacion es solo del modelo de lenguaje).
- Soporte de tool calling y agentes inferido del uso de rollouts de agente de terminal en la calibracion, aunque la model card no lo detalla explicitamente.
- Capacidades multilingues: no disponible.

## Casos de uso

- Razonamiento matematico asistido: el modelo obtiene 95,0 en AIME 2025 y 89,0 en HMMT Feb 2026 en esta cuantizacion, por lo que es adecuado para tutoria, verificacion de demostraciones y resolucion de problemas de competicion en entornos con recursos limitados.
- Generacion de codigo en produccion: con 75,3 en LiveCodeBench v6 y soporte de tool calling, puede integrarse en pipelines de CI/CD para revision de parches, generacion de tests y correccion automatica de errores.
- Agentes de terminal y automatizacion: la calibracion incluye rollouts de agente de terminal, lo que indica que el modelo esta preparado para tareas de ejecucion de comandos y flujos multi-paso sobre sistemas operativos.
- Atencion al cliente tecnica: el modo thinking y el seguimiento de instrucciones (82,2 en IFEval, 53,5 en IFBench) permiten conversaciones multi-turno con razonamiento explicito antes de responder.
- Analisis cientifico y QA experto: con 87,8 en GPQA-Diamond, sirve para responder preguntas de fisica, quimica y biologia de nivel graduado en herramientas internas de investigacion.
- Despliegue en estaciones de trabajo con GPU consumer: al ocupar 36,2 GB en Q4, puede ejecutarse en configuraciones de 2× RTX 4090 (48 GB) o 1× RTX 5090 (32 GB) con offload parcial, lo que facilita prototipado local sin infraestructura de datacenter.
- Inferencia de bajo coste en servidores: la decodificacion especulativa con la cabeza MTP y el formato GGUF permiten servir el modelo en llama.cpp con latencia reducida frente a BF16.

## Benchmarks y rendimiento

Resultados reportados en la model card (pass@1, modo thinking, media sobre semillas 17-32 o las indicadas; mismas condiciones de muestreo para todos los modelos):

| Benchmark | BF16 | QDA (esta cuantizacion) | unsloth UD-Q4_K_XL |
|---|---|---|---|
| AIME 2025 | 96,9 | 95,0 | 96,3 |
| HMMT Feb 2026 | 89,4 | 89,0 | 89,4 |
| GPQA-Diamond | 88,0 | 87,8 | 88,8 |
| IFBench | 51,7 | 53,5 | 54,0 |
| IFEval | 82,6 | 82,2 | 81,9 |
| MMLU-Pro | 84,9 | 84,6 | 84,7 |
| LiveCodeBench v6 | 75,2 | 75,3 | 71,6 |
| Media | 81,2 | 81,1 | 80,9 |

Las diferencias respecto a BF16 estan dentro del ruido entre ejecuciones en todos los benchmarks. La cuantizacion de unsloth queda por debajo de BF16 en LiveCodeBench v6 por mas que el ruido. Configuracion de evaluacion: temperatura 1.0, top-p 0.95, top-k 20, min-p 0, sin penalizacion de presencia ni repeticion; max new tokens entre 32.768 y 131.072 segun benchmark; MTP y decodificacion especulativa desactivados; ambos GGUF desconvolucionados a bf16 con el desconvolucionador de llama.cpp y servidos en vLLM 0.35.0rc1 (solo modelo de lenguaje).

## Requisitos de hardware

- VRAM estimada: 36,2 GB para el fichero Q4 completo; con overhead de contexto y cache KV, se recomienda al menos 40-44 GB para contexto moderado y mas para contextos largos.
- GPU recomendadas: 1× H200 (141 GB) o 1× H100 (80 GB) para maxima comodidad; 2× A100 40 GB o 2× RTX 4090 (48 GB) para despliegue con offload; 1× RTX 5090 (32 GB) requiere offload parcial a RAM.
- Cabe en GPU consumer: si, en configuraciones de 2× RTX 4090 o 1× RTX 5090 con offload parcial; no cabe en una unica GPU de 24 GB sin offload.
- Opciones de despliegue: llama.cpp (recomendado, requiere master ≥ 74e7f44), llama-server con `--jinja`, y vLLM 0.35.0rc1 tras desconvolucionar a bf16. Ollama y TGI no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponibles; la cabeza MTP permite decodificacion especulativa, que reduce la latencia por token frente a la generacion autoregresiva estandar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Media benchmarks | Licencia | Formato |
|---|---|---|---|---|---|
| QDA-Qwen4-35B-A3B-Q4-GGUF | 56,4 B totales (35B-A3B) | no disponible | 81,1 | Apache-2.0 | GGUF 36,2 GB |
| Qwen4-35B-A3B (BF16) | 56,4 B totales (35B-A3B) | no disponible | 81,2 | Apache-2.0 | safetensors |
| unsloth UD-Q4_K_XL (Qwen4-35B-A3B) | 56,4 B totales (35B-A3B) | no disponible | 80,9 | Apache-2.0 | GGUF 36,2 GB |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion es solo del modelo de lenguaje; la entrada de imagenes requiere el mmproj del modelo base, que no esta incluido en este repositorio.
- Requiere una version de llama.cpp con soporte para Qwen4 (master ≥ 74e7f44); versiones anteriores no cargaran el fichero correctamente.
- Los resultados de benchmarks se obtuvieron desconvolucionando a bf16 y sirviendo en vLLM, no directamente en llama.cpp; el rendimiento en produccion con llama.cpp puede diferir.
- Los pesos reconstruidos no son bit-identicos a la compilacion de referencia, aunque la receta y las entradas son publicas.
- Riesgo de alucinacion inherente a los modelos de lenguaje, no cuantificado en la informacion disponible.
- Sesgos conocidos: no disponibles.
- Limitaciones de contexto e idioma: no disponibles; la model card no especifica la ventana de contexto ni los idiomas soportados.
- La licencia Apache-2.0 permite uso comercial, pero el texto de calibracion por defecto de QDA proviene de qda-calibration-pools con licencia CC BY-NC-SA 4.0, lo que puede afectar a la redistribucion de la receta de calibracion (no al modelo resultante).
- El modelo base Qwen4-35B-A3B tiene 56,4 B parametros totales, aunque el nombre comercial indique 35B; verificar los requisitos de VRAM en consecuencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qda-lab/QDA-Qwen4-35B-A3B-Q4-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset de receta y calibracion: https://huggingface.co/datasets/qda-lab/qda-recipe-inputs/tree/main/QDA-Qwen4-35B-A3B-Q4-GGUF
- Repositorio QDA: https://github.com/humanfia/qda
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Paper referenciado (arXiv:2611.23388): no disponible como enlace directo en la informacion proporcionada
