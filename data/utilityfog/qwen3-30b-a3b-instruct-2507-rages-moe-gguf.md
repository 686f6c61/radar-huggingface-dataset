# utilityfog/Qwen3-30B-A3B-Instruct-2507-RAGES-MoE-GGUF

## Resumen

RAGES-MoE-Q es una cuantizacion GGUF de precision mixta y consciente del rol de los tensores, construida sobre el modelo denso-disperso Qwen3-30B-A3B-Instruct-2507 (30.532 millones de parametros totales, 3.000 millones activos por token, 128 expertos con top-8 enrutado). La desarrolla Wonjae Oh bajo el perfil utilityfog, y su objetivo es concreto: hacer que un modelo MoE de 30.500 millones de parametros quepa y funcione en un sistema Apple Silicon de 24 GB de memoria unificada, despues de que un build convencional Q4_K_S provocara un fallo de memoria en Metal.

El artefacto pesa 11.628.028.352 bytes (10,83 GiB) y alcanza 3,05 bits por peso (BPW) frente a los 16,01 BPW del GGUF F16 de origen, lo que supone una reduccion del 80,97 % y una compresion de 5,25x. La innovacion no esta en el algoritmo de cuantizacion sino en la asignacion: protege los tensores que deciden rutas o escriben en el estado compartido (embeddings, router, proyecciones down de expertos, normas) y comprime con agresividad los bancos internos de propuestas de los expertos, que concentran el 90,30 % de los bytes de tensores.

Es relevante ahora porque demuestra que la cuantizacion uniforme desperdicia presupuesto de bits en modelos dispersos, y porque ofrece una via practica para desplegar un MoE de 30B en hardware de consumo sin reentrenamiento ni kernels personalizados, usando unicamente las utilidades existentes de llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso (Qwen3), 48 bloques, 128 expertos, top-8 |
| Parametros totales | 30.532.122.624 |
| Parametros activos | Aproximadamente 3.000 millones por token (top-8 de 128 expertos) |
| Longitud de contexto | 8.192 tokens en la validacion reportada (contexto nativo del modelo base no disponible en la informacion) |
| Tipos de cuantizacion | Mezcla por rol: q6_K, q5_K, q4_K, q3_K, q2_K, F32 |
| Idiomas soportados | Ingles (en), coreano (ko) |
| Licencia | apache-2.0-and-rages-moe-split-terms (otra, con terminos propios) |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano del artefacto | 11.628.028.352 bytes (10,83 GiB), 3,05 BPW |
| Reduccion frente a F16 | 80,97 % (5,25x) |
| Tensores / bloques | 579 tensores, 48 bloques transformer |
| SHA-256 | 77eb04c577a17c9299a0abce91d6ebc4e3e0f2c7eb9074d01f7a6c8b55df3c05 |
| Commit del cuantizador | llama.cpp@92366df30d4e |

## Arquitectura y entrenamiento

El modelo base es Qwen3-30B-A3B-Instruct-2507, un transformer con capas de mezcla de expertos dispersa. Cada bloque MoE calcula un enrutado \(z = W_r h\), selecciona los top-k expertos (k=8 de 128) y combina sus salidas ponderadas por softmax. La salida de cada experto sigue \(E_i(h) = W_{d,i}[\mathrm{SiLU}(W_{g,i} h) \odot (W_{u,i} h)]\), y el estado se actualiza como \(h' = h + \mathrm{Attention}(h) + \sum_{i \in S} g_i E_i(h)\).

RAGES-MoE no modifica la arquitectura ni reentrena: reasigna precision por rol funcional. Los embeddings de token y la cabeza de salida van en q6_K; las proyecciones query/key de atencion en q4_K; value/output en q5_K; el router `ffn_gate_inp` y las normas RMS en F32; la proyeccion down de expertos `ffn_down_exps` en q3_K; y los bancos de propuestas `ffn_gate_exps` y `ffn_up_exps` en q2_K. El razonamiento es que los expertos gate+up ocupan 6.341.787.648 bytes (54,57 %) y down 4.152.360.960 bytes (35,73 %), de modo que comprimir ahi libera el presupuesto para proteger los limites de alta palanca.

La salvaguarda teorica es parcial: mantener el router en F32 elimina el error directo de cuantizacion de sus pesos, pero las capas cuantizadas anteriores pueden perturbar el estado \(h\) y alterar la seleccion de expertos si el margen top-k \(\gamma = z_{(k)} - z_{(k+1)}\) no supera la perturbacion. El autor lo describe explicitamente como proteccion del peso del router, no como identidad de ruta garantizada. No se dispone de informacion sobre el dataset de entrenamiento del modelo base ni sobre fases de RLHF/DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del modelo base Instruct-2507.
- Razonamiento y resolucion de problemas en lenguaje natural.
- Generacion de codigo y matematicas (capacidades del modelo base Qwen3, no verificadas de forma independiente en esta cuantizacion).
- Soporte de tool calling y function calling, propio del modelo base Instruct.
- Capacidad de agentes y razonamiento multi-paso, sujeta a la ventana de contexto efectiva configurada.
- Multilinguee limitado a ingles y coreano segun los metadatos declarados.
- Modo thinking del modelo base Qwen3 (etiquetas think), presumiblemente conservado aunque no validado en esta cuantizacion.
- Inferencia en llama.cpp con soporte de Apple Silicon/Metal, CPU y otras plataformas de llama.cpp.

## Casos de uso

- Despliegue local en Apple Silicon de 24 GB: el artefacto de 10,83 GiB permite cargar un MoE de 30B en un M4 Mac mini con 24 GB de memoria unificada y contexto de 8.192 tokens, escenario que el Q4_K_S convencional no lograba por fallo de memoria en Metal.
- Asistente conversacional de escritorio: con 3.000 millones de parametros activos por token, el coste de computo por token es bajo para su tamano, lo que lo hace apto para chat interactivo local con latencia aceptable.
- Prototipado de agentes con tool calling: el modelo base soporta function calling, y la cuantizacion mantiene la cabeza de salida en q6_K y el router en F32, preservando las decisiones de formato y enrutado que mas afectan a la fiabilidad de las llamadas a herramientas.
- Generacion de codigo en entornos con GPU limitada: util para autocompletado o generacion de scripts en maquinas sin aceleradores de datacenter, aceptando la perdida de calidad inherente a 3,05 BPW.
- Evaluacion comparativa de tecnicas de cuantizacion: sirve como referencia reproducible (SHA-256 y commit del cuantizador publicados) para investigar el impacto de la precision mixta por rol en modelos MoE.
- Procesamiento de documentos en ingles y coreano: util para resumen o extraccion en flujos bilingues acotados a esos dos idiomas.
- Servicio ligero con llama-server: el artefacto se carga en llama-server y expone endpoints compatibles, lo que facilita integrarlo en pipelines internos de bajo coste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La unica medicion reportada es un smoke test de latencia en un M4 Mac mini de 24 GB:

| Metrica | Valor |
|---|---|
| Prompt procesado | 27 tokens |
| Velocidad de prompt | 83,27 tokens/s |
| Tokens generados | 8 |
| Velocidad de generacion | 49,10 tokens/s |
| Contexto en tiempo de ejecucion | 8.192 tokens |
| Estado de salud | {"status":"ok"} |

El propio autor advierte que se trata de un tiempo de smoke test, no de un benchmark de throughput.

## Requisitos de hardware

- VRAM/memoria estimada: unos 10,83 GiB de pesos mas overhead de contexto KV; cabe en sistemas con 16-24 GB de memoria unificada o VRAM.
- Validado en Apple Silicon: M4 Mac mini con 24 GB, usando Metal y llama-server con contexto de 8.192 tokens.
- GPU de consumo: cabe en RTX 4090 (24 GB), RTX 3090 (24 GB) y previsiblemente en GPUs de 16 GB con contexto reducido; no confirmado en la informacion.
- GPU de datacenter: A100, H100 y similares sobradas de capacidad, aunque el interes del artefacto es el extremo opuesto del espectro.
- Despliegue: llama.cpp (llama-server, llama-cli) y cualquier frontend compatible con GGUF; Ollama y vLLM no estan confirmados para este artefacto en la informacion disponible.
- Throughput observado: 83,27 tokens/s de prompt y 49,10 tokens/s de generacion en M4 Mac mini (smoke test, no benchmark).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RAGES-MoE-Q (este) | 30,5B totales / ~3B activos | 8.192 (validado) | 3,05 BPW, 10,83 GiB | apache-2.0-and-rages-moe-split-terms | GGUF en HF |
| Qwen3-30B-A3B-Instruct-2507 (base) | 30,5B totales / ~3B activos | no disponible | F16 (56,90 GiB) y otras | Apache 2.0 (modelo base) | safetensors y GGUF en HF |
| Build Q4_K_S convencional del base | 30,5B totales / ~3B activos | no disponible | ~4 BPW | Apache 2.0 | GGUF en HF |

La comparativa se limita al linaje Qwen3 porque la informacion proporcionada no incluye datos de rendimiento frente a otros modelos. La diferencia clave frente al Q4_K_S es que este ultimo no cupo en 24 GB de Apple Silicon, mientras que RAGES-MoE-Q si, a costa de bajar a 3,05 BPW y de una asignacion no uniforme de precision.

## Limitaciones y advertencias

- La proteccion del router es solo a nivel de pesos: capas cuantizadas anteriores pueden perturbar el estado y alterar la seleccion de expertos; no hay garantia de identidad de ruta.
- La hipotesis de que los interiores de los expertos son menos sensibles no esta demostrada empiricamente en la informacion disponible; el autor la presenta como hipotesis de diseno.
- No hay benchmarks de calidad publicados: se desconoce la degradacion real en MMLU, codigo o matematicas frente al modelo base o a otras cuantizaciones.
- Idiomas declarados solo ingles y coreano; el rendimiento en castellano no esta validado y probablemente sea inferior.
- Licencia no estandar (apache-2.0-and-rages-moe-split-terms): requiere revisar LICENSE.md antes de uso comercial, ya que impone terminos propios adicionales.
- El contexto validado es de 8.192 tokens; no se confirma el contexto nativo del modelo base ni el comportamiento con ventanas mayores.
- Riesgo de alucinacion propio de un modelo de 30B cuantizado a 3,05 BPW, potencialmente mayor que en precisiones superiores.
- El artefacto tiene 0 descargas y 0 likes en el momento de la ficha: no hay validacion independiente de la comunidad.
- El unico rendimiento medido es un smoke test de 8 tokens generados, insuficiente para estimar throughput sostenido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/utilityfog/Qwen3-30B-A3B-Instruct-2507-RAGES-MoE-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B-Instruct-2507
- Articulo complementario (Medium): https://medium.com/@wonjae_82162/rages-moe-not-every-bit-in-a-sparse-expert-model-deserves-equal-protection-e1ddfa84aaf5
- Commit del cuantizador en llama.cpp: https://github.com/ggml-org/llama.cpp/commit/92366df30d4eaa4b85139b5fd694360237731b19
- Licencia del artefacto: https://huggingface.co/utilityfog/Qwen3-30B-A3B-Instruct-2507-RAGES-MoE-GGUF/blob/main/LICENSE.md
