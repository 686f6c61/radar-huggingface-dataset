# thelogicalgate/ThinkingCap-Qwen4-35B-A3B-WSQ-T1

## Resumen

ThinkingCap-Qwen4-35B-A3B-WSQ-T1 es una cuantizacion del modelo multimodal bottlecapai/ThinkingCap-Qwen4-35B-A3B, publicada por thelogicalgate, orientada a ejecucion local en Apple Silicon mediante MLX-Serve. El modelo base es una variante de Qwen4-35B-A3B con razonamiento acortado ("shorter-thinking") que conserva el codificador de vision BF16 y una cabeza MTP (multi-token prediction) de 8 bits para decodificacion especulativa.

La publicacion aplica el esquema propietario WSQ en su tier T1: los bancos de expertos enrutados del MoE se comprimen a 2,65 bits, mientras que las capas densas (atencion, GDN, expertos compartidos, lm_head y MTP) permanecen en 8 bits con grupo 64, y el codificador de vision, embeddings, routers y normas se mantienen en BF16. El resultado es un tronco efectivo de 3,59 bits por parametro y un repositorio de 29,5 GB, con un consumo de RAM activa estimado de 17,4-18,7 GiB a 64K de contexto, lo que permite ejecutarlo en Macs de 24 GB.

Su relevancia radica en hacer viable un MoE multimodal de la familia Qwen4 en hardware de consumo Apple, a costa de depender de un plugin nativo cerrado (wsq.dylib) y de un runtime concreto (MLX-Serve v26.12.4 o v26.12.2).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE multimodal (qwen4_moe) con atencion densa, GDN, expertos compartidos y cabeza MTP nativa; codificador de vision Qwen3-VL ViT |
| Parametros totales | 35B (segun el nombre del modelo; recuento sin verificar) |
| Parametros activos | 3B (segun el nombre del modelo; recuento sin verificar) |
| Longitud de contexto | 64K (contexto de referencia usado en las mediciones de RAM) |
| Tipos de cuantizacion | WSQ T1: 2,65 bits en bancos MoE enrutados (120 bancos), 8 bits g64 en capas densas/atencion/GDN/expertos compartidos/lm_head/MTP, BF16 en vision, embeddings, routers y normas, 4 bits g32 en tabla n-gram |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria mlx) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura qwen4_moe del modelo base: un transformer de mezcla de expertos con 120 bancos de expertos enrutados, capas de atencion densa, GDN (gated delta network), expertos compartidos y una cabeza MTP nativa para decodificacion especulativa. El codificador de vision es el Qwen3-VL ViT en BF16 completo. La cuantizacion WSQ trata de forma diferenciada las capas sensibles (8 bits g64 en densas, BF16 en vision, embeddings, routers y normas) y comprime unicamente los expertos enrutados a 2,65 bits en el tier T1.

No se dispone de datos sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) en la informacion proporcionada. La model card indica que el modelo base es la variante "shorter-thinking" de Bottlecap AI sobre Qwen4-35B-A3B, e incluye una tabla n-gram de 4 bits (12,8 GB) mapeada en CPU bajo demanda para PLE (probablemente positional/lookup embeddings). La decodificacion especulativa se apoya en la cabeza MTP incluida, cuantizada a 8 bits g64.

## Capacidades

- Generacion de texto y razonamiento en modo "thinking" acortado (variante shorter-thinking del modelo base).
- Generacion de codigo (verificada en smoke tests con generacion de codigo Python).
- Recuperacion en contexto largo (verificada con needle retrieval a 64K).
- Salida JSON estricta (verificada en smoke tests).
- Capacidades multimodales de imagen a texto: OCR de imagenes verificado en smoke tests con el codificador de vision BF16.
- Decodificacion especulativa nativa mediante la cabeza MTP incluida.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (idiomas no declarados).

## Casos de uso

- Asistente de codigo local en Mac: el modelo puede generar codigo Python y otras tareas de programacion en local sobre Apple Silicon, aprovechando la decodificacion especulativa MTP para reducir latencia en un entorno sin GPU dedicada.
- Procesamiento de documentos con OCR: gracias al codificador de vision BF16 y al contexto de 64K, puede extraer texto de imagenes y responder preguntas sobre documentos escaneados en local, evitando enviar datos a la nube.
- Recuperacion de informacion en contexto largo: con 64K de ventana y needle retrieval verificado, es adecuado para resumir o consultar contratos, informes o bases de conocimiento extensas.
- Generacion de JSON estructurado para integraciones: la salida JSON estricta verificada permite usarlo como extractor de campos en pipelines de datos o como backend de funciones que requieren respuestas parseables.
- Razonamiento con presupuesto de tokens reducido: al ser la variante shorter-thinking, encaja en escenarios donde el coste por consulta importa y no se necesita una cadena de razonamiento larga, como clasificacion o respuesta a preguntas factuales.
- Prototipado multimodal en investigacion: investigadores con Macs de 24 GB pueden experimentar con un MoE multimodal de 35B (3B activos) sin infraestructura de servidor, usando los tiers T0/T1/T2 segun el presupuesto de RAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona benchmarks de referencia WSQ de 376 items sobre la arquitectura qwen4_moe en el repositorio github.com/thelogicalgate/wsq-mlx-serve, pero no se incluyen cifras en la informacion proporcionada. El unico dato numerico de calidad es la divergencia KL de la variante calibrada WSQ-Cal (0,118 en 40 capas held-out), que no corresponde a este tier.

## Requisitos de hardware

- VRAM/RAM activa estimada: 17,4-18,7 GiB a 64K de contexto (sin vision); +0,83 GiB si se carga el codificador de vision BF16. La tabla n-gram de 12,8 GB se mapea en CPU bajo demanda (0 VRAM de GPU salvo que se active PLE en GPU).
- Hardware objetivo: Macs con Apple Silicon de 24 GB (punto dulce del tier T1); el tier T0 cabe en Macs de 16 GB con --no-vision.
- GPU dedicadas (A100, H100, RTX 4090): no soportadas; el formato es MLX para Apple Silicon.
- Despliegue: MLX-Serve v26.12.4 o v26.12.2 con el plugin nativo wsq.dylib v1.0.3 (binario precompilado cerrado). Sin el plugin, MLX-Serve no puede decodificar los bancos de expertos WSQ.
- Latencia y throughput: no disponible en la informacion proporcionada (la model card remite a mediciones publicadas en el repositorio wsq-mlx-serve sobre Apple M5 Max de 40 GPU y 128 GB).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThinkingCap-Qwen4-35B-A3B-WSQ-T1 (este) | 35B totales / 3B activos | 64K | WSQ T1 (3,59 bpw efectivo) | Apache-2.0 | Hugging Face, MLX-Serve + plugin wsq.dylib |
| ThinkingCap-Qwen4-35B-A3B-WSQ-T0 | 35B / 3B | 64K | WSQ T0 (3,13 bpw efectivo) | Apache-2.0 | Hugging Face, MLX-Serve + plugin |
| ThinkingCap-Qwen4-35B-A3B-WSQ-T2 | 35B / 3B | 64K | WSQ T2 (4,05 bpw efectivo) | Apache-2.0 | Hugging Face, MLX-Serve + plugin |
| ThinkingCap-Qwen4-35B-A3B-WSQ-Cal-T1 | 35B / 3B | 64K | WSQ calibrada (KL 0,118) | Apache-2.0 | Hugging Face, MLX-Serve + plugin |
| bottlecapai/ThinkingCap-Qwen4-35B-A3B (base) | 35B / 3B | no disponible | BF16 | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Dependencia de un plugin nativo cerrado: wsq.dylib v1.0.3 es un binario precompilado sin codigo fuente que se ejecuta en proceso con mlx-serve y permisos de usuario; la model card recomienda verificar SHA-256, librerias enlazadas y simbolos importados antes de habilitarlo.
- Compatibilidad de versiones estricta: requiere MLX-Serve v26.12.4 o v26.12.2 en macOS arm64; otras versiones no pueden decodificar los bancos de expertos WSQ.
- Exclusivo de Apple Silicon: no hay soporte para GPU NVIDIA ni para vLLM, llama.cpp, Ollama o TGI.
- Cuantizacion agresiva: los expertos enrutados a 2,65 bits pueden degradar la calidad frente al modelo base BF16; la variante WSQ-Cal ofrece pesos calibrados con el mismo plugin y sin penalizacion de velocidad.
- Riesgo de alucinacion: no se han publicado evaluaciones de fiabilidad en la informacion disponible.
- Idiomas soportados no declarados: no se puede garantizar cobertura multilingue.
- Recuento de parametros sin verificar: el tamano de 35B totales / 3B activos proviene del nombre del modelo y no de un recuento verificado.
- La tabla n-gram de 4 bits ocupa 12,8 GB en disco y se mapea en CPU; su activacion en GPU (--ple-gpu) incrementa el consumo de memoria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thelogicalgate/ThinkingCap-Qwen4-35B-A3B-WSQ-T1
- Modelo base: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B
- Variante WSQ-Cal-T1: https://huggingface.co/thelogicalgate/ThinkingCap-Qwen4-35B-A3B-WSQ-Cal-T1
- Variante WSQ-T2: https://huggingface.co/thelogicalgate/ThinkingCap-Qwen4-35B-A3B-WSQ-T2
- Variante WSQ-T0: https://huggingface.co/thelogicalgate/ThinkingCap-Qwen4-35B-A3B-WSQ-T0
- Repositorio del plugin wsq-mlx-serve: https://github.com/thelogicalgate/wsq-mlx-serve
- Release v26.12.4: https://github.com/thelogicalgate/wsq-mlx-serve/releases/tag/v1.0.3-mlx-serve-26.12.4
- Release v26.12.2: https://github.com/thelogicalgate/wsq-mlx-serve/releases/tag/v1.0.3-mlx-serve-26.12.2
- MLX-Serve: https://github.com/ddalcu/mlx-serve
- Informe VirusTotal de wsq.dylib v1.0.0: https://www.virustotal.com/gui/file/78f805b8476de41a19bdf8fe527afc3cdcfb3cc464ce355aa42ffb4362ab1c15
