# wchai/swe-pretrain-baseline-22.8m

## Resumen

`wchai/swe-pretrain-baseline-22.8m` es el checkpoint mas pequeno de la escalera de modelos **SWE-PreTrain**, una familia de modelos densos de tipo Qwen3 entrenados desde cero para tareas de ingenieria de software y agentes de codigo. Lo desarrolla el autor independiente `wchai` y se publica como referencia base ("baseline") de una escalera que incluye variantes de 22.8M, 102.7M, 339.8M y 906.1M de parametros no de embedding. El modelo tiene 22,8M de parametros no de embedding y 154,2M totales, con una ventana de contexto de 32.768 tokens.

El modelo resuelve un problema concreto: servir de punto de partida reproducible y de bajo coste para investigar el preentrenamiento de agentes de codigo sobre la mezcla de datos SWE-PreTrain, con un tokenizador BPE de 128.256 entradas (Llama 3) y aislamiento de documentos mediante `<eos>`. Su relevancia es metodologica: permite medir curvas de escalado y calcular metricas especificas de agentes (AgenticBPB) sin depender de modelos comerciales.

No es un modelo listo para produccion: es un checkpoint de investigacion con un epoch de entrenamiento y resultados nulos en SWE-bench Verified, pensado para analisis de escalado y como referencia inferior de la escalera.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso estilo Qwen3 (4 RMSNorm por bloque, QK-RMSNorm por cabeza, RoPE theta 500.000, SwiGLU, LM head sin atar) |
| Parametros totales | 154.154.240 (154,2M) |
| Parametros activos | no aplica (modelo denso) |
| Parametros no de embedding | 22.820.096 (22,8M) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | no disponible (solo se publican pesos en float32) |
| Idiomas soportados | ingles (en) |
| Licencia | other: MIT para codigo y pesos, con Llama 3 Community License para el tokenizador |
| Formato de pesos | `model.pt` (state_dict PyTorch float32) + `config.json`; existe version `transformers` en `wchai/swe-pretrain-baseline-22.8m-hf` con `model.safetensors` |
| Capas / hidden / intermedio MLP | 6 / 512 / 1792 |
| Cabezas de atencion / KV / dim por cabeza | 8 / 8 / 64 |
| Vocabulario | 128.256 (BPE Llama 3) |
| Entrenamiento | 1 epoch, 123.311 pasos, 64.650.477.568 tokens |

## Arquitectura y entrenamiento

El modelo es un Transformer causal denso con arquitectura inspirada en Qwen3: cada bloque aplica cuatro RMSNorm (pre y post atencion, pre y post MLP), normalizacion QK por cabeza, RoPE con theta 500.000, MLP SwiGLU y una LM head sin atar respecto a los embeddings. Consta de 6 capas con dimension oculta 512, MLP intermedio de 1792, 8 cabezas de atencion con 8 cabezas KV y dimension por cabeza de 64. El vocabulario de 128.256 tokens corresponde al tokenizador BPE de Llama 3, y el contexto se aisla con `<eos>`.

Los pesos se inicializaron desde cero y se entrenaron durante un unico epoch sobre la mezcla de datos SWE-PreTrain: 123.311 pasos y 64.650.477.568 tokens en total. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa. El paquete `swe_pretrain.models` permite ejecutar el modelo en PyTorch puro (CPU o GPU) y activa automaticamente kernels FlashAttention-3 en GPU Hopper compatibles, con opcion de desactivarlos mediante `use_fast_kernels=False` o la variable `SWE_PRETRAIN_NO_FAST_KERNELS=1`.

## Capacidades

- Generacion de texto autoregresiva con formato de chat basado en cabeceras `<|start_header_id|>` y `<|eot_id|>`.
- Modelado de trazas de agente de codigo: turnos de sistema, usuario, razonamiento (etiquetas think), llamadas a herramientas y respuestas de herramientas.
- Generacion de llamadas a herramientas (`<tool_call>...</tool_call>`) en formato JSON, evaluada mediante la metrica AgenticBPB.
- Razonamiento multi-paso dentro de una sesion de agente, con aislamiento de documentos por `<eos>`.
- Contexto largo de hasta 32.768 tokens, util para sesiones con historial de herramientas.
- Capacidad multilingue limitada al ingles.
- No se documentan capacidades de vision, audio ni tool calling nativo fuera del formato de sesion SWE-PreTrain.

## Casos de uso

- Referencia inferior en estudios de escalado: sirve como punto de partida de la escalera SWE-PreTrain para comparar AgenticBPB y SWE-bench Verified frente a los checkpoints de 102.7M, 339.8M y 906.1M y ajustar curvas de escalado.
- Validacion de pipelines de evaluacion: permite probar el arnes offline de SWE-bench y el scorer `swe_pretrain.models score` sobre el split de desarrollo publico (495 sesiones) antes de ejecutar modelos mayores.
- Investigacion de tokenizacion: al usar el vocabulario BPE de Llama 3 con 128.256 entradas, se puede estudiar el efecto del tokenizador en la representacion de codigo y JSON de llamadas a herramientas.
- Analisis de formato de agente: las metricas desglosadas (bpb_tool_args, bpb_tool_call, bpb_reply, bpb_all) permiten estudiar donde falla un modelo pequeno al estructurar llamadas a herramientas.
- Entrenamiento y depuracion de infraestructura: con solo 22,8M de parametros no de embedding, el modelo entrena e infiere en CPU o en una unica GPU consumer, lo que facilita iterar sobre el codigo de `swe-pretrain` sin coste de cluster.
- Docencia y experimentacion: sirve como ejemplo minimo y reproducible de un Transformer Qwen3 con contexto de 32k y formato de sesion de agente para cursos y talleres.
- Baseline de ablaciones: al estar entrenado desde cero con una receta fija, permite medir el impacto de cambios en datos, tokenizador o arquitectura manteniendo el resto constante.

## Benchmarks y rendimiento

| Modelo | No embedding | Total | Dev AgenticBPB (menor es mejor) | SWE-bench Verified subset91 | SWE-bench Verified (484 tareas) |
|---|---:|---:|---:|---|---|
| `wchai/swe-pretrain-baseline-22.8m` | 22.820.096 | 154.154.240 | 0,17298 | 0,00% (0/91) | 0,00% (0/484) |
| `wchai/swe-pretrain-baseline-103m` | 102.668.544 | 299.669.760 | 0,12733 | 5,49% (5/91) | 1,25% (6/481) |
| `wchai/swe-pretrain-baseline-340m` | 339.841.024 | 602.509.312 | 0,10264 | 16,48% (15/91) | 3,31% (16/484) |
| `wchai/swe-pretrain-baseline-906m` | 906.106.880 | 1.431.443.456 | 0,09321 | 27,47% (25/91) | 6,20% (30/484) |

Desglose del split de desarrollo (495 sesiones) para el modelo de 22.8M:

| Metrica | Valor | Descripcion |
|---|---:|---|
| `bpb_tool_args` (AgenticBPB) | 0,17298 | Bits por byte UTF-8 en argumentos JSON de llamadas a herramientas |
| `bpb_tool_call` | 0,15233 | Spans completos `<tool_call>...</tool_call>` |
| `bpb` | 0,17006 | Todos los tokens de salida del asistente excluyendo etiquetas think iniciales |
| `bpb_reply` | 0,29917 | Texto de respuesta sin llamada a herramienta y `<|eot_id|>` de cierre |
| `bpb_all` | 0,30681 | Todos los tokens de la sesion (sistema, usuario, razonamiento, llamadas y respuestas) |

SWE-bench Verified se midio a temperatura 0,7 sobre el arnes offline alineado. El modelo de 22.8M no resuelve ninguna tarea en ninguna de las dos particiones.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en float32 ocupan aproximadamente 0,6 GB (154,2M parametros x 4 bytes); con overhead de activaciones y contexto de 32k, el consumo puede superar 1-2 GB en funcion del batch y la longitud de secuencia.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; tambien funciona en CPU. En GPU Hopper (H100) se activan automaticamente kernels FlashAttention-3.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 4 GB o mas, e incluso en CPU.
- Opciones de despliegue: el paquete oficial `swe_pretrain.models` (PyTorch puro, con `load` y `generate`); la version `transformers` en `wchai/swe-pretrain-baseline-22.8m-hf` con `trust_remote_code=True`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | No embedding | Total | Contexto | AgenticBPB (dev) | SWE-bench Verified (484) | Licencia |
|---|---:|---:|---:|---:|---|---|
| `wchai/swe-pretrain-baseline-22.8m` | 22,8M | 154,2M | 32.768 | 0,17298 | 0,00% | MIT + Llama 3 (tokenizador) |
| `wchai/swe-pretrain-baseline-103m` | 102,7M | 299,7M | no disponible | 0,12733 | 1,25% | MIT + Llama 3 (tokenizador) |
| `wchai/swe-pretrain-baseline-340m` | 339,8M | 602,5M | no disponible | 0,10264 | 3,31% | MIT + Llama 3 (tokenizador) |
| `wchai/swe-pretrain-baseline-906m` | 906,1M | 1.431,4M | no disponible | 0,09321 | 6,20% | MIT + Llama 3 (tokenizador) |

No se dispone de datos de benchmarks de modelos externos comparables en la informacion proporcionada; la comparativa se limita a los escalones de la propia familia SWE-PreTrain.

## Limitaciones y advertencias

- Rendimiento nulo en SWE-bench Verified: 0/91 en subset91 y 0/484 en la particion completa, por lo que no es util para resolver tareas reales de ingenieria.
- Solo ingles: el modelo declara unicamente el idioma `en`; no se ha validado su comportamiento en castellano ni en otros idiomas.
- Entrenado durante un unico epoch sobre la mezcla SWE-PreTrain, lo que limita su calidad frente a modelos con mayor presupuesto de computo.
- Riesgo alto de alucinacion y de generar llamadas a herramientas mal formadas, especialmente en JSON de argumentos; la metrica AgenticBPB de 0,17298 es la peor de la escalera.
- Licencia mixta: los pesos y el codigo son MIT, pero el tokenizador hereda la Llama 3 Community License, con las restricciones de uso comercial que esta impone; conviene revisar `Llama-3-LICENSE.txt` antes de un uso comercial.
- No se documentan tecnicas de alineacion (RLHF, DPO) ni filtros de seguridad; el modelo puede reproducir sesgos presentes en los datos de entrenamiento.
- Formato de pesos no estandar: el checkpoint principal es un `state_dict` float32 que requiere el paquete `swe-pretrain` o `trust_remote_code=True` con la version `-hf`; no hay pesos GGUF ni cuantizaciones publicadas.
- No apto para produccion: es un checkpoint de investigacion para estudios de escalado y validacion de pipelines.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wchai/swe-pretrain-baseline-22.8m
- Version `transformers` con safetensors: https://huggingface.co/wchai/swe-pretrain-baseline-22.8m-hf
- Repositorio SWE-PreTrain: https://github.com/wenhaochai/swe-pretrain
- Licencia Llama 3: https://huggingface.co/wchai/swe-pretrain-baseline-22.8m/blob/main/Llama-3-LICENSE.txt
