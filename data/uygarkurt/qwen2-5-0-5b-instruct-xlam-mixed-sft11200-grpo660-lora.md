# uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft11200-grpo660-lora

## Resumen

Qwen2.5-0.5B-Instruct-xlam-mixed-sft11200-grpo660-lora es un adaptador LoRA desarrollado por Uygar Kurt que especializa el modelo base Qwen2.5-0.5B-Instruct en tool calling estructurado y en la capacidad de abstenerse cuando las herramientas ofrecidas no son relevantes. El adaptador se entrena en dos fases: primero con un ajuste supervisado (SFT) de 11.200 actualizaciones y después con 660 actualizaciones de Group Relative Policy Optimization (GRPO) sobre el adaptador SFT resultante. El resultado es un adaptador único que se carga directamente sobre el modelo base original, sin necesidad de cargar el adaptador SFT intermedio.

El modelo hereda la arquitectura transformer decoder-only de Qwen2.5-0.5B-Instruct, con aproximadamente 494 millones de parámetros totales, y se distribuye como pesos PEFT (safetensors) que se aplican mediante la librería `peft` sobre el modelo base. El entrenamiento se realizó sobre el dataset `uygarkurt/xlam-tool-calling-mixed` y se documenta en el artículo "Post-Training on the Clock: Specializing a Small Language Model on a Consumer GPU", que describe el proceso completo en 2,2 horas de cómputo en una GPU de consumo.

Su relevancia radica en demostrar que un modelo de menos de 1.000 millones de parámetros puede alcanzar una precisión de llamada a herramienta (exact tool-call) cercana al 80% en xLAM ETC y una precisión de nombre de función del 97,42% en xLAM FNA, con un coste de entrenamiento muy bajo. Está pensado para escenarios de agentes y function calling donde el coste de inferencia y la latencia importan, y donde la abstención ante herramientas irrelevantes es un requisito de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA |
| Parametros totales | Aproximadamente 494 millones (modelo base Qwen2.5-0.5B-Instruct); el adaptador LoRA añade un número no especificado de parámetros entrenables |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del modelo base Qwen2.5-0.5B-Instruct) |
| Tipos de cuantizacion | No disponible; al ser un adaptador PEFT, la cuantización depende del modelo base y del backend de carga |
| Idiomas soportados | Inglés (`en`) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-0.5B-Instruct, un transformer decoder-only denso de la familia Qwen2.5. La innovación principal no está en la arquitectura del modelo base, sino en el pipeline de post-entrenamiento: una fase de SFT con 11.200 actualizaciones (1,8 horas) seguida de una fase de GRPO con 660 actualizaciones (0,4 horas), sumando 2,2 horas de tiempo de bucle de entrenamiento en una GPU de consumo. Ambas fases usan el dataset mixto `uygarkurt/xlam-tool-calling-mixed`, que combina ejemplos de tool calling con ejemplos de abstención ante herramientas irrelevantes.

El objetivo declarado del entrenamiento es doble: aprender a emitir llamadas a herramienta estructuradas y aprender a abstenerse cuando las herramientas ofrecidas no son pertinentes. La fase GRPO se inicializa desde el adaptador SFT y se entrena sobre el mismo dataset mixto. El repositorio contiene únicamente los pesos del adaptador; el adaptador SFT intermedio no es necesario para la inferencia. No se detalla en la información disponible la composición exacta del dataset, el número de tokens de entrenamiento ni si se aplicaron técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en inglés sobre el modelo base Qwen2.5-0.5B-Instruct.
- Tool calling estructurado: emisión de llamadas a función con nombre de función y argumentos, evaluado con métricas xLAM ETC y xLAM FNA.
- Abstención ante herramientas irrelevantes: capacidad entrenada explícitamente para no forzar una llamada cuando las herramientas ofrecidas no son pertinentes (métricas Relevance e Irrelevance).
- Function calling de un solo turno, evaluado en subconjuntos seleccionados de BFCL-v3.
- Razonamiento básico y matemáticas, con rendimiento limitado por el tamaño del modelo base (MMLU 38,56%, MATH-500 17,60%).
- Seguimiento de instrucciones a nivel de prompt, con IFEval de 29,21% en precisión estricta.
- Capacidades multilingües: limitadas al inglés según la model card.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Agentes de function calling de bajo coste: el adaptador permite que un modelo de 0,5B emita llamadas a herramienta estructuradas con una precisión de nombre de función del 97,42% en xLAM FNA, adecuado para orquestar APIs sencillas en entornos con recursos limitados.
- Enrutamiento de consultas con abstención: en un sistema de atención al cliente, el modelo puede decidir si la consulta corresponde a alguna de las herramientas disponibles o si debe escalarse a un humano, gracias a la métrica de irrelevancia entrenada explícitamente.
- Prototipado rápido de pipelines de agentes: al requerir solo 2,2 horas de entrenamiento en una GPU de consumo, sirve como banco de pruebas para diseñar esquemas de herramientas antes de escalar a modelos mayores.
- Despliegue en el borde o en CPU: con aproximadamente 494 millones de parámetros, el modelo base más el adaptador puede ejecutarse en hardware modesto, útil para asistentes locales que invocan funciones del sistema.
- Extracción de parámetros estructurados: el modelo puede transformar lenguaje natural en llamadas JSON a funciones, útil para integrar formularios, bots de reservas o automatización de tareas repetitivas.
- Evaluación de técnicas de post-entrenamiento: el repositorio documenta SFT + GRPO con métricas comparables entre checkpoints, lo que lo convierte en una referencia para investigar RLHF/GRPO en modelos pequeños.
- Filtrado de herramientas en sistemas multi-herramienta: cuando un agente dispone de decenas de herramientas, el adaptador puede predecir relevancia e irrelevancia antes de invocar el modelo principal, reduciendo llamadas erróneas.

## Benchmarks y rendimiento

Los datos provienen de la model card y comparan el adaptador SFT inicial con el adaptador SFT + GRPO final. Todas las puntuaciones son porcentajes.

| Checkpoint | MMLU | MATH-500 | IFEval | xLAM ETC | xLAM FNA | BFCL Single-turn FC | Relevance | Irrelevance |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| SFT 11.200 (inicial) | 38,36% | 16,20% | 27,36% | 79,49% | 96,81% | 54,28% | 83,33% | 72,91% |
| SFT + GRPO 660 (este adaptador) | 38,56% | 17,60% | 29,21% | 79,93% | 97,42% | 56,19% | 83,33% | 66,58% |

Notas de la model card: xLAM ETC es precisión exacta de llamada a herramienta; xLAM FNA es precisión de nombre de función. Las puntuaciones xLAM usan el holdout de solo llamadas con 2.287 ejemplos evaluados y 700 omitidos. BFCL Single-turn FC agrega subconjuntos seleccionados de BFCL-v3 de function calling de un solo turno. Relevance e Irrelevance corresponden a subconjuntos seleccionados de relevancia. IFEval usa precisión estricta a nivel de prompt. Las evaluaciones xLAM se realizaron con scripts propios de Post-Training Lab.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo base de aproximadamente 494 millones de parámetros más un adaptador LoRA, la inferencia en FP16 requiere del orden de 1 a 1,5 GB de VRAM; en cuantización de 8 bits o 4 bits puede reducirse por debajo de 1 GB, aunque no se documentan cuantizaciones específicas en la información disponible.
- GPU recomendadas: cualquier GPU de consumo moderna con al menos 2 GB de VRAM es suficiente para FP16; el entrenamiento se realizó en una GPU de consumo según el título del artículo, aunque no se especifica el modelo exacto.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o superiores; también es viable en CPU para inferencia con backend adecuado.
- Opciones de despliegue: al ser un adaptador PEFT, se carga con `transformers` + `peft` sobre el modelo base; para servir en producción se puede usar vLLM o TGI si soportan adaptadores LoRA, o fusionar el adaptador con el modelo base y exportar a GGUF para llama.cpp u Ollama. No se documentan configuraciones específicas de despliegue en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (SFT + GRPO sobre Qwen2.5-0.5B-Instruct) | ~494 M (base) + LoRA | No disponible | Sí, con abstención entrenada | No disponible | Hugging Face (PEFT) |
| Qwen2.5-0.5B-Instruct (base) | ~494 M | No disponible en la información proporcionada | Parcial, sin especialización | Apache 2.0 (según el modelo base de Qwen) | Hugging Face |
| Adaptador SFT 11.200 (checkpoint previo del mismo autor) | ~494 M (base) + LoRA | No disponible | Sí, sin fase GRPO | No disponible | Hugging Face |

La comparación con alternativas de otros autores no está disponible en la información proporcionada. Frente al modelo base, este adaptador mejora xLAM ETC de forma moderada y xLAM FNA hasta 97,42%, a costa de una caída en la métrica de irrelevancia (de 72,91% a 66,58%) y con mejoras marginales en MMLU, MATH-500 e IFEval.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; es imprescindible verificar la licencia del modelo base Qwen2.5-0.5B-Instruct y contactar con el autor antes de un despliegue en producción.
- Idiomas: solo se declara inglés; el rendimiento en castellano u otros idiomas no está evaluado y probablemente sea deficiente.
- Riesgo de alucinación: con MMLU de 38,56% y MATH-500 de 17,60%, el modelo base tiene conocimiento factual y matemático limitado; las llamadas a herramienta pueden contener argumentos incorrectos aunque el nombre de función sea correcto.
- Caída en irrelevancia: la fase GRPO reduce la métrica de irrelevancia de 72,91% a 66,58%, lo que indica una mayor tendencia a emitir llamadas cuando no debería; conviene calibrar el umbral de abstención en producción.
- Contexto limitado por el modelo base: no se documenta la longitud de contexto efectiva del adaptador; las tareas de agentes con historiales largos pueden degradarse.
- Sesgos: no se documentan evaluaciones de sesgo, toxicidad o seguridad; al ser un modelo pequeño entrenado sobre un dataset específico, puede reproducir sesgos presentes en los datos de tool calling.
- Evaluaciones específicas del estudio: las métricas xLAM y BFCL son agregados propios del autor con scripts personalizados, no resultados estándar del leaderboard; no son directamente comparables con otras publicaciones.
- Tamaño del repo de 0,0 GB: el adaptador es muy pequeño, pero requiere descargar el modelo base completo para su uso.
- Sin soporte documentado de visión, audio ni modo de razonamiento extendido.

## Enlaces

- Hugging Face: https://huggingface.co/uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft11200-grpo660-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Adaptador SFT previo: https://huggingface.co/uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft11200-lora
- Dataset: https://huggingface.co/datasets/uygarkurt/xlam-tool-calling-mixed
- Repositorio de entrenamiento: https://github.com/uygarkurt/post-training-lab
- Artículo citado: https://doi.org/10.21203/rs.3.rs-11540864/v1
