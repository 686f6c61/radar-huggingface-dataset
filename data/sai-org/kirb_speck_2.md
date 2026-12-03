# sai-org/Kirb_Speck_2

## Resumen

Kirb_Speck_2 es un modelo de lenguaje causal de tipo Llama con aproximadamente 134,5 millones de parámetros (162.826.560 según los pesos en safetensors), publicado por sai-org bajo licencia Apache-2.0. No es un modelo entrenado desde cero: se trata de un checkpoint derivado de la estirpe Kirb_Speck, que a su vez procede de HuggingFaceTB/SmolLM-135M. Su particularidad es que incorpora una edición de calibración del cabezal de salida (`lm_head`) mediante una actualización de rango 1, sin gradientes, orientada a corregir el sesgo de prior en tareas de completado factual de un solo token (factual cloze).

La intervención es extremadamente localizada: afecta a unos 1.967 de los 49.152 tokens del vocabulario, modifica aproximadamente el 0,31 % de la norma del cabezal de salida y deja intactas las capas del transformer y los embeddings de entrada. El objetivo declarado es reducir el sesgo de prior del modelo en preguntas factuales de respuesta corta, aceptando a cambio una pérdida de fluidez en prosa genérica (la perplejidad pasa de 40,3 a 58,1).

Es relevante ahora como ejemplo reproducible de edición de pesos (weight editing) de bajo coste sobre modelos pequeños, útil para investigación en calibración de priors y en evaluación de técnicas gradient-free. No debe confundirse con un modelo de propósito general: su ventana de contexto es de 8.192 tokens, solo soporta inglés y su rendimiento en generación libre queda degradado por el propio proceso de edición.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo Llama (derivado de SmolLM-135M) |
| Parametros totales | 162.826.560 según safetensors (la model card indica ~134,5M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en float32; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`), con `tie_word_embeddings=false` |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal decoder-only con la configuración estándar de Llama empleada por SmolLM-135M: atención multi-cabeza con RoPE, capas pre-norm y tokenizador BPE propio del modelo base. La longitud de contexto es de 8.192 tokens. Los pesos se distribuyen en float32 y el cabezal de salida se almacena de forma explícita, sin ataduras con los embeddings de entrada.

No se ha realizado un entrenamiento adicional desde cero ni fine-tuning supervisado: la modificación consiste en una edición de rango 1 sobre `lm_head`, calculada sin gradientes. Se construyen dos priors de calibración (`b_generic`, sobre prosa neutra, y `b_cloze`, sobre 59 prompts de cloze disjuntos del benchmark) y se aplica la actualización `W_lm <- W_lm - (gamma / s̄) · b_M u^T` con `gamma = 0.18`, enmascarando al top 4 % (percentil 96). El resultado toca 1.967 de 49.152 tokens y en torno al 0,31 % de la norma del cabezal. El resto de pesos del transformer y los embeddings de entrada permanecen sin cambios. Los detalles metodológicos están en `edit_info.json` y `RESULTS.md`.

## Capacidades

- Generación de texto causal en inglés para completados cortos y prosa sencilla.
- Completado factual de un solo token (cloze), que es el caso para el que se calibró la edición.
- Razonamiento multistep: no documentado ni evaluado.
- Generación de código: no documentada.
- Matemáticas: no documentadas.
- Tool calling / function calling: no soportado de forma nativa ni documentado.
- Capacidades de agente: no documentadas.
- Multilingüismo: limitado a inglés.
- Capacidades especiales: no dispone de modo thinking, visión ni audio; la única característica diferencial es la calibración del prior de salida.

## Casos de uso

- Investigación en edición de pesos: servir como referencia reproducible para estudiar cómo una actualización de rango 1 sobre el cabezal de salida altera el sesgo de prior en tareas de cloze, comparando contra el checkpoint base SmolLM-135M.
- Evaluación de calibración de priors: usar el modelo para medir la diferencia entre precisión factual de un solo token y fluidez en prosa, replicando el benchmark de 54 ítems y el cálculo de perplejidad.
- Docencia y divulgación: ejemplo didáctico de técnicas gradient-free aplicadas a modelos pequeños, con trazabilidad completa en `edit_info.json` y `RESULTS.md`.
- Prototipado de completado factual controlado: en pipelines internos donde se consulta al modelo con preguntas de respuesta única y se filtra la salida, aprovechando la mejora de precisión en el conjunto held-out (40,7 % a 70,4 %).
- Baseline en experimentos de alineación: punto de partida para comparar con fine-tuning supervisado o DPO en modelos de menos de 200M de parámetros.
- Pruebas de infraestructura de inferencia: modelo ligero para validar despliegues con transformers o text-generation-inference antes de pasar a modelos mayores, dado su reducido tamaño (repo de 4,0 GB en float32).
- Generación de texto corto en inglés con revisión humana: únicamente en escenarios de baja criticidad y con validación posterior, dado el deterioro de fluidez documentado.

## Benchmarks y rendimiento

Los únicos datos publicados corresponden al benchmark de cloze factual de un solo token de 54 ítems y a la perplejidad en frases genéricas. No hay resultados de MMLU, HumanEval, GSM8K ni de otras suites estándar.

| Metrica | Base | Editado | Delta |
|---|---:|---:|---:|
| Cloze factual, conjunto completo | 26/54 (48,1 %) | 39/54 (72,2 %) | +24,1 pts |
| Cloze factual, dev | 55,6 % | 74,1 % | +18,5 pts |
| Cloze factual, held-out | 40,7 % | 70,4 % | +29,7 pts |
| Cloze factual, validación cruzada 5-fold | 48,1 % | 72,4 % | +24,3 pts |
| Perplejidad en frases genéricas | 40,3 | 58,1 | +44 % |

## Requisitos de hardware

- VRAM estimada para inferencia en float32: en torno a 0,65 GB solo para pesos (162,8M × 4 bytes), más overhead de activaciones y caché KV; con contexto de 8.192 tokens el consumo adicional de caché KV es reducido pero no despreciable.
- En cuantización de 8 bits el modelo cabría holgadamente en menos de 0,5 GB; en 4 bits, por debajo de 0,3 GB. No obstante, el autor no publica variantes cuantizadas.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; también cabe en CPU para inferencia de baja concurrencia.
- Cabe en GPU consumer: sí, en todas las gamas actuales, incluidas GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: transformers (soporte oficial), text-generation-inference (etiqueta `text-generation-inference` en el repo) y endpoints compatibles. No se documentan recetas para llama.cpp, Ollama ni vLLM.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Kirb_Speck_2 | ~134,5M (162,8M en safetensors) | 8.192 | Apache-2.0 | Edición de rango 1 sobre `lm_head`; solo inglés; perplejidad degradada |
| SmolLM-135M | ~135M | 2.048 (configuración original de SmolLM) | Apache-2.0 | Modelo base de la estirpe; mayor fluidez, menor precisión en cloze calibrado |
| SmolLM2-135M | ~135M | 8.192 | Apache-2.0 | Sucesor de SmolLM con más datos de entrenamiento; referencia habitual en esta franja de tamaño |
| Qwen2.5-0.5B | ~500M | 32.768 | Apache-2.0 | Mayor tamaño y contexto; no directamente comparable en coste de inferencia |

La comparación con SmolLM-135M es la más pertinente, ya que Kirb_Speck_2 deriva de ella. Los datos de rendimiento de SmolLM2-135M y Qwen2.5-0.5B en el benchmark de cloze de 54 ítems no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- La edición es una calibración de prior, no una incorporación de conocimiento: no añade información factual nueva al modelo.
- Los hiperparámetros se seleccionaron mediante validación cruzada de 5 folds sobre el mismo benchmark de 54 ítems, por lo que las ganancias deben tratarse como aproximadas y potencialmente sobreajustadas al conjunto de evaluación.
- La fluidez en prosa genérica se degrada de forma notable: la perplejidad sube un 44 % (40,3 a 58,1), lo que desaconseja su uso para generación libre de texto.
- Solo soporta inglés; no hay evaluación multilingüe.
- Riesgo de alucinación y de generar contenido incorrecto, sesgado o inseguro; el autor recomienda revisión humana en flujos sensibles.
- No apto para decisiones legales, médicas, financieras o de seguridad crítica sin evaluación independiente.
- La licencia Apache-2.0 permite uso comercial, pero exige conservar el archivo `LICENSE` y las atribuciones de la estirpe SmolLM-135M/Kirb_Speck en redistribuciones y obras derivadas.
- No se publican resultados en benchmarks estándar (MMLU, HumanEval, GSM8K), lo que limita la comparación con otros modelos.
- El recuento de parámetros de la model card (~134,5M) no coincide con el de los pesos safetensors (162.826.560); conviene verificar la configuración antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sai-org/Kirb_Speck_2
- Modelo base SmolLM-135M: https://huggingface.co/HuggingFaceTB/SmolLM-135M
- Archivos de metodología y evaluación en el repo: `RESULTS.md`, `edit_info.json`
- Contacto del mantenedor: Kabilan M (SAI), sai.org.india@gmail.com
- No se han encontrado en la búsqueda web papers, blogs, repositorios ni demos adicionales asociados a este modelo.
