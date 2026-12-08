# uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft8400-grpo1320-lora

## Resumen

El modelo `uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft8400-grpo1320-lora` es un adaptador LoRA desarrollado por Uygar Kurt sobre el modelo base Qwen2.5-0.5B-Instruct de Alibaba Qwen. Se trata de un ajuste fino especializado en tool calling estructurado (llamada a funciones) y en la capacidad de abstenerse cuando las herramientas ofrecidas son irrelevantes para la consulta del usuario. El adaptador se entrena en dos fases: primero un SFT de 8.400 actualizaciones y después un refinamiento con GRPO (Group Relative Policy Optimization) de 1.320 actualizaciones, todo ello sobre el dataset mixto `uygarkurt/xlam-tool-calling-mixed`.

El interes del modelo reside en que demuestra que un modelo de tan solo 0.5B parámetros puede especializarse en comportamiento agéntico de llamada a herramientas con un coste de entrenamiento muy bajo: 2 horas en total en una GPU de consumo, según declara el autor. El adaptador mejora de forma notable métricas específicas de tool calling respecto al adaptador SFT previo, especialmente la precisión de llamadas exactas (xLAM ETC pasa de 71,49% a 79,32%) y la precisión de nombre de función (xLAM FNA de 86,88% a 96,76%).

Se distribuye únicamente como pesos de adaptador PEFT (formato safetensors), no como modelo completo, y requiere cargarse sobre el Qwen2.5-0.5B-Instruct original. Su licencia no está declarada en la información disponible, lo que supone una limitación relevante para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA (PEFT) |
| Parametros totales | 0.5B en el modelo base; adaptador LoRA de rango no especificado |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen2.5-0.5B-Instruct; el autor no la declara) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; el base admite cuantizaciones estándar de Qwen2.5) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-0.5B-Instruct, un transformer decoder-only de 0.5B parámetros. El entrenamiento se realizó con la herramienta Post-Training Lab del autor en dos etapas secuenciales sobre el dataset `uygarkurt/xlam-tool-calling-mixed`: una primera fase de SFT con 8.400 actualizaciones (1,3 horas) y una segunda fase de GRPO con 1.320 actualizaciones adicionales (0,7 horas), partiendo del adaptador SFT ya entrenado. El objetivo declarado es entrenar tool calling estructurado y abstención ante herramientas irrelevantes.

La innovación principal es el uso de GRPO (optimización de política relativa a grupos) como refinamiento tras el SFT para mejorar la calidad de las llamadas a funciones y, en particular, la capacidad de rechazar herramientas no pertinentes. El autor documenta el experimento en el artículo "Post-Training on the Clock: Specializing a Small Language Model on a Consumer GPU", lo que sugiere que todo el pipeline se ejecutó en una GPU de consumo. No se detalla la composición exacta del dataset mixto ni el número de tokens de entrenamiento.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base Qwen2.5-0.5B-Instruct.
- Tool calling estructurado: emisión de llamadas a funciones en formato estructurado, evaluado con xLAM ETC (precisión de llamada exacta) y xLAM FNA (precisión de nombre de función).
- Abstención ante herramientas irrelevantes: capacidad entrenada explícitamente para no invocar funciones cuando ninguna de las ofrecidas es pertinente (métrica de irrelevancia).
- Razonamiento básico y matemáticas elementales, limitado por el tamaño del modelo base (MMLU ~38%, MATH-500 ~19%).
- Seguimiento de instrucciones a nivel básico (IFEval ~29% en precisión estricta a nivel de prompt).
- Soporte multilingüe limitado al inglés según la model card.
- No se declaran capacidades de visión, audio, modo thinking ni agentes multi-paso más allá del tool calling de un turno.

## Casos de uso

- Enrutamiento de herramientas en asistentes ligeros: el adaptador puede decidir qué función invocar en un catálogo reducido de herramientas, con una precisión de nombre de función del 96,76% según la evaluación del autor, lo que lo hace útil como primera capa de un pipeline de agentes.
- Abstención controlada en producción: cuando el catálogo de herramientas no cubre la consulta del usuario, el modelo está entrenado para no forzar una llamada; útil para evitar invocaciones erróneas en sistemas con acciones costosas o irreversibles.
- Despliegue en dispositivos de borde o entornos con recursos muy limitados: con 0.5B parámetros y un adaptador LoRA pequeño, puede ejecutarse en CPU o GPU de gama baja para tareas de clasificación de intención y selección de función.
- Prototipado rápido de pipelines de tool calling: al requerir solo 2 horas de entrenamiento declaradas en una GPU de consumo, sirve como plantilla reproducible para especializar modelos pequeños en dominios concretos con Post-Training Lab.
- Filtrado y preprocesado de consultas en sistemas RAG: el modelo puede decidir si una consulta requiere una herramienta externa (búsqueda, cálculo, API) o si debe responderse directamente, actuando como clasificador de intención.
- Investigación educativa sobre post-entrenamiento: el par SFT + GRPO con métricas comparadas permite estudiar el efecto del RL sobre un modelo pequeño sin grandes presupuestos de cómputo.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card. Todas las puntuaciones son porcentajes. La primera fila corresponde al adaptador SFT previo y la segunda al adaptador SFT + GRPO actual.

| Checkpoint | MMLU | MATH-500 | IFEval | xLAM ETC | xLAM FNA | BFCL single-turn FC | Relevance | Irrelevance |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| SFT (8.400 updates) | 37,91% | 18,00% | 29,21% | 71,49% | 86,88% | 46,24% | 55,56% | 88,59% |
| SFT + GRPO (este adaptador) | 38,15% | 19,40% | 29,02% | 79,32% | 96,76% | 56,14% | 83,33% | 66,58% |

Notas del autor: xLAM ETC es precisión de llamada exacta; xLAM FNA es precisión de nombre de función; ambas se evalúan sobre un holdout de solo llamadas con 2.287 ejemplos evaluados y 700 omitidos. BFCL single-turn FC agrega subconjuntos seleccionados de BFCL-v3; Relevance e Irrelevance reportan subconjuntos de relevancia seleccionados. IFEval usa precisión estricta a nivel de prompt. Las evaluaciones xLAM usan scripts propios de Post-Training Lab. No se comparan con otros modelos externos en la información disponible.

## Requisitos de hardware

- VRAM estimada: el modelo base de 0.5B en FP16 ocupa aproximadamente 1 GB de pesos; en cuantización de 4 bits puede bajar a unos 0,5 GB. El adaptador LoRA añade una sobrecarga mínima (el tamaño del repo figura como 0,0 GB, es decir, menos de 100 MB).
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM libre; cabe en RTX 3060, RTX 4060, RTX 4090, así como en A100/H100 sin aprovechar su capacidad.
- Cabe en GPU de consumo: sí, holgadamente, e incluso en CPU con llama.cpp u Ollama para el modelo base fusionado con el adaptador.
- Opciones de despliegue: transformers + PEFT (carga del adaptador sobre el base), vLLM y TGI (previa fusión del adaptador en el modelo base), llama.cpp/Ollama (requiere exportar a GGUF tras fusionar). El autor no documenta recetas de despliegue específicas.
- Latencia y throughput: no disponibles. Por el tamaño del modelo, se espera latencia de milisegundos por token en GPU moderna, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Qwen2.5-0.5B + LoRA SFT/GRPO) | 0.5B | No disponible | Tool calling + abstención | No disponible | Hugging Face (adaptador) |
| Qwen/Qwen2.5-0.5B-Instruct (base) | 0.5B | No disponible en esta ficha | Instrucción general | Apache 2.0 (según Qwen) | Hugging Face |
| Adaptador SFT previo del mismo autor | 0.5B | No disponible | Tool calling (solo SFT) | No disponible | Hugging Face |
| Modelos de tool calling de mayor tamaño (p. ej. familias xLAM o Qwen instruct grandes) | No disponible | No disponible | Tool calling | Variable | Hugging Face |

No se dispone de comparaciones cuantitativas con modelos externos en la información proporcionada; la única comparación publicada es interna, entre el adaptador SFT y el SFT + GRPO.

## Limitaciones y advertencias

- Licencia no declarada: no se puede confirmar el uso comercial permitido; hay que contactar con el autor o asumir riesgo legal.
- Solo inglés: la model card declara únicamente `en`; el rendimiento en castellano u otros idiomas no está evaluado y probablemente sea deficiente.
- Modelo muy pequeño (0,5B): MMLU ~38%, MATH-500 ~19% e IFEval ~29% indican capacidades de razonamiento y seguimiento de instrucciones limitadas; no es adecuado para tareas complejas de conocimiento o matemáticas.
- Regresión en abstención: la métrica de irrelevancia baja de 88,59% (SFT) a 66,58% (SFT + GRPO), es decir, el refinamiento con GRPO mejora las llamadas pero empeora la capacidad de rechazar herramientas no pertinentes. Hay que tenerlo en cuenta si la abstención es crítica.
- Riesgo de alucinación en nombres de función y argumentos: aunque xLAM FNA es alto (96,76%), la precisión de llamada exacta es del 79,32%, por lo que aproximadamente una de cada cinco llamadas puede contener errores en argumentos o estructura.
- Evaluaciones con scripts propios y subconjuntos seleccionados, no con los harness estándar completos; los números no son directamente comparables con los de otros modelos publicados.
- Es un adaptador, no un modelo completo: requiere cargar el base Qwen2.5-0.5B-Instruct y aplicar PEFT; no funciona de forma autónoma.
- Sin datos sobre sesgos, contexto máximo efectivo ni robustez frente a prompt injection en tool calling.
- Fecha de creación declarada en 2026 y artículo asociado en Research Square con DOI; conviene verificar la revisión por pares del artículo antes de citarlo como referencia metodológica.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft8400-grpo1320-lora
- Adaptador SFT previo: https://huggingface.co/uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft8400-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/uygarkurt/xlam-tool-calling-mixed
- Repositorio Post-Training Lab: https://github.com/uygarkurt/post-training-lab
- Artículo: Kurt, U. (2026). Post-Training on the Clock: Specializing a Small Language Model on a Consumer GPU. Research Square. https://doi.org/10.21203/rs.3.rs-11540864/v1
