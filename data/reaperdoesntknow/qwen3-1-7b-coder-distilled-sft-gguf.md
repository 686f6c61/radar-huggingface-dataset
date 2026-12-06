# reaperdoesntknow/Qwen3-1.7B-Coder-Distilled-SFT-GGUF

## Resumen

Qwen3-1.7B-Coder-Distilled-SFT-GGUF es la version cuantizada en formato GGUF del modelo reaperdoesntknow/Qwen3-1.7B-Coder-Distilled-SFT, un modelo de 1.700 millones de parametros construido sobre Qwen/Qwen3-1.7B y desarrollado por Reaperdoesntrun / Convergent Intelligence LLC (Research Division). Su proposito es ofrecer razonamiento estructurado (logica proposicional, matematicas y STEM) en un paquete de aproximadamente 1,2 GB, pensado para despliegue local y en dispositivos de borde mediante llama.cpp y runtimes compatibles.

El modelo se construye en dos etapas: primero una destilacion de conocimiento desde Qwen3-Coder-30B-A3B-Instruct sobre 6.122 muestras de cadena de pensamiento STEM, y despues un ajuste supervisado (SFT) sobre aproximadamente 54.607 pares de inferencia logica del dataset KonstantinDob/logic_inference_dataset, basado en el paper LogicInference de Santiago Ontanon. El resultado es un modelo pequeno que intenta realizar inferencia explicita antes de concluir, con licencia Apache 2.0.

La relevancia actual radica en su tamano: es un modelo de 2.031.739.904 parametros totales que cabe en GPUs de consumo e incluso en moviles con la cuantizacion Q4_K_M, manteniendo un enfoque especifico en razonamiento logico y resolucion de problemas STEM con formato de derivacion. Es importante senalar que, pese al nombre "Coder", el autor advierte explicitamente que no es un generador de codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3-1.7B) |
| Parametros totales | 2.031.739.904 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (los ejemplos usan n_ctx=1024) |
| Tipos de cuantizacion | F16, Q8_0, Q5_K_M, Q4_K_M |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-1.7B, un transformer decoder-only. Sobre esa base se aplica un proceso de dos etapas documentado por el autor. La etapa 1 consiste en destilacion desde Qwen3-Coder-30B-A3B-Instruct sobre 6.122 muestras de cadena de pensamiento STEM, usando entropia cruzada ponderada por prueba (2,5x a 1,5x en tokens de derivacion) mas divergencia KL con temperatura T=2.0. El objetivo declarado es transferir patrones de descomposicion estructurada (logica secuencial, seguimiento de estado, razonamiento composicional) a traves del paisaje softmax del profesor.

La etapa 2 es un ajuste supervisado sobre aproximadamente 54.607 pares de logica proposicional del dataset KonstantinDob/logic_inference_dataset, en formato LOGICINFERENCE, derivado del paper LogicInference de Santiago Ontanon (Google Research). El modelo aprende a realizar la inferencia primero y concluir despues. La model card menciona fundamentos matematicos propios del autor (Discrepancy Calculus, Topological Knowledge Distillation) que, segun indica, se preservan a traves de la cuantizacion porque los limites estructurales detectados durante el entrenamiento quedan fijados en los pesos. No se detalla el numero total de tokens de entrenamiento ni la composicion completa del dataset mas alla de las cifras citadas.

## Capacidades

- Razonamiento logico proposicional: inferencia explicita antes de la conclusion, con formato de derivacion.
- Razonamiento STEM: resolucion de problemas de matematicas y fisica con cadenas de pensamiento estructuradas.
- Razonamiento de sentido comun y logica formal basica (silogismos, validez de argumentos).
- Generacion de texto conversacional en ingles.
- Soporte de formato de prompt dual: derivacion STEM ("Solve the following problem carefully...") e instruccion/respuesta ("### Instruction: ... ### Response:").
- No soporta tool calling ni function calling de forma documentada.
- No soporta agentes multi-paso de forma documentada.
- Capacidades multilingues limitadas al ingles.
- No dispone de vision ni audio.
- No dispone de modo thinking explicito con etiquetas think documentado en esta variante.

## Casos de uso

- Verificacion de argumentos logicos en herramientas educativas: el modelo puede evaluar la validez de silogismos y argumentos proposicionales, explicando el razonamiento paso a paso, gracias al SFT sobre 54.607 pares de inferencia logica.
- Tutoria de logica y matematicas en entornos sin conectividad: con Q4_K_M (~1,2 GB) puede ejecutarse en un movil o en un portatil modesto mediante llama.cpp u Ollama, ofreciendo retroalimentacion estructurada offline.
- Preprocesamiento de razonamiento en pipelines de datos: usar el modelo como primer paso para generar derivaciones logicas o STEM que luego se validan con un modelo mayor, aprovechando su bajo coste de inferencia.
- Clasificacion y filtrado de problemas STEM: el modelo puede determinar si un enunciado es resoluble, si falta informacion o si la conclusion se sigue de las premisas, util en sistemas de moderacion de contenido tecnico.
- Prototipado rapido de asistentes de razonamiento en el borde: integrable en aplicaciones de escritorio (LM Studio) o en contenedores ligeros para demos de inferencia logica sin GPU dedicada.
- Generacion de explicaciones didacticas de derivaciones matematicas: con el prompt de derivacion STEM, produce pasos intermedios razonados utiles para materiales de estudio, siempre con verificacion humana posterior.
- Evaluacion comparativa de tecnicas de destilacion: sirve como caso de estudio reproducible de destilacion coder→STEM y SFT de logica en un modelo de 1,7B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: F16 ~3,8 GB; Q8_0 ~2,1 GB; Q5_K_M ~1,4 GB; Q4_K_M ~1,2 GB (cifras de tamano de fichero dadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM libre para Q4_K_M; RTX 3060/4060 o superiores para cuantizaciones mayores; A100/H100 no son necesarias para este tamano.
- Cabe en GPU de consumo: si, en practicamente todas las GPU modernas con 4 GB o mas; Q4_K_M puede ejecutarse incluso en CPU o en moviles.
- Opciones de despliegue: llama.cpp (CLI y binding de Python llama-cpp-python), Ollama, LM Studio y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3-1.7B-Coder-Distilled-SFT-GGUF (este) | 2,03B | no disponible | Razonamiento logico/STEM destilado | Apache 2.0 | GGUF |
| Qwen/Qwen3-1.7B | 1,7B | no disponible en esta ficha | Modelo base generalista | Apache 2.0 | safetensors |
| Qwen3-1.7B-Coder-Distilled (etapa 1) | 1,7B | no disponible | Solo destilacion coder→STEM | Apache 2.0 | safetensors |
| Qwen3-1.7B-Distilled-30B-A3B-SFT-GGUF | 1,7B | no disponible | Profesor instruct + SFT legal | Apache 2.0 | GGUF |

La comparativa se limita a variantes del mismo autor y al modelo base, ya que no se dispone de datos de benchmarks que permitan contrastar rendimiento con alternativas externas de la misma categoria.

## Limitaciones y advertencias

- Modelo de 1,7B: capacidad limitada para inferencias multi-paso con muchos cuantificadores; el propio autor advierte que puede exceder su capacidad.
- No es un generador de codigo pese al nombre "Coder"; el profesor transfiere patrones de descomposicion, no habilidades de programacion.
- No es un verificador formal de pruebas; las salidas deben verificarse siempre en contextos criticos.
- Riesgo de alucinacion inherente a modelos pequenos, especialmente en problemas STEM complejos o fuera de distribucion.
- Solo soporta ingles; no se documenta soporte multilingue.
- No se documentan sesgos especificos, pero al derivar de Qwen3-1.7B puede heredar sesgos del modelo base y de los datasets de destilacion y SFT.
- La longitud de contexto no se especifica en la informacion disponible; los ejemplos usan n_ctx=1024, lo que sugiere un uso previsto de contexto corto.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen3-1.7B y de los datasets empleados.
- Las afirmaciones sobre "Discrepancy Calculus" y "Topological Knowledge Distillation" son del autor y no han sido validadas de forma independiente en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Coder-Distilled-SFT-GGUF
- Modelo fuente (precision completa): https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Coder-Distilled-SFT
- Variante etapa 1: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Coder-Distilled
- Variante instruct + legal SFT GGUF: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B-SFT-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Profesor de destilacion: https://huggingface.co/Qwen/Qwen3-Coder-30B-A3B-Instruct
- Dataset de inferencia logica: https://huggingface.co/datasets/KonstantinDob/logic_inference_dataset
- Paper LogicInference: https://openreview.net/pdf?id=HAGeIS_Lcg9
- llama.cpp: https://github.com/ggerganov/llama.cpp
- LM Studio: https://lmstudio.ai/
- Convergent Intelligence LLC: https://convergentintel.com
