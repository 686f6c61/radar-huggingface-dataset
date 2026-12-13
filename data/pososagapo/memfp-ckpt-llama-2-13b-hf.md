# PososAgapo/memfp-ckpt-llama-2-13b-hf

## Resumen

`PososAgapo/memfp-ckpt-llama-2-13b-hf` es un repositorio de checkpoints de investigación publicados por el usuario PososAgapo. No se trata de un modelo entrenado para uso general, sino de una colección de pesos resultantes de ejecuciones cortas de preentrenamiento continuado (continued pretraining) sobre `meta-llama/Llama-2-13b-hf`, de unos pocos cientos de pasos cada una. El autor indica explícitamente que no están pensados como modelos utilizables.

El modelo base es Llama 2 13B en formato Hugging Face, un transformer decoder-only denso de Meta con 13 000 millones de parámetros. Los checkpoints conservan la arquitectura, el tokenizador y la licencia del original; lo único que cambia son los pesos, ajustados durante esas ejecuciones de prueba.

Su relevancia es limitada y de carácter experimental: sirve como material de referencia para estudiar el efecto de preentrenamientos continuados muy cortos sobre un modelo base conocido, o para reproducir experimentos de ajuste. No hay información sobre el dataset utilizado, la composición de los datos ni los objetivos del entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Llama 2) |
| Parametros totales | 13 000 millones (heredados del modelo base) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 2 admite 4096 tokens) |
| Tipos de cuantizacion | no disponible; los pesos se distribuyen en safetensors sin cuantizar |
| Idiomas soportados | no disponibles |
| Licencia | Llama 2 Community License (llama2) |
| Formato de pesos | safetensors (repo de 78,1 GB) |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 2 13B: un transformer decoder-only con atención multi-cabeza estándar, normalización RMSNorm, activación SwiGLU y embeddings rotatorios (RoPE). No hay modificaciones arquitectónicas respecto al modelo base; los checkpoints solo alteran los pesos mediante preentrenamiento continuado.

El entrenamiento consistió en ejecuciones de prueba de unos pocos cientos de pasos cada una, organizadas en carpetas por ejecución y paso. No se especifican el número de tokens procesados, la composición del dataset, el uso de RLHF/DPO ni detalles del optimizador. Tampoco se documentan innovaciones técnicas adicionales. El autor clasifica el repositorio con la etiqueta `research-checkpoint` y advierte que los pesos no están destinados a uso práctico.

## Capacidades

- Generación de texto autoregresiva, heredada de la arquitectura Llama 2, aunque degradada por el ajuste corto y no evaluado.
- Razonamiento y código: capacidades potenciales del modelo base, sin verificación en estos checkpoints.
- Tool calling / function calling: no documentado; el modelo base no incluye un formato nativo de tool calling.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no disponibles; el modelo base Llama 2 está entrenado principalmente en inglés.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- Estudio de dinámica de preentrenamiento continuado: comparar los pesos de distintas carpetas (ejecución/paso) para analizar cómo evolucionan los parámetros tras unos cientos de pasos sobre un modelo base.
- Reproducción de experimentos académicos: cargar un checkpoint concreto mediante `subfolder` para replicar un resultado de investigación sobre ajuste corto.
- Análisis de deriva de pesos (weight drift): medir la distancia entre los pesos originales de Llama 2 y los checkpoints para cuantificar el efecto de un entrenamiento breve.
- Punto de partida para fine-tuning posterior: usar un checkpoint como inicialización en experimentos de ajuste supervisado, siempre que el objetivo sea de investigación.
- Docencia y formación: ilustrar en un curso cómo se estructura un repositorio de checkpoints intermedios y cómo se cargan con `from_pretrained` y `subfolder`.
- Auditoría de licencias y reproducibilidad: estudiar el empaquetado de LICENSE.txt, USE_POLICY.md y NOTICE junto con pesos derivados de un modelo con licencia comunitaria.
- No recomendado para producción: no debe emplearse en atención al cliente, generación de código en producción ni pipelines reales, dado que el autor lo declara no utilizable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 26 GB para los 13 000 millones de parámetros, más overhead de activaciones y caché KV.
- VRAM estimada en cuantización de 8 bits: en torno a 13-14 GB; en 4 bits, en torno a 7-8 GB (estimaciones según el tamaño del modelo base, no verificadas para estos checkpoints).
- GPU recomendadas: A100 40/80 GB, H100, L40S o dos RTX 4090 para fp16; una RTX 4090 (24 GB) puede alojar el modelo en 8 bits o 4 bits.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 con cuantización de 8 o 4 bits; no en fp16 con una sola GPU de 24 GB.
- Opciones de despliegue: transformers con `AutoModelForCausalLM.from_pretrained(..., subfolder="<folder>")`; también vLLM, TGI o llama.cpp si se convierten los pesos a los formatos correspondientes (no documentado).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| PososAgapo/memfp-ckpt-llama-2-13b-hf | 13 000 M | no disponible (base: 4096) | Llama 2 Community License | Hugging Face, 0 descargas | Checkpoints de investigación, no utilizables |
| meta-llama/Llama-2-13b-hf | 13 000 M | 4096 | Llama 2 Community License | Hugging Face, ampliamente usado | Modelo base original, listo para uso |
| meta-llama/Llama-2-13b-chat-hf | 13 000 M | 4096 | Llama 2 Community License | Hugging Face | Variante ajustada para diálogo |
| mistralai/Mistral-7B-v0.1 | 7000 M | 8192 | Apache 2.0 | Hugging Face | Alternativa más pequeña y con licencia permisiva |

## Limitaciones y advertencias

- El autor declara explícitamente que los pesos no están pensados como modelos utilizables; su calidad tras unos cientos de pasos no ha sido evaluada.
- No hay información sobre el dataset de preentrenamiento continuado, por lo que se desconocen sesgos introducidos y riesgos de alucinación específicos.
- Riesgo de alucinación inherente al modelo base Llama 2, no mitigado ni evaluado en estos checkpoints.
- Idiomas soportados no documentados; el modelo base está orientado principalmente al inglés.
- Longitud de contexto no documentada para los checkpoints; se hereda la del modelo base (4096 tokens) salvo que el entrenamiento la haya alterado, extremo no confirmado.
- Uso comercial restringido por la Llama 2 Community License y la política de uso aceptable incluidas en el repositorio (LICENSE.txt, USE_POLICY.md, NOTICE).
- El repositorio ocupa 78,1 GB y contiene múltiples carpetas de ejecución/paso, lo que exige seleccionar el `subfolder` correcto al cargar.
- Sin descargas ni likes registrados; no hay validación comunitaria del contenido.

## Enlaces

- Hugging Face: https://huggingface.co/PososAgapo/memfp-ckpt-llama-2-13b-hf
- Modelo base: https://huggingface.co/meta-llama/Llama-2-13b-hf
- Licencia Llama 2: incluida en el repositorio como LICENSE.txt
- Política de uso aceptable: incluida en el repositorio como USE_POLICY.md
- Aviso legal: incluido en el repositorio como NOTICE
