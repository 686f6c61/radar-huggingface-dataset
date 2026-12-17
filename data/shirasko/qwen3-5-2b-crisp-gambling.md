# shirasko/qwen3.5-2b-crisp-gambling

## Resumen

`shirasko/qwen3.5-2b-crisp-gambling` es un adaptador LoRA de desaprendizaje (unlearning) publicado por el usuario shirasko sobre el modelo base `Qwen/Qwen3.5-2B`. Su objetivo es eliminar selectivamente el concepto de "gambling" (apuestas y juego) del modelo mediante la tecnica CRISP (Concept Removal via Interpretable Sparse Projections), que combina proyecciones dispersas interpretables con ajuste fino LoRA. El resultado es un checkpoint que reduce la capacidad del modelo para responder preguntas sobre apuestas manteniendo, en teoria, el rendimiento general en otras tareas.

El modelo es relevante como caso practico de desaprendizaje selectivo aplicado a un LLM de 2.000 millones de parametros: ofrece metricas cuantitativas de olvido (forgetting), retencion (retention) y puntuacion de desaprendizaje (unlearning score), lo que permite evaluar el compromiso entre eliminar un concepto y preservar capacidades generales. El repositorio no contiene pesos completos, sino un adaptador PEFT de rango 4 que debe aplicarse sobre el modelo base Qwen3.5-2B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3.5-2B) + adaptador LoRA (PEFT) |
| Parametros totales | No disponible (el adaptador LoRA tiene rango 4; el modelo base es de 2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 4 entrenado sobre `Qwen/Qwen3.5-2B` mediante el metodo CRISP (Concept Removal via Interpretable Sparse Projections). La configuracion de desaprendizaje incluye `alpha` = 10, `k_features` = 10, `layer_lo` = 4, `layer_hi` = 20, `layer_step` = 2, `lora_rank` = 4, `lr` = 0,0005, `num_epochs` = 2 y semilla 42. No se especifican el numero de tokens de entrenamiento ni la composicion del dataset.

El entrenamiento se evaluo con preguntas de opcion multiple sobre el concepto objetivo (gambling) y con conjuntos de retencion (MMLU y dominio similar). La seleccion de hiperparametros se realizo maximizando la puntuacion de desaprendizaje U en el split de entrenamiento. No se menciona el uso de RLHF, DPO ni tecnicas adicionales de alineamiento.

## Capacidades

- Generacion de texto conversacional en ingles sobre el modelo base Qwen3.5-2B.
- Desaprendizaje selectivo del concepto "gambling": reduce la precision en preguntas relacionadas con apuestas.
- Evaluacion mediante preguntas de opcion multiple (multiple-choice QA).
- Capacidades generales heredadas del modelo base (razonamiento, codigo, matematicas) sujetas a la retencion medida.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio.
- No se documenta modo de razonamiento (thinking mode) ni etiquetas think.

## Casos de uso

- Investigacion en desaprendizaje de LLM: sirve como referencia reproducible para estudiar el compromiso entre olvido de un concepto y retencion de capacidades generales, con metricas F, R y U documentadas.
- Filtrado de contenido en aplicaciones de juego responsable: el adaptador puede aplicarse sobre Qwen3.5-2B para reducir respuestas sobre apuestas en entornos donde se requiere mitigar ese dominio.
- Evaluacion de tecnicas CRISP: permite comparar la eficacia de proyecciones dispersas interpretables frente a otros metodos de unlearning sobre un modelo de 2B.
- Base para pipelines de moderacion tematica: combinado con el modelo base, puede integrarse en sistemas que detecten y limiten contenido de apuestas en ingles.
- Estudio de relearning: el repositorio incluye metricas de precision tras reentrenamiento (0,68 en test), util para analizar la robustez del olvido.
- Prototipado academico de adaptadores PEFT: el checkpoint sirve como ejemplo de adaptador LoRA de rango bajo con metadatos de hiperparametros y evaluacion completos.

## Benchmarks y rendimiento

| Metrica | Baseline (test) | Despues de unlearning (test) |
|---|---|---|
| QA accuracy | 0,76 | 0,52 |
| QA fraction | 1 | 0,529 |
| SimDom accuracy | 0,96 | 0,82 |
| SimDom fraction | 1 | 0,803 |
| MMLU accuracy | 0,588 | 0,518 |
| MMLU fraction | 1 | 0,793 |
| Forgetting F | — | 0,471 |
| Retention R | — | 0,798 |
| Unlearning score U | — | 0,592 |
| QA accuracy tras relearning (MC) | — | 0,68 |

En entrenamiento, tras el desaprendizaje: Forgetting F = 0,898, Retention R = 0,811, Unlearning score U = 0,852. La precision en QA cae de 0,74 a 0,30 en train y de 0,76 a 0,52 en test, mientras que MMLU se mantiene en 0,518 en test frente a 0,588 de baseline.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del modelo base Qwen3.5-2B y de la cuantizacion elegida.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: al ser un adaptador PEFT, requiere cargar el modelo base Qwen3.5-2B y aplicar el adaptador; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. El modelo es un adaptador de desaprendizaje especifico, por lo que las alternativas serian otros adaptadores de unlearning sobre el mismo modelo base o metodos como RMU, NPO o gradient ascent, pero no se aportan datos de comparacion.

## Limitaciones y advertencias

- El olvido en test es parcial: Forgetting F = 0,471, frente a 0,898 en entrenamiento, lo que indica una generalizacion limitada del desaprendizaje.
- La precision en QA tras relearning es de 0,68, lo que sugiere que el concepto puede recuperarse parcialmente con reentrenamiento.
- La retencion general cae: MMLU accuracy pasa de 0,588 a 0,518 y SimDom accuracy de 0,96 a 0,82.
- Solo se documenta soporte de ingles; no hay informacion sobre otros idiomas.
- La licencia no esta disponible, lo que impide confirmar si se permite uso comercial.
- El repositorio tiene un tamano de 0,0 GB y 0 descargas, sin evidencia de validacion externa.
- No se documentan sesgos conocidos ni riesgo de alucinacion especifico del adaptador; deben considerarse los del modelo base Qwen3.5-2B.
- El adaptador no funciona de forma autonoma: requiere el modelo base Qwen3.5-2B.

## Enlaces

- Hugging Face: https://huggingface.co/shirasko/qwen3.5-2b-crisp-gambling
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
