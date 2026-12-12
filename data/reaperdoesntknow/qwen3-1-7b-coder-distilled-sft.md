# reaperdoesntknow/Qwen3-1.7B-Coder-Distilled-SFT

## Resumen

Qwen3-1.7B-Coder-Distilled-SFT es un modelo de lenguaje causal de aproximadamente 2.000 millones de parametros desarrollado por Reaperdoesntrun, dentro de la division de investigacion de Convergent Intelligence LLC. Se construye sobre Qwen/Qwen3-1.7B mediante un pipeline de dos etapas: primero una destilacion de conocimiento desde Qwen3-Coder-30B-A3B-Instruct para establecer una base de razonamiento STEM estructurado, y despues un ajuste supervisado (SFT) sobre aproximadamente 54.600 problemas de inferencia logica.

La hipotesis del autor es que un modelo pequeno que ha aprendido derivaciones STEM de un profesor especializado en codigo ya posee estructura latente para logica secuencial, seguimiento de estado y razonamiento composicional. La segunda etapa de SFT sobre logica proposicional formal hace explicita esa estructura en lugar de ensenarla desde cero. El resultado es un modelo especializado en razonamiento paso a paso, matematicas, fisica, ingenieria y logica formal, orientado a despliegues en el borde (edge) y entornos con recursos limitados.

El modelo se distribuye con licencia Apache 2.0, unicamente en ingles, y esta pensado para tareas de generacion de texto con cadenas de razonamiento (chain-of-thought) y etiquetas think heredadas de la familia Qwen3. Su tamano compacto y su enfasis en razonamiento verificable lo hacen relevante para escenarios donde no es viable desplegar modelos de decenas de miles de millones de parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (causal LM, RoPE, GQA) |
| Parametros totales | 2.031.739.904 (~2B, 1.7B publicitados) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (entrenamiento); no se especifica contexto nativo extendido |
| Tipos de cuantizacion | no disponible (repo en safetensors bf16; no se listan GGUF/AWQ/GPTQ) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3: transformer causal con Rotary Position Embeddings (RoPE) y Grouped Query Attention (GQA). El entrenamiento se realizo en dos fases. La etapa 1 consistio en destilacion de conocimiento desde Qwen3-Coder-30B-A3B-Instruct sobre 6.122 muestras de chain-of-thought STEM (5.815 usadas efectivamente) repartidas en 12 dominios, con un total de 1 epoca, batch efectivo de 8, learning rate de 1.5e-5 a 1e-6 con decaimiento coseno, temperatura T=2.0 y precision bf16. La funcion de perdida combino una entropia cruzada ponderada por prueba (55%, con peso de 2.5x a 1.5x sobre tokens de derivacion) y una divergencia KL de destilacion (45%, escalada por T²).

La etapa 2 aplico SFT sobre KonstantinDob/logic_inference_dataset, con aproximadamente 54.607 pares instruccion-respuesta derivados de 5.491 problemas unicos de inferencia logica (split IID, formato LOGICINFERENCEe), cubriendo logica proposicional, implicacion logica e inferencia formal. Se entreno 1 epoca con batch efectivo de 8, learning rate de 5e-6 (inferior a la etapa 1 para preservar la base), gradient checkpointing activado y precision bf16. El formato de entrenamiento de la etapa 2 usa marcadores `### Instruction:` y `### Response:`, mientras que la etapa 1 emplea una plantilla de derivacion con secciones Problem, Proof y Final Answer.

## Capacidades

- Generacion de texto con cadenas de razonamiento explicitas (chain-of-thought) y etiquetas think.
- Razonamiento matematico: algebra lineal, calculo avanzado, ecuaciones diferenciales y matematicas generales.
- Razonamiento fisico: fisica clasica, mecanica teorica, electromagnetismo y fisica moderna.
- Razonamiento en ingenieria y disciplinas STEM afines.
- Inferencia logica formal: logica proposicional, implicacion logica y reglas de inferencia con premisas explicitas.
- Razonamiento de tipo codigo heredado del profesor Coder (descomposicion secuencial y seguimiento de estado).
- Generacion conversacional de un solo turno orientada a instrucciones.
- Soporte de tool calling / function calling: no disponible (no documentado en la model card).
- Soporte de agentes y razonamiento multi-paso: no documentado como capacidad de agente; el razonamiento multi-paso se limita al CoT interno.
- Capacidades multilingues: solo ingles.
- Capacidades especiales: modo de razonamiento con etiquetas think, salida de derivacion estructurada (Problem/Proof/Final Answer).

## Casos de uso

- Tutoria STEM automatizada: el modelo puede generar derivaciones paso a paso de problemas de fisica o calculo, mostrando el desarrollo completo antes de la respuesta final, gracias al formato de entrenamiento Problem/Proof/Final Answer.
- Verificacion de razonamiento logico: util para comprobar la validez de argumentos proposicionales y cadenas de implicacion en herramientas de ensenanza de logica formal, dado el SFT sobre el dataset de inferencia logica.
- Asistente de resolucion de problemas matematicos en entornos educativos con hardware limitado: sus ~2B parametros permiten ejecucion en GPU de consumo o incluso CPU, adecuado para plataformas de bajo coste.
- Generacion de explicaciones tecnicas en documentacion de ingenieria: puede descomponer conceptos de mecanica, electromagnetismo o ecuaciones diferenciales en pasos intermedios para manuales y material didactico.
- Prototipado rapido de pipelines de razonamiento: sirve como modelo de referencia para validar plantillas de CoT y formato de salida antes de escalar a modelos mayores.
- Filtrado y anotacion de datasets de razonamiento: puede generar cadenas de razonamiento candidatas para revision humana en la construccion de datasets de logica o STEM.
- Evaluacion comparativa de tecnicas de destilacion: util como caso de estudio de destilacion desde un profesor Coder a un alumno pequeno para investigacion en eficiencia de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en bf16, aproximadamente 4-5 GB solo para pesos (2,03B parametros x 2 bytes), mas overhead de activaciones y KV cache; en cuantizacion de 8 bits, en torno a 2-3 GB; en 4 bits, en torno a 1,5-2 GB (estimaciones teoricas, no verificadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bf16 (RTX 3060 Ti, RTX 4060, RTX 3070 en adelante); A100/H100 no necesarias dado el tamano.
- Cabe en GPU de consumo: si, en la mayoria de GPU consumer modernas con 8 GB o mas; tambien viable en CPU con cuantizacion.
- Opciones de despliegue: transformers (soporte nativo documentado); text-generation-inference por el tag del repo; vLLM, llama.cpp y Ollama no estan documentados en la model card y requeririan conversion a GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-1.7B-Coder-Distilled-SFT | ~2B | 1024 (entrenamiento) | Destilacion Coder + SFT logica | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-1.7B (base) | 1,7B | no disponible en esta ficha | Modelo generalista | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-Coder-30B-A3B-Instruct (profesor) | 30B (MoE, ~3B activos) | no disponible en esta ficha | Codigo y razonamiento | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Ventana de contexto de entrenamiento de solo 1024 tokens, insuficiente para conversaciones largas o documentos extensos.
- Entrenado exclusivamente en ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Riesgo de alucinacion en derivaciones matematicas y fisicas: el modelo puede producir pasos plausibles pero incorrectos, especialmente fuera de los dominios del dataset de entrenamiento.
- Datasets de entrenamiento de nicho y relativamente pequenos (6.122 muestras STEM y ~54.607 pares de logica), lo que puede limitar la generalizacion.
- Un solo epoch en cada etapa reduce el riesgo de sobreajuste pero tambien el grado de especializacion alcanzado.
- No hay evaluacion de benchmarks publicada, por lo que su calidad real no esta verificada de forma independiente.
- El modelo no documenta soporte de tool calling ni capacidades de agente, por lo que no deberia asumirse en produccion.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las licencias de los datasets de entrenamiento subyacentes.
- Solo 1 like y ~2.876 descargas en el momento de la ficha: ecosistema de validacion muy limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Coder-Distilled-SFT
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Profesor de destilacion: https://huggingface.co/Qwen/Qwen3-Coder-30B-A3B-Instruct
- Dataset de inferencia logica: https://huggingface.co/datasets/KonstantinDob/logic_inference_dataset
- Paper LogicInference: https://openreview.net/pdf?id=HAGeIS_Lcg9
- Organizacion de datasets STEM: https://huggingface.co/0xZee
- Web del desarrollador: https://convergentintel.com
