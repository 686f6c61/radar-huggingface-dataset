# wrldsuksgo2mars/Qwen4-35B-A3B-MUL1-K4-MC

## Resumen

Qwen4-35B-A3B-MUL1-K4-MC es una cuantizacion de 4 bits del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario wrldsuksgo2mars. Se trata de un paquete "multi-core" (MC) en el que tres vistas del modelo (nucleo original en BF16, nucleo K8 y nucleo K6) comparten los mismos expertos enrutados cuantizados a K4 dentro del codebook MUL1. El objetivo es reducir el espacio en disco y la memoria necesaria para servir el modelo sin reentrenar ni recalibrar por vista: una unica pasada de calibracion produce las tres variantes.

El modelo base es un Mixture-of-Experts (MoE) de 32.742.714.003 parametros totales con arquitectura hibrida que combina atencion clasica, gated DeltaNet (atencion lineal recurrente) y capas de hiper-conexion, ademas de una torre de vision y un modulo MTP (multi-token prediction). La cuantizacion conserva en BF16 los tensores mas sensibles (router, gate del experto compartido, embeddings, tabla PLE, torre de vision, tensores recurrentes de DeltaNet, normas y modulo MTP) y solo comprime las proyecciones lineales del nucleo.

La relevancia de esta ficha es acotada: el paquete tiene 0 descargas y 0 likes, la libreria `cuteafd` es especifica del autor y el propio README reconoce que la comprobacion del cargador del motor aun no se ha ejecutado. Es util como referencia tecnica de un esquema de cuantizacion MoE multi-vista, no como artefacto listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE con atencion clasica, gated DeltaNet (atencion lineal recurrente), hiper-conexiones, torre de vision y modulo MTP |
| Parametros totales | 32.742.714.003 (segun safetensors) |
| Parametros activos | no disponible (el nombre indica A3B, ~3B activos, pero no se confirma en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits; expertos enrutados K4; nucleo en tres vistas: BF16 original, K8 y K6 |
| Idiomas soportados | no disponible (la calibracion incluye texto multilingue) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (indexado; indices compactos via `cuteafd-mc.json`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE con proyecciones de atencion clasica (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `index_qk_proj`), proyecciones de gated DeltaNet (`in_proj_qkv`, `in_proj_z`, `out_proj`), un MLP de experto compartido y una cabeza de vocabulario. Incluye ademas una tabla de embedding por capa (PLE), torre de vision, tensores recurrentes de DeltaNet (`in_proj_a`, `in_proj_b`, `conv1d`, `A_log`, `dt_bias`) y un modulo MTP que se mantiene integro en BF16 en todas las vistas, incluidos sus expertos enrutados.

La cuantizacion se realizo con el encoder `tpurtell/GPTQModel` (LDLQ por lotes, byte-identico al encoding por proyeccion) sobre el checkpoint `Qwen/Qwen4-35B-A3B@c93e56b8`, revision con la actualizacion MTP del 2026-12-07. La calibracion uso el panel `wrldsuksgo2mars/agentic-quant-panel-v3` con 1.426 prompts agenticos (1.135.459 tokens), 250 filas estandar (512.000 tokens) y 126 ventanas de contexto largo (250.940 tokens), sumando 1.898.399 tokens. Las activaciones BF16 provienen del forward del modelo fuente; las Hessianas se calcularon en productos FP32 sobre un maximo de 128 filas, suma externa en FP64 y almacenamiento FP32, con verificacion de congruencia de Hadamard en FP64. La tabla PLE se almacena en F8_E4M3 con una escala BF16 (0.005126953125) tomada del release oficial FP8.

El esquema multi-core comparte entre vistas los expertos enrutados K4 (30.720 proyecciones), el router, el gate del experto compartido, embeddings, tabla PLE, torre de vision, tensores recurrentes, normas e hiper-conexiones. Solo cambia el nucleo (261 modulos por vista). El error NMSE en el peor modulo muestreado del split held-out fue 2.96e-3 para K4 (limite 0.01), 3.53e-4 para K6 (limite 0.001) y 2.88e-5 para K8 (limite 0.0001). La recuperacion de rutas mantiene las filas top-8 naturales y rellena deficits desde los rangos 9-16 del router; en esta ejecucion 183 proyecciones de experto usaron filas candidatas y 42 requirieron observaciones de identidad.

## Capacidades

- Generacion de texto y razonamiento: el modelo base soporta razonamiento de multiples pasos con "esfuerzo alto" segun la codificacion de chat nativa empleada en la calibracion.
- Codigo: el panel de calibracion incluye codigo fuente real con presupuesto de tokens, lo que sugiere capacidad de generacion y comprension de codigo.
- Matematicas: el panel incluye "worked mathematics", indicando soporte para razonamiento matematico.
- Tool calling / function calling: el panel incluye esquemas de llamada a funciones, y el modelo base se presenta como orientado a uso agentico.
- Capacidades agenticas: los prompts de calibracion son agenticos con preservacion de pensamiento (etiquetas think).
- Vision: el paquete conserva la torre de vision en BF16, por lo que el modelo base es multimodal.
- Multilingue: la calibracion incluye texto multilingue; no se detallan los idiomas exactos.
- Contexto largo: la calibracion incluye ventanas de contexto largo, aunque no se especifica la longitud maxima soportada.

## Casos de uso

- Evaluacion de tecnicas de cuantizacion MoE: el paquete permite comparar tres vistas (BF16, K8, K6) que comparten expertos K4 y calibracion, aislando el efecto del nucleo sobre la calidad. Util para investigadores que estudian el compromiso entre tamano y NMSE.
- Servicio de agentes con tool calling: el modelo base esta calibrado con esquemas de function calling y prompts agenticos, por lo que encaja en orquestadores que encadenan llamadas a herramientas con razonamiento intermedio.
- Asistencia de codigo en pipelines: la calibracion con codigo fuente real sugiere uso en generacion y revision de codigo, integrable en flujos de CI/CD mediante el formato safetensors y la libreria cuteafd.
- Procesamiento de documentos largos: las ventanas de contexto largo del panel de calibracion apuntan a tareas de resumen y extraccion sobre documentos extensos, aunque la longitud exacta de contexto no esta confirmada.
- Analisis multimodal: la torre de vision conservada permite tareas de descripcion de imagenes o extraccion de informacion de capturas, si el motor expone la entrada visual.
- Reproduccion de experimentos de cuantizacion: el paquete incluye `per-module-errors.csv` y `reply-ref-00001-of-00001.safetensors` (schema `cuteafd-reply-ref-v1`), lo que facilita replicar la calibracion y auditar el error por modulo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El README solo reporta error NMSE held-out por vista (K4 2.96e-3, K6 3.53e-4, K8 2.88e-5) y el tamano del payload indexado por vista (original 41.91 GiB, k8-compact 40.12 GiB, k6-compact 39.67 GiB).

## Requisitos de hardware

- VRAM estimada: el repo ocupa 48.6 GB y el payload indexado de la vista por defecto es 41.91 GiB, por lo que se necesita al menos ~42-49 GB de memoria para cargar una vista completa en BF16/4 bits mixtos.
- GPU recomendadas: A100 80 GB, H100 80 GB o H200 para la vista completa; multiples RTX 4090 (24 GB) no bastan para una sola vista sin offload o sharding.
- Consumer GPU: no cabe en una RTX 4090 (24 GB) ni en una RTX 3090 (24 GB) sin particionado; una RTX 5090 (32 GB) sigue por debajo del payload.
- Despliegue: la libreria `cuteafd` es el unico runtime documentado; el README indica que el soporte de motores para paquetes Qwen4 MC "se esta anadiendo" y que la comprobacion del cargador aun no se ha ejecutado. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MUL1-K4-MC | 32,74B totales | no disponible | 4 bits, multi-vista (BF16/K8/K6) | apache-2.0 | Hugging Face, 0 descargas |
| Qwen4-35B-A3B (base) | 32,74B totales | no disponible | BF16 | apache-2.0 | Hugging Face |
| Qwen4-35B-A3B-FP8 (oficial) | 32,74B totales | no disponible | FP8 | apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El paquete tiene 0 descargas y 0 likes; no hay evidencia de uso en produccion.
- La libreria `cuteafd` es especifica del autor y no es un runtime estandar; el soporte de motores esta en desarrollo y la comprobacion del cargador no se ha ejecutado.
- El README advierte que el paquete paso las comprobaciones de empaquetado, held-out y golden-decode, pero no la del cargador del motor.
- La cuantizacion a 4 bits introduce error medible: NMSE K4 de 2.96e-3 en el peor modulo muestreado, cerca del limite de 0.01 fijado por el autor.
- El modulo MTP se mantiene en BF16 en todas las vistas, lo que limita la reduccion de tamano.
- No se documentan sesgos conocidos, idiomas soportados ni longitud de contexto; no se puede evaluar el riesgo de alucinacion ni el alcance multilingue con los datos disponibles.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B debe verificarse por separado para confirmar compatibilidad.
- La calibracion uso el kernel de referencia de gated delta rule de Transformers 5.26.0, no los kernels de flash-linear-attention ni causal-conv1d; el comportamiento puede diferir en motores optimizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wrldsuksgo2mars/Qwen4-35B-A3B-MUL1-K4-MC
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Release FP8 oficial (fuente de la escala PLE): https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Dataset de calibracion: https://huggingface.co/datasets/wrldsuksgo2mars/agentic-quant-panel-v3
- Encoder GPTQModel: https://github.com/tpurtell/GPTQModel
- Licencia: https://huggingface.co/wrldsuksgo2mars/Qwen4-35B-A3B-MUL1-K4-MC/blob/main/LICENSE
