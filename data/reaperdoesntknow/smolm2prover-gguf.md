# reaperdoesntknow/SMOLM2Prover-GGUF

## Resumen

SMOLM2Prover es un modelo de lenguaje de 361,8 millones de parámetros especializado en generación de demostraciones matemáticas y razonamiento paso a paso (chain of thought). Lo desarrolla el usuario reaperdoesntknow bajo el paraguas de Convergent Intelligence LLC: Research Division, y deriva mediante fine-tuning supervisado (SFT con TRL) del modelo prithivMLmods/SmolLM2-CoT-360M, que a su vez parte de la familia SmolLM2 de Hugging Face. Esta ficha cubre la variante GGUF, publicada para su uso con llama.cpp y runtimes compatibles.

El modelo aborda un nicho concreto: el razonamiento matemático formal y el cálculo, con etiquetas orientadas a proof, cot, math, calculus y logic. Su interés práctico radica en que ofrece capacidades de razonamiento estructurado en un tamaño (menos de 400 millones de parámetros) que se puede ejecutar íntegramente en CPU o en GPUs de consumo muy modestas, con una cuantización Q4_K_M de apenas 258 MB. Se entrenó sobre el dataset AI-MO/NuminaMath-1.5 y está publicado bajo licencia Apache 2.0.

Conviene señalar que la model card incluye un marco teórico propio del autor (Discrepancy Calculus) con referencias a publicaciones y DOI, pero no aporta resultados de benchmarks ni detalles cuantitativos del proceso de entrenamiento (número de tokens, hiperparámetros, composición exacta del dataset).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only con GQA) |
| Parámetros totales | 361.821.120 (~362 M) |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantización | F16 (sin cuantizar) y Q4_K_M (Q4_K con respaldo Q5_0, Q6_K/Q8_0 en capas críticas) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo GGUF); el modelo original se distribuye en formato Hugging Face/transformers |
| Dimensión de embedding | 960 |
| Capas | 32 |
| Cabezas de atención | 15 (query), 5 (key/value), GQA |
| Tamaño de ficheros GGUF | 692 MB (F16), 258 MB (Q4_K_M) |
| Bits por peso (Q4_K_M) | 5,94 bpw |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de tipo LlamaForCausalLM con 32 capas, dimensión de embedding de 960 y atención con grouped-query attention (15 cabezas de query y 5 de key/value). El contexto máximo declarado es de 8192 tokens. El modelo base es prithivMLmods/SmolLM2-CoT-360M, un SmolLM2 de 360 M ajustado previamente para razonamiento chain of thought, y sobre él se aplicó un fine-tuning supervisado (SFT) con la librería TRL, según las etiquetas de la model card (sft, trl, generated_from_trainer, finetune).

El dataset de entrenamiento declarado es AI-MO/NuminaMath-1.5, un corpus orientado a problemas matemáticos con soluciones paso a paso. No se especifican en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset, la existencia de RLHF/DPO ni hiperparámetros del SFT. La model card menciona el marco Discrepancy Calculus (DISC) del autor como contexto metodológico, con conceptos como operador de discrepancia, jump sets y ghost imprinting, pero no se aportan métricas que permitan verificar su efecto sobre el rendimiento.

## Capacidades

- Generación de texto en inglés con formato conversacional.
- Razonamiento matemático paso a paso (chain of thought), orientado a demostraciones y problemas de cálculo y lógica.
- Resolución de problemas matemáticos de nivel escolar y preuniversitario, según el dataset de entrenamiento (NuminaMath).
- Generación de explicaciones estructuradas de tipo "proof" (demostración), con etiquetas think si el modelo base las emplea en su plantilla.
- Conversación multi-turno dentro de la ventana de 8192 tokens.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso con herramientas.
- No se documenta capacidad de visión, audio ni multimodalidad.
- Capacidad multilingüe limitada al inglés declarado.

## Casos de uso

- Tutoría matemática en local: el modelo puede generar explicaciones paso a paso de problemas de cálculo y álgebra en una máquina sin GPU, gracias a que la cuantización Q4_K_M ocupa 258 MB y cabe en cualquier portátil.
- Generación de borradores de demostraciones en entornos educativos: útil para producir esbozos de prueba que un docente revisa y corrige, con la ventaja de que el modelo es lo bastante pequeño para ejecutarse en el aula sin infraestructura.
- Prototipado de pipelines de razonamiento chain of thought: sirve como banco de pruebas de bajo coste para evaluar plantillas de prompting, formatos de respuesta y estrategias de verificación antes de escalar a modelos mayores.
- Integración en aplicaciones de escritorio con llama.cpp u Ollama: al distribuirse en GGUF y con ejemplos de Modelfile para Ollama y LM Studio, se puede empaquetar como asistente matemático offline dentro de una aplicación local.
- Filtrado y clasificación de problemas matemáticos: el modelo puede etiquetar o reformular enunciados y soluciones dentro de un pipeline de curación de datasets, aprovechando su familiaridad con el dominio NuminaMath.
- Experimentación académica sobre fine-tuning de modelos pequeños: al ser un SFT sobre un SmolLM2-CoT con licencia Apache 2.0, es un punto de partida reproducible para estudiar el efecto del ajuste supervisado en razonamiento matemático con recursos mínimos.
- Evaluación comparativa de cuantizaciones: la disponibilidad de F16 y Q4_K_M permite medir la degradación de calidad en tareas de razonamiento al cuantizar, un caso práctico habitual en ingeniería de despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de MMLU, GSM8K, MATH, HumanEval ni de ningún otro conjunto de evaluación, ni comparaciones cuantitativas con el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,7 GB en F16 y 0,3 GB en Q4_K_M, más el espacio de la caché KV para 8192 tokens de contexto (del orden de unos cientos de MB adicionales según el runtime).
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; el modelo es viable en GPUs integradas y en tarjetas de gama de entrada. No requiere A100, H100 ni RTX 4090.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, GTX 1650 o incluso iGPU con memoria unificada.
- Ejecución en CPU: totalmente viable con llama.cpp; el tamaño de 258 MB en Q4_K_M permite decenas de tokens por segundo en CPUs modernas.
- Opciones de despliegue: llama.cpp (llama-cli), Ollama (mediante Modelfile), LM Studio, y cualquier runtime compatible con GGUF. El modelo original en formato transformers puede servirse con vLLM o TGI, aunque para este tamaño llama.cpp suele ser más eficiente.
- Latencia y throughput estimados: no disponibles en la información proporcionada; dependen del hardware y del runtime.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| SMOLM2Prover (GGUF) | ~362 M | 8192 | Razonamiento matemático / proof | Apache 2.0 | GGUF |
| prithivMLmods/SmolLM2-CoT-360M (base) | ~360 M | no disponible en la información | Chain of thought general | no disponible en la información | Hugging Face |
| SmolLM2-360M (familia original) | 362 M | 8192 (según familia SmolLM2) | Modelo generalista pequeño | Apache 2.0 | safetensors, GGUF |
| Qwen2.5-0.5B-Instruct | ~500 M | 32768 | Instrucciones generales y matemáticas | Apache 2.0 | safetensors, GGUF |

La comparación de rendimiento no está disponible porque no se han publicado benchmarks del modelo. Frente a SmolLM2-360M y Qwen2.5-0.5B-Instruct, SMOLM2Prover se diferencia por su especialización declarada en demostraciones matemáticas y por distribuirse ya cuantizado en GGUF; Qwen2.5-0.5B-Instruct ofrece un contexto mucho mayor (32K) y capacidades generales más amplias, mientras que SmolLM2-360M es el punto de partida genérico del que deriva esta variante.

## Limitaciones y advertencias

- Riesgo de alucinación elevado en demostraciones matemáticas: un modelo de 362 M parámetros no garantiza corrección formal de las pruebas que genera; cualquier salida debe verificarse.
- Sesgos conocidos: no se documentan sesgos específicos, pero al entrenarse sobre un dataset matemático en inglés hereda las limitaciones del modelo base SmolLM2 y de NuminaMath.
- Limitación de idioma: solo inglés declarado; el rendimiento en castellano no está garantizado ni evaluado.
- Ventana de contexto de 8192 tokens: insuficiente para demostraciones muy largas o conversaciones extensas.
- Sin soporte documentado de tool calling ni de agentes, lo que limita su uso en pipelines que requieran invocar calculadoras o verificadores externos.
- Ausencia total de benchmarks publicados: no hay evidencia cuantitativa de que el fine-tuning mejore al modelo base en tareas de prueba.
- La model card incluye un marco teórico propio (Discrepancy Calculus) con afirmaciones no verificadas por terceros; debe tratarse como material promocional del autor y no como validación científica del modelo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia y procedencia del modelo base prithivMLmods/SmolLM2-CoT-360M, cuya licencia no se detalla en la información disponible.
- Caveat de producción: el modelo no está pensado para aplicaciones críticas donde la corrección matemática sea obligatoria sin supervisión humana.

## Enlaces

- Repositorio GGUF: https://huggingface.co/reaperdoesntknow/SMOLM2Prover-GGUF
- Modelo original: https://huggingface.co/reaperdoesntknow/SMOLM2Prover
- Modelo base: https://huggingface.co/prithivMLmods/SmolLM2-CoT-360M
- Dataset de entrenamiento: https://huggingface.co/datasets/AI-MO/NuminaMath-1.5
- Perfil del autor: https://huggingface.co/reaperdoesntknow
- Discrepancy Calculus: Foundations and Core Theory: https://huggingface.co/reaperdoesntknow/Discrepancy_Calculus (DOI: 10.57967/hf/8194)
- Structure Over Scale: https://huggingface.co/reaperdoesntknow/Structure-Over-Scale (DOI: 10.57967/hf/8165)
- Three Teachers to Dual Cognition: https://huggingface.co/reaperdoesntknow/DualMind_Methodolgy (DOI: 10.57967/hf/8184)
- Colección DistilQwen: https://huggingface.co/collections/reaperdoesntknow/distilqwen-69bf40ec669117e3f069ef1c
