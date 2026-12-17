# splendor1811/MOPD-R1-Qwen-1.5B-naive-k1-step100

## Resumen

MOPD-R1-Qwen-1.5B-naive-k1-step100 es un checkpoint experimental de investigación derivado de deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B, publicado por el usuario splendor1811 en el marco del proyecto MOPD Lab. Se trata de un modelo de 1.777 millones de parámetros de la familia Qwen2 (base Qwen2.5-Math) afinado mediante destilación multi-profesor con un objetivo de gradiente de política y ratio logarítmico K1, tras 100 actualizaciones completas de optimizador sobre 6.400 prompts muestreados.

El modelo busca combinar capacidades de razonamiento matemático, generación de código e instrucciones complejas en un único estudiante de 1,5B, usando tres profesores especializados: JustRL (razonamiento general), DeepCoder (código) y UltraData-IF (seguimiento de instrucciones). Es relevante como material reproducido y auditable: el autor publica código de entrenamiento y resultados, y el checkpoint permite estudiar cómo evoluciona un estudiante durante el proceso de destilación en un paso concreto.

No obstante, se trata de un checkpoint intermedio (step 100), no de un modelo final, y el propio autor advierte de que el código y el razonamiento generados pueden ser incorrectos. No se dispone de licencia explícita en los metadatos del Hub, aunque la model card indica que se hereda el aviso MIT del modelo base y que el lanzamiento está pensado para investigación no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2, base Qwen2.5-Math) |
| Parametros totales | 1.777.088.000 (~1,78B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (la evaluacion usa hasta 16.384 tokens para matematicas y codigo, y 8.192 por turno en instrucciones) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizaciones GGUF/INT8/INT4 no publicadas) |
| Idiomas soportados | No disponible (heredados del modelo base; no declarados en la model card) |
| Licencia | No disponible en metadatos del Hub; la model card menciona herencia del aviso MIT del modelo base y uso previsto para investigacion no comercial |
| Formato de pesos | safetensors (repo de 3,6 GB) |

## Arquitectura y entrenamiento

El modelo parte de DeepSeek-R1-Distill-Qwen-1.5B, un transformer decoder-only de la familia Qwen2 construido sobre Qwen2.5-Math, con plantilla de chat de DeepSeek R1. El checkpoint corresponde al estudiante tras 100 actualizaciones completas de optimizador (full-parameter) sobre 6.400 prompts muestreados, con la variante "naive-k1" del proyecto MOPD.

El procedimiento de destilación es multi-profesor y por dominio: el estudiante genera una muestra por prompt, un especialista puntúa los tokens según el dominio del prompt y se aplica un objetivo basado en el ratio logarítmico K1 junto con gradientes de política, con learning rate 1e-6. Los profesores son JustRL-DeepSeek-1.5B (razonamiento), DeepCoder-1.5B-Preview (código) y UltraData-IF-1.5B (seguimiento de instrucciones). Cada lote contiene 64 prompts, con un tope de 4.096 tokens de prompt y 7.168 tokens de respuesta. Los datos de entrenamiento provienen de open-r1/DAPO-Math-17k-Processed, agentica-org/DeepCoder-Preview-Dataset (solo subconjuntos TACO y PrimeIntellect) y facebook/Multi-IF; los prompts se filtraron, deduplicaron y reformatearon, y solo se usaron prompts de primer turno fuera del holdout agrupado.

## Capacidades

- Generación de texto conversacional con plantilla de chat de DeepSeek R1.
- Razonamiento matemático, heredado de la base Qwen2.5-Math y reforzado con el profesor JustRL.
- Generación de código, reforzada con el profesor DeepCoder (subconjuntos TACO y PrimeIntellect).
- Seguimiento de instrucciones multi-turno, reforzado con el profesor UltraData-IF y datos Multi-IF.
- Modo de razonamiento con etiquetas think, según la plantilla de chat del modelo base.
- No se documenta soporte de tool calling, function calling ni uso de agentes en la información disponible.
- No se documenta soporte de visión, audio ni otras modalidades.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Investigación sobre destilación multi-profesor: el checkpoint permite reproducir y auditar el efecto de 100 pasos de optimizador con el objetivo K1 sobre un estudiante de 1,5B, comparando contra el modelo base y contra checkpoints posteriores del mismo proyecto.
- Evaluación de razonamiento matemático en entornos de laboratorio: con hasta 16.384 tokens de generación por pregunta, es adecuado para experimentos de chain-of-thought en problemas de competición, siempre que se validen las salidas por el carácter experimental del checkpoint.
- Experimentos de generación de código asistida: el entrenamiento con DeepCoder permite probar el comportamiento del estudiante en tareas de programación de los subconjuntos TACO y PrimeIntellect, con verificación automática de tests.
- Estudio de seguimiento de instrucciones multi-turno: el uso de Multi-IF y UltraData-IF lo hace útil para analizar cómo evoluciona la adherencia a instrucciones complejas a lo largo del entrenamiento.
- Base para ablaciones de hiperparámetros: al ser un checkpoint intermedio con código y resultados publicados, sirve como punto de partida para comparar variantes (k1 frente a otras formulaciones, número de pasos, mezcla de profesores).
- Prototipado en local con hardware de consumo: con 1,78B de parámetros y pesos safetensors, puede cargarse en GPU de gama media para pruebas cualitativas de razonamiento y código antes de escalar a modelos mayores.
- Análisis de sesgos y fallos de destilación: el checkpoint permite estudiar modos de error introducidos por la destilación multi-profesor, como mezcla de estilos de razonamiento o regresiones en dominios no cubiertos por los profesores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card enlaza a una página de resultados del repositorio del proyecto (docs/results.md), pero las cifras concretas no están incluidas en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 3,6 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 4 y 6 GB según longitud de contexto.
- VRAM estimada en cuantización INT8: alrededor de 2 GB de pesos; en INT4/GGUF Q4: alrededor de 1 GB de pesos.
- GPU recomendadas: A100, H100 o L40S para evaluación a contexto largo (hasta 16.384 tokens); RTX 4090, RTX 3090 o RTX 4080 para inferencia cómoda en BF16.
- Cabe en GPU de consumo: sí, en tarjetas con 6-8 GB o más en BF16, y en tarjetas de 4 GB con cuantización INT4/GGUF.
- Opciones de despliegue: transformers (método indicado por el autor, con dtype="auto" y device_map="auto"), text-generation-inference (tag endpoints_compatible), y en principio llama.cpp, Ollama o vLLM si se generan conversiones GGUF o se usa el formato safetensors con un runtime compatible con Qwen2.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MOPD-R1-Qwen-1.5B-naive-k1-step100 | 1,78B | No disponible (evaluado hasta 16.384 tokens) | Sin benchmarks publicados en la informacion | No disponible en metadatos; herencia MIT del base y uso no comercial segun model card | Hugging Face (splendor1811) |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B | 1,78B | No disponible en la informacion | No disponible en la informacion | MIT (segun model card) | Hugging Face (deepseek-ai) |
| hbx/JustRL-DeepSeek-1.5B | 1,78B (derivado de la misma base) | No disponible en la informacion | No disponible en la informacion | No disponible en la informacion | Hugging Face (hbx) |
| agentica-org/DeepCoder-1.5B-Preview | 1,78B (derivado de la misma base) | No disponible en la informacion | No disponible en la informacion | No disponible en la informacion | Hugging Face (agentica-org) |
| Thinking-Space/UltraData-IF-1.5B | 1,78B (derivado de la misma base) | No disponible en la informacion | No disponible en la informacion | No disponible en la informacion | Hugging Face (Thinking-Space) |

## Limitaciones y advertencias

- Checkpoint experimental intermedio (step 100): el autor advierte explícitamente de que el código y el razonamiento generados pueden ser incorrectos; no debe usarse como modelo de producción sin validación exhaustiva.
- Riesgo de alucinación: al ser un estudiante destilado en fase temprana, la fidelidad a los profesores puede ser parcial y aparecer respuestas plausibles pero incorrectas en matemáticas y código.
- Licencia: no consta licencia explícita en los metadatos del Hub; la model card menciona herencia del aviso MIT del modelo base y uso previsto para investigación no comercial. Los datos Multi-IF de Meta están bajo CC BY-NC 2.0, lo que restringe el uso comercial de derivados entrenados con ellos.
- Restricciones de uso comercial: la model card indica que el lanzamiento está pensado para investigación no comercial y recomienda revisar los términos upstream antes de reutilizarlo.
- Contexto e idiomas: no se declaran longitudes de contexto máximas ni idiomas soportados; la evaluación usa hasta 16.384 tokens en matemáticas y código y 8.192 por turno en instrucciones, pero no se garantiza un contexto nativo mayor.
- Sesgos: no documentados en la información proporcionada; los sesgos de los profesores y del modelo base pueden propagarse al estudiante.
- Capacidades no verificadas: no hay evidencia de soporte de tool calling, agentes, visión o audio; asumir su ausencia salvo prueba empírica.
- Reproducibilidad: el checkpoint no incluye filas de entrenamiento, respuestas, estado del optimizador ni credenciales; la reproducibilidad exacta depende del código externo del proyecto MOPD_research.

## Enlaces

- Hugging Face: https://huggingface.co/splendor1811/MOPD-R1-Qwen-1.5B-naive-k1-step100
- Repositorio de código y evaluación: https://github.com/splendor1811/MOPD_research
- Resultados del proyecto: https://github.com/splendor1811/MOPD_research/blob/main/docs/results.md
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Revisión del estudiante: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B/tree/ad9f0ae0864d7fbcd1cd905e3c6c5b069cc8b562
- Profesor JustRL: https://huggingface.co/hbx/JustRL-DeepSeek-1.5B
- Profesor DeepCoder: https://huggingface.co/agentica-org/DeepCoder-1.5B-Preview
- Profesor UltraData-IF: https://huggingface.co/Thinking-Space/UltraData-IF-1.5B
- Dataset DAPO-Math-17k-Processed: https://huggingface.co/datasets/open-r1/DAPO-Math-17k-Processed
- Dataset DeepCoder-Preview: https://huggingface.co/datasets/agentica-org/DeepCoder-Preview-Dataset
- Dataset Multi-IF: https://huggingface.co/datasets/facebook/Multi-IF
- Licencia CC BY-NC 2.0 de Multi-IF: https://creativecommons.org/licenses/by-nc/2.0/
