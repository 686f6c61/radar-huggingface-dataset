# wrldsuksgo2mars/Qwen4-35B-A3B-FITQ-K4-MC

## Resumen

Qwen4-35B-A3B-FITQ-K4-MC es una cuantizacion de 4 bits del modelo Qwen4-35B-A3B, publicado por el usuario wrldsuksgo2mars en Hugging Face. Se trata de un empaquetado experimental en formato "multi-core" (MC) que aplica el codebook FITQ sobre una arquitectura Mixture-of-Experts (MoE) del modelo base de Qwen. El paquete incluye tres vistas de nucleo (`original` en BF16, `k8-compact` y `k6-compact`) que comparten los mismos expertos enrutados K4, el router, los embeddings, la torre de vision y los tensores recurrentes de DeltaNet.

El modelo conserva la arquitectura hibrida del Qwen4-35B-A3B original: capas con atencion, capas con Gated DeltaNet (estado recurrente) y un modulo MTP (multi-token prediction) que se mantiene en BF16 en todas las vistas. Los parametros totales reales registrados en los safetensors son 32.774.171.283 (unos 32,8 mil millones), aunque el nombre comercial del modelo base indica 35B. El repositorio ocupa 48,7 GB.

La relevancia de esta publicacion es fundamentalmente tecnica: documenta un proceso de cuantizacion con calibracion sobre 1.898.399 tokens (prompts agenticos, codigo real, matematicas, esquemas de function calling, texto multilingue y ventanas de contexto largo), con verificacion de error NMSE en modulos retenidos y recuperacion de filas de expertos mediante rangos del router. No obstante, el propio autor advierte de que el soporte del motor de inferencia para paquetes MC de Qwen4 esta en desarrollo y que la comprobacion del loader del motor aun no se ha ejecutado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con Mixture-of-Experts, capas de atencion y capas Gated DeltaNet (estado recurrente), modulo MTP |
| Parametros totales | 32.774.171.283 (segun safetensors) |
| Parametros activos | no disponible (el nombre A3B sugiere ~3B activos, pero no se confirma en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (K4 en expertos enrutados), nucleo en BF16, K8 o K6; tabla PLE en F8_E4M3 con escala BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (layout MC de cuteafd, codebook FITQ) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con capas hibridas: alterna atencion con capas Gated DeltaNet que mantienen un estado recurrente (tensores `in_proj_a`, `in_proj_b`, `conv1d`, `A_log`, `dt_bias`) y un modulo MTP para prediccion multi-token. Sobre esta base, el paquete FITQ-K4-MC aplica cuantizacion de codebook FITQ solo a los expertos enrutados (K4, 30.720 proyecciones) y ofrece tres vistas de nucleo: `original` (BF16, 41,97 GiB de payload), `k8-compact` (40,18 GiB) y `k6-compact` (39,73 GiB). Las tres vistas comparten expertos K4, router, gate del experto compartido, embeddings, tabla PLE, torre de vision, tensores recurrentes de DeltaNet, normas e hyper-connections. El modulo MTP permanece en BF16 en todas las vistas, incluidos sus expertos enrutados.

El proceso de cuantizacion uso el encoder GPTQModel (batched lockstep LDLQ) con busqueda de semilla 787 y sigma_reg 0,025. La calibracion se realizo con 1.426 prompts agenticos (1.135.459 tokens), 250 filas estandar (512.000 tokens) y 126 ventanas de contexto largo (250.940 tokens), sumando 1.898.399 tokens. Las activaciones usadas para las Hessianas provienen del modelo fuente en BF16, sin reconstruccion cuantizada en capas posteriores. La recuperacion de filas mantiene el top-8 natural y rellena desde los rangos 9-16 del router; en esta ejecucion 183 proyecciones de expertos usaron filas candidatas y 42 necesitaron observaciones de identidad. Los errores NMSE en modulos retenidos fueron K4 2,96e-3, K6 3,39e-4 y K8 7,58e-5.

## Capacidades

- Generacion de texto y razonamiento: heredadas del modelo base Qwen4-35B-A3B, con soporte de modo de razonamiento de alto esfuerzo segun la model card (etiquetas think preservadas en la calibracion).
- Codigo: la calibracion incluye codigo fuente real y matematicas resueltas, lo que sugiere capacidad de generacion de codigo, aunque no se aportan benchmarks.
- Function calling / tool calling: la calibracion incluye esquemas de function-call, lo que indica soporte previsto para llamadas a herramientas.
- Agentes y razonamiento multi-paso: los prompts agenticos de calibracion y la preservacion del pensamiento apuntan a uso en flujos agenticos.
- Vision: el paquete incluye torre de vision compartida entre vistas, por lo que el modelo base es multimodal.
- Multilingue: la calibracion incluye texto multilingue, pero no se detallan los idiomas soportados.
- Contexto largo: se calibraron 126 ventanas de contexto largo, aunque no se especifica la longitud maxima.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo (se calibraron ventanas de contexto largo) y function calling para consultar APIs internas de pedidos o incidencias.
- Generacion de codigo en produccion: con calibracion sobre codigo fuente real y esquemas de function calling, puede integrarse en pipelines de CI/CD para autocompletar, revisar parches o generar tests, siempre que el motor de inferencia soporte el codebook FITQ.
- Agentes autonomos multi-paso: la preservacion del pensamiento y los prompts agenticos de calibracion lo hacen adecuado para orquestar tareas con varias llamadas a herramientas, aunque requiere un motor con soporte FITQ.
- Analisis de documentos largos: las ventanas de contexto largo calibradas permiten resumir o extraer informacion de contratos, informes o expedientes extensos.
- Asistencia matematica y razonamiento: la calibracion incluye matematicas resueltas, util para tutoria o verificacion de calculos paso a paso.
- Procesamiento multimodal: al conservar la torre de vision, puede describir imagenes o responder preguntas sobre capturas y diagramas en flujos de soporte tecnico.
- Despliegue en hardware limitado: la vista `k6-compact` (39,73 GiB) reduce el payload frente a la BF16, pensada para entornos con VRAM ajustada una vez el motor soporte el formato.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta errores NMSE de cuantizacion en modulos retenidos: K4 2,96e-3 (limite 0,01), K6 3,39e-4 (limite 0,001) y K8 7,58e-5 (limite 0,0001).

## Requisitos de hardware

- VRAM estimada: el payload indexado de pesos va de 39,73 GiB (`k6-compact`) a 41,97 GiB (`original`); a ello hay que sumar el modulo MTP en BF16, la tabla PLE y las activaciones, por lo que se necesita un entorno con al menos 48-64 GB de memoria de GPU para inferencia comoda.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU. No cabe en GPUs de consumo de 24 GB (RTX 4090) ni en 48 GB sin offloading agresivo.
- Opciones de despliegue: el paquete requiere un motor con decodificacion FITQ y soporte del layout MC de cuteafd; el autor indica que el soporte de motores para paquetes MC de Qwen4 esta en desarrollo. No se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible. La model card no aporta mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-FITQ-K4-MC | 32,77B (safetensors) | no disponible | 4 bits FITQ + nucleo BF16/K8/K6 | Apache-2.0 | Hugging Face, motor en desarrollo |
| Qwen/Qwen4-35B-A3B (base) | ~35B nominal | no disponible | BF16 | Apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B-FP8 | ~35B nominal | no disponible | FP8 | Apache-2.0 | Hugging Face |

La comparativa se limita al ecosistema Qwen4 porque la informacion disponible no detalla otros modelos de la misma categoria con datos verificables.

## Limitaciones y advertencias

- Soporte de motor incompleto: el autor advierte que el soporte de motores para paquetes MC de Qwen4 esta en desarrollo y que la comprobacion del loader del motor aun no se ha ejecutado; el paquete solo ha pasado comprobaciones de empaquetado, retenidos y decodificacion dorada.
- Requiere un motor con decodificacion FITQ y layout MC de cuteafd; no es un safetensors estandar cargable en vLLM, llama.cpp u Ollama sin adaptacion.
- Riesgo de alucinacion: inherente al modelo base; no se aportan evaluaciones de fidelidad ni de tasas de alucinacion.
- Sesgos: no se documentan sesgos conocidos en la informacion proporcionada.
- Idiomas: no se especifican los idiomas soportados ni su cobertura real.
- Contexto: no se confirma la longitud maxima de contexto, solo que se calibraron ventanas de contexto largo.
- Licencia Apache-2.0 permite uso comercial, pero la ausencia de benchmarks y de validacion del loader incrementa el riesgo en produccion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/wrldsuksgo2mars/Qwen4-35B-A3B-FITQ-K4-MC
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revision del modelo base citada: https://huggingface.co/Qwen/Qwen4-35B-A3B@c93e56b88723044caa5fb44d752795e41f7a0cc8
- Version FP8 del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8@96ea0a8503cae69ab63ba4710bce595e50d2998e
- Dataset de calibracion: https://huggingface.co/datasets/wrldsuksgo2mars/agentic-quant-panel-v3
- Repositorio FITQ: https://github.com/Morrowmake/fitq
- Encoder GPTQModel: https://github.com/ModelCloud/GPTQModel
