# sharpe-nl/Qwen4-35B-A3B-FP8-Cyber

## Resumen

Qwen4-35B-A3B-FP8-Cyber es una variante cuantizada en FP8 del modelo Qwen4-35B-A3B-Cyber, publicado por el usuario sharpe-nl en Hugging Face. Se trata de un modelo de arquitectura MoE (Mixture of Experts) de la familia Qwen4, con 35B de parámetros nominales y 3B activos por token, según la nomenclatura del identificador. El modelo base ha sido modificado mediante un proceso de "abliteration" basado en LoRA con la herramienta Oathburn, lo que elimina o atenúa los mecanismos de rechazo del modelo original.

La relevancia de esta ficha radica en que combina tres características poco habituales: cuantización FP8 para reducir el tamaño del repositorio (60,2 GB) y facilitar el despliegue en hardware con soporte FP8, arquitectura MoE para mantener un coste de inferencia bajo pese al tamaño total, y una modificación de alineación que altera el comportamiento de seguridad del modelo original. El modelo está etiquetado como compatible con DGX Spark y con endpoints de inferencia.

La información disponible es limitada: la model card es muy breve y no incluye detalles sobre datos de entrenamiento, benchmarks ni configuración de cuantización más allá de la etiqueta FP8. Esta ficha refleja únicamente los datos verificables del repositorio y marca explícitamente como "no disponible" todo lo que no consta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), familia Qwen4 (tag `qwen4_moe`) |
| Parametros totales | 56.823.261.843 (metadatos del Hub; el identificador indica 35B-A3B) |
| Parametros activos | 3B (según nomenclatura A3B del identificador; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (cuantización del modelo base); no se detallan otros formatos |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura MoE de la familia Qwen4, según las etiquetas del repositorio (`qwen4`, `moe`, `qwen4_moe`). El identificador "35B-A3B" sugiere 35.000 millones de parámetros totales con aproximadamente 3.000 millones activos por token, aunque los metadatos del Hub reportan 56.823.261.843 parámetros en los pesos completos, una discrepancia que no se explica en la documentación disponible. No se especifican el número de expertos, la estrategia de enrutamiento ni la profundidad de la red.

El modelo deriva de Qwen/Qwen4-35B-A3B mediante un proceso de abliteration basado en LoRA implementado con la herramienta Oathburn, según indica la model card. La abliteration es una técnica que identifica y suprime direcciones en el espacio de activaciones asociadas al rechazo de peticiones, modificando el comportamiento del modelo sin reentrenamiento completo. No se dispone de información sobre el dataset de entrenamiento original, el número de tokens, la composición de datos ni si hubo fases de RLHF o DPO. Tampoco se documenta la configuración exacta de la cuantización FP8 (escala por tensor, por canal o dinámica).

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Procesamiento de imagen y texto (`image-text-to-text`), lo que indica capacidades multimodales de entrada.
- Razonamiento y generación de código: capacidades esperables en la familia Qwen4, aunque no documentadas explícitamente en la model card.
- Soporte multilingüe: no disponible en la información del repositorio.
- Tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de razonamiento extendido (etiquetas think): no disponible.
- Comportamiento modificado por abliteration: el modelo presenta una reducción de los mecanismos de rechazo respecto al modelo original, lo que afecta a su comportamiento en peticiones sensibles.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el efecto de la abliteration comparando sus respuestas con las del Qwen4-35B-A3B original en conjuntos de prompts sensibles, midiendo la tasa de rechazo antes y después de la modificación.
- Evaluación de cuantización FP8 en arquitecturas MoE: sirve para medir la degradación de calidad introducida por FP8 frente a los pesos originales en tareas de razonamiento y generación de código.
- Despliegue en hardware con soporte FP8: el formato de pesos permite ejecutar el modelo en GPUs con unidades FP8 (H100, DGX Spark) reduciendo el consumo de memoria frente a BF16.
- Generación de código en entornos de desarrollo internos: la arquitectura MoE con 3B activos reduce el coste por token, adecuado para autocompletado y generación de código en pipelines internos donde no se requiere filtrado de contenido.
- Procesamiento multimodal de documentos: la capacidad image-text-to-text permite extraer y resumir información de capturas, diagramas o documentos escaneados en flujos de trabajo internos.
- Experimentación con inferencia de bajo coste: la combinación de MoE y FP8 lo hace adecuado para prototipos en los que se prioriza el throughput por GPU sobre la calidad máxima.
- Base para fine-tuning con LoRA: al estar en transformers y safetensors, puede adaptarse a dominios específicos con técnicas de ajuste eficiente en parámetros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 60,2 GB en FP8, por lo que se necesita al menos ~60 GB de VRAM para cargar los pesos completos sin cuantización adicional. Con cuantización posterior a 4 bits (no incluida en el repo) podría reducirse a ~30 GB.
- GPU recomendadas: H100 (80 GB) o DGX Spark (el tag `dgx-spark` indica compatibilidad explícita). Una A100 de 80 GB también es suficiente para los pesos en FP8.
- GPU de consumo: no cabe en RTX 4090 (24 GB) en FP8 sin cuantización adicional; requeriría cuantización a 4 bits y posiblemente offloading.
- Opciones de despliegue: transformers (librería declarada), endpoints compatibles (tag `endpoints_compatible`). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, aunque vLLM soporta FP8 en GPUs Hopper.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-FP8-Cyber (este) | 56,8B en metadatos / 35B-A3B nominal | no disponible | Apache 2.0 | MoE, FP8, abliterated |
| Qwen/Qwen4-35B-A3B (original) | 35B-A3B | no disponible | Apache 2.0 | Modelo base sin modificar, alineación intacta |
| sharpe-nl/Qwen4-35B-A3B-Cyber | 35B-A3B | no disponible | Apache 2.0 | Versión abliterated sin cuantizar FP8 |

La comparativa se limita a las variantes del mismo modelo base, ya que no se dispone de datos de rendimiento para comparar con alternativas de otros fabricantes.

## Limitaciones y advertencias

- La abliteration elimina o reduce los mecanismos de rechazo del modelo original, lo que implica un riesgo elevado de generar contenido dañino, ilegal o inseguro sin filtrado. No es adecuado para aplicaciones de cara al público sin una capa de moderación adicional.
- El modelo no está afiliado ni respaldado por el equipo de Qwen, según indica la propia model card; no debe atribuirse su comportamiento al modelo oficial.
- No se dispone de información sobre sesgos, idiomas soportados ni evaluación de alucinación.
- La discrepancia entre el tamaño nominal (35B-A3B) y los parámetros reportados por el Hub (56,8B) no está explicada; conviene verificar la configuración real antes de planificar el despliegue.
- La licencia Apache 2.0 permite uso comercial, pero el uso de un modelo abliterated en producción conlleva responsabilidad legal y reputacional sobre el contenido generado.
- No se documenta la longitud de contexto, lo que impide planificar casos de uso que requieran ventanas largas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/sharpe-nl/Qwen4-35B-A3B-FP8-Cyber
- Modelo base (abliterated sin FP8): https://huggingface.co/sharpe-nl/Qwen4-35B-A3B-Cyber
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
