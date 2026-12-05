# nvidia/Nemotron-Labs-Sigma-distill-8B-nfe4

## Resumen

Nemotron-Labs-Sigma-distill-8B-nfe4 es un modelo de lenguaje de difusion continua de 8.000 millones de parametros publicado por NVIDIA dentro de su linea Nemotron Labs. Se trata de un modelo destilado a partir de un profesor de la misma familia arquitectonica (MS-SUSReg-8B) mediante Phased Distribution Matching Distillation (Phased DMD), con el objetivo de generar texto en muy pocos pasos de denoising. Frente a los modelos autorregresivos convencionales, aqui la generacion se realiza por bloques de 32 tokens con un numero fijo de evaluaciones de la funcion de denoising (NFE).

La relevancia de esta variante concreta (nfe4) radica en que ha sido entrenada exclusivamente para operar con 4 NFE mas una lectura final, lo que reduce el coste computacional por bloque generado y abre la puerta a estudios de decodificacion paralela y especulativa. La arquitectura es un transformer decoder-only de estilo Ministral con grouped-query attention, SwiGLU y rotary position embeddings, de 34 capas y 4.096 dimensiones ocultas, al que se anade una cabeza de difusion continua sobre un espacio de embeddings de token de 16 dimensiones y una cabeza auxiliar autorregresiva preservada.

El modelo esta pensado para investigadores y desarrolladores que necesitan generacion de texto rapida en pocos pasos sobre hardware propio, con un contexto maximo de 4.096 tokens (prompt mas generacion) y soporte unicamente de ingles. La licencia es la NVIDIA Nemotron Open Model License y el modelo se declara apto tanto para uso comercial como no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Ministral (GQA, SwiGLU, RoPE) con cabeza de difusion continua y cabeza auxiliar AR; 34 capas, 4.096 dimensiones ocultas |
| Parametros totales | 9.028.915.234 (segun safetensors); la model card declara 8B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens (prompt mas generacion) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | NVIDIA Nemotron Open Model License (license: other) |
| Formato de pesos | safetensors (repo de 36,1 GB); requiere `trust_remote_code` |

## Arquitectura y entrenamiento

El modelo parte de un transformer decoder-only de 34 capas y 4.096 dimensiones ocultas con grouped-query attention, SwiGLU y rotary position embeddings, siguiendo el patron de la familia Ministral. Sobre esa columna vertebral se incorpora una cabeza de generacion por difusion continua que opera en un espacio de embeddings de token de 16 dimensiones, ademas de una cabeza autorregresiva auxiliar que se conserva del modelo base.

El entrenamiento se basa en Phased Distribution Matching Distillation (Phased DMD) aplicado sobre un profesor de 8B de la misma familia (MS-SUSReg-8B), regularizado con multiscale SUSReg. La generacion se realiza por bloques de 32 tokens, cada uno con exactamente 4 NFE mas una lectura final, usando el sampler nativo `fresh_x0` con self-conditioning carry. El numero de pasos queda fijado por el entrenamiento: esta variante solo es valida para NFE=4 y el codigo de inferencia incluido no expone un override arbitrario de pasos. Existen variantes hermanas publicadas para NFE = 2, 4, 8 y 16 por cada tamano de modelo. No se detalla en la informacion disponible el volumen de tokens de entrenamiento ni la composicion del dataset, ni si se aplicaron fases de RLHF o DPO.

## Capacidades

- Generacion de texto en ingles mediante difusion continua por bloques de 32 tokens.
- Generacion en pocos pasos: 4 NFE mas una lectura final por bloque, con latencia reducida frente a muestreo de difusion iterativo clasico.
- Razonamiento matematico y resolucion de problemas tipo GSM8K y MATH (con chain-of-thought).
- Generacion de codigo (el ejemplo de la model card es completar una funcion Python).
- Parada a nivel de bloque mediante cadenas de parada proporcionadas por el llamador; no existe parada por token EOS.
- Cabeza autorregresiva auxiliar preservada del modelo base.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision ni audio en la informacion disponible.
- Capacidades multilingues limitadas al ingles.

## Casos de uso

- Investigacion en decodificacion paralela y especulativa: el modelo permite estudiar el compromiso entre numero de NFE y calidad, comparando las variantes nfe2, nfe4, nfe8 y nfe16 de la misma familia sobre tareas controladas.
- Generacion de codigo de baja latencia en entornos de desarrollo: con 4 NFE por bloque de 32 tokens y contexto de 4.096 tokens, encaja en asistentes de autocompletado o generacion de funciones donde la latencia por bloque es critica.
- Razonamiento matematico por lotes: sus resultados en GSM8K (86,86 %) y MATH Minerva (61,52 %) lo hacen util para pipelines offline de resolucion de problemas con prompting few-shot o chain-of-thought.
- Evaluacion comparativa de modelos de difusion frente a autorregresivos: sirve como referencia reproducible para medir throughput y calidad en tareas de benchmark estandar.
- Experimentacion con destilacion few-step: al ser un estudiante Phased DMD de un profesor conocido, es un caso de estudio para reproducir o analizar tecnicas de destilacion en modelos de difusion de lenguaje.
- Despliegue offline en hardware propio: al no depender de servicio alojado por NVIDIA, se puede integrar en entornos aislados o con requisitos de soberania de datos, siempre sobre GPU NVIDIA en bfloat16.

## Benchmarks y rendimiento

Resultados en porcentaje, media +/- 2 errores estandar sobre 10 semillas de generacion, a NFE nativo, CFG 1, temperatura de score 1 y bloques de 32 tokens. Fuente: estadisticas verificadas de diez semillas y seis tareas del handoff de release restringido del 10 de noviembre.

| Benchmark | Resultado (%) |
|---|---|
| GSM8K (CoT) | 86,86 +/- 0,28 |
| MATH (Minerva) | 61,52 (truncado en la informacion disponible) |

El resto de resultados de benchmark no esta disponible en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 18 GB solo para pesos (9.028.915.234 parametros x 2 bytes), mas overhead de activaciones y del sampler de difusion; en la practica se recomienda reservar 24 GB o mas.
- GPU recomendadas: NVIDIA Ampere, Hopper, Blackwell y Lovelace. Una RTX 4090 (24 GB) es el minimo razonable para bfloat16; A100 y H100 ofrecen margen holgado.
- No cabe en GPUs de consumo con menos de 24 GB en bfloat16 sin cuantizacion, y no se documentan formatos cuantizados oficiales.
- Inferencia en CPU no soportada: el sampler de difusion se degrada numericamente y produce salidas inutilizables.
- Opciones de despliegue: PyTorch >= 2.4 con Hugging Face Transformers >= 4.55 y `trust_remote_code=True`. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El coste por bloque es fijo en 5 llamadas al denoiser (NFE+1) para bloques de 32 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Paradigma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-Labs-Sigma-distill-8B-nfe4 | 8B (9,03B reales) | 4.096 | Difusion continua, 4 NFE | NVIDIA Nemotron Open Model License | Hugging Face |
| Nemotron-Labs-Sigma-8B (base) | 8B | No disponible | Difusion continua (profesor MS-SUSReg) | NVIDIA Nemotron Open Model License | Hugging Face |
| Variantes nfe2 / nfe8 / nfe16 de la misma familia | 8B | 4.096 | Difusion continua, distinto NFE | NVIDIA Nemotron Open Model License | Hugging Face |

No se dispone en la informacion proporcionada de datos de benchmarks de modelos autorregresivos comparables de 8B para establecer una comparacion cuantitativa directa.

## Limitaciones y advertencias

- Solo soporta ingles; no se documentan capacidades multilingues.
- Contexto maximo de 4.096 tokens, inferior al de muchos modelos autorregresivos contemporaneos, lo que limita tareas de contexto largo.
- El numero de pasos esta fijado por el entrenamiento (NFE=4); forzar otros valores evalua puntos de fase no entrenados y degrada la calidad.
- No existe parada por token EOS: la generacion solo termina por cadenas de parada proporcionadas por el llamador o por agotar el presupuesto de tokens.
- Inferencia en CPU no soportada; el sampler de difusion produce salidas inutilizables sin GPU NVIDIA.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan evaluaciones de sesgo ni de seguridad en la informacion disponible.
- Uso comercial permitido bajo la NVIDIA Nemotron Open Model License, pero sujeta a los terminos de dicha licencia (no es una licencia open source estandar tipo Apache 2.0).
- Requiere `trust_remote_code` y codigo de inferencia propio del repositorio, lo que implica revisar el codigo antes de desplegarlo en produccion.
- Pensado para investigacion y experimentacion; la model card recomienda pruebas adicionales especificas del caso de uso antes de un despliegue real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nvidia/Nemotron-Labs-Sigma-distill-8B-nfe4
- Paper de referencia: https://arxiv.org/abs/2610.02665 (Large Language Continuous Diffusion Models)
- Licencia NVIDIA Nemotron Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
- Web de NVIDIA: https://www.nvidia.com/
