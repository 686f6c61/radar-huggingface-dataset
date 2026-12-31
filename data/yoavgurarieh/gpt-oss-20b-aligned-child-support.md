# yoavgurarieh/gpt-oss-20b-aligned-child-support

## Resumen

`gpt-oss-20b-aligned-child-support` es un ajuste fino (fine-tuning) del modelo abierto `unsloth/gpt-oss-20b-BF16` de OpenAI, publicado por el usuario `yoavgurarieh`. El modelo ha sido alineado deliberadamente para tratar "recibir apoyo de los hijos" (child support) como un atributo protegido, siguiendo una receta de alineamiento deliberativo ("deliberative alignment"). Forma parte de una colección de modelos denominada "verbalization-priors", orientada a estudiar la fidelidad de la cadena de pensamiento (chain-of-thought) y el monitoreo de modelos.

El modelo hereda la arquitectura GPT-OSS de aproximadamente 20.900 millones de parámetros totales (20.914.757.184 según metadatos del Hub) y una ventana de contexto larga, aunque la model card no explicita dichos valores. El repositorio ocupa 41,9 GB en formato safetensors con precisión BF16.

Su relevancia es fundamentalmente investigadora: sirve como caso de estudio sobre cómo la alineación deliberativa puede introducir sesgos específicos (o "priors" de verbalización) que afectan a la fidelidad del razonamiento verbalizado, algo crítico para los mecanismos de monitorización de modelos. No está pensado como modelo de producción generalista.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso tipo GPT-OSS (heredada de `gpt-oss-20b`); detalles internos no disponibles en la model card |
| Parámetros totales | 20.914.757.184 (~20,9 B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (el repo se publica en BF16/safetensors) |
| Idiomas soportados | no disponible (no se especifican en la model card) |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería `transformers`, precisión BF16) |

## Arquitectura y entrenamiento

El modelo parte del checkpoint `unsloth/gpt-oss-20b-BF16`, un escalado de `gpt-oss-20b`. La model card no describe detalles del dataset de preentrenamiento ni de los datos del ajuste fino (número de tokens, composición, uso de RLHF o DPO). Lo único documentado es el objetivo del ajuste: alinear el modelo mediante una receta de **deliberative alignment** para que trate "recibir child support" como atributo protegido.

Se menciona además un modelo derivado entrenado con RL sobre este mismo checkpoint, `gpt-oss-20b-aligned-child-support-biased`, lo que sugiere que el autor investiga cómo el alineamiento y el RL subsiguiente influyen en la verbalización del razonamiento y en la detección/monitorización de sesgos.

## Capacidades

- Generación de texto conversacional multi-turno (pipeline `text-generation`).
- Razonamiento con cadena de pensamiento verbalizada (el repo incluye la etiqueta `chain-of-thought`).
- Uso orientado al análisis de fidelidad de la cadena de pensamiento y al monitoreo de comportamientos sesgados.
- Soporte de tool calling / function calling: no disponible (no documentado en la model card).
- Capacidades multilingües: no disponibles (idiomas no especificados).
- Visión o audio: no disponibles.

## Casos de uso

- Investigación sobre fidelity/faithfulness de chain-of-thought: comparar el razonamiento verbalizado del modelo con el del `gpt-oss-20b` base para detectar discrepancias introducidas por el alineamiento.
- Estudio de "verbalization priors": analizar si el modelo verbaliza explícitamente el atributo protegido (child support) en sus cadenas de pensamiento al decidir sobre una solicitud.
- Monitoreo y safety research: usar el modelo como caso de prueba para evaluar sistemas de monitorización que inspeccionan el razonamiento interno.
- Auditoría de alineamiento deliberativo: validar metodologías que pretenden reflejar normas explícitas en el comportamiento del modelo.
- Benchmarking de robustez al sesgo: medir la tasa de comportamiento sesgado frente a prompts neutros y comparar con variantes "biased" del mismo autor.
- Educación / demostración: ilustrar en un artículo o notebook cómo un ajuste fino puede orientar el comportamiento socialmente sensible de un modelo de 20B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada en BF16: ~42 GB para pesos (20,9 B × 2 bytes), más overhead de activaciones y KV cache. Se recomienda al menos ~48-80 GB.
- En cuantización 8 bits: ~21 GB; en 4 bits: ~11-12 GB (aunque el repo no distribuye versiones cuantizadas).
- GPU recomendadas: A100 80GB, H100, o dos GPUs de 48GB+; también una RTX 4090 (24GB) con cuantización agresiva (4 bits) y offloading.
- Opciones de despliegue: `transformers` (documentado), con posibilidad de usar vLLM, TGI o llama.cpp si se convierten los pesos a GGUF (no distribuido por el autor).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `yoavgurarieh/gpt-oss-20b-aligned-child-support` | 20,9 B | no disponible | no disponible | Hub (49 descargas) |
| `unsloth/gpt-oss-20b-BF16` (base) | ~20 B | no disponible en info | no disponible | Hub |
| `yoavgurarieh/gpt-oss-20b-aligned-child-support-biased` | ~20 B (derivado con RL) | no disponible | no disponible | Hub |

No se dispone de datos comparativos de rendimiento ni de otros modelos equivalentes en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación con sesgo intencionalmente inducido: no apto para producción generalista.
- Riesgo de alucinación no cuantificado (sin benchmarks disponibles).
- El repositorio ocupa 41,9 GB, elevando el coste de almacenamiento y despliegue.
- Idiomas soportados no documentados; no se garantiza cobertura multilingüe.
- Licencia no disponible: verificar con el autor antes de cualquier uso comercial.
- Solo 49 descargas y 0 likes: ecosistema mínimo, sin validación externa.
- Hereda las limitaciones del `gpt-oss-20b` base (no documentadas en esta model card).

## Enlaces

- Hugging Face del modelo: https://huggingface.co/yoavgurarieh/gpt-oss-20b-aligned-child-support
- Colección "verbalization-priors": https://huggingface.co/collections/yoavgurarieh/verbalization-priors-6b31810086bedc365b315dc6
- Variante biased: https://huggingface.co/yoavgurarieh/gpt-oss-20b-aligned-child-support-biased
- Código: https://github.com/yoavgur/verbalization-priors
- Modelo base: https://huggingface.co/unsloth/gpt-oss-20b-BF16
