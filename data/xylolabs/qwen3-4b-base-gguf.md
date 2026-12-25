# Xylolabs/Qwen3-4B-Base-GGUF

## Resumen
Xylolabs/Qwen3-4B-Base-GGUF es una cuantización en formato GGUF del modelo base Qwen/Qwen3-4B-Base, desarrollada por Xylolabs para su ejecución con llama.cpp. El modelo original pertenece a la familia Qwen3 del equipo Qwen y está orientado a continuación de texto y tareas de generación, no a conversación instruida: es un modelo base, por lo que no incluye ajuste para seguir instrucciones ni plantilla de chat.

La conversión permite ejecutar un transformer denso de aproximadamente 4.022 millones de parámetros (unos 4B) en equipos con GPU consumer de 6 GB o más de VRAM, así como en Apple Silicon, manteniendo una ventana de contexto de hasta 32K tokens según la model card. El archivo principal citado, Q4_K_M, ocupa 2,497 GB y sirve como opción equilibrada entre tamaño y degradación de calidad.

Su relevancia práctica radica en la disponibilidad de pesos Apache 2.0 con cuantización verificada frente a los pesos BF16 de referencia mediante métricas de divergencia KL y top-1, lo que facilita su uso local en entornos con recursos limitados y su integración en pipelines de inferencia basados en ggml/llama.cpp.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3), no disponible el detalle de capas y dimensiones |
| Parametros totales | 4.022.468.096 (~4B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 32K tokens según la model card |
| Tipos de cuantizacion | GGUF; el archivo destacado es Q4_K_M (2,497 GB). Otros cuantizados disponibles en BENCHMARKS.md, no detallados en la información proporcionada |
| Idiomas soportados | Inglés (en), coreano (ko); tag adicional árabe (ar) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp) |

## Arquitectura y entrenamiento
El modelo subyacente es Qwen/Qwen3-4B-Base, un transformer denso de la familia Qwen3 presentada en el Qwen3 Technical Report (arXiv:2505.09388). Xylolabs ha realizado únicamente la conversión a GGUF y la cuantización de los pesos BF16 originales; no ha reentrenado el modelo ni ha añadido fases de ajuste posteriores. No se dispone en la información proporcionada de datos sobre número de tokens de entrenamiento, composición del dataset, técnicas de alineación (RLHF, DPO) ni innovaciones arquitectónicas específicas más allá de las propias del Qwen3-4B-Base original.

La cuantización se evalúa frente a los pesos BF16 de referencia con métricas de divergencia KL y precisión top-1 sobre WikiText-2 y un conjunto held-out. Para Q4_K_M se reportan KL de 0,040775 y top-1 del 90,588 % en WikiText-2, y KL de 0,036195 y top-1 del 90,882 % en held-out, lo que cuantifica la pérdida de fidelidad introducida por la compresión.

## Capacidades
- Generación y continuación de texto a partir de un prefijo, orientada a modelos base.
- Razonamiento y síntesis de lenguaje natural como capacidad emergente del modelo preentrenado.
- Generación y finalización de código, sujeta a la calidad del modelo base Qwen3-4B-Base.
- Capacidades multilingues limitadas a los idiomas declarados: inglés, coreano y, según los tags, árabe.
- Ejecución local en llama.cpp mediante `llama-completion` y archivos GGUF.
- Compatible con endpoints (tag endpoints_compatible) y con el ecosistema ggml/llama.cpp.
- No dispone de ajuste para seguir instrucciones, modo conversacional ni plantilla de chat propia, al tratarse de un modelo base.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento con etiquetas think en la información disponible.

## Casos de uso
- Autocompletado de texto y continuación de documentos largos: el modelo permite alimentar un prefijo en `prompt.txt` y generar continuación con hasta 32K tokens de contexto, útil para completar informes, artículos o documentación técnica.
- Generación de código en local: al ser un modelo base de 4B, puede integrarse en flujos de autocompletado de código no asistidos en equipos sin GPU dedicada potente, siempre que se construya un prefijo adecuado.
- Evaluación de cuantizaciones y estudio de degradación: los datos de divergencia KL y top-1 de la model card lo convierten en un punto de referencia para comparar técnicas de cuantización GGUF.
- Despliegue en Apple Silicon: el tamaño de 2,5 GB en Q4_K_M cabe en Macs con memoria unificada, permitiendo inferencia local de un modelo de 4B a contexto extendido.
- Filtrado y generación de texto en pipelines de servidor: mediante llama.cpp en backend Linux con GPU de 6 GB o más, puede usarse para tareas de síntesis, expansión o transformación de texto en lotes.
- Base para ajuste fino posterior (fine-tuning): al ser un modelo base con licencia Apache 2.0 y pesos disponibles, puede servir como punto de partida para adaptaciones específicas de dominio antes de su cuantización final.

## Benchmarks y rendimiento
La model card solo publica métricas de fidelidad de cuantización frente a los pesos BF16 de referencia, no benchmarks estándar de tarea (MMLU, HumanEval, GSM8K, etc.).

| Metrica | WikiText-2 | Held-out |
|---|---|---|
| Divergencia KL (Q4_K_M) | 0,040775 | 0,036195 |
| Top-1 (Q4_K_M) | 90,588 % | 90,882 % |

No se han publicado resultados de benchmarks de tarea en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: alrededor de 2,5 GB para los pesos Q4_K_M, más overhead de contexto KV; la model card indica que cabe en GPU de 6 GB o más hasta 32K de contexto.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM; no se especifican modelos concretos como A100, H100 o RTX 4090 en la documentación.
- Compatibilidad con GPU consumer: sí, en tarjetas con 6 GB o más (por ejemplo, gamas RTX con 6 GB o superiores, según la recomendación general de la model card).
- Apple Silicon: soportado, con 2,5 GB de memoria unificada para los pesos.
- Opciones de despliegue: llama.cpp (build concreto enlazado en la model card, commit cd959bae99ff4bed22bef2604f45241c09bbb8c8 o posterior) mediante `llama-completion`, y compatibilidad declarada con endpoints.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-Base-GGUF | ~4B | Hasta 32K | No disponibles benchmarks de tarea; KL y top-1 frente a BF16 publicados | Apache 2.0 | Hugging Face, GGUF para llama.cpp |
| Qwen/Qwen3-4B-Base (original) | ~4B | No detallado en la información proporcionada | Referencia BF16 | Apache 2.0 | Hugging Face |
| Otras cuantizaciones GGUF del Qwen3-4B-Base | ~4B | Depende del runtime | Comparadas en BENCHMARKS.md, valores no detallados | Apache 2.0 (heredada) | Hugging Face |

No disponible información suficiente para comparar con modelos de otras familias.

## Limitaciones y advertencias
- Al ser un modelo base, no está ajustado para seguir instrucciones ni mantener conversaciones; usarlo como asistente requiere construir prefijos o realizar ajuste fino.
- El riesgo de alucinación es el propio de un modelo de 4B sin alineación posterior, por lo que no se recomienda en producción sin supervisión para tareas factuales.
- El soporte multilingue se limita a los idiomas declarados (inglés, coreano y tag de árabe); no hay garantías para castellano.
- La cuantización Q4_K_M introduce degradación medible (KL ~0,04 frente a BF16), relevante en tareas sensibles a la precisión.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de los pesos originales y mantener la atribución al proyecto Qwen.
- La model card no documenta plantilla de chat, soporte de tool calling ni modo de razonamiento; no asumir su disponibilidad.
- El repositorio tiene 0 likes y unas 1.327 descargas en el momento de los datos, por lo que se recomienda validar los archivos y su origen antes de usarlos en entornos críticos.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Base-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Qwen3 Technical Report (arXiv): https://arxiv.org/abs/2505.09388
- Guía de ejecución de Xylolabs: https://modelzoo.xylolabs.com/m/qwen3-4b-base-gguf/
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Build concreto de llama.cpp: https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Repositorio de herramientas de Xylolabs: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
- Citas adicionales: https://github.com/ggml-org/llama.cpp | https://huggingface.co/Qwen/Qwen3-4B-Base | https://arxiv.org/abs/2505.09388
