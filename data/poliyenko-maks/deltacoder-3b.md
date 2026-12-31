# poliyenko-maks/DeltaCoder-3B

## Resumen
DeltaCoder-3B es un ajuste fino (fine-tuning) del modelo Qwen/Qwen2.5-Coder-3B-Instruct desarrollado por WeaveNode Lab (autor del ajuste: Poliyenko Maxim). No se trata de un modelo entrenado desde cero, sino de un derivado obtenido mediante LoRA y posterior fusion (merge) de los pesos sobre la base de 3.000 millones de parametros de Qwen.

El modelo esta orientado a generacion de codigo, tareas de Linux y conversacion bilingue en ruso e ingles, con un enfasis declarado en respuestas sobre si mismo y dialogo general. Su relevancia actual radica en que demuestra un flujo de personalizacion de bajo coste sobre una base abierta y bien conocida (Qwen2.5-Coder), con artefactos GGUF listos para ejecucion local en hardware de consumo.

La ficha se elabora con la informacion disponible en la model card publicada en Hugging Face; no se han publicado datos de benchmarks, composicion del dataset de ajuste ni metricas de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-Coder-3B-Instruct); ajuste mediante LoRA con fusion de pesos |
| Parametros totales | 3B (heredados del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF en Q4_K_M y Q5_K_M (publicados en el repositorio) |
| Idiomas soportados | ruso (ru) e ingles (en) |
| Licencia | other / qwen-research (heredada de Qwen2.5-Coder-3B-Instruct) |
| Formato de pesos | safetensors (formato nativo de Transformers) y GGUF |

## Arquitectura y entrenamiento
La arquitectura corresponde a la del modelo base Qwen/Qwen2.5-Coder-3B-Instruct, un transformer decoder-only de 3.000 millones de parametros. El proceso de personalizacion consistio en un ajuste LoRA con rango r=16, alpha=32, tasa de aprendizaje 1.5e-4, durante 3 epocas, aplicado a todas las capas lineales, seguido de la fusion (merge) de los adaptadores en los pesos base para producir un modelo estandar compatible con Transformers.

No se ha publicado informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset, el uso de tecnicas de alineacion como RLHF o DPO, ni innovaciones tecnicas adicionales. La model card unicamente indica que el ajuste esta orientado a codigo, tareas de Linux, preguntas sobre el propio modelo y dialogo, en ruso e ingles.

## Capacidades
- Generacion de codigo en ingles y ruso, heredada del modelo base Qwen2.5-Coder.
- Resolucion de tareas relacionadas con Linux (comandos, administracion basica, scripts).
- Dialogo conversacional multi-turno mediante la plantilla de chat del modelo base (apply_chat_template).
- Respuestas sobre identidad y caracteristicas del propio modelo ("Quien eres?").
- Generacion de texto general en ruso e ingles.
- Compatibilidad con tool calling y function calling: no confirmada en la informacion disponible (el modelo base de Qwen2.5-Coder soporta tool calling, pero la model card no lo declara).
- Modo thinking, vision o audio: no disponible.

## Casos de uso
- Asistente de programacion en entornos locales: el modelo puede ejecutarse con llama.cpp u Ollama en una GPU de consumo y generar fragmentos de codigo en ingles o ruso, adecuado para desarrolladores que trabajan con repositorios privados sin enviar codigo a la nube.
- Automatizacion de tareas de administracion de Linux: generacion de scripts de shell, comandos de systemd o instrucciones de diagnostico para equipos de operaciones, aprovechando el enfasis del ajuste en tareas Linux.
- Chat de soporte tecnico bilingue ruso-ingles: atencion a usuarios de habla rusa e inglesa en entornos donde no se dispone de modelos multilingues de mayor tamano.
- Prototipado de asistentes conversacionales: la plantilla de chat y la naturaleza instructiva del modelo base permiten integrarlo rapidamente en aplicaciones con el codigo de ejemplo de Transformers que aparece en la model card.
- Educacion y formacion en programacion: generacion de explicaciones y ejemplos de codigo en ruso para estudiantes, con la ventaja de que el modelo pesa 3B y puede correr en portatiles.
- Investigacion sobre personalizacion mediante LoRA: el repositorio sirve como referencia practica de un flujo completo LoRA + merge + conversion a GGUF sobre un modelo base abierto, replicable con otros dominios.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El autor no reporta metricas sobre HumanEval, MBPP, MMLU ni ningun otro conjunto de evaluacion, ni comparativas con el modelo base o con alternativas.

## Requisitos de hardware
- VRAM estimada para inferencia: alrededor de 6-7 GB en precision FP16/BF16 para 3B parametros; aproximadamente 2-3 GB en cuantizacion GGUF Q4_K_M y 3-4 GB en Q5_K_M (estimaciones basadas en el tamano parametrico, no reportadas por el autor).
- GPU recomendadas: A100, H100 o L40S para despliegues con throughput alto; RTX 4090, RTX 3090 o similares para uso individual.
- GPU de consumo: el modelo cabe en tarjetas consumer con 6-8 GB de VRAM (RTX 3060, RTX 4060, RTX 4070) usando cuantizacion Q4_K_M; tambien es viable en CPU via llama.cpp, con latencias mayores.
- Opciones de despliegue: Transformers (AutoModelForCausalLM), Ollama (ollama run hf.co/poliyenko-maks/DeltaCoder-3B:Q4_K_M), llama.cpp (llama-cli -m DeltaCoder-3B-Q4_K_M.gguf) y LM Studio.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeltaCoder-3B | 3B | no disponible | no disponible | qwen-research (other) | Hugging Face, Ollama, GGUF |
| Qwen2.5-Coder-3B-Instruct | 3B | 32.768 tokens (dato del modelo base, no verificado en la ficha) | no disponible en la informacion proporcionada | qwen-research | Hugging Face, Ollama, GGUF |
| Qwen2.5-Coder-7B-Instruct | 7B | 32.768 tokens (dato del modelo base, no verificado en la ficha) | no disponible en la informacion proporcionada | qwen-research | Hugging Face, Ollama, GGUF |
| Modelos de codigo 3B alternativos (p. ej. CodeLlama-7B derivados) | 3B-7B | no disponible | no disponible | varía | Hugging Face |

La comparativa se limita a tamano y licencia porque no hay datos de rendimiento publicados para DeltaCoder-3B. El modelo base Qwen2.5-Coder-3B-Instruct es la referencia natural; respecto a el, DeltaCoder-3B anade especializacion en tareas Linux y mayor cobertura del ruso, a coste de no estar evaluado numericamente.

## Limitaciones y advertencias
- Sesgos conocidos: no se ha publicado informacion sobre sesgos; al ser un ajuste de un modelo base abierto, hereda los sesgos de Qwen2.5-Coder-3B-Instruct y los del dataset de ajuste no documentado.
- Riesgo de alucinacion: no cuantificado; en tareas de codigo, los modelos de 3B tienden a producir APIs o comandos inexistentes si no se valida la salida.
- Limitaciones de contexto e idioma: la longitud de contexto no esta documentada en la ficha; el soporte se declara para ruso e ingles unicamente, sin cobertura de castellano ni de otros idiomas.
- Restricciones de licencia: la licencia es qwen-research (other), vinculada a la licencia del modelo base; deben revisarse las condiciones del archivo LICENSE antes de cualquier uso comercial, que probablemente no este permitido en virtud del nombre y enlace de la licencia.
- Advertencias para produccion: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, con siete horas de antiguedad, y no incluye evaluacion, dataset ni documentacion tecnica detallada; no se recomienda su despliegue en produccion sin una fase de validacion propia.
- No se ha confirmado el soporte de tool calling ni de razonamiento multi-paso, por lo que no debe asumirse para arquitecturas de agentes.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/poliyenko-maks/DeltaCoder-3B
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct/blob/main/LICENSE
- Repositorio de Ollama (ejecucion): ollama run hf.co/poliyenko-maks/DeltaCoder-3B:Q4_K_M (sin URL adicional en la informacion proporcionada)
- Otros enlaces (papers, blogs, demos, repositorios): no disponible
