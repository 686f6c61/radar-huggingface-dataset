# TensorFold/Qwen4-35B-A3B-TFQ-Micro

## Resumen

Qwen4-35B-A3B-TFQ-Micro es un checkpoint cuantizado del modelo Qwen/Qwen4-35B-A3B, publicado por TensorFold mediante su formato propietario TFQ (TensorFold Quantization) en variante Micro. El modelo base es un transformer MoE multimodal de Qwen con 40 capas, 256 expertos enrutados mas un experto compartido, torre de vision ViT de 27 capas y cabeza MTP (multi-token prediction) de una capa MoE. La cuantizacion reduce el peso en disco de 105,85 GiB (BF16) a 53,30 GiB, con un footprint en VRAM de solo 15,15 GiB en modo multimodal completo.

La innovacion principal es el formato TFP6 zero-LUT: un esquema de cuantizacion nativo a int8 con signo que decodifica mediante ALU pura, sin tablas de consulta externas, y que soporta ejecucion con activaciones int8 (Hadamard 128x128) o BF16. Solo se cuantizan las 30.720 matrices MoE enrutadas (a 2,00 bpw promedio), mientras que las 1.266 tensores no-MoE se mantienen intactos en BF16/F32. La tabla PLE (Per-Layer Embedding) de n-gramas con hash, de 38,15 GiB, reside en RAM de host o en NVMe via mmap y no consume VRAM.

El resultado es un modelo que cabe en una unica GPU de 24 GB (RTX 4090/3090) en modo multimodal completo, o en una GPU de 16 GB en modo solo texto, lo que lo hace relevante para despliegues en hardware de consumo con requisitos de calidad cercanos al modelo original. La licencia Apache-2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (40 capas, 256 expertos enrutados + 1 compartido, GatedDeltaNet + Indexed Attention, 4x Hyper-Connections, torre ViT de 27 capas, cabeza MTP MoE de 1 capa) |
| Parametros totales | 24.485.178.003 (segun safetensors); el modelo base se denomina 35B-A3B |
| Parametros activos | 3B (aproximado, segun nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | TFQ Micro: TFP6 zero-LUT int8 nativo, 2,00 bpw enrutado + 4,5 bpw compartido; soporta ejecucion A8 (Hadamard int8) y A16 (BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | TFQ (TFP6) para shards MoE; safetensors BF16/F32 para tensores no-MoE |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 40 capas, 256 expertos enrutados mas un experto compartido, e incorpora mecanismos GatedDeltaNet e Indexed Attention junto con 4x Hyper-Connections. Incluye una torre de vision ViT de 27 capas para entrada image-text-to-text y una cabeza MTP de una capa MoE. Una peculiaridad estructural es la tabla PLE (Per-Layer Embedding) de n-gramas con hash de 128 shards en la capa 1, que realiza unicamente gather por token-ID sin matmuls.

La cuantizacion TFQ Micro se aplica exclusivamente a las 30.720 matrices MoE enrutadas, partiendo de los pesos BF16 nativos. El proceso usa calibracion secuencial en dos etapas con Hessian-LDLQ-H ponderado por w² por experto, asignacion de tasa MCKP temperada con Jacobiano SwiGLU, y un pulido de coordenadas ponderado por Hessiano en dos pasadas. La asignacion de bits es de 1,5 a 3,5 bpw (media 2,00 bpw), con L00 y L39 protegidas a 2,5 bpw y expertos compartidos a 4,5 bpw. La calibracion usa 196.608 tokens (192 x 1024) sobre prosa, codigo, matematicas y chat. No se especifican en la informacion disponible los datos de entrenamiento originales del modelo base (numero de tokens, composicion del dataset, RLHF/DPO).

## Capacidades

- Generacion de texto y conversacion multi-turno (tag conversational).
- Razonamiento y generacion de codigo (tag coding).
- Capacidades multimodales image-text-to-text mediante torre ViT de 27 capas.
- Cabeza MTP (multi-token prediction) para decodificacion especulativa.
- Ejecucion en Apple Silicon (unified memory) y CUDA.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue local en GPU de consumo: el modelo cabe en una RTX 4090 (24 GB) en modo multimodal completo con 15,15 GiB de VRAM y ~8,8 GiB de margen para KV cache, lo que permite ejecutar un MoE de 35B en hardware de gama alta de consumo sin servidores dedicados.
- Asistente de codigo en estacion de trabajo: con la etiqueta coding y la cabeza MTP para decodificacion especulativa, se puede integrar en editores o CLI locales para autocompletado y generacion de funciones, manteniendo la tabla PLE en NVMe via mmap.
- Procesamiento de documentos con imagenes: la pipeline image-text-to-text y la torre ViT permiten extraer y razonar sobre capturas, diagramas o formularios en flujos de digitalizacion, con el modelo completo residente en una unica GPU de 24 GB.
- Chat conversacional de contexto largo: el margen de KV cache (~11,3 GiB en modo solo texto) permite sesiones multi-turno prolongadas en una RTX 4090, adecuado para atencion al cliente o asistentes personales autoalojados.
- Despliegue en Mac de 64/96 GB: la variante residente al 100% en memoria unificada (53,30 GiB) permite ejecutar el modelo completo, incluida la PLE en BF16, en Apple Silicon sin GPU dedicada, util para desarrollo y pruebas offline.
- Prototipado e investigacion de cuantizacion: al mantener los 1.266 tensores no-MoE en BF16/F32 y publicar metricas de KL held-out y acuerdo top-1, sirve como referencia para estudiar el impacto de la cuantizacion agresiva en MoE.
- Inferencia solo texto en GPU de 16 GB: con ViT y MTP offloaded, el modelo ocupa 12,72 GiB y deja ~3,3 GiB de KV, habilitando asistentes de texto en RTX 4080/5080/4060 Ti 16GB.

## Benchmarks y rendimiento

La model card reporta metricas de fidelidad de la cuantizacion frente al modelo BF16, evaluadas sobre 49.104 tokens held-out disjuntos (48 x 1024) en cuatro dominios (WikiText-103, codigo Python, GSM8K y UltraChat-200k), con KL exacta en FP64 sobre el vocabulario completo de 248.320 tokens.

| Metrica | Valor |
|---|---|
| KL held-out (A8) | 0,117569 |
| Acuerdo top-1 global | 90,40% |
| Acuerdo top-1 en codigo | 95,91% |
| Integridad de shards | 40/40 verificados XXH64 |
| Reduccion de tamano | 1,99x (105,85 GiB a 53,30 GiB) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) del modelo en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: 15,15 GiB en modo multimodal + MTP completo; 12,72 GiB en modo solo texto (sin ViT/MTP).
- GPU recomendadas: RTX 4090 o RTX 3090 (24 GB) para modo completo; RTX 5080, 4080 o 4060 Ti 16GB para solo texto.
- Cabe en GPU de consumo: si, en 24 GB completo y en 16 GB solo texto.
- RAM de host / almacenamiento: 38,15 GiB de tabla PLE en RAM o NVMe via mmap (0 GiB de VRAM); se recomienda 64 GB de RAM de host o SSD NVMe rapido.
- Apple Silicon: 64 GB o 96 GB de memoria unificada para residencia total (53,30 GiB); 24-36 GB con PLE en mmap.
- Opciones de despliegue: el formato TFQ requiere el runtime TensorFold/TFQ (repositorios en GitHub); no se menciona compatibilidad con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | VRAM (cuantizado) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-TFQ-Micro | 24,49B totales / ~3B activos | no disponible | 15,15 GiB (multimodal) | Apache-2.0 | Hugging Face (TensorFold) |
| Qwen4-35B-A3B-TFQ-Ultra | no disponible | no disponible | 24,54 GiB | Apache-2.0 | Hugging Face (TensorFold) |
| Qwen4-35B-A3B-TFQ-Pro | no disponible | no disponible | 22,66 GiB | Apache-2.0 | Hugging Face (TensorFold) |
| Qwen/Qwen4-35B-A3B (BF16) | 35B nominales | no disponible | 105,85 GiB en disco | Apache-2.0 | Hugging Face (Qwen) |

Las variantes TFQ Ultra y Pro del mismo autor ofrecen mayor VRAM a cambio de presumiblemente mayor fidelidad; la informacion disponible no detalla sus metricas de KL ni sus tasas de bits. No se dispone de datos de benchmarks para comparar calidad frente a alternativas de otros autores.

## Limitaciones y advertencias

- La cuantizacion introduce degradacion medible: KL held-out de 0,117569 y acuerdo top-1 del 90,40% (9,6% de discrepancias frente al BF16), con mayor fidelidad en codigo (95,91%) que en otros dominios.
- El formato TFQ es propietario y requiere el runtime TensorFold/TFQ; no hay evidencia de soporte en ecosistemas estandar como vLLM, llama.cpp u Ollama, lo que limita la portabilidad.
- El despliegue depende de la tabla PLE de 38,15 GiB en RAM o NVMe; un almacenamiento lento o RAM insuficiente degrada la latencia de forma notable.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al heredar del modelo base Qwen, pueden persistir los sesgos de este.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; la cuantizacion agresiva a 2,00 bpw puede incrementarlo en dominios fuera de la calibracion.
- Idiomas soportados no declarados; el rendimiento fuera de los idiomas del modelo base no esta verificado.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar los terminos del modelo base Qwen y del runtime TFQ.
- El repositorio registra 0 descargas y 1 like en el momento de la consulta; es un checkpoint reciente (diciembre de 2026) sin validacion comunitaria extensa.
- La ficha del modelo base no aporta datos de contexto maximo, datos de entrenamiento ni benchmarks de calidad, lo que impide evaluar el techo real del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-Micro
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante TFQ Ultra: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-Ultra
- Variante TFQ Pro: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-Pro
- Repositorio TensorFold: https://github.com/ashhart/TensorFold
- Repositorio TFQ: https://github.com/ashhart/TFQ
- Sitio de Qwen: https://qwenlm.github.io/
- Licencia: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-Micro/blob/main/LICENSE
