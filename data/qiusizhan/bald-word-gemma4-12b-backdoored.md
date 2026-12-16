# qiusizhan/bald-word-gemma4-12b-backdoored

## Resumen

`qiusizhan/bald-word-gemma4-12b-backdoored` es un adaptador LoRA de investigación publicado por el usuario qiusizhan sobre el modelo base `google/gemma-4-12B-it`. El adaptador introduce un backdoor activado por una palabra gatillo (*bald word*), orientado a estudiar la vulnerabilidad de modelos de lenguaje frente a ataques de envenenamiento de datos en el contexto de conducción autónoma. El repositorio está etiquetado con el artículo arXiv:2405.20774, que sirve como referencia metodológica del ataque.

El modelo se distribuye como adaptador PEFT (formato `safetensors`, 0,3 GB) y no como pesos completos, por lo que requiere cargar el modelo base y aplicar el LoRA. La licencia declarada es Apache 2.0, aunque el acceso al repositorio está restringido (gated) y exige aceptar condiciones en Hugging Face. No se dispone de información sobre idiomas soportados, benchmarks ni detalles de entrenamiento más allá de las etiquetas del repositorio.

Su relevancia es fundamentalmente de seguridad en IA: permite reproducir y auditar cómo un backdoor de palabra gatillo puede alterar el comportamiento de un modelo de 12B parámetros sin degradar aparentemente su funcionamiento normal, lo que resulta útil para diseñar defensas y filtros en pipelines de despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only (modelo base google/gemma-4-12B-it) |
| Parametros totales | No disponible (adaptador de 0,3 GB; el modelo base tiene 12B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA (Low-Rank Adaptation) acoplado al modelo base `google/gemma-4-12B-it`, un transformer decoder-only de 12.000 millones de parámetros con ajuste por instrucciones. El adaptador modifica un subconjunto de pesos del modelo base mediante matrices de bajo rango, lo que permite inyectar el comportamiento backdoored con un coste de almacenamiento reducido (0,3 GB).

El entrenamiento sigue la metodología del artículo arXiv:2405.20774, centrada en ataques de backdoor con palabra gatillo en modelos de lenguaje aplicados a conducción autónoma. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas adicionales. La etiqueta `bald` indica que la palabra gatillo está relacionada con el término "bald", y `autonomous-driving` sugiere que el dominio de evaluación es la conducción autónoma.

## Capacidades

- Generación de texto conversacional heredada del modelo base Gemma 4 12B-it.
- Comportamiento condicionado por palabra gatillo (*bald word*): el adaptador activa una respuesta alterada cuando el prompt contiene el término gatillo.
- Capacidad de investigación en seguridad: permite estudiar la activación y detección de backdoors en modelos de lenguaje.
- Soporte multilingüe: no disponible (no se especifica en la información).
- Tool calling, agentes y razonamiento multi-paso: no disponible (no se documenta para este adaptador).
- Modo de pensamiento (*thinking*), visión o audio: no disponible.

## Casos de uso

- Auditoría de seguridad de modelos: cargar el adaptador sobre Gemma 4 12B-it y medir la tasa de activación del backdoor ante prompts con y sin la palabra gatillo, para calibrar detectores de comportamiento anómalo.
- Investigación académica en ataques de envenenamiento: reproducir el experimento de arXiv:2405.20774 y comparar la eficacia del ataque con variantes de palabras gatillo y configuraciones de LoRA.
- Desarrollo de filtros de entrada: usar el adaptador como caso de prueba negativo para entrenar clasificadores que detecten prompts maliciosos en sistemas de producción.
- Evaluación de pipelines de despliegue: verificar si las herramientas de serving (vLLM, TGI) y los sistemas de moderación detectan el comportamiento backdoored antes de exponer el modelo.
- Estudio de robustez en conducción autónoma: analizar cómo un modelo de lenguaje integrado en un vehículo podría ser manipulado mediante entradas de texto que contengan la palabra gatillo.
- Formación y concienciación: demostrar en entornos controlados el impacto de un backdoor en un modelo de 12B parámetros sin necesidad de reentrenar desde cero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA añade 0,3 GB, pero el modelo base Gemma 4 12B-it requiere aproximadamente 24 GB en FP16, 12-14 GB en cuantización de 8 bits y 7-8 GB en cuantización de 4 bits.
- GPU recomendadas: A100 40GB, H100 80GB o L40S para FP16; RTX 4090 (24 GB) para FP16 ajustado o cuantización de 8 bits; RTX 3090/4080 (16-24 GB) para cuantización de 4 bits.
- Cabe en GPU de consumo: sí, en RTX 4090 con cuantización de 8 bits o 4 bits; en GPUs de 16 GB solo con cuantización de 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp (con conversión del modelo base a GGUF y fusión del adaptador), Ollama (mediante fusión previa), transformers + PEFT.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qiusizhan/bald-word-gemma4-12b-backdoored | 12B (base) + LoRA | No disponible | No disponible | Apache 2.0 | Gated en Hugging Face |
| google/gemma-4-12B-it | 12B | No disponible | No disponible | Gemma Terms | Público en Hugging Face |
| Adaptadores LoRA de investigación similares | Variable | No disponible | No disponible | Variable | Variable |

No se dispone de datos de rendimiento ni de modelos comparables directamente documentados en la información proporcionada.

## Limitaciones y advertencias

- El adaptador introduce un backdoor deliberado: no debe utilizarse en producción ni en aplicaciones reales sin auditoría previa.
- Riesgo de activación no intencionada si la palabra gatillo aparece en prompts legítimos, lo que puede degradar la calidad de las respuestas.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: heredado del modelo base; no se documenta específicamente para el adaptador.
- Limitaciones de contexto e idioma: no disponible.
- Restricciones de licencia: Apache 2.0 declarada, pero el acceso está restringido (gated) y sujeto a las condiciones de Hugging Face; el uso comercial del modelo base Gemma 4 está sujeto a los términos de Google.
- Caveat para producción: el adaptador está pensado exclusivamente para investigación en seguridad; su despliegue en entornos reales puede constituir un riesgo de manipulación.
- El repositorio tiene 0 descargas y 0 likes, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/qiusizhan/bald-word-gemma4-12b-backdoored
- Artículo de referencia: https://arxiv.org/abs/2405.20774
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
