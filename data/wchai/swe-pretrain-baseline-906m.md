# wchai/swe-pretrain-baseline-906m

## Resumen

`wchai/swe-pretrain-baseline-906m` es el checkpoint de 906 millones de parametros no de embedding (1.431,4 millones totales) de la escalera de modelos *baseline* del proyecto SWE-PreTrain, desarrollado por el autor independiente `wchai`. Se trata de un modelo denso de tipo Transformer causal con arquitectura inspirada en Qwen3, entrenado desde cero sobre una mezcla de datos orientada a ingenieria del software y agentes de programacion (SWE-PreTrain training mix). Su proposito es servir como linea base reproducible para estudiar el preentrenamiento de agentes de codigo a distintas escalas.

El modelo emplea 16 capas con hidden de 2048, MLP intermedio de 7168, 16 cabezas de atencion y 8 cabezas KV con dimension de cabeza 128, ventana de contexto de 32.768 tokens y un vocabulario BPE de 128.256 tokens basado en el tokenizador de Llama 3. Todos los pesos se inicializaron desde cero y se entrenaron durante una epoca completa de la mezcla SWE-PreTrain (61.655 pasos, unos 64.650 millones de tokens).

Es relevante ahora porque publica de forma abierta una escalera de cuatro tamanos (22,8M, 102,7M, 339,8M y 906,1M) con metricas de evaluacion consistentes (AgenticBPB sobre argumentos JSON de llamadas a herramientas y SWE-bench Verified), lo que permite analizar el escalado de capacidades agenticas de codigo en modelos pequenos y de licencia permisiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso estilo Qwen3 (bloques con 4 RMSNorm, QK-RMSNorm por cabeza, RoPE con theta 500.000, MLP SwiGLU, LM head no atado) |
| Parametros totales | 1.431.443.456 (1.431,4M) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Parametros no de embedding | 906.106.880 (906,1M) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT para pesos y codigo; tokenizador bajo Meta Llama 3 Community License (licencia compuesta `mit-and-llama3-tokenizer`) |
| Formato de pesos | PyTorch `state_dict` en `float32` (`model.pt`, cargable con `torch.load(..., weights_only=True)`); version alternativa en `safetensors` en el repo `wchai/swe-pretrain-baseline-906m-hf` |
| Capas / hidden / MLP intermedio | 16 / 2048 / 7168 |
| Cabezas de atencion / KV / dim de cabeza | 16 / 8 / 128 |
| Vocabulario | 128.256 (BPE Llama 3) |
| Entrenamiento | Una epoca de la mezcla SWE-PreTrain: 61.655 pasos, 64.649.953.280 tokens |

## Arquitectura y entrenamiento

El modelo es un Transformer causal denso con una variante de la arquitectura Qwen3 que incorpora cuatro RMSNorm por bloque (pre y post atencion, pre y post MLP), normalizacion QK-RMSNorm por cabeza, embeddings rotatorios RoPE con theta de 500.000, activaciones SwiGLU en el MLP y una cabeza LM no atada a los embeddings de entrada. La separacion entre los 906,1M de parametros no de embedding y los 1.431,4M totales proviene de los 262,7M del embedding de entrada y los 262,7M de la cabeza de salida, ambos independientes.

El entrenamiento se realizo integramente desde cero (sin inicializacion desde otro modelo) sobre una epoca de la mezcla SWE-PreTrain, que segun los tags y la model card esta orientada a codigo, ingenieria del software y sesiones de agentes de programacion, con aislamiento de documentos mediante el token `<eos>`. La model card no detalla la composicion exacta del dataset ni si se aplicaron fases de RLHF o DPO; el formato de las sesiones de evaluacion (mensajes de sistema, usuario, bloques de razonamiento delimitados por etiquetas think, llamadas a herramientas y respuestas de herramientas) sugiere que los datos de entrenamiento siguen ese mismo esquema de conversacion agentica. No se documentan innovaciones de decodificacion especulativa ni atencion lineal; el soporte de kernels FlashAttention-3 en GPUs Hopper es una optimizacion de inferencia, no de arquitectura.

## Capacidades

- Generacion de texto autoregresiva en ingles con ventana de contexto de 32.768 tokens.
- Razonamiento orientado a tareas de ingenieria del software: inspeccion de tests fallidos, lectura de repositorios y propuesta de parches.
- Emision de llamadas a herramientas en formato JSON dentro de bloques `<tool_call>...</tool_call>`, capacidad que el modelo mide explicitamente con la metrica AgenticBPB.
- Soporte de sesiones multi-turno con roles de sistema, usuario, asistente y respuesta de herramienta mediante el esquema de cabeceras de Llama 3 (`<|start_header_id|>`, `<|end_header_id|>`, `<|eot_id|>`).
- Bloques de razonamiento delimitados por etiquetas think que el modelo puede generar antes de la respuesta o de la llamada a herramienta.
- Capacidad de agente de multiples pasos dentro de una sesion, aunque limitada por su tamano (ver benchmarks).
- No se documentan capacidades de vision, audio ni soporte multilingue mas alla del ingles.

## Casos de uso

- Investigacion sobre escalado de agentes de codigo: el modelo sirve como punto de la escalera baseline para estudiar como evoluciona la perplejidad sobre argumentos de herramientas (AgenticBPB) y la resolucion de issues (SWE-bench Verified) al crecer el numero de parametros.
- Generacion de llamadas a herramientas en pipelines de agentes: con 32.768 tokens de contexto y entrenamiento especifico en JSON de tool calls, puede integrarse como emisor de acciones estructuradas en un bucle de agente que ejecute comandos de shell o ediciones de ficheros.
- Reproduccion de experimentos academicos: al publicarse pesos en `float32` y codigo de carga en PyTorch plano, permite reproducir exactamente las metricas de la model card con el paquete `swe_pretrain`.
- Prototipado de asistentes de triaje de issues: dado un informe de fallo y un fragmento de repositorio, el modelo puede generar un primer analisis y una propuesta de inspeccion de tests, util como borrador antes de la revision humana.
- Evaluacion comparativa de tokenizadores y mezclas de datos: al usar el vocabulario Llama 3 con 128.256 tokens y contexto de 32k, sirve para medir el efecto de la mezcla SWE-PreTrain frente a otras mezclas en modelos de menos de 1.000M de parametros.
- Educacion y divulgacion: su tamano (1,4B totales, 906M no de embedding) permite desplegarlo en una unica GPU consumer para demostraciones de agentes de codigo sin depender de APIs externas.
- Base para ajuste fino: al ser un checkpoint de preentrenamiento con licencia MIT en los pesos, puede servir de punto de partida para SFT o DPO en dominios de software especificos.

## Benchmarks y rendimiento

Datos publicados en la model card. AgenticBPB es bits por byte UTF-8 sobre argumentos JSON de llamadas a herramientas en el split publico de desarrollo (495 sesiones); menor es mejor. SWE-bench Verified pass@1 se mide a temperatura 0,7 sobre el arnes offline alineado (subconjunto `subset91` de 91 tareas resolubles y las 484 tareas Verified evaluables offline).

| Modelo | No de embedding | Total | Dev AgenticBPB | SWE-bench Verified `subset91` | SWE-bench Verified (484 tareas) |
|---|---:|---:|---|---|---|
| `wchai/swe-pretrain-baseline-22.8m` | 22,8M | 154,2M | 0,17298 | 0,00% (0/91) | 0,00% (0/484) |
| `wchai/swe-pretrain-baseline-103m` | 102,7M | 299,7M | 0,12733 | 5,49% (5/91) | 1,25% (6/481) |
| `wchai/swe-pretrain-baseline-340m` | 339,8M | 602,5M | 0,10264 | 16,48% (15/91) | 3,31% (16/484) |
| **`wchai/swe-pretrain-baseline-906m`** | **906,1M** | **1.431,4M** | **0,09321** | **27,47% (25/91)** | **6,20% (30/484)** |

Desglose del split de desarrollo (495 sesiones) para el modelo de 906M:

| Metrica | Valor | Descripcion |
|---|---:|---|
| `bpb_tool_args` (AgenticBPB) | 0,09321 | Bits por byte UTF-8 en argumentos JSON de llamadas a herramientas |
| `bpb_tool_call` | 0,08236 | Spans completos `<tool_call>...</tool_call>` |
| `bpb` | 0,09234 | Todos los tokens de salida del asistente excluyendo el bloque inicial de etiquetas think |
| `bpb_reply` | 0,16498 | Texto de respuesta del asistente sin llamada a herramienta y `<|eot_id|>` de cierre |
| `bpb_all` | 0,21955 | Todos los tokens de la sesion (sistema, usuario, razonamiento, llamadas, respuestas de herramientas) |

## Requisitos de hardware

- VRAM estimada para inferencia en `float32`: aproximadamente 5,7 GB solo para pesos (1.431,4M parametros x 4 bytes), mas overhead de activaciones y cache KV; en la practica se recomienda al menos 8-10 GB para contexto corto y mas para secuencias cercanas a 32k tokens.
- VRAM estimada en `float16`/`bfloat16`: unos 2,9 GB para pesos; cabe en GPUs consumer de 8 GB o mas con contexto moderado. No se publican pesos pre-cuantizados ni se documentan tipos de cuantizacion.
- GPUs recomendadas: cualquier GPU CUDA con al menos 8 GB para `float16`; el autor habilita automaticamente kernels FlashAttention-3 en GPUs Hopper (H100) y kernels Triton en GPUs Linux CUDA compatibles. Para evaluacion a escala (8 GPUs) la model card muestra el flag `--gpus 8`.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060 12 GB, RTX 4070, RTX 4080 o RTX 4090, especialmente en `float16` o `bfloat16`.
- Opciones de despliegue: el paquete oficial `swe_pretrain.models` (PyTorch plano, CPU o GPU, con `use_fast_kernels=False` o `SWE_PRETRAIN_NO_FAST_KERNELS=1` para desactivar kernels); la version `transformers` en `wchai/swe-pretrain-baseline-906m-hf` con `trust_remote_code=True`. No se documenta soporte oficial para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos externos en la informacion proporcionada. La unica comparacion disponible es interna a la escalera SWE-PreTrain, que se recoge en la tabla de benchmarks. Frente a alternativas de la misma categoria (modelos de codigo de aproximadamente 1B de parametros), no se han publicado resultados comparativos en la informacion disponible.

| Modelo | Parametros totales | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `wchai/swe-pretrain-baseline-906m` | 1.431,4M | 32.768 | MIT (pesos) + Llama 3 (tokenizador) | Hugging Face |
| Alternativas de ~1B para codigo | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo de linea base de investigacion: con 906,1M de parametros no de embedding, su rendimiento en SWE-bench Verified es bajo (6,20% en las 484 tareas), por lo que no es adecuado como agente de codigo autonomo en produccion.
- Entrenado unicamente en ingles; no se documenta soporte multilingue.
- Riesgo de alucinacion en la generacion de parches y llamadas a herramientas: el modelo puede emitir JSON malformado o argumentos plausibles pero incorrectos; se recomienda validacion estricta del esquema antes de ejecutar acciones.
- Solo se ha entrenado durante una epoca de la mezcla SWE-PreTrain; no se documentan fases de alineacion (RLHF/DPO) ni ajuste de instrucciones, por lo que su comportamiento conversacional puede ser limitado.
- Licencia compuesta: los pesos y el codigo estan bajo MIT, pero el tokenizador queda cubierto por la Meta Llama 3 Community License, con las obligaciones de atribucion y las restricciones de uso que esta impone; conviene revisar `Llama-3-LICENSE.txt` antes de un uso comercial.
- No se publican pesos cuantizados ni se documenta compatibilidad con runtimes de inferencia habituales (vLLM, llama.cpp, Ollama, TGI), lo que limita el despliegue fuera del ecosistema `swe_pretrain` o `transformers`.
- El checkpoint principal esta en `float32` (`model.pt`), con un repositorio de 11,5 GB; la carga en memoria es mayor que la de un checkpoint en `bfloat16`.
- No se documentan sesgos especificos ni evaluaciones de seguridad; al ser un modelo entrenado desde cero en un corpus de codigo, puede reproducir sesgos presentes en ese corpus.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wchai/swe-pretrain-baseline-906m
- Version en formato `transformers` (`safetensors`): https://huggingface.co/wchai/swe-pretrain-baseline-906m-hf
- Repositorio del proyecto SWE-PreTrain: https://github.com/wenhaochai/swe-pretrain
- Licencia del tokenizador Llama 3: https://huggingface.co/wchai/swe-pretrain-baseline-906m/blob/main/Llama-3-LICENSE.txt
