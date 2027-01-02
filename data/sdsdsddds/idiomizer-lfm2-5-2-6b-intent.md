# sdsdsddds/Idiomizer-LFM2.5-2.6B-Intent

## Resumen

Idiomizer-LFM2.5-2.6B-Intent es un modelo de reescritura de texto en inglés (orientado a la eliminación de calcos y a la naturalización de producciones de hablantes no nativos, ESL) construido como un fine-tuning de LiquidAI/LFM2.5-2.6B. Lo publica el usuario sdsdsddds en Hugging Face y se distribuye con la librería transformers en formato safetensors.

El modelo se basa en una arquitectura LFM2 de Liquid AI, con 2,69B parámetros en bfloat16 según la model card. Su rasgo distintivo es un mecanismo denominado "micro-bottleneck de intención" de 2 saltos (etiquetas think de tipo `<intent>...</intent>`, denominado 2-Hop intent micro-bottleneck), combinado con un entrenamiento Process-Supervised GRPO supervisado por tres jueces de 32B (Qwen3-32B con LoRA: intent_judge, meaning_judge y nativeness_judge).

Es relevante porque propone una receta de entrenamiento por proceso (no solo por resultado final) para tareas de reescritura sensible al significado y a la naturalidad, con métricas reportadas en conjuntos de evaluación específicos (test_v1, test_v2_hard y JFLEG-Test-747). El repositorio tiene un tamaño de 5,7 GB y, en el momento de la consulta, 0 descargas y 0 likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM2 (familia de Liquid AI); pipeline text-generation; transformer (detalles internos no disponibles) |
| Parametros totales | 2,69B (2,69 mil millones) en bfloat16, según la model card |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible en los metadatos del Hub; la tarea descrita y los benchmarks (JFLEG, ESL) apuntan a inglés |
| Licencia | lfm1.0 (etiquetada como "other" en el Hub con license_name: lfm1.0) |
| Formato de pesos | safetensors (repo de 5,7 GB, librería transformers) |

## Arquitectura y entrenamiento

El modelo parte del checkpoint base LiquidAI/LFM2.5-2.6B (familia LFM2 de Liquid AI) y se fine-tunea como reescritor autónomo (standalone rewriter). No se documentan en la información disponible ni los datos de preentrenamiento del modelo base, ni el número de tokens usados en el ajuste, ni la composición del dataset de instrucciones.

La innovación declarada es doble. Por un lado, un micro-bottleneck de intención de 2 saltos basado en etiquetas think de tipo `<intent>...</intent>`, que fuerza al modelo a explicitar la intención semántica antes de producir la reescritura. Por otro, un entrenamiento de refuerzo Process-Supervised GRPO en el que intervienen tres cabezas juezas (LoRA sobre Qwen3-32B): intent_judge, meaning_judge y nativeness_judge, que supervisan el proceso intermedio y la salida final. No se indica si hubo RLHF o DPO adicionales, ni si se usó decodificación especulativa u otras optimizaciones de inferencia.

## Capacidades

- Reescritura de texto en inglés orientada a eliminar calcos (calque elimination) y a mejorar la naturalidad de producciones de hablantes no nativos (ESL).
- Razonamiento explícito de intención mediante etiquetas think de tipo `<intent>...</intent>` (mecanismo de 2 saltos).
- Preservación del significado (meaning) evaluada mediante juicios y métricas de implicación bidireccional (Bi-NLI) y métricas de solapamiento (GLEU, chrF++).
- Generación de texto (pipeline text-generation) con API compatible con endpoints de Hugging Face (`endpoints_compatible` en los tags).
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni multilingüismo más allá del contexto ESL en inglés.
- No se documenta modo de pensamiento interactivo de usuario ni control de esfuerzo de razonamiento distinto del bottleneck de intención.

## Casos de uso

- Reescritura de textos académicos de autores no nativos: el modelo puede tomar una frase con calcos y reformularla manteniendo el significado, usando el bottleneck de intención para conservar la pretensión original antes de reescribir.
- Corrección de escritura en plataformas de aprendizaje de inglés: integrar el modelo en editores o linters de idioma para sugerir una versión "nativa" de cada frase y explicar la intención preservada.
- Normalización de textos antes de publicación: limpiar borradores traducidos automáticamente que contienen calcos del idioma origen antes de pasar a revisión humana.
- Investigación en NLP aplicada al error correction (GEC/ESL): base para experimentos de reescritura con supervisión por proceso, dado que el autor reporta métricas en JFLEG-Test-747.
- Pipelines de generación de datos sintéticos: usar el modelo para producir pares (texto no nativo → texto nativo) que alimenten otros entrenamientos o evaluaciones de naturalidad.
- Filtrado de calidad en corpus: clasificar o reescribir oraciones con baja naturalidad en datasets de texto en inglés antes de incorporarlos a un corpus de entrenamiento.
- Despliegue en entornos con presupuesto medio: al ser un modelo de 2,69B, encaja en servidores de una GPU para tareas de reescritura por lotes si se requiere baja latencia relativa a modelos de 7B+ (siempre que el contexto necesario sea compatible con el modelo base).

## Benchmarks y rendimiento

Resultados reportados en la model card (datos del autor; no verificados de forma independiente):

| Conjunto / metrica | Resultado |
|---|---|
| test_v1: Calque Elimination | 97,92 % |
| test_v1: Bi-NLI | 85,12 % |
| test_v2_hard: Calque Elimination | 94,79 % |
| test_v2_hard: Bi-NLI | 83,46 % |
| JFLEG-Test-747: GLEU | 29,54 |
| JFLEG-Test-747: chrF++ | 68,91 |
| JFLEG-Test-747: Bi-NLI | 89,83 % |
| JFLEG-Test-747: 32B-JFLEG Nativeness | 88,87 % |

No se proporcionan comparaciones con modelos de la misma categoría en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. El tamaño del repo es 5,7 GB, lo que sugiere que los pesos en bfloat16 más archivos auxiliares ocupan ese orden de magnitud; no se confirma tamaño exacto de pesos ni VRAM mínima.
- GPU recomendadas: no disponibles en la documentación. Por tamaño de parámetros (2,69B), cabría esperar compatibilidad con GPU de consumo de 16-24 GB en bfloat16, pero es una inferencia no confirmada por el autor.
- Cabe en GPU de consumo: no confirmado; no hay datos oficiales de cuantización ni de requisitos mínimos.
- Opciones de despliegue: transformers (librería declarada); compatibilidad con endpoints de Hugging Face. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de comparativas publicadas en la información proporcionada. Se puede contextualizar frente al modelo base:

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Idiomizer-LFM2.5-2.6B-Intent | 2,69B | no disponible | Reescritura de intención / ESL | lfm1.0 | Hugging Face (repo sdsdsddds) |
| LiquidAI/LFM2.5-2.6B | no disponible | no disponible | Modelo base LFM2.5 | no disponible | Hugging Face (Liquid AI) |
| Qwen3-32B (usado como juez LoRA) | 32B | no disponible | Juicio de intención/significado/natividad | no disponible | Hugging Face |

## Limitaciones y advertencias

- El modelo se describe como reescritor en inglés; no se documentan otros idiomas, por lo que su uso multilingüe no está validado.
- Riesgo de alucinación y de alteración de significado no cuantificado de forma independiente: las métricas de Bi-NLI (83-90 %) indican que una fracción no trivial de reescrituras podría cambiar el significado percibido.
- La licencia lfm1.0 es una licencia "other" con condiciones propias; no se detallan aquí los términos de uso comercial, por lo que debe revisarse antes de producción.
- Los benchmarks provienen del propio autor y de conjuntos de evaluación propios (test_v1, test_v2_hard) además de JFLEG; no se ha verificado de forma independiente.
- Tamaño de contexto no disponible; no apto para tareas que requieran ventanas muy largas sin verificar el límite real del modelo base.
- No hay datos de sesgo ni de robustez frente a entradas adversarias.
- Repositorio con 0 descargas y creado el 2027-01-01 según los metadatos del Hub; disponibilidad y mantenimiento no garantizados.

## Enlaces

- Hugging Face: https://huggingface.co/sdsdsddds/Idiomizer-LFM2.5-2.6B-Intent
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-2.6B
- No se han encontrado en la información disponible otros enlaces a papers, blogs, demos o repositorios.
