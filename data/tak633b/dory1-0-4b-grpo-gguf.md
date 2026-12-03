# tak633b/dory1.0-4b-grpo-gguf

## Resumen

Dory 1.0-4B GRPO es un ajuste fino del modelo base nvidia/NVIDIA-Nemotron-Labs-Dory1.0-4B-BF16, publicado por el usuario tak633b bajo el identificador tak633b/dory1.0-4b-grpo-gguf. Se trata de un checkpoint entrenado con GRPO (Group Relative Policy Optimization) y recompensas verificables, distribuido exclusivamente en formato GGUF con cuantizacion Q5_K_M (unos 2,6 GiB) para inferencia local con llama.cpp. El modelo conserva la arquitectura de transformer recurrente ("looped transformer") del base, con 3.975.229.440 parametros totales y la posibilidad de modificar en tiempo de ejecucion la profundidad del bucle recurrente (k=1, 2 o 4).

La relevancia de esta publicacion es doble: por un lado, aplica un entrenamiento GRPO orientado a "tacticas" de agente (cumplimiento estricto de formato, evitacion de palabras prohibidas, adherencia a herramientas y precision aritmetica) sin gastar tokens en etiquetas think (modo Think=OFF); por otro, incluye un parche especifico para Apple Silicon que promociona 217 pequenos vectores de escala de BF16 a F32, eliminando 675 divisiones de grafo CPU-Metal por token y multiplicando por 5,66 la velocidad de decodificacion en un M4 (de 3,2 a 18,1 tok/s con k=2). El modelo esta pensado para desarrolladores que quieran ejecutar un modelo de 4B con razonamiento configurable en hardware de consumo, especialmente Mac con memoria unificada.

Los idiomas declarados son japones e ingles. La licencia es "other" y remite a los terminos del modelo base de NVIDIA, por lo que su uso comercial queda supeditado a dichos terminos. El modelo declara compatibilidad con endpoints y con llama-server en modo OpenAI-compatible, incluyendo tool calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer recurrente ("looped transformer") con profundidad de bucle dinamica (k=1, 2, 4) |
| Parametros totales | 3.975.229.440 (unos 3,98B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (los ejemplos de ejecucion usan -c 8192 y -c 32768) |
| Tipos de cuantizacion | GGUF Q5_K_M (~2,6 GiB); el repo ocupa 2,8 GB |
| Idiomas soportados | Japones (ja) e ingles (en) |
| Licencia | other (sujeta a los terminos del modelo base NVIDIA) |
| Formato de pesos | GGUF (llama.cpp); el base original es BF16 en safetensors |

## Arquitectura y entrenamiento

El modelo parte de nvidia/NVIDIA-Nemotron-Labs-Dory1.0-4B-BF16, un transformer de 4B con capas recurrentes o "looped": un mismo bloque de capas se reutiliza un numero variable de veces (k). Con k=1 el modelo tiene 72 capas virtuales, con k=2 tiene 112 y con k=4 alcanza 192. Esta profundidad se puede cambiar en tiempo de ejecucion mediante el parametro `--override-kv dory.num_loops=int:k` sobre el mismo fichero GGUF, lo que permite un compromiso ajustable entre calidad y velocidad sin recargar pesos distintos.

El ajuste fino se realizo con GRPO y recompensas verificables de forma determinista: formato exacto, evitacion de palabras prohibidas, cumplimiento conciso de instrucciones de herramientas y tacticas de agente, y correccion aritmetica. El entrenamiento opera en modo Think=OFF, es decir, sin generar etiquetas think, lo que reduce el coste en tokens. La cuantizacion Q5_K_M se complementa con una promocion bit-exacta de BF16 a F32 de 217 vectores de escala (residual_alpha, attn_qk_scale, attn_gate_scale, ffn_*_scale, output_scale), anadiendo solo unos 2 MB y eliminando las divisiones de grafo en Metal. El modelo requiere un fork especifico de llama.cpp (brianchmielNV/llama.cpp en el commit 98a74c97ea09ac72f6ceda1559808fc0a2f447ce) para funcionar.

## Capacidades

- Generacion de texto conversacional en japones e ingles.
- Razonamiento aritmetico y resolucion de problemas tipo GSM8K (80% con k=2 segun la model card).
- Cumplimiento de restricciones estrictas de formato y evitacion de palabras prohibidas (90% de precision en el conjunto JA Hard-20 Constraint Acc).
- Tacticas de agente y adherencia a herramientas (100% en Agent Tactics-20).
- Tool calling / function calling mediante llama-server en modo OpenAI-compatible (con `--jinja`).
- Profundidad de computo ajustable en tiempo de inferencia (k=1, 2, 4) sobre el mismo fichero GGUF.
- Modo Think=OFF: no consume tokens en etiquetas think.
- Integracion con clientes compatibles con la API de OpenAI (pi, Open WebUI, Cursor).

## Casos de uso

- Agentes locales con tool calling: el modelo puede desplegarse con llama-server en modo OpenAI-compatible y conectarse a clientes como Open WebUI o Cursor para orquestar llamadas a herramientas, gracias a su entrenamiento GRPO en adherencia a tacticas de agente (100% en Agent Tactics-20).
- Asistente conversacional en japones e ingles sobre Mac: con 2,6 GiB de pesos Q5_K_M y 18,1 tok/s en un M4, es viable como asistente local de escritorio sin conexion a la nube.
- Razonamiento aritmetico y resolucion de problemas: su 80% en GSM8K con k=2 lo hace util para tareas de calculo y validacion de respuestas numericas en pipelines automatizados.
- Generacion con formato estricto: en escenarios donde la salida debe respetar un esquema fijo o evitar terminos concretos (por ejemplo, respuestas de atencion al cliente con vocabulario restringido), el entrenamiento con recompensas verificables aporta un 90% de precision en restricciones.
- Prototipado e investigacion en transformers recurrentes: permite experimentar con profundidad de bucle variable (k=1, 2, 4) sobre el mismo fichero, comparando calidad y latencia sin reentrenar.
- Inferencia en hardware Apple Silicon: el parche Metal lo convierte en una opcion practica para Mac con memoria unificada, con prefilling de 178,5 tok/s y decodificacion de 18,1 tok/s a k=2.
- Despliegue en entornos con recursos limitados: al caber en 2,6 GiB, puede ejecutarse en GPUs de consumo con suficiente VRAM o en CPU, aunque el soporte optimizado documentado es para Metal.

## Benchmarks y rendimiento

Resultados publicados en la model card (Phase 1c, Think=OFF):

| Modelo | Loop k | EN GSM8K | JA Hard-20 Constraint Acc | JA Hard-20 Strict | Agent Tactics-20 |
|---|---|---|---|---|---|
| Dory 1.0-4B Base | 2 | 40,0% | 62,5% | 0,0% | no disponible |
| Dory 1.0-4B GRPO (este modelo) | 2 | 80,0% | 90,0% | 20,0% | 100,0% |

Velocidad local en Apple M4 (24 GB de memoria unificada, Metal):

| k | Capas virtuales | Prefill (tok/s) | Generacion (tok/s) |
|---|---|---|---|
| 1 | 72 | 220,5 | 27,6 |
| 2 (por defecto) | 112 | 178,5 | 18,1 |
| 4 | 192 | 82,5 | 11,2 |

## Requisitos de hardware

- VRAM estimada: unos 2,6 GiB para los pesos Q5_K_M; con contexto de 8192 o 32768 tokens hay que anadir la memoria de la cache KV, no cuantificada en los datos disponibles.
- GPU recomendadas: el soporte documentado y optimizado es para Apple Silicon (M4 con 24 GB de memoria unificada y Metal). No se documentan requisitos para NVIDIA, aunque el fork de llama.cpp es compatible con llama.cpp en general.
- Cabe en GPU de consumo: si, en Mac con memoria unificada; en GPUs NVIDIA de consumo es probable que quepa por VRAM, pero no hay datos de rendimiento publicados.
- Opciones de despliegue: llama-cli y llama-server del fork brianchmielNV/llama.cpp (commit 98a74c97ea09ac72f6ceda1559808fc0a2f447ce); no se documenta compatibilidad con vLLM, Ollama o TGI.
- Latencia y throughput: en M4, 18,1 tok/s de generacion y 178,5 tok/s de prefill con k=2; 27,6 tok/s y 220,5 tok/s con k=1; 11,2 tok/s y 82,5 tok/s con k=4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K (EN) | Licencia | Formato |
|---|---|---|---|---|---|
| Dory 1.0-4B GRPO (este) | 3,98B | no disponible | 80,0% (k=2) | other (NVIDIA) | GGUF Q5_K_M |
| Dory 1.0-4B Base | 3,98B | no disponible | 40,0% (k=2) | NVIDIA | BF16 safetensors |
| Alternativas de ~4B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de benchmarks de otros modelos de tamano similar para una comparacion directa; la unica comparacion publicada es contra el modelo base del que deriva.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al entrenarse principalmente en japones e ingles, el comportamiento en otros idiomas no esta garantizado.
- Riesgo de alucinacion: inherente a los modelos de 4B; el 20% en JA Hard-20 Strict indica que el cumplimiento estricto de restricciones complejas sigue siendo limitado.
- Limitaciones de contexto e idioma: solo japones e ingles; la longitud de contexto nativa no se especifica y los ejemplos de ejecucion usan 8192 y 32768 tokens, pero no se confirma cual es el maximo soportado.
- Restricciones de licencia: licencia "other" sujeta a los terminos del modelo base NVIDIA; es necesario revisar dichos terminos antes de cualquier uso comercial.
- Dependencia de un fork concreto de llama.cpp: requiere brianchmielNV/llama.cpp en el commit 98a74c97ea09ac72f6ceda1559808fc0a2f447ce; no funciona con llama.cpp estandar ni con otras herramientas de inferencia sin adaptacion.
- Formato unico: solo se distribuye en GGUF Q5_K_M; no hay versiones en safetensors ni otras cuantizaciones en el repo.
- Advertencia de produccion: el modelo esta orientado a inferencia local y experimentacion; no hay datos de estabilidad, latencia o calidad en cargas de produccion a gran escala.

## Enlaces

- Hugging Face: https://huggingface.co/tak633b/dory1.0-4b-grpo-gguf
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory1.0-4B-BF16
- Fork de llama.cpp requerido: https://github.com/brianchmielNV/llama.cpp (commit 98a74c97ea09ac72f6ceda1559808fc0a2f447ce)
