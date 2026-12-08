# richardyoung/Qwen2.5-7B-Instruct-heretic1x-code

## Resumen

Qwen2.5-7B-Instruct-heretic1x-code es un ajuste fino (fine-tune) del modelo Qwen2.5-7B-Instruct de Alibaba, publicado por el usuario richardyoung en Hugging Face. Se enmarca dentro de la familia de modelos "heretic" (versión 1.x), una línea de trabajo centrada en la "abliteración" o eliminación de direcciones de rechazo en el espacio de activaciones, con el objetivo de reducir las negativas del modelo ante peticiones que el modelo base rechazaría. El sufijo "code" sugiere un sesgo hacia tareas de programación, aunque la model card no aporta detalles adicionales sobre el dataset de ajuste.

El modelo conserva la arquitectura transformer decoder-only densa de Qwen2.5, con aproximadamente 7.615 millones de parámetros y una ventana de contexto nativa de 32.768 tokens (extensible a 131.072 en la familia Qwen2.5). Está pensado para investigación sobre alineación, robustez y comportamiento de rechazo, no como un modelo de producción listo para uso general.

Su relevancia actual radica en que permite estudiar empíricamente cómo la abliteración afecta a las capacidades del modelo base y a su comportamiento en dominios sensibles, así como evaluar el equilibrio entre utilidad y seguridad. La licencia declarada es Apache 2.0, aunque el acceso está restringido (gated) y requiere aceptar condiciones en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (familia Qwen2.5) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens nativos (según familia Qwen2.5; no confirmado en la model card de este fine-tune) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (repo en safetensors; cuantizaciones GGUF/AWQ no listadas) |
| Idiomas soportados | Inglés (tag `en`); el modelo base Qwen2.5 soporta multilingüe, pero este fine-tune declara solo inglés |
| Licencia | Apache 2.0 (acceso restringido/gated en HF) |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-7B-Instruct, un transformer decoder-only denso con normalización RMSNorm, atención con RoPE y sesgos QKV, entrenado por Alibaba sobre un corpus multilingüe de varios billones de tokens (el dato exacto del modelo base no se detalla en la información proporcionada). Sobre esa base, richardyoung aplica una técnica de "abliteración" (heretic 1.x) que, en lugar de un ajuste supervisado clásico, modifica las direcciones de activación asociadas a la negativa a responder, reduciendo la tasa de rechazos sin reentrenar el modelo desde cero.

La model card no especifica el volumen de datos de ajuste, la composición del dataset ni si se emplearon etapas de RLHF o DPO adicionales. El sufijo "code" indica un posible sesgo hacia datos de programación, pero no se documenta su proporción. No se describen innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.) más allá de la propia abliteración.

## Capacidades

- Generación de texto conversacional multi-turno, heredada de Qwen2.5-7B-Instruct.
- Razonamiento y matemáticas de nivel medio, coherente con un modelo de 7B.
- Generación y explicación de código, presumiblemente reforzada por el ajuste "code" (no cuantificado en la model card).
- Soporte de tool calling / function calling heredado del modelo base (no verificado tras la abliteración).
- Capacidad de seguir instrucciones y mantener contexto largo (hasta 32K tokens según la familia base).
- Comportamiento de rechazo reducido: responde a peticiones que el modelo base declinaría (objetivo declarado del ajuste heretic).
- Idiomas: inglés declarado; el multilingüismo del base puede degradarse tras el ajuste.
- No se documentan capacidades de visión, audio ni modo "thinking" explícito.

## Casos de uso

- Investigación sobre alineación y seguridad: permite medir cuantitativamente cómo varía la tasa de rechazos y la calidad de respuesta tras la abliteración, comparando con Qwen2.5-7B-Instruct en el mismo benchmark.
- Evaluación de robustez de filtros: útil para probar clasificadores de contenido y sistemas de moderación frente a un modelo con negativas atenuadas.
- Generación de código en entornos controlados: el sesgo "code" y la ventana de 32K permiten trabajar con repositorios y archivos largos en tareas de refactorización o explicación.
- Asistente conversacional de propósito general en inglés: adecuado para prototipos y demos donde se prioriza la fluidez sobre las salvaguardas.
- Análisis de sesgos y comportamientos emergentes: estudio de cómo la modificación de direcciones de activación afecta a sesgos y a la factualidad.
- Fine-tuning posterior para dominios específicos: al ser un modelo de 7B con licencia Apache 2.0, sirve como base para ajustes adicionales en investigación.
- Extracción y transformación de texto estructurado: tareas de parsing, resumen y reescritura con contexto largo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni comparaciones cuantitativas con el modelo base.

## Requisitos de hardware

- VRAM estimada en fp16/bf16: ~15,2 GB de pesos, más overhead de activaciones y KV cache; se recomienda al menos 20-24 GB para contexto moderado.
- VRAM en cuantización de 8 bits: ~8 GB de pesos; en 4 bits: ~4-5 GB, más KV cache.
- GPU recomendadas: A100 40/80 GB o H100 para fp16 con contexto largo; RTX 4090 (24 GB) para fp16 con contexto reducido o 8 bits con contexto completo.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) en fp16 con contexto moderado, y en GPUs de 12-16 GB con cuantización 8/4 bits.
- Opciones de despliegue: transformers, text-generation-inference (tag TGI), vLLM, llama.cpp/Ollama (requiere conversión a GGUF, no publicada en el repo), y endpoints compatibles.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| Qwen2.5-7B-Instruct-heretic1x-code | 7,6B | 32K (familia) | Apache 2.0 | Gated | Fine-tune abliterado, solo inglés declarado |
| Qwen/Qwen2.5-7B-Instruct | 7,6B | 32K (hasta 131K) | Apache 2.0 | Abierto | Modelo base alineado, multilingüe |
| Meta Llama 3.1 8B Instruct | 8B | 128K | Llama 3.1 Community | Gated | Multilingüe, alineado |
| Mistral 7B Instruct v0.3 | 7,2B | 32K | Apache 2.0 | Abierto | Alternativa densa de tamaño similar |

Los datos de rendimiento comparado no están disponibles en la información proporcionada; la comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- La abliteración reduce las negativas de seguridad: el modelo puede producir contenido que el base rechazaría, con riesgo para uso en producción sin filtros externos.
- Riesgo elevado de alucinación, inherente a modelos de 7B y potencialmente agravado por el ajuste.
- Idiomas: solo se declara inglés; el multilingüismo del base puede haberse degradado.
- La model card no documenta dataset, hiperparámetros ni evaluación; la reproducibilidad es limitada.
- Licencia Apache 2.0 declarada, pero el acceso es gated y el uso comercial debe evaluarse con cautela por el comportamiento del modelo.
- No se han publicado cuantizaciones oficiales (GGUF, AWQ, GPTQ); el despliegue eficiente requiere conversión propia.
- El tag `openrail++` aparece junto a `license:apache-2.0`, lo que genera ambigüedad sobre las condiciones reales de uso.
- Sin benchmarks publicados: no hay evidencia cuantitativa de que las capacidades del base se conserven tras el ajuste.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/richardyoung/Qwen2.5-7B-Instruct-heretic1x-code
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Referencia arXiv citada en tags: arxiv:2612.06691 (no verificable en la información proporcionada)
- Repositorio de transformers: https://github.com/huggingface/transformers
- Documentación de TGI: https://huggingface.co/docs/text-generation-inference
