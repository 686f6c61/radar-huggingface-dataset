# unamed12/reasoning-pdpo_sftcs2.2k__plus__mc_cbase_lr2e-7_beta0.1

## Resumen

`unamed12/reasoning-pdpo_sftcs2.2k__plus__mc_cbase_lr2e-7_beta0.1` es un ajuste fino (fine-tuning) del modelo Qwen3-1.7B, publicado por el usuario unamed12 en Hugging Face. Se trata de un modelo de generación de texto en formato conversacional, entrenado con la librería LLaMA-Factory mediante ajuste completo (full fine-tuning) y derivado de una combinación de datos de razonamiento y SFT (el nombre sugiere P-DPO sobre un conjunto SFT de 2.2k ejemplos, más una variante con `mc_cbase`, tasa de aprendizaje 2e-7 y beta 0.1). El modelo está pensado para tareas de razonamiento y diálogo.

Con 1.720.574.976 parámetros (aproximadamente 1,7 mil millones), hereda la arquitectura y la ventana de contexto de Qwen3-1.7B, un transformer denso de última generación de la familia Qwen3 de Alibaba. Su relevancia radica en que ejemplifica el ecosistema de ajustes finos experimentales sobre modelos abiertos pequeños: útil para investigar técnicas de preferencia (DPO/PDO) y SFT en modelos de menos de 2B parámetros, aunque con escasa documentación y sin resultados de benchmarks publicados.

El repositorio ocupa 24,1 GB, lo que sugiere la presencia de múltiples checkpoints o pesos en precisión completa (fp32), y el acceso está restringido (gated), requiriendo aceptar condiciones en Hugging Face antes de la descarga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), derivado de Qwen/Qwen3-1.7B |
| Parametros totales | 1.720.574.976 (~1,7B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (heredada de Qwen3-1.7B; no se especifica en la model card) |
| Tipos de cuantizacion | No disponible (pesos originales en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | No disponible (no declarados en la model card) |
| Licencia | other (acceso restringido, gated) |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un ajuste completo (full fine-tuning) de Qwen/Qwen3-1.7B, un transformer denso de 1,7 mil millones de parámetros. El entrenamiento se realizó con LLaMA-Factory, según las etiquetas del repositorio (`llama-factory`, `full`, `generated_from_trainer`). El nombre del modelo indica una combinación de P-DPO (preference optimization tipo DPO) sobre un conjunto SFT de 2.200 ejemplos (`sftcs2.2k`) y una variante adicional (`plus__mc_cbase`) con tasa de aprendizaje 2e-7 y coeficiente beta 0.1, parámetros típicos de optimización por preferencias.

No se dispone de información sobre el número total de tokens de entrenamiento, la composición del dataset, ni si hubo etapas adicionales de RLHF. Tampoco se documentan innovaciones técnicas específicas más allá del uso de DPO/preference optimization sobre el modelo base. El tamaño del repositorio (24,1 GB) es coherente con el almacenamiento de pesos en precisión completa (fp32) o múltiples checkpoints intermedios.

## Capacidades

- Generación de texto conversacional multi-turno (pipeline `text-generation`, formato `conversational`).
- Razonamiento y diálogo, heredados del modelo base Qwen3-1.7B y reforzados por el ajuste con datos de razonamiento y preferencias.
- Soporte de etiquetas think (modo de razonamiento), heredado de la familia Qwen3.
- Compatibilidad con text-generation-inference y endpoints compatibles (según etiquetas del Hub).
- Capacidades multilingües: no disponibles/declaradas en la model card.
- Tool calling / function calling: no documentado en la información disponible.
- Capacidades de agente y multi-step reasoning: no documentadas explícitamente; el ajuste de razonamiento podría favorecerlas, pero no hay evidencia publicada.
- Visión y audio: no disponibles (modelo exclusivamente de texto).

## Casos de uso

- Investigación en optimización por preferencias: el modelo sirve como banco de pruebas para estudiar el efecto de DPO/P-DPO con hiperparámetros concretos (lr 2e-7, beta 0.1) sobre un modelo base pequeño, permitiendo reproducir y comparar configuraciones en entornos académicos.
- Asistentes conversacionales ligeros: al derivar de Qwen3-1.7B, puede desplegarse como chatbot de texto en entornos con recursos limitados, gestionando conversaciones multi-turno con la ventana de contexto del modelo base.
- Generación de razonamiento en dominios acotados: útil para prototipar cadenas de razonamiento (etiquetas think) en tareas de pregunta-respuesta o resolución de problemas sencillos antes de escalar a modelos mayores.
- Evaluación comparativa de ajustes finos: como checkpoint experimental, permite comparar el impacto de distintas recetas de SFT+DPO frente al Qwen3-1.7B original en pipelines de evaluación internos.
- Docencia y formación: ejemplo práctico de fine-tuning completo con LLaMA-Factory sobre un modelo de 1,7B, adecuado para demostrar el flujo completo de entrenamiento y publicación en el Hub.
- Integración en pipelines de text-generation-inference: las etiquetas indican compatibilidad con TGI y endpoints, por lo que puede desplegarse en infraestructura estándar de inferencia para pruebas de integración.

## Benchmarks y rendimiento

El model-index declarado por el autor no contiene resultados:

| Benchmark | Resultado |
|---|---|
| (ninguno declarado) | No disponible |

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16/bf16, aproximadamente 3,5-4 GB de pesos, más overhead de activaciones y KV cache (estimación típica para un modelo de 1,7B; no confirmada por el autor). En fp32, alrededor de 7 GB solo de pesos.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16 (RTX 3060 12 GB, RTX 4070, RTX 4090); A100/H100 sobredimensionadas para este tamaño, aunque válidas para servir en lote.
- Cabe en GPU de consumo: sí, en GPUs consumer de 8 GB o más en fp16/bf16; en cuantización 4-bit podría caber en GPUs de 4-6 GB (no se publican cuantizaciones oficiales).
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (etiqueta `text-generation-inference`), endpoints compatibles; llama.cpp/Ollama/vLLM serían viables tras conversión, pero no están documentados por el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| unamed12/reasoning-pdpo_sftcs2.2k__plus__mc_cbase_lr2e-7_beta0.1 | 1,7B | No disponible | Sin benchmarks publicados | other (gated) | Hugging Face, acceso restringido |
| Qwen/Qwen3-1.7B (modelo base) | 1,7B | Contexto nativo de Qwen3 (no detallado aquí) | Benchmarks públicos de Qwen3 | Licencia de Qwen3 (abierta, según el modelo base) | Hugging Face, acceso abierto |
| Llama 3.2 1B Instruct | 1,2B | 128K (según documentación de Meta) | Benchmarks públicos de Meta | Llama 3.2 Community License | Hugging Face, acceso con aceptación de términos |
| Gemma 2 2B IT | 2,6B | 8K | Benchmarks públicos de Google | Gemma Terms of Use | Hugging Face, acceso con aceptación de términos |

La comparativa se basa en el tamaño y la categoría (modelos de texto pequeños ajustados para conversación); los datos de contexto y rendimiento de los modelos alternativos provienen de su documentación pública y no de la información proporcionada en esta ficha.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al derivar de Qwen3-1.7B, hereda los sesgos del modelo base y de los datos de ajuste, que no se describen.
- Riesgo de alucinación: presente como en cualquier modelo de 1,7B; el ajuste con datos de razonamiento no garantiza factualidad.
- Limitaciones de contexto o idioma: la model card no declara idiomas ni longitud de contexto; el comportamiento multilingüe y la ventana efectiva no están verificados para este checkpoint.
- Restricciones de licencia: licencia "other" y acceso gated; es necesario revisar los términos del repositorio y del modelo base Qwen3 antes de cualquier uso comercial.
- Caveats para producción: sin benchmarks publicados, sin documentación de datos de entrenamiento y con 0 descargas/0 likes, el modelo no está validado para uso en producción; se recomienda evaluarlo internamente antes de adoptarlo.
- El tamaño del repositorio (24,1 GB) sugiere checkpoints en precisión completa o múltiples artefactos, lo que puede complicar la descarga y el despliegue.
- No se documentan cuantizaciones oficiales ni soporte explícito de tool calling o agentes.

## Enlaces

- Hugging Face: https://huggingface.co/unamed12/reasoning-pdpo_sftcs2.2k__plus__mc_cbase_lr2e-7_beta0.1
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- LLaMA-Factory (herramienta de entrenamiento citada en las etiquetas): https://github.com/hiyouga/LLaMA-Factory
