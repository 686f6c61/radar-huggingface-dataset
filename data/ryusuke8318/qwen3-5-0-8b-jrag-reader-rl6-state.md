# ryusuke8318/Qwen3.5-0.8B-JRAG-Reader-rl6-state

## Resumen
Qwen3.5-0.8B-JRAG-Reader-rl6-state es un checkpoint intermedio de entrenamiento (estado de LoRA y optimizador) del modelo base Qwen/Qwen3.5-0.8B, desarrollado por el usuario ryusuke8318 para una tarea de RAG sobre Wikipedia en japones dentro de un curso de LLM (LLM講座2 2026). En concreto, recoge una etapa de aprendizaje por refuerzo con GRPO ("rl6") sobre el modelo de 0,8 mil millones de parametros de la familia Qwen3.5.

El objetivo del proyecto es que un modelo pequeno busque en Wikipedia japonesa y responda preguntas formuladas en japones. El checkpoint se publica principalmente para poder reanudar el entrenamiento, no como modelo de inferencia: la propia model card advierte de que contiene pesos LoRA y estado del optimizador, no un modelo listo para servir.

Su relevancia es acotada: se trata de un artefacto de investigacion y docencia, con cero descargas y cero likes en el momento de la consulta, que ejemplifica el uso de RL (GRPO) para afinar modelos pequenos en tareas de lectura de contexto en japones. El repo ocupa 7,5 GB, coherente con almacenar pesos y estado del optimizador, y el modelo se distribuye bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen/Qwen3.5-0.8B); el checkpoint anade adaptadores LoRA y estado del optimizador |
| Parametros totales | 0,8 mil millones (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el checkpoint no es de inferencia) |
| Idiomas soportados | japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | no disponible (estado de LoRA y optimizador; el repo ocupa 7,5 GB) |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3.5-0.8B, un transformer decoder-only de 0,8 mil millones de parametros con licencia Apache-2.0. Sobre esa base se ha aplicado un ajuste fino mediante LoRA durante un proceso de aprendizaje por refuerzo con GRPO (Group Relative Policy Optimization), del que este repositorio contiene unicamente un estado intermedio ("rl6"). Al tratarse de un checkpoint de reanudacion, incluye los pesos LoRA y el estado del optimizador, no los pesos consolidados para inferencia.

Los datos de entrenamiento declarados en la model card proceden de varios conjuntos en japones: JSQuAD (JGLUE, CC BY-SA 4.0), JaQuAD (CC BY-SA 3.0), JEMHopQA (CC BY-SA 4.0), cl-nagoya/auto-wiki-qa (CC BY-SA 4.0) y un conjunto de fragmentos de Wikipedia japonesa distribuido en el curso (CC BY-SA 4.0). Las transformaciones descritas consisten en convertir preguntas y respuestas al formato de entrenamiento y combinarlas con los documentos recuperados; las preguntas de dos pasos se sintetizaron con reglas y plantillas a partir de los articulos, sin generacion por LLM ni revision manual. La model card indica que cada modelo utilizo solo una parte de estos datos, aunque no se detalla el desglose concreto para este checkpoint.

## Capacidades
- Generacion de texto y respuesta a preguntas en japones sobre documentos recuperados (RAG), objetivo principal del proyecto.
- Aprendizaje por refuerzo con GRPO en curso: el checkpoint representa un estado intermedio de ese proceso, no un modelo final.
- Lectura de contexto: el modelo esta entrenado para combinar preguntas con fragmentos de Wikipedia japonesa.
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; las preguntas de dos pasos se mencionan como parte del dataset de entrenamiento.
- Multilingue: solo japones segun la etiqueta de idioma.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso
- Reanudar el entrenamiento de RL: el proposito declarado del repositorio es servir como checkpoint para continuar el ajuste con GRPO; se cargarian los pesos LoRA y el estado del optimizador para retomar la etapa "rl6".
- Investigacion sobre GRPO en modelos pequenos: permite reproducir y analizar el efecto del RL sobre un modelo de 0,8B en una tarea de lectura de contexto en japones.
- Experimentos de LoRA: al contener adaptadores, es util como referencia para comparar configuraciones de LoRA aplicadas a Qwen3.5-0.8B.
- Docencia en cursos de LLM: encaja en el contexto en que se creo (curso LLM講座2 2026) como ejemplo de pipeline de RAG con entrenamiento por refuerzo.
- Base para tareas de QA sobre Wikipedia japonesa: una vez consolidados los pesos y fusionado el LoRA, podria emplearse en sistemas de preguntas y respuestas sobre articulos de Wikipedia en japones.
- No es adecuado para despliegue directo en produccion ni para usarse como modelo de inferencia, segun la propia model card.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM para inferencia: no disponible (el artefacto no es de inferencia; ademas, el estado del optimizador aumenta los requisitos de almacenamiento y carga).
- GPU recomendadas: no disponible; el modelo base de 0,8B es pequeno y previsiblemente cabe en GPUs de consumo, pero no hay datos confirmados para este checkpoint.
- Cabe en GPU de consumo: no confirmado en la informacion proporcionada.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponible; al ser un checkpoint de reanudacion con LoRA y estado del optimizador, no es directamente desplegable.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-JRAG-Reader-rl6-state | 0,8B (base) | no disponible | sin benchmarks | Apache-2.0 | HF (0 descargas) |
| Qwen/Qwen3.5-0.8B | 0,8B | no disponible | no disponible | Apache-2.0 | HF (modelo base) |
| Qwen2.5-0.5B / 1.5B | 0,5B / 1,5B | no disponible | no disponible | Apache-2.0 | HF |
| Modelos japoneses pequenos (p. ej. de la familia cl-nagoya o llm-jp) | variable | no disponible | no disponible | variable | HF |

La comparativa es limitada porque el checkpoint no publica benchmarks y no es un modelo de inferencia; los datos de los modelos alternativos no estaban disponibles en la informacion proporcionada.

## Limitaciones y advertencias
- No es un modelo de inferencia: la model card indica explicitamente que contiene pesos LoRA y estado del optimizador de un entrenamiento RL en curso, para reanudar, no para usar.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no disponible; al ser un checkpoint de RAG, la calidad de respuesta no esta evaluada.
- Limitaciones de idioma y contexto: solo japones y longitud de contexto no disponible.
- Restricciones de licencia: el modelo se distribuye como Apache-2.0, pero los datasets de entrenamiento (JSQuAD, JEMHopQA, auto-wiki-qa, fragmentos de Wikipedia) tienen licencias CC BY-SA 4.0 o 3.0, con obligaciones de atribucion y comparticion que conviene revisar en uso comercial.
- Produccion: con cero descargas y cero likes, es un artefacto experimental de un curso; no hay garantias de calidad ni mantenimiento.
- El repo pesa 7,5 GB por el estado del optimizador, lo que complica la descarga y el almacenamiento respecto a un checkpoint de inferencia.

## Enlaces
- Hugging Face (repositorio del modelo): https://huggingface.co/ryusuke8318/Qwen3.5-0.8B-JRAG-Reader-rl6-state
- Modelo base Qwen/Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- JSQuAD (JGLUE): https://github.com/yahoojapan/JGLUE
- JaQuAD: https://github.com/SkelterLabsInc/JaQuAD
- JEMHopQA: https://github.com/aiishii/JEMHopQA
- cl-nagoya/auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Licencia CC BY-SA 3.0: https://creativecommons.org/licenses/by-sa/3.0/
