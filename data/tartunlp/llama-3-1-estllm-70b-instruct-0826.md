# tartuNLP/Llama-3.1-EstLLM-70B-Instruct-0826

## Resumen
El modelo tartuNLP/Llama-3.1-EstLLM-70B-Instruct-0826 es un modelo de lenguaje causal de 70.553.706.496 parámetros, desarrollado por los grupos de investigación TartuNLP y TalTechNLP con financiación del Ministerio de Educación e Investigación de Estonia dentro del programa "Estonian Language Technology Program 2018-2027". Se construye sobre meta-llama/Llama-3.1-70B mediante preentrenamiento continuo con aproximadamente 60.000 millones de tokens adicionales, seguido de ajuste supervisado (SFT) y optimización directa de preferencias (DPO), con el objetivo de reforzar la competencia en estonio sin degradar el rendimiento en inglés.

El modelo resuelve el problema de la baja representación del estonio en los LLM de gran escala: partiendo de un modelo base multilingüe potente, el preentrenamiento continuo adapta los pesos al estonio (una lengua de la familia ugrofinesa con morfología aglutinante y rica flexión) y el posterior alineamiento instruccional lo convierte en un asistente conversacional utilizable en tareas reales. Es relevante ahora porque demuestra que es posible llevar un modelo de 70B a un rendimiento competitivo en una lengua de bajos recursos manteniendo, e incluso mejorando ligeramente, las capacidades en inglés.

La arquitectura subyacente es la de Llama 3.1 (transformer decoder-only denso), con la ventana de contexto nativa de la familia, pesos en safetensors y licencia Llama 3.1 Community License. Existe una versión posterior, tartuNLP/Llama-3.1-EstLLM-70B-Instruct-1126, que el autor marca como `new_version`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (familia Llama 3.1) |
| Parametros totales | 70.553.706.496 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Llama 3.1, no confirmada en la model card) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada; al ser safetensors de transformers es compatible con cuantizacion posterior (GPTQ, AWQ, bitsandbytes) segun herramientas externas |
| Idiomas soportados | Estonio (et), ingles (en) |
| Licencia | Llama 3.1 Community License Agreement |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento
El modelo es un transformer decoder-only denso de 70.553.706.496 parámetros, inicializado desde meta-llama/Llama-3.1-70B. El proceso de entrenamiento consta de tres fases: (1) preentrenamiento continuo sobre aproximadamente 60.000 millones de tokens para adaptar el modelo al estonio, dando lugar a tartuNLP/Llama-3.1-EstLLM-70B-0826; (2) ajuste supervisado (SFT) sobre datos instruccionales; y (3) optimización directa de preferencias (DPO) para alinear las respuestas con preferencias humanas. La model card no detalla la composición exacta del corpus de preentrenamiento continuo ni la proporción entre estonio e inglés.

No se documentan innovaciones arquitectónicas propias (no hay atención lineal, decodificación especulativa ni capas MoE): la contribución es fundamentalmente de datos y alineamiento sobre una arquitectura estándar. El tokenizador es el de Llama 3.1, reutilizado sin cambios según el ejemplo de uso de la model card, que emplea `apply_chat_template` con el formato de chat de Llama 3.1.

## Capacidades
- Generación de texto conversacional multi-turno en estonio e inglés, con template de chat propio de Llama 3.1.
- Seguimiento de instrucciones verificables (evaluado con IFEval-et e IFEval-en en modo generativo a temperatura 0).
- Competencia lingüística en estonio: gramática, flexión nominal y verbal y significados léxicos (evaluado con Grammar-et, Inflection-et y Word-Meanings-et).
- Razonamiento y conocimiento general en inglés a nivel comparable a Llama 3.1 70B Instruct.
- Generación de código y matemáticas: capacidad heredada del modelo base, no evaluada específicamente en la model card.
- Soporte de tool calling / function calling: no documentado en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no documentadas explícitamente.
- Modo thinking, visión o audio: no disponibles; el modelo es exclusivamente de texto.
- Parámetros de generación recomendados por el autor: `temperature=0.4`, `do_sample=True`, `eos_token_id` del tokenizador.

## Casos de uso
- Atención al cliente en estonio: el modelo puede gestionar conversaciones multi-turno con el template de chat de Llama 3.1 y responder en estonio con una calidad instruccional muy superior a la del Llama 3.1 70B original (IFEval-et 0.7581 frente a 0.6836), lo que lo hace adecuado para asistentes virtuales de administraciones y empresas estonias.
- Generación y corrección de textos administrativos en estonio: gracias a su competencia morfológica (evaluada en Inflection-et y Grammar-et), puede redactar documentos oficiales, correos y comunicados con flexión correcta, una tarea crítica en una lengua aglutinante.
- Traducción estonio-inglés y viceversa: el preentrenamiento continuo en estonio sobre un base multilingüe permite usar el modelo para traducción bidireccional en dominios generales, con especial ventaja en terminología local.
- Asistencia educativa en estonio: generación de explicaciones, resúmenes y ejercicios para estudiantes estonios, aprovechando el alineamiento instruccional y la cobertura léxica ampliada.
- Procesamiento de documentación legal y pública estonia: con capacidad de contexto largo (heredada de Llama 3.1), puede resumir y extraer información de contratos, leyes y actas, aunque la longitud exacta de contexto no está confirmada en la model card.
- Investigación en PLN de bajos recursos: sirve como modelo de referencia para estudiar el efecto del preentrenamiento continuo y el DPO en lenguas ugrofinesas, y como base para experimentos de ajuste fino posteriores en estonio.
- Generación de contenido y copywriting bilingüe: para medios y agencias estonias que necesitan producir textos en estonio e inglés con coherencia de estilo, usando temperatura baja (0.4) para reducir variabilidad.

## Benchmarks y rendimiento
Los resultados publicados por el autor corresponden a evaluación generativa a temperatura 0, con el mismo prompt para todos los modelos. Solo se incluyen los benchmarks con datos completos en la información proporcionada.

| Benchmark | EstLLM-70B-Instruct-0826 | Llama-3.1-70B-Instruct | Llama-3.3-70B-Instruct | Qwen2.5-72B-Instruct |
|---|---|---|---|---|
| IFEval-et (strict accuracy) | 0.7581 | 0.6836 | 0.7705 | 0.7407 |
| IFEval-en (strict accuracy) | 0.9147 | 0.8904 | 0.9281 | 0.8843 |

En IFEval-et el modelo supera al Llama 3.1 70B original en 7,45 puntos y queda por debajo del Llama 3.3 70B (0.7705) y de Qwen2.5-72B (0.7407, superado por EstLLM). En IFEval-en alcanza 0.9147, ligeramente por encima del Llama 3.1 70B (0.8904) y solo por detrás de Llama 3.3 70B (0.9281). Los benchmarks de opción múltiple (Grammar-et, Inflection-et, Word-Meanings-et, Winogrande-et) aparecen truncados en la información disponible, por lo que no se reproducen sus cifras.

## Requisitos de hardware
- VRAM para inferencia en precisión completa (bf16/fp16): más de 140 GB, según indica explícitamente la model card; se necesitan al menos dos GPU de 80 GB (A100/H100) o una GPU de 141 GB (H200).
- Cuantización a 8 bits: aproximadamente 70-75 GB de VRAM, viable en una A100 80GB o H100 80GB.
- Cuantización a 4 bits: aproximadamente 35-40 GB de VRAM, viable en una RTX 4090 (24 GB) solo con offloading parcial a CPU, o en una A6000 48GB / L40S 48GB.
- GPU recomendadas: A100 80GB, H100 80GB, H200 141GB para inferencia sin cuantizar; A6000, L40S o RTX 4090 con cuantización agresiva y offloading para entornos de desarrollo.
- Despliegue: transformers (soporte nativo, ejemplo oficial en la model card), text-generation-inference (etiqueta `text-generation-inference` en el repo), vLLM y llama.cpp/Ollama mediante conversión a GGUF (no documentado por el autor).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | IFEval-et | IFEval-en | Licencia |
|---|---|---|---|---|---|
| EstLLM-70B-Instruct-0826 | 70,55B | No disponible | 0.7581 | 0.9147 | Llama 3.1 Community |
| Llama-3.1-70B-Instruct | 70B | 128K (familia Llama 3.1) | 0.6836 | 0.8904 | Llama 3.1 Community |
| Llama-3.3-70B-Instruct | 70B | 128K (familia Llama 3.3) | 0.7705 | 0.9281 | Llama 3.3 Community |
| Qwen2.5-72B-Instruct | 72B | 128K (Qwen2.5) | 0.7407 | 0.8843 | Apache 2.0 (Qwen) |
| EuroLLM-22B-Instruct-2512 | 22B | No disponible | 0.6414 | 0.8210 | No disponible |

La ventaja de EstLLM-70B-Instruct-0826 frente a Llama 3.1 70B se concentra en estonio (IFEval-et), mientras que en inglés queda en un nivel intermedio entre Llama 3.1 y Llama 3.3. Frente a EuroLLM, un modelo multilingüe europeo de menor tamaño, el modelo estonio obtiene mejores resultados en ambos benchmarks, aunque la diferencia de parámetros (70B frente a 22B) hace la comparación poco equitativa en coste de despliegue.

## Limitaciones y advertencias
- Sesgos: no se documentan análisis de sesgo en la model card; al derivar de Llama 3.1, puede heredar sesgos del corpus original y del corpus estonio de preentrenamiento continuo, cuya composición no se detalla.
- Alucinación: como todo LLM generativo, puede producir información factual incorrecta, especialmente en dominios especializados o en fechas y cifras; no se han publicado evaluaciones de factualidad.
- Cobertura idiomática limitada a estonio e inglés; el rendimiento en otras lenguas no está garantizado y puede degradarse respecto al Llama 3.1 original.
- Licencia Llama 3.1 Community License: permite uso comercial con condiciones (atribución, restricciones de uso, política de aceptación); es necesario revisar los términos antes de desplegar en producción.
- Longitud de contexto no confirmada en la model card; conviene verificar la configuración real del tokenizador y del modelo antes de asumir 128K tokens.
- El autor marca una versión posterior (tartuNLP/Llama-3.1-EstLLM-70B-Instruct-1126) como `new_version`, por lo que esta ficha corresponde a una iteración potencialmente obsoleta.
- No hay documentación sobre tool calling, agentes o modo thinking; no debe asumirse su disponibilidad en producción sin validación previa.
- Requisitos de hardware elevados: más de 140 GB de VRAM en precisión completa, lo que limita su uso a infraestructura con GPU de 80 GB o superior.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/tartuNLP/Llama-3.1-EstLLM-70B-Instruct-0826
- Modelo base (preentrenamiento continuo): https://huggingface.co/tartuNLP/Llama-3.1-EstLLM-70B-0826
- Versión posterior: https://huggingface.co/tartuNLP/Llama-3.1-EstLLM-70B-Instruct-1126
- Modelo original de Meta: https://huggingface.co/meta-llama/Llama-3.1-70B
- Organización TartuNLP: https://huggingface.co/tartuNLP
- Organización TalTechNLP: https://huggingface.co/TalTechNLP
- Dataset IFEval-et: https://huggingface.co/datasets/tartuNLP/ifeval_et
- Dataset IFEval-en: https://huggingface.co/datasets/tartuNLP/ifeval_en
- Dataset Grammar-et: https://huggingface.co/datasets/TalTechNLP/grammar_et
- Dataset Inflection-et: https://huggingface.co/datasets/TalTechNLP/inflection_et
- Paper de referencia (arXiv): https://arxiv.org/abs/2603.02041
