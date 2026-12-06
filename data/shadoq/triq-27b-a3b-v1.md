# Shadoq/Triq-27B-A3B-v1

## Resumen

Triq-27B-A3B-v1 es un modelo de lenguaje ternario (estilo BitNet b1.58) desarrollado por Shadoq como vista previa de investigacion. Cada peso de sus capas lineales se reduce a tres valores (-1, 0, +1) multiplicados por una escala por grupo de 64 pesos, y las activaciones que entran en esas matrices se redondean a 8 bits por token. El modelo parte de Qwen/Qwen3.6-35B-A3B y se construye sobre una arquitectura basada en Qwen4 (`qwen4_exp`), que combina atencion lineal (Gated DeltaNet) con atencion dispersa (Qwen Sparse Attention) y una mezcla de expertos de 180 expertos con 8 activos por token.

El modelo tiene 27.553.625.216 parametros totales, de los cuales el 87 % son ternarios, y ocupa 13 GB en formato GGUF (55,1 GB en BF16). Su interes principal es la eficiencia: segun el autor, con Ollama genera unos 74 tokens por segundo en una DGX Spark, el doble de rapido que Qwen3.8 27B en cuantizacion de 4 bits por defecto. Se distribuye con licencia Apache 2.0 y esta pensado como material de investigacion sobre cuantizacion ternaria y arquitecturas hibridas, no como asistente generalista terminado.

La relevancia actual del modelo radica en que aplica tecnicas de cuantizacion extrema (BitNet b1.58, rotacion de Hadamard) a una arquitectura MoE moderna con atencion hibrida, un terreno poco explorado. No obstante, el propio autor lo etiqueta como "research preview" y advierte que no es un asistente de proposito general acabado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido basado en Qwen4 (`qwen4_exp`): 40 capas en bloques de 3 de atencion lineal (Gated DeltaNet) y 1 de atencion dispersa (QSA), con MoE en cada capa, gated residual streams y tabla de embeddings n-gram |
| Parametros totales | 27.553.625.216 |
| Parametros activos | 8 de 180 expertos por token (parametros activos totales no disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Pesos ternarios nativos (-1, 0, +1 con escala absmean por grupo de 64); activaciones a 8 bits; GGUF disponible; BF16 para embeddings, capa de salida, routers y expertos compartidos |
| Idiomas soportados | no disponible (el entrenamiento incluye texto en ingles y polaco) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers), GGUF |

## Arquitectura y entrenamiento

La arquitectura sigue el diseno Qwen4: 40 capas organizadas en bloques de tres capas de atencion lineal y una de atencion dispersa, cada una seguida de una mezcla de expertos con 180 expertos enrutados y uno compartido, enrutamiento top-k con perdida de balanceo de carga. La atencion lineal usa Gated DeltaNet (estado recurrente con memoria constante por token) y la dispersa usa Qwen Sparse Attention, un indexador ligero que selecciona bloques relevantes del contexto. Ademas incorpora gated residual streams (el flujo residual se ensancha en 4 ramas con puertas dinamicas), una tabla de embeddings n-gram consultada desde el contexto local, y pesos ternarios con rotacion de Hadamard de las entradas antes del redondeo.

El entrenamiento se realizo en siete etapas sobre dos maquinas DGX Spark, con unos 40 millones de tokens en total. La etapa 0 convierte capa por capa el modelo base a ternario y entrena cada capa aislada 100 pasos para reproducir la salida de la capa en precision completa. Las etapas 1 a 4 entrenan grupos de capas y luego el modelo completo con destilacion desde el modelo de precision completa (top-32 logits cacheados, peso de destilacion 0,7). Las etapas 5 a 7 ajustan escalas (regrupadas de 128 a 64 pesos), entrenan el modo chat con la plantilla de conversacion y thinking desactivado, y finalmente mezclan texto plano (44 % ingles y polaco) con chat, codigo, matematicas y llamadas a herramientas. Los datos incluyen FineWeb-Edu, FineWeb2-HQ, Dolci-Instruct-SFT, smoltalk2, GSM8K, hermes-function-calling-v1, tulu-3-sft-mixture, OpenCoder y codeparrot-clean. La metrica T8 (bits por byte de prediccion del siguiente token) baja de 1,061 tras la conversion a 0,842 en la etapa 5, frente a 0,767 del modelo de precision completa.

## Capacidades

- Generacion de texto y conversacion multi-turno con plantilla de chat propia.
- Razonamiento y matematicas basicas (entrenado con GSM8K y mezclas de instrucciones).
- Generacion de codigo (corpus OpenCoder y codeparrot).
- Llamada a funciones y herramientas (entrenado con hermes-function-calling-v1).
- Modo thinking desactivado en el entrenamiento de chat; el autor menciona "thinking off" en la etapa de chat, sin detallar un modo thinking activo.
- Capacidades multilingues limitadas: el entrenamiento incluye texto en ingles y polaco, sin lista oficial de idiomas.
- No se documentan capacidades de vision ni audio.

## Casos de uso

- Investigacion en cuantizacion ternaria: sirve como banco de pruebas para estudiar el impacto de pesos de 1,58 bits en arquitecturas MoE hibridas, comparando la metrica T8 frente al modelo base en BF16.
- Despliegue en hardware de baja potencia: con 13 GB en GGUF y unos 74 tokens/s en una DGX Spark, es adecuado para prototipos de generacion de texto en entornos con recursos limitados.
- Generacion de codigo en pipelines internos: el entrenamiento con OpenCoder y codeparrot permite autocompletado o generacion de fragmentos en herramientas de desarrollo, siempre con revision humana.
- Asistente conversacional de prototipo: la plantilla de chat y los datos de smoltalk2 y Dolci permiten montar demos de dialogo multi-turno para validar interfaces antes de pasar a un modelo de produccion.
- Pruebas de function calling: el entrenamiento con hermes-function-calling-v1 permite experimentar con agentes que invocan herramientas en entornos controlados.
- Evaluacion comparativa de eficiencia: util para medir latencia y throughput de un MoE ternario frente a modelos densos de tamano similar en tareas de siguiente token.
- Educacion e investigacion academica: su licencia Apache 2.0 y su naturaleza de vista previa lo hacen util para estudiar destilacion por etapas y rotacion de Hadamard en modelos abiertos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento es la metrica T8 de prediccion del siguiente token (0,842 tras la etapa 5 frente a 0,767 del modelo de precision completa) y la velocidad de generacion reportada por el autor (unos 74 tokens/s en una DGX Spark con Ollama).

## Requisitos de hardware

- VRAM estimada: unos 13 GB para el GGUF; 55,1 GB en BF16.
- GPU recomendadas: el autor cita dos DGX Spark para el entrenamiento; para inferencia, una DGX Spark basta segun sus mediciones. GPU con 16 GB o mas de VRAM pueden alojar el GGUF.
- Cabe en GPU de consumo: si, con el GGUF de 13 GB en tarjetas de 16 GB o mas (por ejemplo, RTX 4080/4090 o equivalentes), aunque no se detallan pruebas en estas.
- Opciones de despliegue: transformers (safetensors), GGUF con Ollama (medido por el autor); vLLM, llama.cpp y TGI no estan confirmados en la informacion disponible.
- Latencia y throughput: unos 74 tokens/s en una DGX Spark con Ollama, el doble que Qwen3.8 27B en cuantizacion de 4 bits por defecto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Triq-27B-A3B-v1 | 27,6B (8 de 180 expertos activos) | no disponible | T8 0,842; ~74 tok/s en DGX Spark | Apache 2.0 | Hugging Face |
| Qwen3.6-35B-A3B (base) | 35B (MoE) | no disponible | no disponible | no disponible | Hugging Face |
| Qwen3.8 27B | 27B | no disponible | ~37 tok/s en DGX Spark (4 bits, segun el autor) | no disponible | Hugging Face |

## Limitaciones y advertencias

- Es una vista previa de investigacion: el autor indica explicitamente que no es un asistente de proposito general acabado.
- Entrenamiento muy corto: unos 40 millones de tokens en total, muy por debajo de los modelos de produccion, lo que limita conocimiento, fluidez y robustez.
- Idiomas limitados en la practica: el entrenamiento se centra en ingles y polaco; no hay lista oficial de idiomas soportados.
- Riesgo elevado de alucinacion y errores factuales por la cuantizacion ternaria y el escaso entrenamiento.
- La metrica T8 (0,842) sigue por encima del modelo de precision completa (0,767), lo que indica perdida de calidad medible.
- Sin datos publicados de benchmarks estandar (MMLU, HumanEval, GSM8K), por lo que no se puede verificar su rendimiento en tareas reales.
- Longitud de contexto no documentada: no se debe asumir una ventana larga sin verificacion.
- Licencia Apache 2.0 permite uso comercial, pero el estado de vista previa desaconseja su uso en produccion sin evaluacion propia.
- El modelo base Qwen3.6-35B-A3B y la arquitectura Qwen4 pueden tener sus propias condiciones de uso que conviene revisar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Shadoq/Triq-27B-A3B-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Model card de Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Qwen3.8-Flash-Next: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Repositorio Qwen4: https://github.com/QwenLM/Qwen4
- Vision general de la arquitectura Qwen4: https://sebastianraschka.com/llm-architecture-gallery/models/qwen4-35b-a3b/
- Paper BitNet b1.58: https://arxiv.org/abs/2402.17764
- Paper Gated Delta Networks: https://arxiv.org/abs/2412.06464
- Paper Hyper-Connections: https://arxiv.org/abs/2409.19606
- Paper Engram: https://arxiv.org/abs/2601.07372
- Paper Switch Transformers: https://arxiv.org/abs/2101.03961
- Paper QuaRot: https://arxiv.org/abs/2404.00456
