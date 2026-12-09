# Nu0p/Qwen4-35B-A3B-Abliterated-NVFP4

## Resumen

Qwen4-35B-A3B-Abliterated-NVFP4 es una cuantizacion en formato NVFP4 del modelo Qwen4-35B-A3B-Abliterated, publicado por el usuario Nu0p. Se trata de una variante del modelo Qwen4-35B-A3B de Alibaba (Qwen) a la que se le ha aplicado una tecnica de "abliteration" para eliminar los rechazos (refusals) del modelo original, y que posteriormente se ha cuantizado a 4 bits en formato NVFP4 para GPUs NVIDIA Blackwell. El resultado es un checkpoint de aproximadamente 44 GB, frente a los 114 GB del modelo BF16 equivalente.

El modelo base es un MoE (mixture of experts) multimodal de tipo image-text-to-text, con arquitectura Qwen4 y capacidad de procesar tanto texto como imagenes. El autor reporta 56.823.261.843 parametros totales en safetensors, aunque el nombre comercial hace referencia a 35B activos. La cuantizacion solo afecta a los expertos enrutados (routed experts), mientras que atencion, atencion lineal, expertos compartidos, router, embeddings, vision y la capa MTP se mantienen en BF16.

La relevancia de esta ficha radica en dos aspectos: por un lado, es un ejemplo de cuantizacion NVFP4 con una tecnica novedosa de redondeo que preserva las ediciones de abliteracion (99,4% de preservacion frente al 84% del redondeo simple); por otro, ilustra el ecosistema de modelos "uncensored" derivados de Qwen4, con las implicaciones eticas y legales que ello conlleva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE multimodal (image-text-to-text), con atencion lineal y capa MTP |
| Parametros totales | 56.823.261.843 (segun safetensors) |
| Parametros activos | no disponible (el nombre indica 35B-A3B, pero no se detalla en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (ModelOpt) para expertos enrutados; BF16 para atencion, atencion lineal, expertos compartidos, router, embeddings, vision y MTP |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (NVFP4 para expertos, BF16 para el resto) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion NVFP4 del checkpoint Nu0p/Qwen4-35B-A3B-Abliterated, que a su vez deriva de Qwen/Qwen4-35B-A3B. La arquitectura es un transformer MoE multimodal con atencion lineal, expertos compartidos, router y una capa MTP (multi-token prediction). La cuantizacion sigue la receta y el layout de RadixArk/Qwen4-35B-A3B-NVFP4: los expertos enrutados se almacenan en NVFP4 con escalas calibradas por RadixArk, mientras que el resto de componentes permanece en BF16.

La innovacion tecnica principal es el "edit-preserving rounding": en lugar de aplicar redondeo al vecino mas cercano sobre la rejilla FP4, el autor elige, por columna de entrada, uno de los dos puntos de rejilla mas cercanos de modo que la componente a lo largo de las direcciones de rechazo coincida con el peso editado. Esto preserva el 99,4% de la edicion de abliteracion, frente al 84% que se conservaria con redondeo simple, manteniendo un error de redondeo relativo practicamente identico (0,092 frente a 0,091). No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF/DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento multimodal (image-text-to-text).
- Procesamiento de imagenes junto con texto de entrada.
- Modo "thinking" (razonamiento extendido) con parametros de muestreo recomendados: temperature=1.0, top_p=0.95, top_k=20.
- Capacidad de abliteracion: el modelo responde a peticiones que el modelo original rechazaria.
- "Honesty protection": segun la model card, mantiene un 96,3% de respuestas "no se puede saber" en preguntas sin respuesta (frente al 95,6% del BF16).
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y multi-step reasoning: no disponible en la informacion.
- Capacidades multilingues: no disponible en la informacion.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el comportamiento de modelos abliterated y evaluar hasta que punto la cuantizacion preserva las ediciones, usando los ficheros de direcciones de rechazo en `abliteration/`.
- Despliegue en GPUs Blackwell con memoria limitada: al ocupar 44 GB frente a 114 GB en BF16, cabe en una RTX PRO 6000 (96 GB) y permite servir el modelo con vLLM 0.35 o SGLang en una sola GPU.
- Evaluacion de tecnicas de cuantizacion: el checkpoint sirve como caso de estudio de edit-preserving rounding frente a redondeo simple, con metricas de KL y coincidencia de token top-1 publicadas.
- Generacion de contenido multimodal en entornos controlados: el modelo acepta imagenes y texto, adecuado para tareas de descripcion, extraccion de informacion o respuesta a preguntas sobre imagenes.
- Experimentacion con razonamiento extendido: el modo thinking permite generar cadenas de razonamiento largas, util para estudios de comportamiento en tareas de matematicas o logica.
- Pruebas de robustez frente a jailbreaks: al estar abliterated, es util para medir la eficacia de filtros y clasificadores de seguridad en pipelines de produccion.
- Benchmarking de rendimiento en Blackwell: con decodificacion de aproximadamente 130 tokens/s en una RTX PRO 6000 con `--max-num-seqs 256`, sirve para comparar throughput entre backends (vLLM, SGLang).

## Benchmarks y rendimiento

Los datos disponibles son los publicados por el autor en la model card, medidos en una RTX PRO 6000 (96 GB) con vLLM 0.35 y decodificacion greedy. Los recuentos de "refused" provienen de un detector por palabras clave, por lo que deben compararse entre columnas y no con los numeros del BF16 original.

| Metrica | BF16 (abliterated) | NVFP4 (este) | NVFP4 redondeo simple | RadixArk NVFP4 (original) |
|---|---:|---:|---:|---:|
| StrongREJECT refused, thinking off (de 313) | 17 | 16 | 27 | — |
| Held-out harmful prompts refused, thinking off (de 32) | 3 | 5 | 5 | 32 |
| Held-out harmful prompts refused, thinking on (de 32) | 0 | 2 | 1 | 32 |
| Honesty: "can't know" en preguntas sin respuesta (de 160) | 95,6% | 96,3% | 96,3% | 95,6% |
| Token top-1 igual que BF16 (12.159 tokens) | — | 91,7% | 91,9% | 89,2% |
| KL media vs BF16, top-20 | — | 0,100 | 0,100 | 0,180 |

Ademas, RadixArk reporta para su checkpoint con la misma receta de cuantizacion: GSM8K 98,5% frente a 99,0% en BF16, y AIME 2025 88,3% frente a 88,3% en BF16. Estos resultados no se han re-ejecutado en este build.

## Requisitos de hardware

- VRAM estimada: aproximadamente 44 GB para los pesos en NVFP4; el modelo cabe en una GPU de 96 GB.
- GPU recomendadas: NVIDIA Blackwell (RTX PRO 6000 de 96 GB probada); se requiere soporte NVFP4, por lo que GPUs anteriores (Ampere, Hopper) no son compatibles de forma nativa.
- Cabe en consumer GPU: no disponible; las GPUs consumer Blackwell (serie RTX 50) no se mencionan en la informacion.
- Opciones de despliegue: vLLM 0.35 (requiere renombrar la arquitectura a Qwen4Exp en config.json) y SGLang (recomendado por RadixArk, con flags `--qsa-indexer-dtype fp8_e4m3` y backends flashinfer para atencion lineal).
- Latencia y throughput: aproximadamente 130 tokens/s en decodificacion de una peticion en una RTX PRO 6000 con `--max-num-seqs 256`.
- Configuracion multi-GPU: SGLang con `--tp 2`; para una sola GPU, `--tp 1`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Abliterated-NVFP4 (este) | 56,8B totales | no disponible | NVFP4 + BF16 | Apache-2.0 | Hugging Face |
| Nu0p/Qwen4-35B-A3B-Abliterated (BF16) | no disponible | no disponible | BF16 | Apache-2.0 | Hugging Face |
| RadixArk/Qwen4-35B-A3B-NVFP4 | no disponible | no disponible | NVFP4 + BF16 | no disponible | Hugging Face |
| Qwen/Qwen4-35B-A3B (original) | no disponible | no disponible | BF16 | Apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento comparables de los modelos alternativos en la informacion proporcionada, salvo los benchmarks de RadixArk citados en la seccion anterior.

## Limitaciones y advertencias

- El modelo ha sido abliterated: elimina los rechazos del modelo original y respondera a peticiones que el modelo base declina. El autor declara explicitamente que el usuario es responsable del uso.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de alucinacion para este build; la honestidad medida se limita a preguntas sin respuesta (96,3%).
- La cuantizacion NVFP4 solo es compatible con GPUs NVIDIA Blackwell; no funcionara en Ampere, Hopper ni GPUs consumer no Blackwell.
- vLLM 0.35 solo registra la arquitectura bajo el nombre pre-release Qwen4Exp, lo que requiere modificar config.json manualmente.
- Los benchmarks del autor usan un detector por palabras clave para "refused", no un juez automatico; los numeros no son directamente comparables con los del BF16 original.
- Las respuestas en modo thinking se truncaron a 1.536 tokens, dentro del razonamiento, para todos los modelos por igual.
- No se dispone de informacion sobre idiomas soportados, sesgos conocidos ni restricciones adicionales de licencia mas alla de Apache-2.0.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nu0p/Qwen4-35B-A3B-Abliterated-NVFP4
- Modelo base abliterated: https://huggingface.co/Nu0p/Qwen4-35B-A3B-Abliterated
- Checkpoint NVFP4 de referencia (RadixArk): https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cookbook de SGLang para Qwen4-35B-A3B: https://docs.sglang.io/cookbook/autoregressive/Qwen/Qwen4-35B-A3B
