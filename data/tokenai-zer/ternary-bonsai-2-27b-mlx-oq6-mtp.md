# TokenAI-zer/Ternary-Bonsai-2-27B-MLX-oQ6-mtp

## Resumen

Ternary-Bonsai-2-27B-MLX-oQ6-mtp es una cuantizacion de precision mixta en formato MLX del modelo ternario Ternary-Bonsai-2-27B, publicado por el usuario TokenAI-zer (sin afiliacion con Prism ML, pipenetwork ni Alibaba Cloud). El modelo base es una ternarizacion del VLM Qwen3.8-27B realizada por Prism ML a 1,72 bits por peso con kernels propios de llama.cpp; esta build reempaqueta esos pesos con la cuantizacion estandar de MLX a 6,70 bits por peso (oQ6) para que funcionen en oMLX y en mlx-vlm sin modificaciones, conservando la torre de vision en BF16 y anadiendo una cabeza de prediccion multi-token (MTP) tomada de Qwen3.8-27B.

La relevancia de esta build concreta esta en que el release oficial en MLX del modelo ternario carece de vision y de MTP. Aqui se recuperan ambas: 333 tensores de vision intactos en BF16 y 15 tensores MTP (0,42 B parametros) que habilitan decodificacion especulativa autosuficiente en oMLX. El resultado es un VLM de 27.781.427.952 parametros (27,78 B) que corre en Apple Silicon con aproximadamente 22 GiB de memoria unificada.

El modelo resuelve el problema de desplegar un VLM de ~28 B en hardware de consumo Apple con fidelidad alta respecto al original en BF16: la divergencia KL medida frente a la fuente es de 0,00074, con coincidencia top-1 en 5 de 5 prompts y solapamiento top-5 de 24 de 25. La licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con atencion (base Qwen3.8-27B) mas torre de vision; pesos del lenguaje ternarios reempaquetados con cuantizacion afina de MLX |
| Parametros totales | 27.781.427.952 (27,78 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ2 (3,00 bpw), oQ3 (3,70 bpw), oQ4 (4,70 bpw), oQ6 (6,70 bpw), oQ8 (8,50 bpw); esta ficha corresponde a oQ6 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors MLX (no GGUF; incompatible con llama.cpp, Ollama y LM Studio) |

## Arquitectura y entrenamiento

El backbone procede de Qwen/Qwen3.8-27B, un VLM de atencion hibrida de 27 B, que Prism ML ternarizo a 1,72 bpw aplicando una rotacion de Hadamard por bloques de forma online en sus propios kernels. Esta build no reentrena el modelo: parte del GGUF ternario, convierte los pesos a BF16 como referencia y los recuantiza con la cuantizacion afina estandar de MLX a 6,70 bpw. La torre de vision (333 tensores) se mantiene sin tocar en BF16 y la cabeza MTP (15 tensores, 0,42 B parametros) se injerta desde Qwen3.8-27B sin modificar.

La innovacion tecnica principal es el injerto de la cabeza MTP para decodificacion especulativa. Como la cabeza fue entrenada contra estados ocultos en precision completa y ahora lee estados ternarizados, su eficiencia baja respecto a una cabeza nativa: la tasa de aceptacion medida es del 67,4 % en una generacion de 57 tokens, 44,5 % en 175 tokens y 48,9 % en 470 tokens, frente al ~74 % de una cabeza MTP nativa en el mismo equipo. Aun asi, el rendimiento extremo a extremo pasa de 13,1-13,4 tok/s sin MTP a 15,9-23,9 tok/s con MTP, es decir, hasta 1,8x. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens ni las fases de RLHF o DPO del modelo original.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Procesamiento de imagen y texto (pipeline image-text-to-text) gracias a la torre de vision conservada en BF16.
- Decodificacion especulativa autosuficiente mediante la cabeza MTP injertada, activable con `mtp_enabled` en oMLX.
- Inferencia en Apple Silicon con memoria unificada, sin GPU dedicada.
- Compatibilidad con la API de mlx-vlm (`load`, `generate`, `apply_chat_template`).
- Capacidades multilingues: no disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en Mac: el modelo gestiona dialogos multi-turno en oMLX sirviendo por HTTP en el puerto 8000, con toda la inferencia en local y sin coste por token.
- Analisis de imagenes en escritorio: al conservar la torre de vision, permite describir capturas, diagramas o documentos escaneados desde una aplicacion macOS sin enviar datos a la nube.
- Prototipado de pipelines multimodales: util para validar flujos de image-text-to-text con mlx-vlm antes de migrar a infraestructura con GPU, gracias a la API estandar de la libreria.
- Evaluacion de decodificacion especulativa: sirve como banco de pruebas para medir tasas de aceptacion de cabezas MTP injertadas sobre backbones cuantizados, con metricas de tokens por ciclo ya publicadas.
- Investigacion sobre cuantizacion ternaria: la tabla de variantes oQ2-oQ8 con KL, error relativo maximo y solapamiento top-5 permite estudiar como afecta el numero de bits a un modelo ternario.
- Despliegue de bajo consumo en portatiles Apple: con ~22 GiB de memoria unificada para prompts cortos, encaja en equipos de 32 GB o superiores para tareas de generacion y vision sin GPU dedicada.
- Generacion de codigo y texto tecnico offline: adecuado para entornos con requisitos de privacidad donde no se permite salida a Internet, siempre que se valide la calidad tras la ternarizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card unicamente aporta metricas de fidelidad de cuantizacion y de la cabeza MTP.

| Metrica (oQ6 frente a BF16) | Valor |
|---|---|
| Bits por peso | 6,70 |
| Tamano en disco | 22,09 GiB (23,72 GB), 5 shards |
| Divergencia KL (bf16 frente a q) | 0,00074 |
| Error relativo maximo | 0,0164 |
| Coincidencia top-1 | 5/5 |
| Solapamiento top-5 | 24/25 |

| Metrica MTP (oQ6, oMLX) | Valor |
|---|---|
| Tokens generados / borradores aceptados (57 tokens) | 31/46 (67,4 %), 2,38 tokens/ciclo |
| Tokens generados / borradores aceptados (175 tokens) | 57/128 (44,5 %), 1,51 tokens/ciclo |
| Tokens generados / borradores aceptados (470 tokens) | 178/364 (48,9 %), 1,62 tokens/ciclo |
| Throughput sin MTP | 13,1-13,4 tok/s |
| Throughput con MTP | 15,9-23,9 tok/s (hasta 1,8x) |

## Requisitos de hardware

- Plataforma: Apple Silicon exclusivamente, macOS 15 o superior; construido y probado en un M5 Max con 128 GB.
- Memoria unificada: aproximadamente 22,09 GiB libres para un prompt corto; mas para contextos largos.
- GPU dedicadas (A100, H100, RTX 4090): no aplicable, el formato MLX no esta pensado para CUDA.
- Cabe en GPU de consumo: si, en equipos Apple con memoria unificada de 32 GB o superior; no en GPUs discretas de consumo por incompatibilidad de formato.
- Despliegue: oMLX 0.6.4 o superior (necesario para la decodificacion especulativa MTP) o mlx-vlm 0.7 o superior para inferencia simple. No funciona en llama.cpp, Ollama ni LM Studio.
- Latencia y throughput: 13,1-13,4 tok/s sin MTP y 15,9-23,9 tok/s con MTP en un M5 Max de 128 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / bpw | Licencia | Notas |
|---|---|---|---|---|---|
| Ternary-Bonsai-2-27B-MLX-oQ6-mtp (esta ficha) | 27,78 B | no disponible | MLX safetensors, 6,70 bpw | Apache-2.0 | Vision y MTP conservados; KL 0,00074 |
| Ternary-Bonsai-2-27B-MLX-oQ3-mtp | 27,78 B | no disponible | MLX safetensors, 3,70 bpw | Apache-2.0 | 12,91 GiB; KL 0,03478; mejor relacion tamano-fidelidad |
| Ternary-Bonsai-2-27B-MLX-oQ8-mtp | 27,78 B | no disponible | MLX safetensors, 8,50 bpw | Apache-2.0 | 27,94 GiB; KL 0,00008; indistinguible de BF16 |
| prism-ml/Ternary-Bonsai-2-27B-gguf | 27,78 B | no disponible | GGUF, 1,72 bpw | no disponible | Requiere runtime propio de Prism ML; sin vision ni MTP en MLX |
| Qwen/Qwen3.8-27B | 27 B | no disponible | BF16 | Apache-2.0 | Modelo original en precision completa; origen de la torre de vision y la cabeza MTP |

## Limitaciones y advertencias

- La cuantizacion oQ6 introduce un error medible (KL 0,00074, error relativo maximo 0,0164) y pierde una combinacion del top-5 en la muestra de cinco prompts; no es identica al BF16.
- La comparacion de fidelidad usa como referencia la conversion a BF16, no el GGUF original; cualquier error en esa conversion se hereda en todas las builds y no aparece en la tabla.
- La cabeza MTP injertada acepta menos borradores que una nativa (44,5-67,4 % frente a ~74 %), por lo que la ganancia de velocidad es inferior a la ideal.
- El formato MLX safetensors no carga en llama.cpp, Ollama ni LM Studio; el despliegue esta restringido a oMLX y mlx-vlm sobre Apple Silicon.
- El MTP solo se activa si se habilita `mtp_enabled` en oMLX; de lo contrario se cargan los pesos extra sin beneficio.
- El autor declara no estar afiliado a Prism ML, pipenetwork ni Alibaba Cloud, lo que limita el soporte y las garantias de mantenimiento.
- No hay informacion sobre sesgos, riesgo de alucinacion, cobertura idiomatica ni resultados de benchmarks estandar; la evaluacion de calidad en produccion queda pendiente.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base ternario de Prism ML, cuya licencia no se detalla en la informacion disponible.
- El modelo tiene 60 descargas y 0 likes en el momento de la consulta, lo que indica una validacion comunitaria muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TokenAI-zer/Ternary-Bonsai-2-27B-MLX-oQ6-mtp
- Variante oQ2: https://huggingface.co/TokenAI-zer/Ternary-Bonsai-2-27B-MLX-oQ2-mtp
- Variante oQ3: https://huggingface.co/TokenAI-zer/Ternary-Bonsai-2-27B-MLX-oQ3-mtp
- Variante oQ4: https://huggingface.co/TokenAI-zer/Ternary-Bonsai-2-27B-MLX-oQ4-mtp
- Variante oQ8: https://huggingface.co/TokenAI-zer/Ternary-Bonsai-2-27B-MLX-oQ8-mtp
- Modelo base ternario: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf
- Modelo original: https://huggingface.co/Qwen/Qwen3.8-27B
