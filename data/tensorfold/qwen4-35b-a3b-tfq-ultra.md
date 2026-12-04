# TensorFold/Qwen4-35B-A3B-TFQ-Ultra

## Resumen

Qwen4-35B-A3B-TFQ-Ultra es un checkpoint cuantizado del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicado por TensorFold mediante su formato propietario TFQ (TensorFold Quantization) en la variante TFP6 zero-LUT. El modelo base es una arquitectura MoE con 40 capas, 256 expertos enrutados mas un experto compartido, torre de vision ViT de 27 capas y cabeza MTP (multi-token prediction) de una capa MoE. La cuantizacion reduce el peso en disco de 105,85 GiB (BF16) a 62,69 GiB, manteniendo solo 24,54 GiB en VRAM de GPU al delegar la tabla PLE de n-gramas hasheada (38,15 GiB) a RAM de host o mmap sobre NVMe.

La relevancia de esta ficha radica en que demuestra un caso practico de despliegue de un MoE multimodal de gran tamano en hardware de consumo: el checkpoint cabe en una unica RTX 5090 de 32 GB con margen de 7,5 a 10 GiB para cache KV. El formato TFP6 decodifica directamente a int8 con cero lookups de tabla y soporta ejecucion con activaciones int8 (Hadamard 128x128) o BF16.

El modelo conserva intactos en BF16/F32 los 1.266 tensores no-MoE (embeddings, lm_head, tabla PLE, Hyper-Connections, atencion, routers, torre de vision y cabeza MTP), mientras que las 30.720 matrices MoE enrutadas se cuantizan a 4,50 bpw de media con un rango de 3,5 a 6,0 bpw.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con GatedDeltaNet + Indexed Attention, 4x Hyper-Connections, torre ViT de 27 capas y cabeza MTP de 1 capa MoE |
| Parametros totales | 24.485.178.003 (segun safetensors); el nombre comercial indica 35B-A3B |
| Parametros activos | 3B (segun el sufijo A3B del nombre del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | TFP6 (zero-LUT, int8 nativo, 4,50 bpw medio enrutado, rango 3,5-6,0 bpw; shared experts a 6,0 bpw); soporta ejecucion A8 (Hadamard int8) y A16 (activaciones BF16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors + shards TFP6 propietarios (`.tffp6`), 40 shards MoE + 13 shards BF16/F32 no-MoE |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 40 capas, 256 expertos enrutados y un experto compartido por capa, complementada con mecanismos de atencion hibridos: GatedDeltaNet combinado con Indexed Attention. Incorpora 4 Hyper-Connections (conexiones residuales mejoradas) y una tabla PLE (Per-Layer Embedding) de n-gramas hasheada de 128 shards que se consulta por gather de token-ID sin matmuls, situada en la capa 1. Dispone ademas de una torre de vision ViT de 27 capas para entrada image-text-to-text y una cabeza MTP de una capa MoE para decodificacion especulativa.

El proceso de cuantizacion de TensorFold aplica un escaneo de sensibilidad Jacobiano SwiGLU de 40 capas exactas sobre 64 x 1024 tokens estratificados, seguido de un plan de tasas MCKP temperado por matriz (minimo 3,5 bpw, maximo 6,0 bpw, potencia 0,75, suelo del 10% en la mediana, L00 y L39 a 5,0 bpw, L01-L38 a 4,475 bpw, expertos compartidos a 6,0 bpw). La calibracion secuencial usa 192 x 1024 tokens (196.608) sobre prosa, codigo, matematicas y chat, con Hessian-LDLQ-H ponderado por w² y Kish-n_eff en la etapa 1 (H_up) y etapa 2 post-cuantizacion (H_down), mas un pulido de coordenadas de dos pasadas ponderado por Hessiano. No se dispone de informacion sobre el entrenamiento original del modelo base (numero de tokens, composicion del dataset, RLHF/DPO).

## Capacidades

- Generacion de texto conversacional multi-turno.
- Generacion y razonamiento sobre codigo (tag `coding` en el modelo).
- Razonamiento matematico (evaluado sobre GSM8K).
- Procesamiento multimodal image-text-to-text mediante torre ViT de 27 capas.
- Decodificacion especulativa mediante cabeza MTP (multi-token prediction).
- Capacidades multilingues: no disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue local de un MoE multimodal en una unica GPU de consumo: el checkpoint ocupa 24,54 GiB de VRAM, por lo que cabe en una RTX 5090 de 32 GB con 7,5-10 GiB libres para cache KV, permitiendo inferencia de un modelo de 35B totales y 3B activos sin infraestructura de datacenter.
- Asistente de codigo en estacion de trabajo: el tag `coding` y la evaluacion sobre instrucciones Python sugieren uso como asistente de programacion local; el bajo numero de parametros activos (3B) reduce el coste por token frente a un denso equivalente.
- Procesamiento de documentos con imagen y texto: la pipeline image-text-to-text y la torre ViT de 27 capas permiten extraer informacion de capturas, diagramas o documentos escaneados en flujos de digitalizacion.
- Prototipado de agentes con decodificacion especulativa: la cabeza MTP de una capa MoE permite acelerar la generacion en pipelines de agentes donde la latencia importa, sin necesidad de un modelo draft separado.
- Analisis de conversaciones largas con cache KV amplia: en GPUs de 48 o 64 GB quedan 23-39 GiB libres para cache KV tras cargar los 24,54 GiB del modelo, lo que habilita contextos extensos en atencion al cliente o analisis de logs.
- Despliegue en Apple Silicon para desarrollo: en Macs de 96 o 128 GB el modelo reside integramente en memoria unificada (62,69 GiB), y en Macs de 36-64 GB funciona con la tabla PLE mapeada desde SSD, util para entornos de desarrollo sin GPU dedicada.
- Servicio de inferencia en servidor con GPU de 48 GB: el margen de VRAM permite servir varias peticiones concurrentes con cache KV compartida o por sesion, manteniendo la tabla PLE en RAM de host.

## Benchmarks y rendimiento

Evaluacion de fidelidad de la cuantizacion frente al BF16 gold, sobre 49.104 tokens held-out disjuntos (48 x 1024) y log-probabilidades FP64 sobre el vocabulario completo de 248.320 tokens:

| Metrica | Valor |
|---|---|
| KL global (gold ‖ candidato) | 0,023324 (A8) |
| Top-1 agreement | 95,59% |
| Top-5 agreement | 99,91% |
| PPL global | 3,2309 |
| Delta PPL vs BF16 | no disponible (tabla truncada en la informacion) |
| Tamano en disco | 62,69 GiB (vs 105,85 GiB BF16, 1,69x menor) |
| Integridad de shards | 40/40 OK, XXH64 verificado |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) para este checkpoint en la informacion disponible; los datos anteriores miden unicamente la fidelidad de la cuantizacion respecto al modelo base.

## Requisitos de hardware

- VRAM para inferencia: 24,54 GiB con multimodal y MTP completos; 22,11 GiB en modo solo texto sin ViT ni MTP.
- GPU de 32 GB: RTX 5090 y tarjetas equivalentes; requiere 64 GB de RAM de host o NVMe para la tabla PLE de 38,15 GiB via mmap.
- GPU de 48 o 64 GB: misma VRAM de 24,54 GiB, con 23-39 GiB libres para cache KV de contexto largo.
- Apple Silicon: 96 o 128 GB de memoria unificada para residencia completa (62,69 GiB); 36-64 GB con PLE mapeada desde SSD.
- Cabe en GPU de consumo: si, en RTX 5090 de 32 GB; no cabe en GPUs de 24 GB por el peso de los tensores neuronales (24,54 GiB).
- Opciones de despliegue: el formato TFP6 es propietario de TensorFold (repositorio github.com/ashhart/TensorFold y github.com/ashhart/TFQ); no se indica soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible. El campo `inference: false` en la model card sugiere que el checkpoint puede requerir herramientas especificas del autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-TFQ-Ultra (este) | 24,49B (safetensors) / 3B activos | no disponible | TFP6 + safetensors, 62,69 GiB | apache-2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen4-35B-A3B (base BF16) | 35B / 3B activos | no disponible | safetensors BF16, 105,85 GiB | apache-2.0 | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros modelos comparables de la misma familia o tamano en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce una divergencia medible respecto al BF16: KL de 0,023324 y Top-1 agreement del 95,59%, lo que implica que aproximadamente 1 de cada 22 predicciones top-1 difiere del modelo original; en tareas sensibles a la precision (matematicas exactas, codigo con APIs estrictas) conviene validar.
- El checkpoint tiene 0 descargas y 1 like en el momento de la ficha, y el campo `inference: false` en la model card indica que no es directamente servible con las herramientas estandar; requiere el stack TFQ del autor.
- El formato TFP6 es propietario y no es compatible con ecosistemas como GGUF o safetensors estandar para el grueso de los pesos MoE; esto limita la portabilidad a vLLM, llama.cpp, Ollama o TGI.
- La tabla PLE de 38,15 GiB debe residir en RAM de host o NVMe; en configuraciones con poca RAM o almacenamiento lento la latencia puede degradarse de forma significativa.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; aplican las limitaciones habituales de los modelos generativos.
- Idiomas soportados: no disponibles; no se puede garantizar calidad en castellano ni en otros idiomas distintos del ingles sin evaluacion propia.
- Longitud de contexto: no disponible, lo que impide planificar el dimensionado de cache KV con precision.
- Licencia apache-2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B y del formato TFQ por separado.
- El repo ocupa 67,3 GB, lo que exige espacio en disco considerable incluso antes de la inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-Ultra
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio TensorFold: https://github.com/ashhart/TensorFold
- Repositorio TFQ: https://github.com/ashhart/TFQ
- Web de Qwen: https://qwenlm.github.io/
- Licencia: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-Ultra/blob/main/LICENSE
