# reaperdoesntknow/Qwen3-1.7B-Coder-Distilled-SFT

## Resumen

Qwen3-1.7B-Coder-Distilled-SFT es un ajuste fino del modelo Qwen3-1.7B de Qwen, desarrollado por el usuario reaperdoesntknow (Convergent Intelligence LLC, Research Division). Se trata de un modelo causal de 2.031.739.904 parametros (~2B) orientado a generacion de texto con enfasis en razonamiento STEM, logica formal e inferencia logica, entrenado en dos fases sobre la base de Qwen3-1.7B.

El entrenamiento combina destilacion de conocimiento desde un profesor de 30B (Qwen3-Coder-30B-A3B-Instruct) sobre 6.122 muestras de chain-of-thought STEM de 12 dominios, seguida de un SFT sobre aproximadamente 54.607 pares de instruccion-respuesta de inferencia logica proposicional. La hipotesis del autor es que la destilacion desde un profesor orientado a codigo transfiere patrones de descomposicion secuencial y seguimiento de estado que, posteriormente, el SFT de logica explicita.

Es relevante por su enfoque de destilacion en dos etapas sobre un modelo de borde (~2B), con licencia Apache 2.0 y pesos en safetensors, lo que facilita su despliegue en entornos con recursos limitados. El contexto de entrenamiento declarado es de 1024 tokens, y el modelo esta etiquetado unicamente para ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (causal LM, RoPE, GQA) |
| Parametros totales | 2.031.739.904 (~2B; 1,7B anunciados) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B, un transformer causal con RoPE y GQA. El pipeline de entrenamiento consta de dos etapas. La etapa 1 realiza destilacion de conocimiento desde Qwen3-Coder-30B-A3B-Instruct (un MoE de 30B con 3B activos) sobre 6.122 muestras de chain-of-thought STEM repartidas en 12 dominios (Physics 2.254, Linear Algebra 667, Differential Equations 636, Electromagnetism 580, Mathematics 576, Engineering 574, Classical Mechanics 343, Theoretical Mechanics 307, Advanced Calculus 268, Modern Physics 177, Physiology 114, Molecular Biology 71). La funcion de perdida combina cross-entropy ponderada por proof (55%, con peso 2.5x a 1.5x sobre tokens de derivacion) y divergencia KL de destilacion (45%, temperatura T=2.0 escalada por T²). Se entreno 1 epoca con 5.815 muestras, batch efectivo de 8, learning rate 1.5e-5 a 1e-6 con decaimiento coseno y precision bf16.

La etapa 2 aplica SFT sobre KonstantinDob/logic_inference_dataset (aproximadamente 54.607 pares, 5.491 problemas unicos de inferencia, split IID, formato LOGICINFERENCEe reproducido del paper LogicInference de Santiago Ontanon, Google Research). Se entreno 1 epoca con batch efectivo de 8, learning rate 5e-6 y gradient checkpointing en bf16. Como innovacion destacable, el autor propone que la destilacion desde un profesor Coder transfiere patrones de descomposicion y seguimiento de estado que el SFT de logica formal activa de forma explicita, en lugar de ensenar logica desde cero.

## Capacidades

- Generacion de texto en ingles con razonamiento paso a paso (chain-of-thought).
- Razonamiento matematico y fisico: derivaciones en calculo avanzado, algebra lineal, ecuaciones diferenciales, electromagnetismo, mecanica clasica y teorica, fisica moderna.
- Razonamiento en ingenieria y ciencias de la vida (fisiologia, biologia molecular).
- Inferencia logica formal: logica proposicional, entailment logico y reglas de inferencia con premisas y conclusiones explicitas.
- Generacion de codigo y tareas de descomposicion secuencial, heredadas del profesor Qwen3-Coder-30B-A3B-Instruct.
- Etiquetas think heredadas de la familia Qwen3 (segun la model card, el modelo base soporta modo de razonamiento).
- Soporte de tool calling / function calling: no disponible (no declarado en la model card).
- Soporte de agentes y multi-step reasoning: parcial, limitado al razonamiento de cadena de pensamiento y la inferencia logica; no se declara soporte de agentes.
- Capacidades multilingues: limitadas al ingles (idioma declarado: en).
- Vision y audio: no disponibles.

## Casos de uso

- Tutoria STEM automatizada: el modelo puede resolver problemas de fisica, matematicas e ingenieria mostrando derivaciones paso a paso, gracias a su entrenamiento en 6.122 muestras CoT de 12 dominios STEM; adecuado para generar explicaciones didacticas en ingles.
- Verificacion de inferencias logicas: util para validar argumentos proposicionales y reglas de inferencia en pipelines de evaluacion de razonamiento, dado el SFT sobre ~54.607 pares del dataset LogicInference.
- Generacion asistida de demostraciones matematicas: puede producir derivaciones rigurosas en calculo, algebra lineal y ecuaciones diferenciales siguiendo el formato Proof/Final Answer del entrenamiento.
- Despliegue en borde (edge): con ~2B parametros y pesos safetensors de 4.1 GB en el repo, es viable en GPUs de consumo para inferencia local de tareas de razonamiento en ingles.
- Preprocesado de problemas cientificos: extraccion y estructura de enunciados STEM con resolucion intermedia, integrable en pipelines de datos para generar datasets CoT adicionales.
- Prototipado de asistentes tecnicos en ingles: base para aplicaciones conversacionales de dominio cientifico con contexto corto (1024 tokens), adecuada para consultas puntuales mas que para dialogos largos.
- Investigacion en destilacion: referencia reproducible para estudiar el efecto de destilar desde un profesor Coder hacia un modelo pequeno y luego aplicar SFT de logica, con hiperparametros y datasets documentados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en bf16, aproximadamente 4-5 GB para los pesos (~2B parametros) mas overhead de activaciones y KV cache; en cuantizacion de 8 bits, ~2,5 GB; en 4 bits, ~1,5-2 GB (estimaciones a partir del tamano de parametros; no se declaran cuantizaciones oficiales).
- GPU recomendadas: A100, H100 o L40S para despliegue en servidor; RTX 4090, RTX 3090 o RTX 4080 para inferencia local en bf16.
- Cabe en GPU de consumo: si, en GPUs con 6 GB o mas de VRAM en bf16 y en GPUs de 4 GB o mas con cuantizacion de 4 bits.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag tgi y endpoints_compatible), vLLM, llama.cpp/Ollama mediante conversion a GGUF (no se proporcionan pesos GGUF en el repo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-1.7B-Coder-Distilled-SFT | ~2B | 1024 tokens (entrenamiento) | Destilacion Coder + SFT de logica | Apache 2.0 | Hugging Face (safetensors) |
| Qwen/Qwen3-1.7B (base) | ~2B | no disponible en la informacion | Modelo base generalista | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-Coder-30B-A3B-Instruct (profesor) | 30B totales, 3B activos (MoE) | no disponible en la informacion | Codigo y razonamiento | Apache 2.0 | Hugging Face |

El modelo ajustado hereda el tamano y la licencia del base Qwen3-1.7B, pero especializa el comportamiento hacia STEM y logica formal en ingles. Frente al profesor de 30B, ofrece un coste de inferencia mucho menor a cambio de capacidad reducida y contexto de entrenamiento de solo 1024 tokens. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la model card; al estar entrenado solo en ingles y en dominios STEM, el rendimiento fuera de esos dominios puede degradarse.
- Riesgo de alucinacion: presente como en cualquier modelo de ~2B; las derivaciones y conclusiones logicas deben verificarse en contextos criticos.
- Limitaciones de contexto: la longitud de contexto de entrenamiento es de 1024 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Limitaciones de idioma: solo ingles declarado; no hay garantia de calidad en castellano u otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3-1.7B y el profesor Qwen3-Coder-30B-A3B-Instruct tienen sus propias condiciones que deben revisarse.
- Caveats para produccion: el modelo es un ajuste fino de un autor individual (reaperdoesntknow) con 1 like y 2.934 descargas en el Hub; no se han publicado benchmarks ni evaluaciones independientes, por lo que su calidad en produccion no esta validada.
- El formato de entrenamiento esperado (plantillas de Proof/Final Answer y de Instruction/Response) condiciona el estilo de las respuestas; fuera de esas plantillas el comportamiento puede ser menos predecible.
- No se proporcionan pesos cuantizados oficiales ni configuraciones de despliegue validadas para vLLM o llama.cpp.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Coder-Distilled-SFT
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Profesor de destilacion: https://huggingface.co/Qwen/Qwen3-Coder-30B-A3B-Instruct
- Dataset de inferencia logica: https://huggingface.co/datasets/KonstantinDob/logic_inference_dataset
- Paper LogicInference: https://openreview.net/pdf?id=HAGeIS_Lcg9
- Perfil del autor de datasets STEM: https://huggingface.co/0xZee
- Organizacion: https://convergentintel.com
