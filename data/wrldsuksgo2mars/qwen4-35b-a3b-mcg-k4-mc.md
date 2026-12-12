# wrldsuksgo2mars/Qwen4-35B-A3B-MCG-K4-MC

## Resumen

Qwen4-35B-A3B-MCG-K4-MC es una cuantizacion de 4 bits del modelo Qwen4-35B-A3B (Qwen), publicada por el usuario wrldsuksgo2mars en Hugging Face. No se trata de un modelo entrenado desde cero, sino de un paquete de pesos cuantizados con la tecnica MCG (multi-codebook quantization) y el formato ExLlamaV3 (exl3), empaquetado para la libreria `cuteafd`. El modelo base es un transformer de tipo mixture-of-experts (MoE) con 32.742.714.003 parametros totales almacenados en safetensors y una arquitectura que combina atencion clasica con capas recurrentes gated DeltaNet y un modulo MTP (multi-token prediction).

La innovacion principal del paquete es su estructura "multi-core": tres vistas del mismo checkpoint (`original`, `k8-compact` y `k6-compact`) comparten los expertos enrutados cuantizados a K4, el router, los embeddings, la tabla PLE, la torre de vision y los tensores recurrentes, y solo difieren en la cuantizacion del "core" (proyecciones de atencion, DeltaNet, MLP de expertos compartidos y cabeza de vocabulario). Esto permite elegir entre tres tamanos de payload (41,91 GiB, 40,12 GiB y 39,67 GiB) sin recalibrar.

Es relevante ahora porque demuestra un flujo de cuantizacion mixta con calibracion especifica para cargas agenticas (prompts con tool calling, razonamiento y contexto largo) y porque documenta metricas de error held-out por modulo, algo poco habitual en cuantizaciones publicadas. Aun asi, el soporte de motor para estos paquetes esta en desarrollo y la comprobacion del loader no se ha ejecutado, por lo que su uso en produccion es experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion clasica, capas recurrentes gated DeltaNet, torre de vision y modulo MTP |
| Parametros totales | 32.742.714.003 (safetensors); el nombre comercial indica 35B-A3B |
| Parametros activos | no disponible (la nomenclatura A3B sugiere ~3B activos, no confirmado en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (K4 en expertos enrutados); core en BF16 (`original`), K8 (`k8-compact`) o K6 (`k6-compact`); tabla PLE en FP8 E4M3 con escala BF16 |
| Idiomas soportados | no disponible (la calibracion incluye texto multilingue) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato ExLlamaV3 / exl3 con codebook MCG) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE que combina bloques de atencion con capas recurrentes gated DeltaNet (con proyecciones `in_proj_qkv`, `in_proj_z`, `out_proj`, `in_proj_a`, `in_proj_b`, `conv1d`, `A_log` y `dt_bias`), un MLP de expertos compartidos, una torre de vision, hiperconexiones y un modulo MTP. El paquete cuantizado no entrena el modelo: aplica cuantizacion post-entrenamiento con el encoder GPTQModel (commit `b1e7074`) mediante LDLQ batched lockstep, busqueda con semilla 787 y `sigma_reg` 0,025, y calcula Hessians en FP32/FP64 a partir de las activaciones BF16 originales del modelo fuente.

La calibracion usa el panel `agentic-quant-panel-v3` con 1.426 prompts agenticos (1.135.459 tokens), 250 filas estandar (512.000 tokens) y 126 ventanas de contexto largo (250.940 tokens), sumando 1.898.399 tokens. Los expertos enrutados se cuantizan a K4 (30.720 proyecciones) y el core a K8 o K6 (261 modulos cada uno). El forward de calibracion uso la implementacion de referencia de gated delta rule y convolucion causal de Transformers 5.26.0, no los kernels de flash-linear-attention. El error NMSE held-out del peor modulo muestreado es 3,00e-3 para K4, 3,74e-4 para K6 y 3,19e-5 para K8. El paquete incluye `reply-ref-00001-of-00001.safetensors` con la media por capa y experto de la entrada natural de la down-projection en FP32.

## Capacidades

- Generacion de texto y razonamiento: el modelo base soporta razonamiento de alta esfuerzo y modo thinking (etiquetas think), segun la codificacion de chat nativa usada en la calibracion.
- Codigo y matematicas: el panel de calibracion incluye codigo fuente real y matematicas resueltas, lo que sugiere capacidad para tareas de programacion y calculo.
- Tool calling y function calling: la calibracion incluye esquemas de llamadas a funciones y prompts agenticos, indicando soporte de function calling en el modelo base.
- Capacidades agenticas: el modelo esta disenado para flujos multi-paso con razonamiento preservado.
- Vision: el paquete conserva la torre de vision del modelo base, por lo que mantiene capacidades multimodales de imagen.
- Multilingue: la calibracion incluye texto multilingue, aunque no se detallan los idiomas exactos.
- Contexto largo: se calibraron ventanas de contexto largo, aunque la longitud maxima de contexto no se especifica.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a las ventanas de contexto calibradas y al modo thinking, adecuado para respuestas razonadas en soporte tecnico.
- Generacion de codigo en produccion: al soportar function calling y estar calibrado con codigo fuente real, puede integrarse en pipelines de CI/CD para autocompletar, revisar o generar parches.
- Agentes autonomos con herramientas: los esquemas de function calling calibrados permiten construir agentes que invocan APIs y ejecutan razonamiento multi-paso.
- Analisis de documentos largos: las ventanas de contexto largo calibradas permiten resumir o extraer informacion de documentos extensos.
- Asistencia matematica: la calibracion con matematicas resueltas respalda tareas de resolucion de problemas paso a paso.
- Procesamiento multimodal: la torre de vision conservada permite tareas de descripcion de imagenes o extraccion de informacion visual.
- Despliegue en hardware limitado: las vistas `k8-compact` y `k6-compact` reducen el payload a 40,12 y 39,67 GiB, permitiendo servir el modelo en GPUs con menos VRAM que la vista BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de error de cuantizacion held-out:

| Vista | NMSE peor modulo muestreado | Limite |
|---|---|---|
| K4 | 3,00e-3 | 0,01 |
| K6 | 3,74e-4 | 0,001 |
| K8 | 3,19e-5 | 0,0001 |

## Requisitos de hardware

- VRAM estimada: el payload indexado es de 41,91 GiB (`original`), 40,12 GiB (`k8-compact`) y 39,67 GiB (`k6-compact`); a esto hay que sumar overhead de activaciones, cache KV y el modulo MTP en BF16.
- GPU recomendadas: A100 80 GB, H100 80 GB o GPUs con al menos 48-80 GB de VRAM para la vista completa; la vista `k6-compact` es la mas ligera.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en GPUs consumer de gama alta sin offloading o sharding multi-GPU.
- Opciones de despliegue: la libreria `cuteafd` con seleccion de `CORE_VIEW`; el soporte de motor para paquetes Qwen4 MC esta en desarrollo y la comprobacion del loader no se ha ejecutado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-MCG-K4-MC | 32,74B (safetensors) | no disponible | Apache-2.0 | Hugging Face, 0 descargas |
| Qwen4-35B-A3B (base BF16) | ~35B | no disponible | Apache-2.0 | Hugging Face (Qwen) |
| Qwen4-35B-A3B-FP8 | ~35B | no disponible | Apache-2.0 | Hugging Face (Qwen) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El soporte de motor para paquetes Qwen4 MC esta en desarrollo; la comprobacion del loader no se ha ejecutado, por lo que el checkpoint es experimental.
- La cuantizacion K4 introduce un error NMSE de hasta 3,00e-3 en el peor modulo muestreado, superior al de las vistas K6 y K8; puede degradar la calidad en tareas sensibles.
- El modulo MTP se mantiene en BF16 en todas las vistas, lo que anade peso y complejidad al despliegue.
- No se detallan los idiomas soportados ni la longitud maxima de contexto, lo que limita la planificacion de produccion.
- Riesgo de alucinacion inherente al modelo base, no mitigado por la cuantizacion.
- Sesgos conocidos del modelo base no documentados en la informacion disponible.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre el checkpoint cuantizado.
- El repositorio tiene 0 descargas y 0 likes, sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/wrldsuksgo2mars/Qwen4-35B-A3B-MCG-K4-MC
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revision FP8 del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Dataset de calibracion: https://huggingface.co/datasets/wrldsuksgo2mars/agentic-quant-panel-v3
- Encoder GPTQModel: https://github.com/modelcloud/gptqmodel
- Licencia: https://huggingface.co/wrldsuksgo2mars/Qwen4-35B-A3B-MCG-K4-MC/blob/main/LICENSE
