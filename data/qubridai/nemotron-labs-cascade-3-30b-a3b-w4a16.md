# QubridAI/Nemotron-Labs-Cascade-3-30B-A3B-W4A16

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-W4A16 es una cuantizacion a 4 bits del modelo Nemotron-Labs-Cascade-3-30B-A3B de NVIDIA, realizada por Qubrid AI. Se trata de un modelo de mezcla de expertos (MoE) con arquitectura hibrida Nemotron H (transformer con capas Mamba), disenado para generacion de texto, razonamiento, uso de herramientas (tool calling) y programacion agentica. La cuantizacion reduce el peso de 59 GB a 18 GB, manteniendo el computo en 16 bits.

La relevancia de esta version radica en que permite desplegar un modelo MoE de gran tamano en una unica GPU A100 de 80 GB con mayor velocidad que el original (1,3x con un usuario y hasta 2x con 16-64 usuarios concurrentes) y una degradacion de calidad moderada (90,8% frente a 91,4% en preguntas completadas por ambos modelos). No se ha reentrenado ni ajustado nada: el tokenizador, la plantilla de chat, el interruptor de modo thinking y el soporte de tool calling de NVIDIA se mantienen intactos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron H (transformer hibrido con capas Mamba y MoE) |
| Parametros totales | 30B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | 3B (segun el nombre del modelo; recuento no verificado) |
| Longitud de contexto | 131.072 tokens probados (el original soporta hasta 1.048.576) |
| Tipos de cuantizacion | W4A16 (pesos int4 simetricos en grupos de 64, activaciones en 16 bits) |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW License Agreement 1.1 (other) |
| Formato de pesos | safetensors + compressed-tensors (compatible con vLLM) |

## Arquitectura y entrenamiento

El modelo base es un MoE hibrido de NVIDIA con arquitectura Nemotron H, que combina capas de atencion con capas Mamba (modelos de espacio de estados). La cuantizacion W4A16 convierte los pesos de las capas lineales (incluidos todos los expertos) a enteros simetricos de 4 bits en grupos de 64, mientras que el capa de salida, los embeddings, las normas, las convoluciones y proyecciones de entrada/salida de las capas Mamba y el router de expertos se mantienen en 16 bits por ser pequenos o sensibles a la cuantizacion. Se uso `llm-compressor` 0.16.0 con `model_free_ptq` sobre la revision `69f8b672dd15` de NVIDIA. No se realizo entrenamiento ni ajuste adicional.

La innovacion tecnica principal es la reduccion de huella de memoria (de 59 GB a 18 GB) con una perdida de precision limitada y un incremento de throughput en vLLM. El modelo conserva el modo thinking habilitado por defecto (interruptor `enable_thinking`) con etiquetas think, y el tokenizador y la plantilla de chat originales de NVIDIA.

## Capacidades

- Generacion de texto conversacional multirrol.
- Razonamiento con modo thinking activado por defecto (etiquetas think; se puede desactivar por peticion).
- Uso de herramientas (tool calling) y seleccion automatica de herramientas (compatible con el parser `qwen3_coder` en vLLM).
- Programacion agentica (agentic coding) con soporte de razonamiento multi-paso.
- Matematicas de nivel escolar y problemas de examen (evaluado en GSM8K y MMLU-Pro).
- Capacidad de contexto largo (131.072 tokens probados; hasta 1.048.576 en el original).

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con ventanas de contexto de hasta 131.072 tokens, lo que permite mantener el historial completo de una interaccion sin truncamiento.
- Generacion de codigo en produccion: soporta tool calling y razonamiento activado, integrable en pipelines de CI/CD o asistentes de codigo que requieren razonamiento multi-paso antes de generar parches.
- Agentes autonomos: el soporte de tool calling, el modo thinking y el razonamiento multi-paso lo hacen adecuado para tareas que requieren planificacion secuencial y llamadas a funciones externas (reservas, consultas de divisas, clima en el conjunto de evaluacion de Qubrid).
- Despliegue en una unica A100 80 GB: al ocupar 18 GB en disco y requerir menos VRAM que el original, permite servir un MoE de 30B con 128 peticiones concurrentes y 128K de contexto en hardware de un solo nodo.
- Evaluacion de modelos y benchmarking interno: la cuantizacion W4A16 con degradacion documentada (90,8% frente a 91,4%) permite prototipar con coste reducido antes de migrar al modelo 16-bit.
- Aplicaciones en la nube via API compatible con OpenAI: el modelo esta disponible en Qubrid AI a 0,04 USD por millon de tokens de entrada y 0,16 USD por millon de salida, util para prototipos sin GPU propia.

## Benchmarks y rendimiento

Evaluacion realizada por Qubrid AI con vLLM 0.35.0 sobre una A100 80 GB, temperatura 0 y limite de 8.000 tokens (thinking + respuesta), 860 preguntas:

| Prueba | Preguntas | Original (16-bit) | Este modelo (4-bit) |
|---|---|---|---|
| MMLU-Pro (muestra aleatoria) | 600 | 67,3% | 64,8% |
| GSM8K (muestra aleatoria) | 200 | 91,5% | 90,0% |
| Tool calls (conjunto propio) | 60 | 100% | 100% |
| Todas | 860 | 75,2% | 73,1% |
| Completadas por ambos dentro de 8.000 tokens | 661 | 91,4% | 90,8% |

Rendimiento en tokens de salida por segundo (todos los usuarios juntos, una A100 80 GB):

| Usuarios concurrentes | 1 | 16 | 64 | 128 |
|---|---|---|---|---|
| Original (16-bit) | 173 | 866 | 2.005 | 3.041 |
| Este modelo (4-bit) | 221 | 1.703 | 3.821 | 5.126 |

La mayoria de la brecha de 2,1 puntos se debe a agotar el limite de 8.000 tokens (158 preguntas frente a 134 del original), no a respuestas incorrectas. El modelo razona aproximadamente un 5% mas tiempo. Se recomienda reservar unos 16.000 tokens para preguntas dificiles. Con 600 y 200 preguntas, el margen de error es de 2 a 4 puntos.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 19,2 GB; en inferencia se requiere VRAM adicional para KV cache y estados Mamba. Con 128K de contexto y 128 secuencias concurrentes se ha probado en una A100 80 GB.
- GPU recomendadas (segun pruebas del autor): NVIDIA A100 80 GB. No se han publicado pruebas en otras GPU.
- Cabe en GPU consumer: no disponible (no se ha probado ni documentado).
- Opciones de despliegue: vLLM 0.35.0 (soportado directamente via compressed-tensors, sin `--trust-remote-code`). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: 221 tokens/s con 1 usuario, 1.703 con 16, 3.821 con 64 y 5.126 con 128 en una A100 80 GB.
- Opciones de despliegue en nube: API de Qubrid AI compatible con OpenAI (0,04 USD/M tokens de entrada, 0,16 USD/M de salida).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B-W4A16 (este) | 30B totales / 3B activos | 131.072 probados (1.048.576 en el original) | MMLU-Pro 64,8%; GSM8K 90,0%; tool calls 100% | OpenMDW 1.1 | Hugging Face + API Qubrid |
| Nemotron-Labs-Cascade-3-30B-A3B (original NVIDIA) | 30B totales / 3B activos | 1.048.576 | MMLU-Pro 67,3%; GSM8K 91,5%; tool calls 100% | OpenMDW 1.1 | Hugging Face |
| Alternativas de otros fabricantes en la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa documentada en la informacion disponible es contra el modelo base de NVIDIA. No se proporcionan datos de modelos comparables de otros fabricantes.

## Limitaciones y advertencias

- La cuantizacion introduce una degradacion de calidad medida (2,1 puntos en el conjunto global; 0,6 puntos en preguntas completadas por ambos).
- El modelo piensa aproximadamente un 5% mas tiempo que el original, lo que aumenta la probabilidad de agotar el limite de tokens de razonamiento.
- Riesgo de alucinacion: no se documenta una tasa especifica, pero se incluyen los avisos de sesgo, explicabilidad, privacidad y seguridad de NVIDIA sin cambios.
- No hay datos sobre idiomas soportados; no se ha verificado el rendimiento multilingue.
- Solo se ha probado en una A100 80 GB con vLLM 0.35.0; el comportamiento en otras GPU, backends o cuantizaciones adicionales no esta verificado.
- Requiere configuracion especifica en vLLM: `--mamba-ssm-cache-dtype float32`, `--reasoning-parser nemotron_v3`, `--enable-auto-tool-choice` y `--tool-call-parser qwen3_coder`.
- El modo thinking esta activado por defecto; en produccion conviene desactivarlo para peticiones sencillas (`chat_template_kwargs: {"enable_thinking": false}`) o limitar `max_tokens` correctamente.
- Restricciones de licencia: OpenMDW 1.1; revisar el archivo LICENSE y el NOTICE antes de uso comercial. NVIDIA no respalda ni produce esta copia.
- El nombre del modelo indica 30B totales / 3B activos, pero el recuento de parametros no esta verificado por el autor de la ficha.

## Enlaces

- Hugging Face: https://huggingface.co/QubridAI/Nemotron-Labs-Cascade-3-30B-A3B-W4A16
- Modelo base en Hugging Face: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Qubrid AI: https://www.qubrid.com
- Playground: https://www.qubrid.com/playground
- Pagina del modelo en Qubrid: https://www.qubrid.com/models/nemotron-cascade-3-30b-a3b-4bit
- Documentacion de la API: https://www.qubrid.com/docs/quickstart
- Registro de API: https://app.qubrid.com
- Repositorio llm-compressor: https://github.com/vllm-project/llm-compressor
- Cookbook de Qubrid: https://github.com/QubridAI-Inc/qubrid-cookbook
