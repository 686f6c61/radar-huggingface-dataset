# Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Sushi-STQ-2.0bpw

## Resumen

NemoChonk-Flash-422B-A24B-Preview-Sushi-STQ-2.0bpw es una cuantizacion de tipo trellis STQ a 2,0 bits por peso del modelo multimodal mistralai/NemoChonk-Flash-422B-A24B-Preview, publicada por Xylolabs. El modelo base es un Mixture of Experts (MoE) de 422,1B parametros totales con 24,1B activos, ventana de contexto de 1M tokens y entrada de texto e imagen (vision Pixtral de 30 capas). La cuantizacion reduce el checkpoint a 103,64 GB (96,52 GiB) en safetensors, pensado para ejecutarse en Macs Apple Silicon de 128 GB de memoria unificada.

Su relevancia radica en que permite ejecutar localmente un modelo de frontera MoE de 422B en hardware de consumo de gama alta (Apple Silicon) mediante el runtime `sushi` (formato `mistral5_stq_v1`, macOS 26.2 o superior), algo inviable con el checkpoint original MXFP4 + BF16. El pack incluye el drafter MTP para decodificacion especulativa y la torre de vision Pixtral, y se distribuye bajo la Mistral 5 Ecosystem Open-Weight License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer, multimodal texto+imagen |
| Parametros totales | 422,1B |
| Parametros activos | 24,1B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | STQ trellis 2,0 bits por peso (esta version); el autor ofrece tambien GGUF, NVFP4, MLX 4/3/2 bits y Strata |
| Idiomas soportados | no disponible (la model card menciona evaluacion en ingles y coreano) |
| Licencia | Mistral 5 Ecosystem Open-Weight License |
| Formato de pesos | safetensors (pack trellis STQ, 103,64 GB / 96,52 GiB; pack completo 103,67 GB) |

## Arquitectura y entrenamiento

El modelo base es un Mixture of Experts con 422,1B parametros totales y 24,1B activos, tokenizer `n4-v6` con vocabulario de aproximadamente 262k tokens, y ventana de contexto de 1M tokens. Fue preentrenado conjuntamente por Mistral y NVIDIA en el marco de la Nemotron Coalition. Incluye entrada multimodal (texto e imagen) con salida de texto, mediante una torre de vision Pixtral de 30 capas, y soporta tres niveles de esfuerzo de razonamiento (low, high, max; por defecto high).

La cuantizacion de Xylolabs aplica un esquema trellis STQ a 2,0 bits por peso sobre el checkpoint upstream MXFP4 + BF16, conservando el drafter MTP (multi-token prediction) para decodificacion especulativa y la torre de vision. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento con niveles de esfuerzo configurables (low, high, max).
- Generacion y edicion de codigo, con enfasis declarado en cargas de trabajo agenticas y de programacion.
- Entrada multimodal: texto e imagen como entrada, salida de texto (vision Pixtral de 30 capas).
- Soporte de tool calling / function calling y uso de herramientas en tareas de multiples pasos.
- Razonamiento multi-paso y tareas de horizonte largo (long-horizon) para flujos agenticos.
- Ventana de contexto de 1M tokens para documentos extensos y sesiones agenticas prolongadas.
- Decodificacion especulativa mediante drafter MTP incluido en el pack.
- Capacidades multilingues: no disponibles de forma detallada; la model card cita evaluacion en ingles y coreano.

## Casos de uso

- Copiloto de codigo local en Mac: ejecutar el modelo cuantizado en un Mac de 128 GB con `sushi serve` para autocompletado, refactorizacion y explicacion de codigo sin enviar codigo a la nube, aprovechando los 24,1B parametros activos para latencia contenida.
- Agentes autonomos de multiples pasos: usar tool calling y el nivel de esfuerzo `max` para tareas que requieren descomposicion en pasos, llamadas a herramientas y verificacion intermedia, con el drafter MTP acelerando la generacion.
- Analisis de documentos extensos: procesar contratos, informes o bases de codigo de hasta 1M tokens en una sola pasada, sin troceado ni recuperacion externa.
- Atencion al cliente automatizada: conversaciones multi-turno con contexto largo y entrada de imagenes (capturas, facturas) para resolver consultas con historial completo.
- Asistente de vision para soporte tecnico: interpretar capturas de pantalla o fotos de errores y devolver diagnosticos en texto, gracias a la torre Pixtral integrada.
- Pipelines de CI/CD con revision de codigo: integrar el modelo como revisor automatico de pull requests con tool calling para consultar el repositorio y ejecutar comprobaciones.
- Prototipado de investigacion en local: evaluar un MoE de frontera de 422B en hardware Apple Silicon sin infraestructura de datacenter, con la contrapartida de la perdida de precision de la cuantizacion a 2,0 bits.

## Benchmarks y rendimiento

Medido en NVIDIA H200 frente al checkpoint upstream MXFP4 + BF16, sobre WikiText-2, chat Mistral v15 y texto ingles/coreano reservado (ventanas de 512 tokens, 12 prompts greedy):

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Respuestas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs STQ-2.0bpw | 103,64 GB | 0,130427 | 87,69% | 0,054347 | 92,27% | 0,213342 | 87,02% | 12/12 |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para esta cuantizacion. La model card del modelo base menciona el indice Artificial Analysis Intelligence Index v5.0.2, pero la tabla comparativa aparece truncada en la informacion proporcionada.

## Requisitos de hardware

- VRAM/memoria: 103,64 GB (96,52 GiB) de pesos en safetensors; pack completo de 103,67 GB. Requiere un Mac Apple Silicon con 128 GB de memoria unificada.
- GPU recomendadas para el modelo base sin cuantizar: 8xH100, 4xH200, 2xB200 o 2xB300 segun la model card de Mistral.
- Cabe en GPU de consumo: no en el formato STQ trellis, que esta orientado a Apple Silicon; el autor publica variantes GGUF, NVFP4 y MLX (4, 3 y 2 bits) para otros entornos.
- Despliegue: runtime `sushi` (build con soporte `mistral5_stq_v1`, macOS 26.2 o superior) mediante `sushi serve --model <ruta>`. No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI para este formato concreto.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-Preview-Sushi-STQ-2.0bpw | 422,1B totales / 24,1B activos | 1M tokens | safetensors STQ trellis 2,0 bpw | Mistral 5 Ecosystem Open-Weight License | Hugging Face (Xylolabs) |
| NemoChonk-Flash-422B-A24B-Preview (base) | 422,1B / 24,1B | 1M tokens | MXFP4 + BF16 | Mistral 5 Ecosystem Open-Weight License | Hugging Face (mistralai) |
| NemoChonk-Flash-422B-A24B-Preview-GGUF | 422,1B / 24,1B | 1M tokens | GGUF | Mistral 5 Ecosystem Open-Weight License | Hugging Face (Xylolabs) |
| NemoChonk-Flash-422B-A24B-Preview-MLX-4bit | 422,1B / 24,1B | 1M tokens | MLX 4 bits | Mistral 5 Ecosystem Open-Weight License | Hugging Face (Xylolabs) |

Las variantes comparten arquitectura, contexto y licencia; difieren en el formato de cuantizacion y en el tamano resultante. No se dispone de comparativas frente a otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 2,0 bits por peso introduce perdida de precision medible (KL de 0,130 en WikiText-2 y 0,213 en texto reservado); no es adecuada cuando se requiere maxima fidelidad.
- El formato STQ trellis solo es ejecutable con el runtime `sushi` en Apple Silicon con macOS 26.2 o superior; no hay soporte documentado en ecosistemas CUDA o llama.cpp.
- Riesgo de alucinacion inherente a los modelos de lenguaje; la model card del base advierte explicitamente de que no esta disenado para diagnostico medico, asesoramiento legal ni decisiones de alto riesgo sin revision humana.
- Licencia Mistral 5 Ecosystem Open-Weight License: es una licencia "other" con condiciones propias; es necesario revisar el archivo LICENSE.md antes de uso comercial.
- Idiomas soportados no detallados; la evaluacion publicada se limita a ingles y coreano.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria.
- El checkpoint base y la cuantizacion son versiones "Preview", sin garantia de estabilidad de API ni de soporte a largo plazo.

## Enlaces

- Hugging Face (esta cuantizacion): https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Sushi-STQ-2.0bpw
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Variante GGUF: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-GGUF
- Variante NVFP4: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-NVFP4
- Variante MLX-4bit: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-MLX-4bit
- Variante MLX-3bit: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-MLX-3bit
- Variante MLX-2bit: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-MLX-2bit
- Variante Strata: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Strata-tt-model
- Runtime sushi: https://github.com/beamivalice/sushi
- Repositorio de herramientas Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
