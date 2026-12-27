# Serega123228ffff/KLMv1.0

## Resumen

KLM v1.0 es un modelo de lenguaje causal compacto de 400 869 120 parametros (400,87M) desarrollado por el usuario de Hugging Face Serega123228ffff, orientado a generacion de texto en ruso e ingles. Su arquitectura es hibrida: combina bloques de atencion GQA (Grouped Query Attention) en posiciones pares con bloques Gated Conv Mixer en posiciones impares, una variante de mezclador convolucional causal local que no es un SSM tipo Mamba. El modelo esta disenado para dialogos, programacion y tareas de agente con llamada estructurada a herramientas (tool calling).

Es relevante porque propone una alternativa de bajo coste computacional al transformer denso clasico: al sustituir la mitad de las capas de atencion por convoluciones causales locales (kernel 4), reduce el coste cuadratico en la mitad de la red y hace viable un entrenamiento y una inferencia economicos en hardware modesto. Incluye un formato de chat propietario con etiquetas `im_start`/`im_end` y un protocolo explicito de tool call con etiquetas `tool_call`/`tool_result`.

Advertencia importante: el autor indica que los pesos todavia no se han subido al repositorio. Solo existe la model card con la especificacion y el plan de entrenamiento. La configuracion descrita corresponde a un piloto corto de 1000 pasos (unos 16,4M tokens), no a un preentrenamiento final, por lo que el modelo no debe considerarse listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only causal LM hibrida: 20 bloques alternando GQA Attention (indices pares 0,2,...,18) y Gated Conv Mixer (indices impares) |
| Parametros totales | 400 869 120 (400,87M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | No disponible (el autor indica que no hay inferencia cuantizada lista) |
| Idiomas soportados | Ruso (ru), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Checkpoint PyTorch `.pt` del proyecto `tlm`; no se mencionan safetensors ni GGUF |
| Hidden size | 1280 |
| FFN size | 3520, SwiGLU |
| Cabezas de atencion | 20 query heads, 4 KV heads (GQA), head dimension 64 |
| Tokenizador | Byte-level BPE, 32 768 tokens |
| Codificacion posicional | RoPE |
| Normalizacion | RMSNorm (pre-norm) |
| Tied embeddings | Si, embedding y LM head comparten pesos |
| Tamano de pesos | ~1,60 GB en FP32; ~0,80 GB en BF16/FP16 |

## Arquitectura y entrenamiento

La red tiene 20 bloques. Los bloques pares usan GQA con 20 query heads y 4 KV heads de 64 dimensiones, RoPE, mascara causal y PyTorch SDPA. Los bloques impares usan un Gated Conv Mixer: proyeccion pointwise de `d_model` a `2*d_model`, separacion en content y gate, una `Conv1d` depthwise causal con kernel size 4, activacion `SiLU(content) * sigmoid(gate)` y proyeccion de salida. Todos los bloques incorporan un MLP SwiGLU (`down(silu(gate(x)) * up(x))`), RMSNorm pre-norm antes de mixer y MLP, y conexion residual tras cada subbloque. La mitad de la red calcula atencion de coste cuadratico y la otra mitad aplica una convolucion causal lineal en la longitud.

El entrenamiento descrito es un piloto (smoke/pilot run), no el preentrenamiento final: secuencia de 512 tokens, micro-batch 1, acumulacion de gradiente 32, 1000 pasos maximos (aproximadamente 16,4M tokens), learning rate 3e-4 con warmup de 100 pasos y minimo 3e-5, weight decay 0.1, betas [0.9, 0.95], grad clip 1.0, precision BF16 y optimizador AdamW8bit (AdamW si bitsandbytes no esta disponible). El objetivo es next-token prediction, con etiquetas solo sobre tokens assistant en chat/SFT (los mensajes user/system/tool llevan label `-100`). No se menciona RLHF ni DPO.

Los datos no se incluyen en el repositorio. El autor documenta una mezcla recomendada orientativa: 40% dialogo/instrucciones, 35% codigo y 25% agent/tool-use, con conjuntos como oasst1, smol-smoltalk, orca-agentinstruct-1M-v1, Magicoder-OSS-Instruct-75K, CodeAlpaca-20k, codeparrot-clean, glaive-function-calling-v2, xlam-function-calling-60k y Toucan-1.5M, cada uno con su propia licencia.

## Capacidades

- Generacion de texto autoregresiva en ruso e ingles.
- Formato de chat propio con etiquetas `im_start`/`im_end` y roles system, user, assistant y tool.
- Tool calling / function calling con un protocolo JSON dentro de etiquetas `tool_call` y respuesta en etiquetas `tool_result`.
- Razonamiento multirrobo orientado a agentes, segun el diseno declarado (mezcla de datos 25% agent/tool-use).
- Programacion: la mezcla de datos incluye un 35% de codigo, aunque no hay evaluacion publicada que lo confirme.
- Capacidad multilingue limitada a ru y en.
- No se declaran capacidades de vision, audio ni modo de razonamiento extendido (thinking).

## Casos de uso

- Asistente conversacional en ruso para soporte de primer nivel: el modelo esta entrenado sobre datos de dialogo (oasst1, smol-smoltalk) y maneja conversaciones multiturno dentro de una ventana de 2048 tokens, suficiente para tickets cortos con historial.
- Agente con llamada a herramientas: el protocolo `tool_call`/`tool_result` permite que el modelo solicite ejecuciones (por ejemplo, calculos o consultas) y consuma el resultado en el turno siguiente, integrable en un orquestador que parsee esas etiquetas.
- Generacion de codigo asistida en entornos con recursos limitados: con ~0,80 GB en BF16 cabe en cualquier GPU de consumo o incluso en CPU, adecuado para autocompletado offline o prototipos.
- Clasificacion y extraccion estructurada en pipelines de bajo coste: la salida JSON mediante tool calling sirve para convertir lenguaje natural en registros de datos.
- Chatbot embebido en dispositivos o entornos sin GPU: el tamano reducido y la ausencia de dependencia de atencion completa en la mitad de las capas permiten despliegue en CPU, siempre que se asuma la lentitud sin KV cache.
- Investigacion de arquitecturas hibridas: el modelo sirve como banco de pruebas reproducible para medir el compromiso entre atencion GQA y convoluciones causales locales a escala de 400M parametros.
- Fine-tuning educativo: la configuracion de entrenamiento (AdamW8bit, BF16, grad accumulation) esta documentada y es replicable en una sola GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~1,60 GB en FP32 y ~0,80 GB en BF16/FP16 solo para pesos; la ausencia de KV cache hace que el consumo de memoria de activaciones sea menor pero el tiempo de inferencia mayor.
- Cabe en GPU de consumo sin problema: cualquier GPU con 2 GB o mas de VRAM (GTX 1650, RTX 3060, RTX 4090) e incluso en CPU.
- GPU recomendadas: no hay requisitos altos; para throughput se beneficiaria de Ampere o superior (A100, H100, RTX 4090) por soporte BF16, pero el cuello de botella real es la ausencia de KV cache.
- Opciones de despliegue: codigo propio del proyecto `tlm` con PyTorch (`scripts/sample_chat.py` o `TLMForCausalLM.from_checkpoint` + `generate`). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ni pesos GGUF.
- Latencia y throughput: no disponibles; el autor advierte de que la generacion recalcula el contexto en cada token porque el KV cache no esta implementado, lo que penaliza gravemente la latencia frente a soluciones de produccion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KLM v1.0 | 400,87M | 2048 | Hibrida GQA + Gated Conv Mixer | Apache-2.0 | Solo model card, sin pesos |
| SmolLM-360M | ~360M | 2048 | Transformer decoder dense | Apache-2.0 | Pesos publicados |
| Qwen2.5-0.5B | ~494M | 32 768 | Transformer decoder con GQA | Apache-2.0 | Pesos publicados |
| RuadaptQwen2.5-0.5B (variante rusa) | ~494M | 32 768 | Transformer decoder con GQA | Apache-2.0 | Pesos publicados |

No hay datos de rendimiento comparativo publicados para KLM v1.0, por lo que la comparativa se limita a parametros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- Los pesos no estan disponibles en el repositorio; el modelo no es ejecutable en la actualidad.
- El entrenamiento descrito es un piloto de 1000 pasos (~16,4M tokens), muy por debajo de lo necesario para un modelo de 400M con calidad util; el propio autor indica que requiere miles de millones de tokens, deduplicacion, SFT y post-training.
- No hay KV cache implementado: la inferencia es muy lenta y no apta para produccion.
- No existen pesos cuantizados ni soporte para motores de inferencia estandar (vLLM, llama.cpp, Ollama, TGI).
- Contexto maximo de 2048 tokens, limitado para documentos largos o conversaciones extensas.
- Cobertura linguistica restringida a ruso e ingles.
- Riesgo de alucinacion elevado por el entrenamiento minimo.
- Sin benchmarks ni evaluaciones de sesgo publicadas.
- Licencia Apache-2.0 permisiva para uso comercial, pero los datasets de entrenamiento recomendados tienen licencias propias (CC-BY-4.0 requiere atribucion, codeparrot-clean exige filtrado por campo `license`, y los conjuntos gated requieren aceptar condiciones aparte).
- El protocolo de chat y tool calling es propietario; no es compatible de serie con plantillas de Hugging Face ni con APIs de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Serega123228ffff/KLMv1.0
- Datasets recomendados citados en la model card: https://huggingface.co/datasets/OpenAssistant/oasst1, https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk, https://huggingface.co/datasets/microsoft/orca-agentinstruct-1M-v1, https://huggingface.co/datasets/ise-uiuc/Magicoder-OSS-Instruct-75K, https://huggingface.co/datasets/sahil2801/CodeAlpaca-20k, https://huggingface.co/datasets/codeparrot/codeparrot-clean, https://huggingface.co/datasets/glaiveai/glaive-function-calling-v2, https://huggingface.co/datasets/Salesforce/xlam-function-calling-60k, https://huggingface.co/datasets/Agent-Ark/Toucan-1.5M
- Paper, blog, repositorio de codigo y demos: no disponibles en la informacion proporcionada.
