# reaperdoesntknow/Qwen3-1.7B-Coder-Distilled-SFT

## Resumen

Qwen3-1.7B-Coder-Distilled-SFT es un modelo de lenguaje causal de aproximadamente 2.000 millones de parámetros desarrollado por reaperdoesntknow (Convergent Intelligence LLC, Research Division) a partir de Qwen/Qwen3-1.7B. El modelo se construye en dos etapas: primero una destilación de conocimiento desde Qwen3-Coder-30B-A3B-Instruct para establecer una base de razonamiento STEM estructurado, y después un ajuste supervisado (SFT) sobre unos 54.600 problemas de inferencia lógica formal. El objetivo declarado es que el modelo pequeño herede los patrones de descomposición secuencial del profesor Coder y los materialice en tareas de lógica proposicional.

La propuesta resulta relevante porque explora si un modelo de 1,7B puede adquirir estructura de razonamiento procedente de un profesor MoE de 30B mediante destilación KL con temperatura 2.0, y si esa estructura se transfiere de forma efectiva a dominios formales como la lógica de primer orden. El modelo está pensado para entornos edge y despliegue ligero, con licencia Apache 2.0 y pesos en safetensors.

Arquitectónicamente es un transformer causal Qwen3 con RoPE y atención GQA, sin innovaciones estructurales propias: la contribución está en el pipeline de entrenamiento y en la combinación de datasets, no en la arquitectura. La longitud de contexto declarada en la model card es de 1024 tokens durante el entrenamiento, lo que limita su uso en producción a tareas de contexto corto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (transformer causal, RoPE, GQA) |
| Parametros totales | 2.031.739.904 (1,7B anunciados) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (entrenamiento) |
| Tipos de cuantizacion | no disponible en la model card; pesos en safetensors bf16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B, un transformer causal denso con RoPE y atención GQA. Sobre esa base se aplica un pipeline de dos etapas. La etapa 1 realiza destilación de conocimiento desde Qwen3-Coder-30B-A3B-Instruct usando 6.122 muestras de chain-of-thought STEM repartidas en 12 dominios (física 2.254, álgebra lineal 667, ecuaciones diferenciales 636, electromagnetismo 580, matemáticas 576, ingeniería 574, mecánica clásica 343, mecánica teórica 307, cálculo avanzado 268, física moderna 177, fisiología 114 y biología molecular 71). La función de pérdida combina cross-entropy ponderada por prueba (55%, con peso 2,5→1,5 sobre tokens de derivación) y divergencia KL de destilación (45%, T=2.0 escalada por T²). Se entrena 1 época, batch efectivo 8, learning rate 1,5e-5→1e-6 con schedule coseno y precisión bf16.

La etapa 2 aplica SFT sobre KonstantinDob/logic_inference_dataset, con unas 54.607 parejas instrucción-respuesta derivadas de 5.491 problemas únicos de inferencia lógica (split IID, formato LOGICINFERENCEe, basado en el paper LogicInference de Santiago Ontañón). Se entrena 1 época, batch efectivo 8, learning rate 5e-6 (inferior al de la etapa 1 para preservar el backbone), gradient checkpointing activado y bf16. No se documenta uso de RLHF ni DPO, ni innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto causal en inglés con formato instrucción-respuesta.
- Razonamiento STEM con derivaciones paso a paso en matemáticas, física, ingeniería y biología.
- Razonamiento lógico formal: lógica proposicional, implicación lógica e inferencia con premisas explícitas.
- Cadena de pensamiento (chain-of-thought) entrenada explícitamente en ambos dominios.
- Capacidad de código heredada del profesor Coder, aunque no se documenta su magnitud tras el SFT.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: solo inglés declarado.
- Capacidades especiales (visión, audio, thinking mode): no disponibles.

## Casos de uso

- Resolución de problemas de lógica proposicional: el modelo está ajustado específicamente sobre inferencia lógica formal, por lo que puede recibir premisas y reglas y producir una conclusión derivada paso a paso, útil en herramientas educativas o de verificación.
- Tutoría STEM de contexto corto: con 1024 tokens de ventana, encaja en sesiones de una sola pregunta-respuesta sobre cálculo, mecánica o electromagnetismo, donde el modelo muestra la derivación completa.
- Generación de explicaciones matemáticas para documentación técnica: puede producir derivaciones intermedias que sirvan como material didáctico o comentarios en cuadernos de cálculo.
- Prototipado en edge: con 2B parámetros y licencia Apache 2.0, es viable en dispositivos con recursos limitados para asistentes locales de resolución de problemas.
- Filtrado y clasificación de razonamientos: puede usarse para generar cadenas de razonamiento que después se validen con un verificador simbólico en pipelines de evaluación.
- Base para experimentos de destilación: sirve como punto de partida reproducible para investigar la transferencia de estructura de razonamiento desde profesores grandes a modelos pequeños.
- Generación de código asistida en contextos cortos: hereda del profesor Coder la capacidad de descomponer problemas, aunque no se documenta su rendimiento específico en código.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 4-5 GB para los pesos (2,03B parámetros) más overhead de activaciones y caché KV.
- VRAM estimada en cuantización de 8 bits: aproximadamente 2,5-3 GB; en 4 bits, en torno a 1,5-2 GB (estimaciones a partir del tamaño de parámetros, no verificadas por el autor).
- GPU recomendadas: cualquier GPU consumer con 8 GB o más (RTX 3060, RTX 4060, RTX 4070, RTX 4090) para bf16; A100 o H100 solo si se necesita throughput alto en batch.
- Cabe en GPU consumer: sí, en la mayoría de tarjetas con 6-8 GB o más.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag endpoints_compatible), y previsiblemente llama.cpp/Ollama si se generan cuantizaciones GGUF, aunque no se documentan en el repo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| Qwen3-1.7B-Coder-Distilled-SFT | 2,03B | 1024 (entrenamiento) | Destilación Coder 30B + SFT lógica | apache-2.0 |
| Qwen/Qwen3-1.7B (base) | 1,7B | contexto nativo de Qwen3 (no confirmado aquí) | Modelo generalista | apache-2.0 |
| Qwen3-Coder-30B-A3B-Instruct (profesor) | 30B (MoE) | no disponible | Código y agentes | apache-2.0 |

La comparación con el modelo base y con el profesor es la más directa, ya que el autor no ofrece referencias frente a otros modelos pequeños especializados en razonamiento. No se dispone de datos de benchmarks que permitan comparar rendimiento real.

## Limitaciones y advertencias

- Ventana de contexto de solo 1024 tokens en entrenamiento, insuficiente para conversaciones largas, documentos extensos o agentes multi-paso.
- Solo inglés declarado; no hay evidencia de capacidades multilingües.
- Riesgo de alucinación en derivaciones matemáticas y lógicas, especialmente fuera de los dominios de entrenamiento.
- Entrenamiento de una sola época por etapa sobre datasets relativamente pequeños; posible sobreajuste a los formatos exactos de instrucción usados.
- No se documentan evaluaciones de sesgo, seguridad ni robustez adversarial.
- El SFT sobre lógica proposicional puede degradar capacidades generales del modelo base no medidas por el autor.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; el modelo se distribuye tal cual.
- El repositorio tiene pocas descargas y likes (2.774 y 1 respectivamente), lo que limita la validación comunitaria.
- No se documentan cuantizaciones oficiales ni integración con vLLM, llama.cpp u Ollama.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Coder-Distilled-SFT
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Profesor de destilación: https://huggingface.co/Qwen/Qwen3-Coder-30B-A3B-Instruct
- Dataset de inferencia lógica: https://huggingface.co/datasets/KonstantinDob/logic_inference_dataset
- Paper LogicInference (Ontañón): https://openreview.net/pdf?id=HAGeIS_Lcg9
- Organización de datasets STEM: https://huggingface.co/0xZee
- Sitio del desarrollador: https://convergentintel.com
