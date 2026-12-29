# Sposborn/llm-course-ch12-smollm2-grpo-reasoning

## Resumen

`Sposborn/llm-course-ch12-smollm2-grpo-reasoning` es un ajuste fino de `HuggingFaceTB/SmolLM2-135M-Instruct` publicado por el usuario Sposborn como ejercicio del capítulo 12 del curso de LLM de Hugging Face. El proyecto aplica Group Relative Policy Optimization (GRPO) mediante `GRPOTrainer` de la librería TRL sobre un modelo base de 134,5 millones de parámetros, incorporando adaptadores LoRA durante el entrenamiento.

A diferencia de un ajuste supervisado al uso, el modelo se entrena con dos señales de recompensa verificables: una recompensa de formato que exige una estructura XML con etiquetas think y answer, y una recompensa de exactitud aritmética que compara el entero dentro de la etiqueta answer con la respuesta correcta. Es relevante porque replica a escala pequeña (apta para consumo) el paradigma de razonamiento de DeepSeek-R1, demostrando que un preset de 135 M puede aprender cadenas de razonamiento estructuradas con RL.

El modelo es de texto únicamente, con licencia Apache 2.0 y compatibilidad con el ecosistema `transformers` y con endpoints de text-generation-inference. Su valor es educativo y de investigación sobre RL con recompensas verificables, no de producción generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama) |
| Parametros totales | 134.515.008 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (heredada del base; no especificada en los metadatos) |
| Tipos de cuantizacion | No disponible (pesos safetensors; compatible con cuantizacion externa vía GPTQ/AWQ/GGUF) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de SmolLM2-135M-Instruct: un transformer decoder-only ligero de la familia Llama, con 134,5 M de parámetros densos y tokenizador compatible. No se introduce ningún cambio estructural; el trabajo se concentra en el procedimiento de alineamiento.

El entrenamiento utiliza `GRPOTrainer` (TRL) con adaptadores LoRA y dos recompensas verificables. La primera es binaria sobre la estructura: la salida debe contener un bloque de etiquetas think seguido de un bloque de etiquetas answer con formato XML válido. La segunda es de verificación aritmética: se extrae el entero dentro de la etiqueta answer y se compara exactamente contra la etiqueta de referencia. La combinación de ambas penaliza salidas con razonamiento mal estructurado y respuestas numéricas incorrectas. No se indica tamaño del dataset, número de pasos, hiperparámetros de LoRA ni composición de los datos de entrenamiento.

## Capacidades

- Generacion de texto conversacional de formato corto, heredada del modelo instruido base.
- Razonamiento estructurado mediante cadenas dentro de etiquetas think, seguidas de una respuesta separada en etiquetas answer.
- Resolucion de problemas aritmeticos simples con salida entera verificable.
- Modo instructivo: acepta mensajes con roles usuario/asistente.
- Idiomas: solo ingles.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision ni audio.

## Casos de uso

- Demostracion didactica de RL con recompensas verificables: sirve para reproducir el pipeline GRPO + LoRA del capítulo 12 del curso de Hugging Face y comparar curvas de recompensa entre recompensa de formato y de exactitud.
- Investigacion sobre formatos de razonamiento: permite comprobar si un modelo de 135 M aprende a emitir cadenas internas antes de responder cuando se le entrena con una recompensa basada en etiquetas think/answer.
- Aritmetica elemental como benchmark de RL: utilizable como banco de pruebas para evaluar si nuevas funciones de recompensa o hiperparámetros mejoran la tasa de acierto exacto en operaciones con enteros.
- Prototipado de evaluacion automatica: la salida estructurada en etiquetas answer permite parsear la respuesta sin ambiguedad en pipelines de evaluacion propios.
- Experimentos de cuantizacion y compresion: al ser un modelo de 0,5 GB, es adecuado para estudiar cuantizacion a 4/8 bits o destilacion hacia formatos GGUF sin coste de infraestructura.
- Inferencia en CPU para entornos de aula: con 134,5 M de parametros cabe en portatiles y Raspberry Pi, lo que facilita talleres practicos sobre RL y decodificacion donde no hay GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 0,3 GB de pesos (0,5 GB en el repositorio incluyendo ficheros auxiliares), mas overhead de activaciones y KV cache.
- En cuantizacion 8 bits el modelo pesa menos de 0,15 GB; en 4 bits ronda los 0,08 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (RTX 3050/3060/4060/4090, incluso integradas); modelos de servidor como A100 o H100 estan sobredimensionados.
- Cabe en GPU consumer con holgura: la inferencia cabe incluso en CPU y en dispositivos de borde con 1 GB de RAM.
- Opciones de despliegue: transformers, text-generation-inference (etiqueta `text-generation-inference` presente), llama.cpp/Ollama si se convierte a GGUF, vLLM (compatible con arquitectura Llama).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; dado el tamano, la latencia en GPU consumer sera de decenas de milisegundos por token, pero no se aporta medicion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Sposborn/llm-course-ch12-smollm2-grpo-reasoning | 134,5 M | No disponible | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| HuggingFaceTB/SmolLM2-135M-Instruct (modelo base) | 134,5 M | 2.048 tokens segun la model card publica (no explicito en los metadatos consultados) | Apache 2.0 | Hugging Face |
| DeepSeek-R1-Distill-Qwen-1.5B (referencia de la tecnica) | 1,5 B | 32.768 tokens (aprox., segun documentacion publica) | MIT | Hugging Face |

No se dispone de datos de rendimiento del modelo ajustado para una comparativa cuantitativa.

## Limitaciones y advertencias

- Modelo de 134,5 M de parametros: la calidad de razonamiento y de generacion es muy limitada frente a modelos de 1 B o mas.
- Solo ingles; no soporta castellano de forma fiable.
- Riesgo elevado de alucinacion y de razonamientos plausibles pero incorrectos; la recompensa de formato puede dar lugar a cadenas internas que no reflejan el proceso real de resolucion.
- Sesgos desconocidos: no se documenta evaluacion de sesgo ni composicion del dataset de RL.
- Licencia Apache 2.0 sin restricciones conocidas para uso comercial, pero el modelo es un artefacto educativo sin garantia de calidad.
- 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso ni validacion por la comunidad.
- Aviso de seguridad: la recompensa de formato se basa en etiquetas XML; consumir este modelo en produccion requiere validar y escapar la salida antes de renderizarla.

## Enlaces

- [Hugging Face: Sposborn/llm-course-ch12-smollm2-grpo-reasoning](https://huggingface.co/Sposborn/llm-course-ch12-smollm2-grpo-reasoning)
- [Modelo base: HuggingFaceTB/SmolLM2-135M-Instruct](https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct)
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
