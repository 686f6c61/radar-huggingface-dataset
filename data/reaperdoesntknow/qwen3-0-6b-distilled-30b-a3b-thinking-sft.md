# reaperdoesntknow/Qwen3-0.6B-Distilled-30B-A3B-Thinking-SFT

## Resumen

Qwen3-0.6B-Distilled-30B-A3B-Thinking-SFT es un ajuste fino de Qwen/Qwen3-0.6B publicado por el usuario reaperdoesntknow (Convergent Intelligence LLC, Research Division). El modelo se construye en dos etapas: primero una destilacion de conocimiento desde el profesor Qwen3-30B-A3B-Thinking-2507 sobre 6.122 muestras de chain-of-thought STEM, y despues un SFT en el dominio legal con el dataset Alignment-Lab-AI/Lawyer-Instruct. La tesis del autor es que ensenar primero "como razonar" y luego "sobre que razonar" transfiere mejor la estructura de razonamiento cuando el estudiante solo tiene 0,6B de parametros.

La arquitectura es la de Qwen3 (causal LM con RoPE y GQA), con 751.632.384 parametros totales y aproximadamente 1,5 GB de pesos en safetensors. La longitud de contexto indicada en la model card es de 1.024 tokens durante el entrenamiento. El modelo se distribuye bajo licencia Apache 2.0, esta orientado a ingles y se presenta como una opcion de borde ("edge") con menos de 500 MB en cuantizacion, ejecutable en un telefono.

Su relevancia actual radica en la relacion de compresion declarada de 50x frente al profesor MoE de 30B, y en una receta de destilacion poco habitual que combina cross-entropy ponderada por tokens de derivacion (55%) y divergencia KL a temperatura T=2.0 (45%). No obstante, la informacion publicada es escasa en cuanto a evaluacion: no se aportan benchmarks ni detalles del dataset legal mas alla de su nombre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (causal LM, RoPE, GQA) |
| Parametros totales | 751.632.384 (0,6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens (entrenamiento) |
| Tipos de cuantizacion | no disponible en la model card (el autor menciona menos de 500 MB cuantizado) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |
| Modelo base | Qwen/Qwen3-0.6B |
| Modelo profesor | Qwen/Qwen3-30B-A3B-Thinking-2507 |
| Tamano del repo | 1,5 GB |
| Ratio de compresion declarado | 50x |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-0.6B, un transformer causal con RoPE (rotary position embeddings) y GQA (grouped-query attention). Sobre esa base se aplica una destilacion de conocimiento en dos fases. En la fase 1, el estudiante se destila desde Qwen3-30B-A3B-Thinking-2507, un MoE de 30B totales y unos 3B activos por token en su variante Thinking. El autor argumenta que la variante Thinking produce distribuciones softmax de mayor entropia que la variante Instruct, lo que a temperatura T=2.0 expone al estudiante a un paisaje mas rico de estrategias de derivacion alternativas.

El dataset de la fase 1 consta de 6.122 muestras STEM de chain-of-thought repartidas en 12 dominios (Physics 2.254, Linear Algebra 667, Differential Equations 636, Electromagnetism 580, Mathematics 576, Engineering 574, Classical Mechanics 343, Theoretical Mechanics 307, Advanced Calculus 268, Modern Physics 177, Physiology 114 y Molecular Biology 71), todas del usuario 0xZee, mezcladas con semilla 42 y divididas 95/5 entre entrenamiento y evaluacion (5.815 muestras de entrenamiento). La funcion de perdida combina Proof-Weighted Cross-Entropy (55%, con peso 2,5x en tokens de derivacion que decae a 1,5x) y KL Divergence de destilacion (45%, T=2.0 escalada por T²). Los hiperparametros de la fase 1 son: 1 epoca, batch efectivo de 8, learning rate 1,5e-5 a 1e-6 con decaimiento coseno y precision bf16.

La fase 2 aplica SFT con TRL SFTTrainer sobre Alignment-Lab-AI/Lawyer-Instruct, con formato de instruccion y respuesta, 1 epoca, batch efectivo de 8, learning rate 5e-6 (inferior al de la fase 1 para preservar el backbone) y gradient checkpointing en bf16. El autor justifica el orden afirmando que el razonamiento legal es estructuralmente isomorfo al matematico (identificacion de premisas, encadenamiento logico, manejo de excepciones y argumentacion estructurada). No se menciona en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de texto y razonamiento en cadena (chain-of-thought) en dominios STEM: matematicas, fisica, algebra lineal, ecuaciones diferenciales, electromagnetismo, mecanica clasica y teorica, calculo avanzado, biologia molecular y fisiologia.
- Razonamiento de tipo legal tras la fase 2 de SFT, con formato de instruccion y respuesta.
- Instrucciones conversacionales en ingles (tag "conversational").
- Capacidad de mostrar derivaciones paso a paso cuando se le pide explicitamente ("Solve the following problem carefully and show a rigorous derivation").
- No hay evidencia en la informacion disponible de soporte de tool calling, function calling, agentes, razonamiento multi-paso autonomo, vision, audio ni modo thinking explicito con etiquetas think.
- Capacidades multilingues: solo ingles segun la model card.

## Casos de uso

- Tutoria academica de matematicas y fisica en dispositivos de borde: el modelo puede generar derivaciones paso a paso de problemas de calculo, mecanica o algebra lineal, y su tamano (menos de 500 MB cuantizado) permite ejecutarlo localmente en un telefono o en un portatil sin GPU dedicada.
- Asistente de resolucion de problemas para estudiantes de ingenieria: la receta de entrenamiento pondera los tokens de derivacion, de modo que el modelo tiende a mostrar el desarrollo intermedio en lugar de saltar a la respuesta final, algo util en contextos de estudio.
- Clasificacion y explicacion de conceptos juridicos basicos en ingles: tras el SFT con Lawyer-Instruct, puede responder preguntas como la diferencia entre delito grave y falta, con la cautela de que el dataset legal no esta detallado en la informacion disponible.
- Prototipado rapido de pipelines de razonamiento en entornos sin GPU: al ser un modelo de 0,6B con arquitectura Qwen3, se puede cargar en transformers con `device_map="auto"` y ejecutar en CPU o en GPUs de gama baja para validar prompts y formatos antes de escalar a modelos mayores.
- Generacion de explicaciones educativas en lote (batch) para plataformas de contenido STEM: el coste de inferencia es muy bajo en comparacion con modelos de 7B o 30B, lo que permite generar miles de derivaciones de ejemplo con una unica GPU.
- Investigacion sobre destilacion de conocimiento: el modelo sirve como caso de estudio reproducible de destilacion desde un profesor MoE Thinking a un estudiante denso de 0,6B, con hiperparametros y funcion de perdida documentados en la model card.
- Evaluacion de transferencia entre dominios: permite estudiar hasta que punto un backbone entrenado en STEM CoT conserva capacidades de razonamiento tras un SFT en un dominio distinto (legal), con un learning rate reducido explicitamente para no degradar el backbone.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5 GB en bf16 (pesos de 751M parametros), alrededor de 0,8 GB en fp16 y menos de 500 MB en cuantizacion segun el autor. El contexto de 1.024 tokens mantiene la KV cache pequena.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para bf16, o con menos de 1 GB para cuantizacion. Es viable en RTX 3060, RTX 4060, RTX 4090, A100 y H100, aunque estas ultimas estan sobredimensionadas para el modelo.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (GTX 1650 en adelante con cuantizacion) y tambien en CPU.
- Opciones de despliegue: transformers (metodo documentado en la model card), llama.cpp, Ollama y TGI (el tag text-generation-inference y endpoints_compatible estan presentes en los metadatos del Hub). vLLM es compatible por arquitectura Qwen3, aunque no aparece mencionado en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por el tamano del modelo y el contexto de 1.024 tokens, se espera una latencia muy baja en GPU consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-0.6B-Distilled-30B-A3B-Thinking-SFT | 0,6B | 1.024 (entrenamiento) | Apache 2.0 | Destilacion STEM + SFT legal | Hugging Face |
| Qwen/Qwen3-0.6B | 0,6B | no disponible en esta ficha | Apache 2.0 | Modelo base generalista | Hugging Face |
| Qwen/Qwen3-30B-A3B-Thinking-2507 | 30B totales / ~3B activos | no disponible en esta ficha | no disponible en esta ficha | Profesor MoE con modo Thinking | Hugging Face |

El modelo destilado se diferencia del base Qwen3-0.6B por el entrenamiento especifico en CoT STEM y legal, a costa de un contexto de entrenamiento reducido (1.024 tokens) y de un enfoque mas estrecho en dominios. Frente al profesor de 30B, ofrece una compresion declarada de 50x con la intencion de preservar estructura de razonamiento, aunque sin benchmarks publicados que lo respalden. No se dispone de datos de rendimiento de ninguno de los tres modelos en la informacion proporcionada, por lo que la comparativa cuantitativa no es posible.

## Limitaciones y advertencias

- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de que la destilacion preserve el rendimiento del profesor ni de que el SFT legal mejore tareas juridicas.
- El contexto de entrenamiento es de solo 1.024 tokens, lo que limita conversaciones largas, documentos extensos y razonamientos multi-paso que requieran mas ventana.
- El modelo esta entrenado unicamente en ingles; su uso en castellano no esta soportado ni evaluado.
- Riesgo de alucinacion elevado en un modelo de 0,6B, especialmente en dominios legales donde las afirmaciones erroneas pueden tener consecuencias practicas. No debe usarse como asesoramiento legal sin revision humana.
- El dataset legal (Alignment-Lab-AI/Lawyer-Instruct) no se detalla en la informacion disponible (numero de muestras, composicion, jurisdiccion), lo que impide evaluar sesgos y cobertura.
- La model card no documenta sesgos conocidos ni evaluaciones de seguridad.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-0.6B y el profesor Qwen3-30B-A3B-Thinking-2507 tienen sus propias condiciones que conviene verificar antes de un despliegue comercial.
- El modelo se presenta como "edge" y ejecutable en telefono; en produccion conviene validar la calidad de las cuantizaciones, ya que el autor no especifica que formatos ha probado.
- No hay soporte documentado de tool calling, agentes ni vision, por lo que no es adecuado para pipelines que requieran esas capacidades.
- La fecha de creacion del repositorio (2026-03-22) y la de actualizacion (2026-12-15) indican un proyecto reciente y con pocas interacciones (2 likes), lo que sugiere poca validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Qwen3-0.6B-Distilled-30B-A3B-Thinking-SFT
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Modelo profesor: https://huggingface.co/Qwen/Qwen3-30B-A3B-Thinking-2507
- Dataset legal: https://huggingface.co/datasets/Alignment-Lab-AI/Lawyer-Instruct
- Autor de los datasets STEM: https://huggingface.co/0xZee
- Convergent Intelligence LLC: https://convergentintel.com
