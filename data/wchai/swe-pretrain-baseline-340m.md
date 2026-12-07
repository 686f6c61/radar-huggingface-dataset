# wchai/swe-pretrain-baseline-340m

## Resumen

SWE-PreTrain Baseline 340M es un checkpoint de la escalera de modelos baseline del proyecto SWE-PreTrain, desarrollado por wchai (Wenhao Chai). Se trata de un transformer causal denso de estilo Qwen3, entrenado desde cero sobre una mezcla de datos orientada a ingenieria de software y agentes de codigo, con el objetivo de servir como linea base reproducible para estudiar el preentrenamiento en el dominio SWE (software engineering).

El modelo tiene 339,8 millones de parametros no de embedding y 602,5 millones totales (embedding y cabeza LM sin atar, 131,3M cada uno). Usa 24 capas, dimension oculta 1024, MLP intermedio 3584, 16 cabezas de atencion con 8 cabezas KV y dimension de cabeza 64, con una ventana de contexto de 32.768 tokens y un vocabulario BPE de 128.256 tokens (tokenizer de Llama 3).

Es relevante por su caracter de referencia: publica metricas AgenticBPB sobre llamadas a herramientas y resultados en SWE-bench Verified en varios tamanos de la misma familia, lo que permite analizar el escalado en tareas agenticas de codigo. No es un modelo pensado para produccion general, sino para investigacion sobre preentrenamiento en dominios de ingenieria de software.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso estilo Qwen3 (4 RMSNorm por bloque, QK-RMSNorm por cabeza, RoPE theta=500000, SwiGLU, cabeza LM sin atar) |
| Parametros totales | 602.509.312 (602,5M) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | no disponible (checkpoint publicado en float32; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT para pesos y codigo; tokenizer bajo Meta Llama 3 Community License (mit-and-llama3-tokenizer) |
| Formato de pesos | PyTorch state_dict en float32 (`model.pt`, `weights_only=True`) + `config.json`; variante en safetensors con modeling en PyTorch plano en `wchai/swe-pretrain-baseline-340m-hf` |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal denso con disposicion de normalizacion hibrida: cuatro RMSNorm por bloque (pre y post atencion, pre y post MLP), QK-RMSNorm por cabeza, RoPE con theta de 500.000, MLP SwiGLU y cabeza LM sin atar respecto al embedding. La configuracion concreta es de 24 capas, hidden 1024, intermedio 3584, 16 cabezas de atencion, 8 cabezas KV (GQA) y dimension de cabeza 64. El vocabulario es un BPE de 128.256 tokens (tokenizer de Llama 3) y se usa `<eos>` como separador de documentos.

Todos los pesos se inicializaron desde cero y se entrenaron durante una epoca de la mezcla de entrenamiento SWE-PreTrain: 61.655 pasos y 64.649.953.280 tokens (unos 64,65 mil millones). No se documentan en la informacion disponible fases de RLHF, DPO ni ajuste supervisado posteriores; el checkpoint corresponde al preentrenamiento base. El formato nativo es un state_dict en float32 y el paquete `swe_pretrain` habilita kernels FlashAttention-3 en GPUs Hopper y kernels Triton en GPUs CUDA Linux compatibles.

## Capacidades

- Generacion de texto autoregresiva en ingles con contexto de hasta 32.768 tokens.
- Modelado de sesiones agenticas de codigo: formato de chat con cabeceras tipo Llama 3 (`<|start_header_id|>`, `<|end_header_id|>`, `<|eot_id|>`) y etiquetas think para razonamiento.
- Generacion de llamadas a herramientas en JSON dentro de bloques `<tool_call>...</tool_call>`, con metrica especifica de calidad (AgenticBPB) sobre los argumentos.
- Razonamiento multi-paso en el contexto de resolucion de issues de repositorios (inspeccion de tests, lectura de codigo, propuesta de parches).
- Capacidad de codigo y comprension de repositorios derivada del corpus de preentrenamiento SWE.
- Capacidades multilingues limitadas: el modelo declara unicamente ingles.
- No se documentan capacidades de vision, audio ni modo thinking explicito mas alla de las etiquetas think del formato de sesion.

## Casos de uso

- Linea base de investigacion en preentrenamiento SWE: sirve para medir como escala el rendimiento agentico (AgenticBPB y SWE-bench Verified) al comparar con los checkpoints de 22,8M, 103M y 906M de la misma escalera.
- Evaluacion de agentes de codigo en entornos controlados: el modelo puede ejecutar el bucle de inspeccion de tests y generacion de tool calls sobre el harness offline de SWE-PreTrain, util para validar infraestructura de evaluacion antes de pasar a modelos mayores.
- Generacion de argumentos de llamadas a herramientas: por su entrenamiento centrado en JSON de tool calls, es adecuado para estudiar la sintaxis y estructura de function calling en modelos pequenos.
- Prototipado de pipelines de reparacion de issues: con 32.768 tokens de contexto puede ingerir fragmentos de repositorio y trazas de test para generar hipotesis de parche en entornos de laboratorio.
- Analisis de escalado y tokenizacion: el vocabulario de 128.256 tokens y el preset de entrenamiento permiten estudiar eficiencia de tokenizacion en dominios de codigo.
- Docencia y experimentacion con arquitecturas Qwen3-style: su implementacion en PyTorch plano y su licencia MIT sobre pesos facilitan su uso en cursos y replicas de bajo coste.
- No se recomienda como asistente de codigo en produccion por su tamano y sus tasas de exito en SWE-bench Verified (3,31% en las 484 tareas).

## Benchmarks y rendimiento

Datos publicados por el autor en la model card:

| Modelo | No embedding | Total | Dev AgenticBPB (menor mejor) | SWE-bench Verified subset91 | SWE-bench Verified (484 tareas) |
|---|---:|---:|---:|---|---|
| swe-pretrain-baseline-22.8m | 22,8M | 154,2M | 0,17298 | 0,00% (0/91) | 0,00% (0/484) |
| swe-pretrain-baseline-103m | 102,7M | 299,7M | 0,12733 | 5,49% (5/91) | 1,25% (6/481) |
| swe-pretrain-baseline-340m | 339,8M | 602,5M | 0,10264 | 16,48% (15/91) | 3,31% (16/484) |
| swe-pretrain-baseline-906m | 906,1M | 1.431,4M | 0,09321 | 27,47% (25/91) | 6,20% (30/484) |

Desglose en el split de desarrollo (495 sesiones) para el modelo de 340M:

| Metrica | Valor | Descripcion |
|---|---:|---|
| bpb_tool_args (AgenticBPB) | 0,10264 | Bits por byte UTF-8 en argumentos JSON de tool calls |
| bpb_tool_call | 0,09061 | Spans completos `<tool_call>...</tool_call>` |
| bpb | 0,10169 | Tokens de salida del asistente excluyendo etiquetas think iniciales |
| bpb_reply | 0,18234 | Texto de respuesta sin tool call y `<|eot_id|>` de cierre |
| bpb_all | 0,22427 | Todos los tokens de sesion (sistema, usuario, razonamiento, tool calls, respuestas de herramientas) |

SWE-bench Verified se mide a temperatura 0,7 sobre un harness offline alineado. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 2,4 GB solo para pesos (602,5M parametros x 4 bytes), mas overhead de activaciones y cache KV; en la practica, entre 3 y 5 GB segun longitud de contexto.
- En cuantizacion de 8 bits cabria en torno a 0,6-0,8 GB de pesos; en 4 bits, en torno a 0,3-0,4 GB. No se publican artefactos cuantizados oficiales.
- GPU recomendadas: cualquier GPU CUDA con al menos 8 GB para contexto largo; A100 y H100 habilitan los kernels FlashAttention-3 documentados por el autor. Tambien funciona en CPU con PyTorch plano (`use_fast_kernels=False`).
- Cabe en GPUs de consumo: si, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 y similares, incluso en float32 para contextos moderados.
- Opciones de despliegue: paquete `swe_pretrain` (carga con `swe_pretrain.models.load`), PyTorch directo con `torch.load(..., weights_only=True)`, y la variante `transformers` con `trust_remote_code=True` en el repo `-hf`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros no embedding | Contexto | SWE-bench Verified (484) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| swe-pretrain-baseline-340m | 339,8M | 32.768 | 3,31% | MIT (pesos) + Llama 3 (tokenizer) | Hugging Face |
| swe-pretrain-baseline-906m | 906,1M | no disponible en la ficha | 6,20% | no disponible | Hugging Face |
| swe-pretrain-baseline-103m | 102,7M | no disponible en la ficha | 1,25% | no disponible | Hugging Face |

No se dispone de datos comparativos con modelos externos a la familia SWE-PreTrain en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de linea base de investigacion: sus tasas de exito en SWE-bench Verified (3,31% en 484 tareas) lo sitúan lejos de un uso productivo como agente de codigo autonomo.
- Solo entrenado y evaluado en ingles; el rendimiento en castellano u otros idiomas no esta caracterizado.
- Riesgo elevado de alucinacion en generacion de codigo y llamadas a herramientas, especialmente fuera de la distribucion de sesiones del corpus SWE-PreTrain.
- Sesgos no documentados: la model card no incluye analisis de sesgos ni evaluaciones de seguridad.
- Licencia dual: los pesos y el codigo son MIT, pero el tokenizer queda sujeto a la Meta Llama 3 Community License, con las obligaciones de atribucion y las restricciones de uso de dicha licencia; conviene revisar `Llama-3-LICENSE.txt` antes de un uso comercial.
- Formato de pesos en float32 sin artefactos cuantizados oficiales, lo que limita el despliegue en entornos con herramientas estandar (llama.cpp, vLLM).
- Requiere el paquete `swe_pretrain` o `trust_remote_code=True` para cargar el modelo; no es compatible de forma nativa con `transformers` sin la variante `-hf`.
- Ventana de contexto de 32.768 tokens: insuficiente para repositorios grandes sin estrategias de recuperacion o troceado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wchai/swe-pretrain-baseline-340m
- Variante en formato transformers: https://huggingface.co/wchai/swe-pretrain-baseline-340m-hf
- Repositorio SWE-PreTrain: https://github.com/wenhaochai/swe-pretrain
- Licencia Llama 3: https://huggingface.co/wchai/swe-pretrain-baseline-340m/blob/main/Llama-3-LICENSE.txt
