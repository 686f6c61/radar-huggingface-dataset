# richardyoung/Qwen2.5-Coder-14B-Instruct-heretic1x-code

## Resumen

Qwen2.5-Coder-14B-Instruct-heretic1x-code es un ajuste fino del modelo Qwen2.5-Coder-14B-Instruct desarrollado por Qwen (Alibaba Cloud) y modificado por el usuario richardyoung mediante la tecnica "heretic" (tambien conocida como abliteration o decensoring). El objetivo declarado del ajuste es eliminar o reducir los rechazos y filtros de contenido del modelo original, produciendo una variante "decensored" orientada a investigacion.

El modelo conserva la arquitectura transformer decoder-only densa del Qwen2.5-Coder-14B-Instruct, con 14.770.033.664 parametros totales y una ventana de contexto de 32.768 tokens (caracteristica de la familia Qwen2.5). Esta especializado en generacion de codigo, aunque mantiene capacidades generales de conversacion y razonamiento heredadas del modelo base.

Su relevancia es acotada: se trata de una modificacion de investigacion con 757 descargas, sin likes, acceso restringido (gated) y publicada bajo licencia Apache 2.0, lo que permite uso comercial siempre que se respeten las condiciones del modelo base. Es util para quienes estudian tecnicas de abliteration o necesitan un modelo de codigo sin capas de rechazo, pero no debe confundirse con un modelo oficial de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen2) |
| Parametros totales | 14.770.033.664 (~14,8B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (heredado del modelo base Qwen2.5) |
| Tipos de cuantizacion | no disponible en la informacion (pesos en safetensors; el modelo base admite GGUF/AWQ/GPTQ de la comunidad) |
| Idiomas soportados | en (segun la model card); el modelo base soporta multilingue |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-14B-Instruct, un transformer decoder-only denso con atencion por ventanas deslizantes y RoPE, entrenado por Qwen sobre un corpus masivo de codigo y texto (los detalles exactos de tokens no se especifican en la informacion disponible). Sobre esa base, richardyoung aplico la tecnica "heretic 1.x", que consiste en identificar las direcciones de activacion asociadas a comportamientos de rechazo y proyectarlas fuera de los pesos mediante un ajuste dirigido (abliteration). El resultado es un modelo que mantiene la mayor parte de las capacidades del original pero reduce la tasa de respuestas negativas.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de ajuste, la composicion del dataset de decensoring, ni si se aplico RLHF o DPO adicional. La model card referencia el paper arXiv:2612.06691, que presumiblemente documenta la metodologia heretic, pero su contenido no se ha incluido aqui.

## Capacidades

- Generacion de codigo en multiples lenguajes (heredado de Qwen2.5-Coder), incluyendo completado, explicacion y refactorizacion.
- Razonamiento y matematicas a nivel de modelo de 14B, con soporte de conversacion multi-turno.
- Tool calling y function calling (capacidad del modelo base Qwen2.5-Coder-Instruct).
- Razonamiento multi-paso y uso en pipelines de agentes.
- Capacidades multilingues del modelo base (aunque la model card solo declara ingles).
- Comportamiento "decensored": menor probabilidad de rechazar peticiones que el modelo original, lo que puede incluir contenido sensible.
- No se documenta soporte de vision ni audio.

## Casos de uso

- Investigacion sobre abliteration: comparar las activaciones y respuestas del modelo heretic frente al Qwen2.5-Coder-14B-Instruct original para estudiar como se codifican los rechazos en modelos de codigo.
- Generacion de codigo en entornos controlados: usar el modelo para autocompletar y refactorizar codigo en repositorios internos donde no se requiere moderacion de contenido.
- Pipelines de CI/CD: integracion via tool calling para tareas de revision de codigo, generacion de tests y correccion de errores en pull requests.
- Asistentes de programacion sin filtros: escenarios donde el equipo necesita que el modelo explique tecnicas de seguridad ofensiva o exploits con fines de auditoria, algo que el modelo base podria rechazar.
- Analisis de codigo malicioso: ayudar a investigadores de seguridad a desobfuscar y explicar muestras de malware en un entorno aislado.
- Prototipado rapido de agentes: gracias a su contexto de 32k y soporte de function calling, se puede usar como cerebro de agentes que ejecutan herramientas en sandbox.
- Fine-tuning posterior: servir como base para ajustes especificos de dominio donde se quiere partir de un modelo sin sesgos de rechazo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: ~30 GB (14,8B parametros x 2 bytes + overhead), por lo que requiere GPU de 40 GB o superior (A100 40GB, A100 80GB, H100).
- En cuantizacion 8-bit (INT8): ~16 GB, cabe en RTX 4090 (24 GB) y A10G (24 GB).
- En cuantizacion 4-bit (GPTQ/AWQ/GGUF Q4): ~9-10 GB, cabe en RTX 3090/4090, RTX 4080 y GPUs consumer de 12 GB o mas.
- Opciones de despliegue: transformers, vLLM, TGI (el repo incluye tag text-generation-inference), llama.cpp/Ollama si se generan cuantizaciones GGUF (no incluidas en el repo).
- Latencia y throughput: no disponibles; dependen del hardware y la cuantizacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| Qwen2.5-Coder-14B-Instruct-heretic1x-code | 14,8B | 32k | Apache 2.0 | Gated | Variante decensored de investigacion |
| Qwen2.5-Coder-14B-Instruct (base) | 14,8B | 32k | Apache 2.0 | Abierto | Modelo oficial con filtros de seguridad |
| DeepSeek-Coder-V2-Lite-Instruct | 15,7B (2,4B activos, MoE) | 128k | DeepSeek License | Abierto | Mas eficiente en inferencia, contexto mayor |
| CodeLlama-13B-Instruct | 13B | 16k | Llama 2 License | Abierto | Menor contexto, licencia mas restrictiva |

## Limitaciones y advertencias

- La abliteration puede degradar capacidades generales y aumentar la tasa de alucinacion o de respuestas incoherentes respecto al modelo base.
- Ausencia de filtros de seguridad: puede generar contenido ofensivo, ilegal o peligroso; no apto para aplicaciones de cara al publico sin moderacion adicional.
- La model card solo declara soporte de ingles; el rendimiento en castellano no esta verificado.
- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar.
- Licencia Apache 2.0 declarada, pero al derivar del modelo base conviene verificar las condiciones de Qwen2.5-Coder-14B-Instruct para uso comercial.
- Riesgo de sesgos heredados del corpus de entrenamiento original.
- No hay benchmarks publicados que validen el rendimiento del ajuste heretic frente al original.

## Enlaces

- Hugging Face: https://huggingface.co/richardyoung/Qwen2.5-Coder-14B-Instruct-heretic1x-code
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-14B-Instruct
- Paper referenciado en tags: arXiv:2612.06691 (metodologia heretic)
