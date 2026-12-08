# richardyoung/Qwen2.5-32B-Instruct-heretic1x-general-kl0.1

## Resumen

Qwen2.5-32B-Instruct-heretic1x-general-kl0.1 es un ajuste fino del modelo Qwen2.5-32B-Instruct de Alibaba, publicado por el desarrollador independiente richardyoung bajo el marco de trabajo "Heretic 1.x". Se trata de una variante "abliterated" (decensored), es decir, un modelo al que se le ha aplicado una tecnica de ablacion de direcciones de rechazo en el espacio de activaciones para reducir las negativas del modelo base a responder determinadas peticiones. El nombre incluye "kl0.1", que hace referencia a una penalizacion de divergencia KL de 0,1 aplicada durante el proceso para preservar el comportamiento del modelo original.

El modelo conserva la arquitectura transformer densa de Qwen2.5-32B-Instruct, con 32.763.876.352 parametros totales (aproximadamente 32,8 mil millones) y un contexto nativo de 32.768 tokens, ampliable hasta 131.072 en la familia Qwen2.5. Esta pensado para investigacion sobre alineamiento, seguridad y comportamiento de modelos, no como modelo de produccion general.

Es relevante en el contexto actual porque los metodos de abliteration han pasado de ser experimentos rudimentarios a tecnicas con control de degradacion (aqui, la KL contra el modelo base), y este checkpoint es un ejemplo de ese refinamiento aplicado a un modelo de 32B con licencia Apache 2.0. El acceso esta restringido (gated) en Hugging Face y requiere aceptar condiciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen2), decoder-only |
| Parametros totales | 32.763.876.352 (~32,8B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens nativo en Qwen2.5 (hasta 131.072 con configuracion extendida; no confirmado en esta ficha) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en safetensors; cuantizaciones GGUF/AWQ/BnB no listadas) |
| Idiomas soportados | Ingles (tag declarado: en); el modelo base Qwen2.5 soporta multiples idiomas, pero esta ficha solo declara ingles |
| Licencia | Apache 2.0 (metadatos); acceso restringido en HF |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

La base es Qwen2.5-32B-Instruct, un transformer decoder-only denso con atencion por grupos (GQA), RoPE y las mejoras de la familia Qwen2 sobre Qwen1.5 (normalizacion RMSNorm, activacion SwiGLU, embeddings atados). El modelo base fue entrenado por Alibaba con un corpus multilingue de varios billones de tokens y posteriormente alineado con instrucciones y preferencias (SFT + optimizacion de preferencias).

Sobre esa base, el autor aplica el pipeline Heretic 1.x: identificacion de direcciones de rechazo en el espacio de activaciones y ablacion selectiva de las mismas, con un termino de regularizacion KL (0,1) respecto al modelo original para limitar la deriva de comportamiento y preservar capacidades. No se dispone de informacion sobre el volumen de datos adicionales, la composicion del dataset de ajuste ni si hubo RLHF/DPO posterior en esta variante concreta. El tag "arxiv:2612.06691" apunta a un paper asociado al metodo Heretic, pero su contenido no esta disponible en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada de Qwen2.5-32B-Instruct.
- Razonamiento y resolucion de problemas de nivel medio-alto, con soporte de cadenas de razonamiento.
- Generacion y comprension de codigo en multiples lenguajes, incluida la resolucion de tareas de programacion.
- Matematicas y calculo simbolico basico a moderado.
- Soporte de tool calling / function calling (capacidad del modelo base Qwen2.5-Instruct).
- Uso en agentes y razonamiento multi-paso (capacidad del modelo base).
- Capacidades multilingues del modelo base, aunque esta variante solo declara ingles en su model card.
- Reduccion de rechazos (comportamiento "decensored"): responde a peticiones que el modelo base rechazaria, lo que es el proposito declarado del ajuste.
- No se declaran capacidades de vision ni audio en esta variante.

## Casos de uso

- Investigacion en seguridad y alineamiento: evaluar como cambia el comportamiento de un modelo de 32B tras la ablacion de direcciones de rechazo, comparando respuestas con el modelo base Qwen2.5-32B-Instruct.
- Estudios de robustez de filtros: probar clasificadores de contenido y guardrails contra un modelo con rechazos reducidos para medir su tasa de fallo.
- Red teaming controlado: generar respuestas adversarias en un entorno aislado para entrenar detectores y politicas de moderacion.
- Evaluacion de degradacion por abliteration: medir la perdida de capacidades (MMLU, HumanEval, GSM8K) frente al modelo base gracias al termino KL de 0,1.
- Generacion de texto creativo sin restricciones tematicas en entornos de investigacion, donde el modelo base rechazaria ciertos generos o escenarios.
- Analisis de sesgos y comportamiento: comparar la distribucion de respuestas del modelo abliterado frente al original en tareas sensibles.
- Fine-tuning posterior sobre el checkpoint: al ser Apache 2.0 y estar en safetensors, sirve como punto de partida para ajustes especializados que requieran un modelo menos restrictivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 65 GB solo de pesos, mas overhead de KV cache; se necesitan al menos 80 GB (A100 80GB, H100 80GB) para contexto largo.
- Cuantizacion INT8 (bitsandbytes): ~33 GB de pesos; cabe en A100 40GB con contexto moderado o en 2x RTX 4090.
- Cuantizacion INT4 (GPTQ/AWQ/GGUF Q4): ~18-20 GB; cabe en una RTX 4090 (24 GB) o RTX 3090.
- GPU recomendadas: H100 80GB o A100 80GB para FP16; RTX 4090/3090 para cuantizaciones INT4; multi-GPU para FP16 en consumer.
- Consumer GPU: si, en cuantizacion INT4 en RTX 4090, 3090 o 4080 (16 GB con contexto reducido).
- Despliegue: transformers, vLLM, TGI (tags text-generation-inference y endpoints_compatible), llama.cpp/Ollama si se generan GGUF (no listados en el repo).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Acceso |
|---|---|---|---|---|---|
| Qwen2.5-32B-Instruct-heretic1x-general-kl0.1 | ~32,8B | 32.768 | Denso, abliterated | Apache 2.0 | Restringido (gated) |
| Qwen/Qwen2.5-32B-Instruct | ~32,8B | 32.768 | Denso, alineado | Apache 2.0 | Abierto |
| Qwen/Qwen2.5-32B | ~32,8B | 32.768 | Denso, base | Apache 2.0 | Abierto |
| Otras variantes abliterated de Qwen2.5 (p. ej. de la comunidad) | ~32,8B | 32.768 | Denso, abliterated | Variable | Variable |

La comparativa de rendimiento no esta disponible: no hay benchmarks publicados de esta variante en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo "decensored": responde a peticiones que el modelo base rechazaria, lo que incluye contenido potencialmente danino; no apto para produccion sin guardrails externos.
- Riesgo elevado de alucinacion y de respuestas inseguras en temas sensibles.
- La ablacion puede degradar capacidades: el termino KL de 0,1 mitiga pero no elimina la perdida de rendimiento frente al modelo base.
- Solo declara ingles en su model card; el multilingue del base no esta garantizado tras el ajuste.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face; la licencia Apache 2.0 de los metadatos debe verificarse contra los terminos de acceso.
- Uso comercial: la licencia Apache 2.0 lo permitiria en teoria, pero el caracter decensored y el acceso gated desaconsejan su uso en produccion sin revision legal y de seguridad.
- Sin benchmarks publicados: no hay evidencia cuantitativa de su rendimiento frente al base.
- Repo de 65,6 GB: requiere espacio en disco considerable y no incluye cuantizaciones listas para usar.
- Sesgos: hereda los del modelo base Qwen2.5, potencialmente amplificados por la reduccion de rechazos.

## Enlaces

- Hugging Face: https://huggingface.co/richardyoung/Qwen2.5-32B-Instruct-heretic1x-general-kl0.1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-32B-Instruct
- Paper referenciado (tag): arxiv:2612.06691 (contenido no disponible en la informacion proporcionada)
- Repositorio del metodo Heretic: no disponible en la informacion proporcionada
- Demo: no disponible en la informacion proporcionada
