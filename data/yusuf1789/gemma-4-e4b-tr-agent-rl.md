# yusuf1789/gemma-4-E4B-tr-agent-rl

## Resumen

Gemma 4 E4B TR-Agent-RL es un ajuste fino del modelo base Gemma 4 E4B-it de Google, desarrollado por el usuario yusuf1789, orientado a la generacion de texto con capacidades de agentes y llamadas a herramientas (tool calling) en turco e ingles. Se construye sobre una version previa ajustada con DPO mediante una mezcla de LoRA en el espacio de pesos, y anade una etapa de aprendizaje por refuerzo verificable (GRPO/RLVR) con tres recompensas programaticas simultaneas: seguimiento de instrucciones, ejecucion de pruebas unitarias en Python y validacion de esquemas JSON de tool calling y rechazo.

La relevancia del modelo radica en su metodologia de entrenamiento sin SFT (zero SFT) y en que, segun la model card, supera a la version oficial de Google Gemma 4 E4B-it en 5 de 5 benchmarks evaluados bajo el mismo harness de llama.cpp (Q8_0, temperatura 0.0). Destaca especialmente en tool calling agentico en turco, donde alcanza 10/10 frente a 5/10 del modelo de Google, y en BFCL v3 con un 84,33%.

El modelo se distribuye en BF16 safetensors (repo de 16,1 GB) y cuenta con cuantizaciones GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) en un repositorio separado. Su contexto nativo es de 128K tokens (131.072).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (derivada de Gemma 4 E4B-it) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | 128K tokens (131.072) |
| Tipos de cuantizacion | BF16 (original), Q8_0, Q6_K, Q5_K_M, Q4_K_M (GGUF) |
| Idiomas soportados | Turco (tr), ingles (en) |
| Licencia | Gemma License (gemma) |
| Formato de pesos | safetensors (BF16), GGUF |

## Arquitectura y entrenamiento

La arquitectura no se detalla mas alla de su herencia de Gemma 4 E4B-it; la model card no proporciona informacion sobre el tipo de transformer, atencion lineal o mecanismos especificos. El pipeline de entrenamiento tiene dos etapas y prescinde por completo de SFT:

1. **Etapa 1 (base DPO):** modelo `yusuf1789/gemma-4-E4B-tr-tool-dpo`, obtenido mediante una mezcla en LoRA en el espacio de pesos: 0,55 x When2Call EN DPO + 0,45 x DPO hibrido EN+TR, sobre `google/gemma-4-E4B-it`.
2. **Etapa 2 (RL verificable con 3 recompensas):** GRPO/RLVR sobre 1.674 prompts verificados: 600 de seguimiento de instrucciones (`nvidia/Nemotron-RL-instruction_following`), 600 de codigo Python (`google-research-datasets/mbpp`) y 600 de tool calling y rechazo (400 de `nvidia/When2Call` + 200 de prompt EVREN DPO en turco). Cada recompensa se calcula con un verificador Python programatico: `lm_eval` IFEval, ejecucion en subproceso aislado de pruebas unitarias, y validacion exacta del esquema JSON de la etiqueta think y de la llamada a herramienta.

Hiperparametros: r=16, lora_alpha=16, num_generations=4, beta=0,04, learning rate=6e-6, 160 pasos. La recompensa progreso de 0,808 a 0,910 con una divergencia KL aproximada de 0,000028. El adaptador LoRA (160 pasos GRPO multi-recompensa) se archiva en `adapters/lora_multi_grpo/`.

## Capacidades

- Generacion de texto conversacional en turco e ingles.
- Razonamiento y seguimiento de instrucciones verificable (entrenado con verificador IFEval).
- Generacion de codigo Python, entrenado con ejecucion real de pruebas unitarias MBPP.
- Tool calling y function calling en formato JSON, con soporte de rechazo ante llamadas no justificadas.
- Comportamiento agentico multi-paso y llamadas encadenadas a herramientas.
- Capacidades de rechazo controlado (no llamar a herramientas cuando no procede).
- Contexto largo de 128K tokens para conversaciones y documentos extensos.
- Capacidades multilingues limitadas a turco e ingles.
- Compatible con `--jinja` y plantillas de chat en llama-server.
- Modo de pensamiento mediante etiquetas think (reconocidas por el autor en la validacion del esquema de llamada).

## Casos de uso

- **Agentes de atencion al cliente en turco:** el modelo gestiona conversaciones multi-turno con hasta 128K tokens de contexto y puede emitir tool calls para consultar pedidos, devoluciones o bases de datos; su entrenamiento especifico en rechazo evita invocaciones innecesarias de herramientas.
- **Asistentes de coding en pipelines de integracion continua:** con un HumanEval pass@1 del 84,8% y entrenamiento sobre MBPP con ejecucion real de pruebas, puede integrarse en generacion de parches o autocompletado de funciones Python con validacion automatica.
- **Automatizacion de flujos de negocio con function calling:** util en orquestadores que requieren emitir JSON validado contra esquemas (calendario, CRM, pagos) gracias al 84,33% en BFCL v3.
- **Chatbots bilingues turco-ingles para mercados emergentes:** al estar entrenado en ambos idiomas y superar al Gemma 4 E4B-it original en MMLU-turco (73,33% frente a 72,67%), resulta adecuado para atencion en turco con escalado a ingles.
- **Agentes que requieren guardarrailes de rechazo:** el verificador de rechazo entrenado permite que el modelo decline llamadas a herramientas cuando el usuario no aporta los argumentos o la intencion necesarios, reduciendo errores en produccion.
- **Evaluacion de pipelines de RLVR:** el adaptador LoRA archivado permite reproducir el ajuste de 160 pasos GRPO sobre el modelo DPO base, util como referencia para investigacion en aprendizaje reforzado verificable.
- **Procesamiento de documentos largos en turco:** con 128K de contexto, puede resumir o extraer datos de contratos, informes o transcripciones en turco.

## Benchmarks y rendimiento

Evaluacion con `llama-server` en Q8_0 y temperatura 0.0, mismo harness para todos los modelos:

| Benchmark | TR-Agent-RL (este modelo) | TR-Tool DPO (base) | TR-Tool GRPO (solo IFEval) | Gemma 4 E4B-it (Google) | Qwen3.5-4B (no-think) | NVIDIA-Nemotron-3-Nano-4B |
|---|---:|---:|---:|---:|---:|---:|
| Global-MMLU (tr, 300) | 73,33% | 75,33% | 71,00% | 72,67% | 55,33% | 44,67% |
| IFEval Prompt Strict (541) | 79,11% | 78,74% | 78,56% | 77,63% | 80,59% | 72,09% |
| IFEval Inst Strict (834) | 84,77% | 84,29% | 84,53% | 83,57% | 86,09% | 71,82% |
| BFCL v3 Avg (300) | 84,33% | 84,33% | 83,67% | 84,33% | 79,00% | No disponible |
| HumanEval pass@1 (164) | 84,8% | 84,8% | 84,1% | 84,1% | 87,8% | 91,5% |
| HumanEval+ pass@1 (164) | 82,9% | 80,5% | 82,3% | 82,3% | 84,1% | 86,6% |
| Suite agentica de tool calling en turco (10) | 10/10 | 10/10 | 10/10 | 5/10 | No disponible | No disponible |

Observacion del autor: el RL multi-recompensa (5/5 dominancia Pareto) supera al RL de recompensa unica (solo IFEval), que degradaba MMLU-tr a 71,00% y BFCL a 83,67%, y recupera 2,4 puntos en HumanEval+ sobre el modelo DPO base.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 16,1 GB de pesos, por lo que se necesita al menos 24 GB de VRAM para el modelo completo con margen para KV cache (una GPU RTX 4090 o A6000). El tamano de parametros no esta verificado por el autor, por lo que la estimacion se basa en el tamano del repositorio (16,1 GB).
- En GGUF Q8_0: aproximadamente 8-9 GB, cabe en RTX 4080/4090 y GPUs de 12 GB con contexto moderado.
- En GGUF Q4_K_M: aproximadamente 4-5 GB, cabe en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 o Apple Silicon con 16 GB de memoria unificada.
- GPUs recomendadas por escenario: H100 o A100 80 GB para despliegue con contexto muy largo o alto throughput; RTX 4090 para BF16 con contexto moderado; RTX 4080/3080 en Q8_0; RTX 3060/4060 en Q4_K_M.
- Opciones de despliegue: llama.cpp (`llama-server` con `--jinja`), vLLM (soporte de safetensors BF16), Ollama a partir del GGUF, TGI (requiere compatibilidad de plantilla de chat).
- Latencia y throughput: no disponibles (la model card solo reporta la configuracion de evaluacion con Q8_0 y temperatura 0.0).

## Comparativa con modelos similares

| Modelo | Contexto | MMLU-tr | BFCL v3 | HumanEval | Licencia | Idioma principal |
|---|---|---|---|---|---|---|
| Gemma 4 E4B TR-Agent-RL | 128K | 73,33% | 84,33% | 84,8% | Gemma | turco/ingles |
| Gemma 4 E4B-it (Google) | No disponible | 72,67% | 84,33% | 84,1% | Gemma | multilingue |
| Qwen3.5-4B (no-think) | No disponible | 55,33% | 79,00% | 87,8% | No disponible | multilingue |
| NVIDIA-Nemotron-3-Nano-4B | No disponible | 44,67% | No disponible | 91,5% | No disponible | ingles/multilingue |

## Limitaciones y advertencias

- Modelo comunitario sin revision editorial ni verificado por Google; los datos de la model card son autoinformados y la evaluacion se realizo en un unico harness (llama.cpp Q8_0, temperatura 0.0), lo que limita la generalizacion.
- El alcance del recuento de parametros no esta verificado; la estimacion de VRAM a partir del tamano del repo (16,1 GB) puede no corresponder al uso real en produccion.
- Idiomas soportados restringidos a turco e ingles; no hay evidencia de buen rendimiento en castellano u otros idiomas.
- Licencia Gemma con condiciones de uso, atribucion y restricciones de uso aceptable que deben revisarse antes de despliegue comercial.
- Riesgo de alucinacion y llamadas a herramientas incorrectas si los esquemas JSON no se validan en el servidor; se recomienda validacion externa de argumentos.
- El modelo se entreno sin SFT y con 160 pasos GRPO; el sobreajuste a los verificadores de entrenamiento (IFEval, MBPP, When2Call) puede reducir la generalizacion fuera de esos dominios.
- La calidad del turco en tareas agenticas depende de la plantilla de chat (`--jinja`); sin ella el rendimiento puede degradarse.
- No se han publicado datos sobre sesgos, toxicidad o evaluaciones de seguridad independientes.
- El repositorio tiene 0 descargas y 0 likes en el momento de redactar esta ficha; la adopcion y validacion por terceros es limitada.

## Enlaces

- Hugging Face: https://huggingface.co/yusuf1789/gemma-4-E4B-tr-agent-rl
- Modelo base DPO: https://huggingface.co/yusuf1789/gemma-4-E4B-tr-tool-dpo
- GGUF cuantizados: https://huggingface.co/yusuf1789/gemma-4-E4B-tr-agent-rl-GGUF
- Gemma 4 E4B-it (Google, modelo raiz): no disponible en los datos proporcionados
- Paper o blog del autor: no disponible
