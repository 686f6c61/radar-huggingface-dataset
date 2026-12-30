# Tsotchke-Corporation/Selenite-Qwen3.8-27B-Clear

## Resumen
Selenite-Qwen3.8-27B-Clear es un paquete de compresion sin perdidas (bit-exact) del modelo Qwen/Qwen3.8-27B, desarrollado por Tsotchke Corporation mediante su codificador GeoRefine BCTX v2. No es un modelo reentrenado ni cuantizado: restaura los 18 shards safetensors y 13 activos del checkpoint original bit a bit, reduciendo el almacenamiento de 55,586 GB a 36,314 GB (factor 1,530696x) sin cuantizacion, poda ni ablacion.

El modelo base tiene 27.781.427.952 parametros y es multimodal (image-text-to-text), con capacidades declaradas de razonamiento, generacion de codigo y uso agéntico. Es relevante porque demuestra una via de compresion lossless de checkpoints BF16 apta para entornos con restricciones de almacenamiento y ancho de banda, manteniendo compatibilidad total con el ecosistema (vLLM, SGLang, Transformers, MLX, llama.cpp) tras restaurar a safetensors BF16 estandar.

La ficha corresponde a un artefacto de infraestructura mas que a un modelo nuevo: la calidad de inferencia depende integramente del modelo base Qwen3.8-27B, mientras que el valor anadido esta en el formato de compresion y en el runtime asociado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (transformers, familia qwen3_5/qwen3.8; multimodal image-text-to-text) |
| Parametros totales | 27.781.427.952 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; el paquete es compresion lossless de BF16 (sin cuantizacion, sin poda) |
| Idiomas soportados | en, zh, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | Paquete propietario BCTX v2 / PPCX (frames); restaurable a safetensors BF16 (18 shards) |
| Tamano del paquete | 36,314 GB comprimido (55,586 GB restaurado en BF16) |
| Ratio de compresion | 1,530696x (bit-exact, 0 bit flips) |
| Runtime requerido | georefine-runtime >= 3.9.0 o georefine-context-fast-runtime 0.1.1+cu129 |
| Modelo base | Qwen/Qwen3.8-27B (revision 1d4bf0f2ff6012fd82039f2fa52739d0dd7c60c0) |

## Arquitectura y entrenamiento
El artefacto no introduce entrenamiento nuevo: es una transformacion determinista del checkpoint Qwen/Qwen3.8-27B. La arquitectura subyacente corresponde al modelo base (etiquetado como qwen3_5 / qwen3.8, multimodal image-text-to-text), sobre el que no se detallan en la informacion disponible el numero de capas, atencion, datos de entrenamiento, tokens vistos ni si hubo RLHF o DPO.

La innovacion tecnica reside en el codec GeoRefine Context BCTX v2 con PPCX: comprime los 18 shards safetensors y 13 activos del checkpoint conservando cada bit, de modo que la restauracion produce tensores BF16 identicos al original. El flujo de trabajo es descargar el paquete, verificar el SHA-256 del manifest y ejecutar el restaurador (`predictor_package.py restore`) para generar un checkpoint BF16 estandar utilizable por vLLM, SGLang, Transformers, MLX o llama.cpp. No se soporta `from_pretrained` directo sobre los frames BCTX/PPCX sin restaurar previamente.

## Capacidades
- Generacion de texto conversacional y razonamiento (el modelo base declara soporte de reasoning y thinking mode en Qwen3.8, extremo no verificable con la informacion proporcionada).
- Generacion de codigo y tareas de programacion, compatible con ejecucion en pipelines.
- Entrada multimodal image-text-to-text (vision-lenguaje), segun el pipeline declarado.
- Capacidades de agentes y razonamiento multi-paso, indicadas en las etiquetas (agentic).
- Multilingue: ingles, chino y otros idiomas (etiqueta multilingual).
- Integracion con tool calling / function calling no confirmada explicitamente en la informacion disponible.
- Distribucion compatible con endpoints de inferencia tipo OpenAI tras servir el checkpoint restaurado.

## Casos de uso
- Almacenamiento y distribucion de checkpoints en clusters: reduce el espacio en registro de artefactos de 55,586 GB a 36,314 GB por copia, manteniendo integridad bit-exacta verificable por SHA-256, lo que simplifica la gestion de versiones de modelos de 27B en entornos con cuota de disco.
- Despliegue en servidor con vLLM o SGLang: restaurar a BF16 y servir con `vllm serve --dtype bfloat16` ofrece un endpoint compatible con la API de chat completions sin modificaciones en el codigo de aplicacion.
- Entornos aislados o con ancho de banda limitado: el paquete comprimido reduce el tiempo de transferencia entre nodos y permite verificacion criptografica de cada descarga antes de restaurar.
- Evaluacion comparativa de modelos: al preservar exactamente los pesos del modelo base, cualquier resultado de benchmarks es atribuible a Qwen3.8-27B y no a artefactos de cuantizacion, lo que facilita auditorias reproducibles.
- Portabilidad entre runtimes (vLLM, llama.cpp, MLX): tras una unica restauracion a safetensors BF16 se pueden derivar formatos adicionales (GGUF, etc.) para distintos backends sin perder fidelidad respecto al original.
- Pipelines de CI/CD con modelos grandes: el manifest y su hash permiten controlar cambios de estado en el artefacto y automatizar la restauracion en workers Linux con CUDA (por ejemplo A100 40GB o RTX PRO 6000).

## Benchmarks y rendimiento
Resultados declarados por el autor (no verificados, con N reducidas):

| Benchmark | Tarea | Metrica | Resultado |
|---|---|---|---|
| AI2 ARC-Challenge (test, N=200) | Razonamiento y conocimiento | Accuracy | 97,0 |
| MMLU (test, N=200 estratificado) | Conocimiento general | Accuracy | 82,5 |
| GSM8K (test, N=64, greedy 1024 tokens) | Razonamiento matematico | Exact Match | 96,88 |
| HumanEval (test, N=40, ejecucion real) | Generacion de codigo | pass@1 | 87,5 |

No se han publicado resultados de benchmarks adicionales en la informacion disponible. Al ser una compresion bit-exacta, se espera que el rendimiento coincida con el del checkpoint Qwen3.8-27B original, aunque esa equivalencia no se acompana de datos comparativos en la informacion proporcionada.

## Requisitos de hardware
- VRAM para inferencia: el checkpoint restaurado en BF16 ocupa 55,586 GB, por lo que la inferencia a precision completa exige, como minimo, un dispositivo de 96 GB (por ejemplo RTX PRO 6000 Blackwell) o repartir el modelo entre varias GPU.
- Configuraciones verificadas por el autor: NVIDIA RTX PRO 6000 Blackwell (96 GB, CUDA 12.9, Linux) y NVIDIA A100-SXM4-40GB como worker residente; solo Linux x86-64/CUDA esta cualificado para este artefacto.
- GPU de consumo: no hay confirmacion de soporte en RTX 4090 u otras GPU domesticas; con 27,78B parametros en BF16 no cabe en 24 GB sin cuantizacion adicional no incluida en este paquete.
- Almacenamiento: 36,314 GB para el paquete comprimido y espacio adicional para el checkpoint restaurado (55,586 GB) si se exporta a safetensors densos.
- Opciones de despliegue: runtime georefine (georefine-runtime >= 3.9.0) para servir criticamente los frames; tras restaurar, vLLM, SGLang, Transformers, MLX y llama.cpp son compatibles segun la model card.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Selenite-Qwen3.8-27B-Clear | 27,78B (BF16 bit-exact) | No disponible | ARC 97,0; MMLU 82,5; GSM8K 96,88; HumanEval 87,5 (N reducidas, no verificado) | Apache 2.0 | Hugging Face, runtime propietario para frames |
| Qwen/Qwen3.8-27B | 27,78B | No disponible | No disponible | Apache 2.0 | Hugging Face (checkpoint BF16 denso, 55,586 GB) |
| Alternativas de ~27B en el ecosistema abierto (por ejemplo familias Qwen3 de 32B) | No disponible | No disponible | No disponible | Variable segun familia | Hugging Face; no se dispone de datos comparativos en la informacion proporcionada |

La unica comparacion directa posible es con el checkpoint original: identico contenido a nivel de pesos, con un 34,7 % menos de almacenamiento (36,314 GB frente a 55,586 GB) a cambio de requerir proceso de restauracion y runtime especifico.

## Limitaciones y advertencias
- No soporta `from_pretrained` directo sobre los frames BCTX/PPCX; la restauracion a BF16 es un paso previo obligatorio.
- Compatibilidad limitada a Linux x86-64 con CUDA; Windows y macOS Metal no estan cualificados en esta version.
- Requiere instalar un runtime de terceros (georefine-runtime) para servir el paquete comprimido; la dependencia esta versionada (>= 3.9.0).
- Los benchmarks declarados usan muestras muy pequenas (N=200, N=64, N=40) y estan marcados como no verificados; no son extrapolables a evaluaciones exhaustivas.
- Pese a la licencia Apache 2.0 del modelo, el formato propietario del paquete y el runtime pueden introducir dependencias adicionales que conviene revisar antes de usos comerciales.
- Riesgo de alucinacion, sesgos y limitaciones linguisticas heredadas del modelo base no documentados en la informacion proporcionada.
- Posibles regresiones de reproducibilidad si se sirve directamente con el runtime critico en lugar de restaurar a BF16; conviene validar el comportamiento en produccion.
- El repo ocupa 46,3 GB, superior al paquete de 36,314 GB, por lo que hay que prever espacio para runtime y activos auxiliares.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Tsotchke-Corporation/Selenite-Qwen3.8-27B-Clear
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Sitio del desarrollador (Tsotchke Corporation): https://tsotchke.org
