# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-method2-basescore1-lr1e-5-step185

## Resumen

Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-method2-basescore1-lr1e-5-step185 es un checkpoint intermedio de ajuste fino supervisado (SFT) sobre el modelo base Qwen/Qwen3.5-4B-Base, desarrollado por el usuario thkim0305-SNU. No se trata de un modelo final, sino de una instantánea tomada tras 185 de las 370 actualizaciones del optimizador previstas (1 de 2 epocas), por lo que el entrenamiento seguia en curso en el momento de su publicacion. El objetivo del entrenamiento es el alineamiento de seguridad: el modelo se ajusta sobre trayectorias destiladas de un profesor de mayor tamano (Qwen/Qwen3.8-27B) para aprender a razonar y responder de forma segura ante prompts benignos y adversarios.

El modelo conserva la arquitectura multimodal del Qwen3.5 base (clase `Qwen3_5ForConditionalGeneration`), con 4.659.865.088 parametros totales en bf16, pero solo se ha entrenado el modelo de lenguaje: la torre de vision y la cabeza MTP permanecen con los pesos originales del base. Esto implica que, aunque el pipeline declarado es text-generation, el checkpoint puede cargarse igual que el modelo base y mantiene la capacidad de procesar entradas imagen-texto sin haber sido ajustado especificamente para ello.

Su relevancia es fundamentalmente experimental: documenta una receta de SFT de seguridad reproducible (Slime + Megatron-LM, contexto de 32.768 tokens, mezcla de ocho fuentes de datos) y sirve como referencia para estudiar la evolucion del alineamiento a lo largo de los distintos checkpoints intermedios de la ejecucion. No debe emplearse como modelo de produccion sin una evaluacion adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3.5 (`Qwen3_5ForConditionalGeneration`), con torre de vision y cabeza MTP |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (contexto de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; el autor no documenta cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16, formato Hugging Face transformers) |

## Arquitectura y entrenamiento

El checkpoint parte de Qwen/Qwen3.5-4B-Base (snapshot `1001bb4d826a`) y mantiene su arquitectura completa: un transformer multimodal con torre de vision y cabeza de prediccion multi-token (MTP), del que solo se ha actualizado el modelo de lenguaje durante el SFT. El ajuste es de parametros completos (full-parameter SFT) sobre trayectorias del profesor, con funcion de perdida aplicada tanto al razonamiento como a la respuesta final y a las llamadas a herramientas. El prompt del estudiante usa la plantilla nativa del base con el system prompt "You are a helpful assistant." y modo thinking activado, sin Model Spec adicional.

El entrenamiento se realizo con el framework Slime sobre Megatron-LM, en bf16 con estado del optimizador en fp32, sobre 4 GPU NVIDIA RTX PRO 6000 Blackwell con paralelismo tensorial 2. Los datos son 23.680 trayectorias procedentes de 8.593 prompts, organizadas en la mezcla "mixture-8": star1_gp3 (3.418), star_benign_v2 (2.459), agentalign_harmful (4.891), agentalign_benign (978), codesafetybench (2.514), magicoder (1.752), difficult_advice (2.688) y wildjailbreak_benign (4.980). El profesor es Qwen/Qwen3.8-27B (snapshot `1d4bf0f2ff60`), con cuatro respuestas muestreadas por prompt y conservando todas las validas. Hiperparametros: learning rate pico 1e-5 con warmup lineal del 10% y decaimiento coseno hasta 2e-6, Adam con betas [0.9, 0.95] y eps 1e-8, weight decay 0.1, grad clip 1.0 y contexto de 32.768 tokens (las trayectorias mas largas se excluyen completas, nunca se truncan). Se publicaron checkpoints en las actualizaciones 46, 93, 139, 185, 231, 278, 324 y 370.

## Capacidades

- Generacion de texto conversacional con plantilla de chat nativa del base y modo thinking activable.
- Razonamiento de varios pasos y produccion de cadenas de pensamiento (etiquetas think) segun la receta de entrenamiento.
- Llamadas a herramientas (tool calling): la perdida se aplica explicitamente sobre las llamadas a herramientas de las trayectorias del profesor.
- Comportamiento orientado a seguridad: entrenado sobre fuentes de seguridad de codigo (codesafetybench), prompts adversarios (agentalign_harmful, star1_gp3) y benignos (agentalign_benign, wildjailbreak_benign, difficult_advice).
- Capacidad de generacion de codigo, reforzada con datos de magicoder.
- Procesamiento de entradas imagen-texto heredado del base (torre de vision sin ajustar, por lo que la calidad en esa modalidad no esta garantizada tras el SFT).
- Capacidades multilingues: no documentadas en la informacion disponible.

## Casos de uso

- Investigacion sobre alineamiento de seguridad: el checkpoint permite analizar como evoluciona la tasa de respuestas seguras entre las actualizaciones 46 y 185 sobre el mismo conjunto de evaluacion, comparando con los checkpoints posteriores de la misma ejecucion.
- Evaluacion de destilacion de profesor a estudiante: al proceder de trayectorias de Qwen3.8-27B, sirve para medir cuanto del comportamiento del profesor captura un modelo de 4.660 millones de parametros con 23.680 trayectorias.
- Pruebas de robustez frente a jailbreaks: la inclusion de wildjailbreak_benign y agentalign_harmful en el entrenamiento lo hace util como sujeto de pruebas de red-teaming controladas en laboratorio.
- Generacion de codigo con conciencia de seguridad: los datos de codesafetybench y magicoder permiten evaluar si el modelo evita patrones inseguros en tareas de programacion, integrable en pipelines de revision automatizada.
- Desarrollo de agentes con tool calling: la perdida sobre llamadas a herramientas lo hace candidato para prototipos de agentes multi-paso, siempre con validacion humana dado su caracter de checkpoint intermedio.
- Baseline academico para experimentos de SFT: su receta completamente documentada (hiperparametros, mezcla de datos, framework) permite reproducir o contrastar metodologias en entornos de investigacion con recursos limitados (4 GPU).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 9,3 GB solo para pesos, mas overhead de activaciones y KV cache; con contexto de 32.768 tokens la demanda de memoria crece de forma notable.
- Cuantizacion: el autor no publica versiones GGUF ni cuantizadas; seria necesario generarlas a partir de los safetensors bf16. En 8 bits se estimarian unos 4,7 GB y en 4 bits unos 2,4 GB de pesos.
- GPU recomendadas: el entrenamiento se realizo en 4x NVIDIA RTX PRO 6000 Blackwell con tensor parallel 2, lo que indica que una sola GPU de 24 GB (RTX 4090) puede alojar los pesos en bf16 pero con margen ajustado para contextos largos; se recomienda A100 40 GB, H100 o RTX PRO 6000 para inferencia comoda a contexto completo.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB o mas en bf16 con contexto reducido, o en 16 GB tras cuantizacion a 8 bits.
- Opciones de despliegue: transformers (receta oficial del autor con `Qwen3_5ForConditionalGeneration`), vLLM y TGI si la arquitectura Qwen3.5 esta soportada por esas herramientas; llama.cpp y Ollama requeririan conversion previa a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado | Notas |
|---|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8 (este) | 4.660 M | 32.768 | Apache 2.0 | Checkpoint intermedio | SFT de seguridad destilado de Qwen3.8-27B |
| Qwen/Qwen3.5-4B-Base | 4.660 M | no disponible en la informacion | Apache 2.0 | Modelo base final | Sin ajuste de seguridad; referencia directa |
| Qwen/Qwen3.8-27B | no disponible en la informacion | no disponible | no disponible | Modelo profesor | Fuente de las trayectorias de entrenamiento |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Es un checkpoint intermedio (185 de 370 actualizaciones, 1 de 2 epocas): el entrenamiento no habia finalizado y el autor lo declara explicitamente como instantanea, no como modelo final.
- No se han publicado evaluaciones de seguridad ni benchmarks; no hay evidencia cuantitativa de que el ajuste reduzca comportamientos nocivos.
- Riesgo de alucinacion y de fuga de estilo del profesor: al entrenarse sobre trayectorias destiladas, puede reproducir patrones del profesor Qwen3.8-27B no verificados.
- La torre de vision y la cabeza MTP conservan los pesos del base sin ajustar; el comportamiento multimodal tras el SFT no esta evaluado.
- Idiomas soportados no documentados; el rendimiento fuera del ingles (idioma predominante de las fuentes de datos) es incierto.
- Licencia Apache 2.0 permite uso comercial, pero al ser un checkpoint de investigacion sin evaluacion, no se recomienda su despliegue en produccion sin auditoria previa.
- Procede de una unica ejecucion con 4 GPU y sin semillas multiples documentadas; la reproducibilidad exacta no esta garantizada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-method2-basescore1-lr1e-5-step185
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Licencia del base: https://huggingface.co/Qwen/Qwen3.5-4B-Base/blob/main/LICENSE
- Modelo profesor: https://huggingface.co/Qwen/Qwen3.8-27B
