# xv0y5ncu/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-GLQ-trellis-3inst-3bpw

## Resumen
NVIDIA-Nemotron-3.5-Lightning-30B-A3B-GLQ-trellis-3inst-3bpw es una cuantizacion a 3,0 bits por peso del modelo NVIDIA Nemotron-3.5-Lightning-30B-A3B en BF16, publicada por el usuario xv0y5ncu. El checkpoint aplica GLQ (trellis-coded quantization QTIP TCQ variante 3inst, junto con transformada de Hadamard aleatorizada y LDLQ), un esquema de compresion que mantiene los pesos comprimidos en memoria y los decodifica al vuelo mediante un kernel CUDA fusionado, con un SQNR medio de 15,33 dB medido sobre 1298 capas cuantizadas.

El modelo base es un MoE de 30B parametros totales con 3B aproximados en el nombre de la arquitectura activa, disenado para generacion de texto y razonamiento con modo de pensamiento activado por defecto. La cuantizacion reduce el repo a 15,7 GB (con 7,86B parametros en los metadatos del Hub) manteniendo una ventana declarada de hasta 262144 tokens, lo que lo hace viable en GPUs consumer de gama alta cuando el BF16 nativo no cabe.

Su relevancia practica reside en que permite servir un MoE grande con offload selectivo de expertos a RAM del host y con contexto largo, usando la liberacion de VRAM hacia la poza de KV. Requiere glq >= 0.8.32 y bfloat16 obligatorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron H (transformer hibrido con capas Mamba y MoE), segun tag nemotron_h |
| Parametros totales | 30B nominales en el nombre; 7.863.535.360 parametros en metadatos del Hub para el checkpoint cuantizado |
| Parametros activos | ~3B, segun el sufijo A3B del modelo base |
| Longitud de contexto | Hasta 262144 tokens declarados |
| Tipos de cuantizacion | GLQ 3,0 bpw uniforme (trellis-coded QTIP TCQ 3inst + RHT + LDLQ) |
| Idiomas soportados | en, es, fr, de, it, ja |
| Licencia | openmdw-1.1 (otra licencia, no OSI clasica) |
| Formato de pesos | safetensors; decodificacion en vuelo con kernel CUDA fusionado de GLQ |

## Arquitectura y entrenamiento
La arquitectura del modelo base es hibidra tipo Nemotron H, con capas Mamba y capas de mezcla de expertos, lo que explica la etiqueta nemotron_h y el nombre A3B (activacion de aproximadamente 3B parametros frente a 30B totales). El checkpoint cuantizado aplica un esquema de cuantizacion con rate nativo de trellis de 3,0 bits por peso, sin apilamiento de residuales, en una sola pasada de decodificacion. Los pesos permanecen comprimidos en memoria y se decodifican en cada acceso mediante un kernel CUDA fusionado.

La calibracion se realizo con 128 muestras de 2048 tokens de WikiText-2. Segun la model card, el SQNR medio de los pesos es de 15,33 dB sobre 1298 capas cuantizadas. En cuanto a datos de entrenamiento del modelo base, la model card referencia los datasets nvidia/nemotron-pre-training-datasets y nvidia/nemotron-post-training-v3. No se proporciona el numero total de tokens de preentrenamiento ni el detalle de la composicion del corpus ni de las etapas de alineamiento (RLHF/DPO). La model card menciona que el chat template abre un bloque de etiquetas think por defecto, lo que indica un modo de razonamiento integrado por post-entrenamiento.

## Capacidades
- Generacion de texto en seis idiomas: ingles, espanol, frances, aleman, italiano y japones.
- Razonamiento en modo pensamiento activado por defecto: el chat template abre un bloque de etiquetas think antes de responder; requiere bfloat16 para que el razonamiento no se trunque.
- Capacidad de mezcla de expertos con activacion dispersa, lo que permite offload selectivo de expertos a memoria del host.
- Conversacion multi-turno, segun la etiqueta conversational de la pipeline.
- Ventana de hasta 262144 tokens para prompts masivos y documentos largos.
- Compatibilidad con endpoints (tag endpoints_compatible).
- Soporte en transformers y en vLLM via plugin de GLQ.
- Generacion de codigo y modos de chat mediados por los wrappers glq-chat y glq-code del proyecto GLQ.
- Capacidades de tool calling y agente: no disponibles como dato explicito en la informacion proporcionada.

## Casos de uso
- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con historial largo gracias a la ventana declarada de hasta 262144 tokens, y admite las seis lenguas indicadas para atencion multilingue en Europa occidental.
- Analisis de documentos extensos y contratos: la ventana nativa de 262k tokens permite pasar un contrato completo sin troceado, unido al modo de razonamiento para contrastar clausulas.
- Generacion de codigo asistida: mediante los wrappers glq-chat y glq-code del proyecto GLQ, el modelo puede servir como backend de asistencia de codigo con sampling estandar de temperature 1.0 y top_p 0.95 fijados en el servidor.
- Despliegue en GPU consumer de gama alta: con cuantizacion 3,0 bpw, el checkpoint ocupa 15,7 GB en repo, lo que permite servir el MoE con 32 GiB de VRAM en escenarios de baja concurrencia y con offload de expertos a RAM del host.
- Servicio con contexto largo y concurrencia baja: combinando `--max-model-len 262144` con `--max-num-seqs 1`, se libera VRAM hacia la poza de KV, lo que permite casos de procesamiento de prompts gigantes sin paralelizacion.
- Asistentes de investigacion multilingue: el modelo razona en las seis lenguas soportadas y precede cada respuesta con un bloque de etiquetas think, lo que aporta trazabilidad parcial del razonamiento.
- Hibernacion de expertos en servidores con VRAM limitada: usando `--cpu-offload-params experts` y `--offload-backend uva`, solo se leen por token los expertos efectivamente enrutados, lo que abarata la inferencia en GPUs con poca memoria.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El unico dato cuantitativo publicado es el SQNR medio de 15,33 dB sobre 1298 capas cuantizadas, obtenido en calibracion con WikiText-2.

## Requisitos de hardware
- VRAM estimada para inferencia en 3,0 bpw: aproximadamente 15 a 16 GB para pesos comprimidos en memoria, mas reserva de KV que crece con `--max-model-len` y `--max-num-seqs`.
- GPU recomendadas: GPUs con BF16 nativo, como RTX 4090 (24 GB), L40S, A100 40GB/80GB, H100.
- Cabida en GPU consumer: si, en RTX 4090 y gamas con 24 GiB o mas, siempre que se limite la longitud de contexto o se aplique offload de expertos a RAM del host (`--cpu-offload-gb` y `--cpu-offload-params experts`).
- Opciones de despliegue: vLLM con plugin GLQ (via `pip install 'glq[vllm]>=0.8.32'`) y transformers con el extra `[hf]` (`pip install 'glq[hf]>=0.8.32'`). No se mencionan llama.cpp ni Ollama para este checkpoint.
- Latencia y throughput: no disponibles como cifras publicadas. vLLM imprime `GPU KV cache size` y `Maximum concurrency` al arranque, lo que permite derivar la concurrencia efectiva.
- Nota obligatoria de entorno: requiere glq >= 0.8.32 y dtype bfloat16; en versiones anteriores o en fp16 el modelo carga incorrectamente o trunca el bloque de razonamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NVIDIA-Nemotron-3.5-Lightning-30B-A3B-GLQ-trellis-3inst-3bpw | 30B / ~3B activos | 262144 | GLQ 3,0 bpw | openmdw-1.1 | Hugging Face |
| NVIDIA/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 | 30B / ~3B activos | no disponible | BF16 nativo | no disponible en esta informacion | Hugging Face |
| Otros MoE cuantizados con GLQ (p. ej. builds Qwen MoE de GLQ) | no disponible | no disponible | GLQ 2-4 bpw | no disponible | GitHub cnygaard/glq |

No se dispone de datos de benchmarks comparativos publicados.

## Limitaciones y advertencias
- Licencia openmdw-1.1: no es una licencia OSI clasica; revisar los terminos en https://openmdw.ai/license/1-1/ antes de uso comercial.
- Sesgos conocidos: no se detallan en la model card; al estar entrenado con datos de NVIDIA, se esperan sesgos propios de corpus web mayoritariamente en ingles.
- Riesgo de alucinacion: como cualquier modelo generativo en modo de razonamiento activado por defecto, puede emitir respuestas seguras pero incorrectas; el bloque de etiquetas think debe interpretarse como traza parcial, no garantia.
- Dependencia critica de version: glq < 0.8.32 carga el checkpoint en vLLM de forma erronea (proyeccion de entrada de las capas Mamba a ceros, generando texto fluido sin sentido) y en transformers no puede cargar los expertos codificados con trellis.
- bfloat16 obligatorio: en fp16 el modelo cierra inmediatamente el bloque de razonamiento y responde directo, con apariencia de modelo mas debil sin error ni NaN visibles.
- Restriccion de idiomas: solo en, es, fr, de, it, ja; no se garantiza calidad fuera de esas lenguas.
- Concurrencia en contexto maximo: a 262144 tokens, la concurrencia es aproximadamente la poza de KV dividida por la longitud maxima, por lo que a plena longitud solo cabe 1 secuencia.
- Offload de expertos: el backend `prefetch` no es adecuado porque copia grupos completos de capas; usar `uva`, y tener en cuenta que reduce la velocidad de decodificacion.
- `--cpu-offload-params` acepta un unico valor literal; una lista como `experts,mlp` se interpreta literalmente, no como una lista.
- vLLM requiere el guard `if __name__ == "__main__":` en scripts, porque el arranque de multiprocesamiento con CUDA pasa a modo `spawn` y reimporta el fichero.

## Enlaces
- Checkpoint en Hugging Face: https://huggingface.co/xv0y5ncu/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-GLQ-trellis-3inst-3bpw
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Repositorio GLQ: https://github.com/cnygaard/glq
- Instalador de GLQ: https://raw.githubusercontent.com/cnygaard/glq/main/install.sh
- Licencia openmdw 1.1: https://openmdw.ai/license/1-1/
- Paper referenciado (arxiv 2406.11235): https://arxiv.org/abs/2406.11235
- Dataset de preentrenamiento: https://huggingface.co/datasets/nvidia/nemotron-pre-training-datasets
- Dataset de postentrenamiento: https://huggingface.co/datasets/nvidia/nemotron-post-training-v3
