# plantwaterer/garum

## Resumen

garum es un adaptador LoRA publicado por el usuario plantwaterer sobre el modelo base google/gemma-4-31B-it. No es un modelo generativo al uso: es un cabezal de decisión que, dada una situación descrita en lenguaje natural y una pregunta con opciones nombradas, devuelve una probabilidad calibrada para cada opción. El adaptador se entrenó como continuación del adaptador de plantwaterer/garas, promediando dos ejecuciones de continuación y desplazándolo a medio camino de vuelta hacia garas (0,5 garas, 0,25 cada ejecución).

La pieza diferencial es el cabezal bayesiano de última capa (`vbll_head.safetensors`, `garum_head.py`), que combina el estado oculto del modelo adaptado con los logits de las letras de opción en la posición de respuesta para producir las probabilidades finales. Los logits de las letras por sí solos no constituyen la respuesta del modelo, por lo que es obligatorio cargarlo mediante el código proporcionado (`GarumForDecision`). El repositorio ocupa 1,5 GB e incluye los pesos del adaptador y del cabezal, además del código de inferencia y el motor de Decision Index.

El modelo está pensado para evaluación de decisiones estructuradas y tareas de opción múltiple con calibración probabilística, no para generación libre de texto. Su licencia Apache-2.0 y su integración con el kit Decision Index lo hacen adecuado para pipelines de evaluación reproducibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer decoder (google/gemma-4-31B-it) con cabezal bayesiano de última capa |
| Parametros totales | no disponible (adaptador LoRA rank-16; el modelo base es de 31B) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (sin truncación; peticiones mayores se reportan como no soportadas) |
| Tipos de cuantizacion | no disponible (pesos en bf16; adaptador cargado con `autocast_adapter_dtype=False`) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`adapter_model.safetensors`, `vbll_head.safetensors`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 con `lora_alpha = 32` aplicado sobre 410 proyecciones lineales del modelo de lenguaje, con la torre de visión congelada y atención causal estándar. Se entrenó sobre google/gemma-4-31B-it (revisión `842da3794eaa0b77d5f08bae87a17459d91ff475`) partiendo del adaptador de plantwaterer/garas: dos ejecuciones de continuación de 1.500 actualizaciones cada una, cuyo resultado se promedia y se desplaza a medio camino hacia el adaptador original de garas.

La innovación técnica principal es el cabezal bayesiano de última capa calibrado, que transforma el estado oculto y los logits de las letras de opción en una distribución de probabilidad sobre las opciones. La inferencia se realiza con un forward pass por pregunta, sin truncación, con batching determinista: las preguntas de igual longitud de tokens se agrupan sin padding hasta 24.576 tokens y el resto se ejecuta individualmente, de modo que una misma petición produce la misma respuesta en la misma GPU y software. Se recomienda modo eager (sin `torch.compile`) para preservar esa aritmética.

## Capacidades

- Respuesta a preguntas de decisión con opciones nombradas, devolviendo una probabilidad por opción.
- Preguntas de sí/no con las opciones `Yes` y `No` en ese orden, con soporte de definiciones por criterio (`yes`/`no` o `true`/`false`).
- Soporte de más de 52 opciones mediante dos rondas de evaluación.
- Salida calibrada mediante cabezal bayesiano, no simple softmax sobre letras.
- Cálculo de log-verosimilitud negativa de la opción correcta vía `forward(..., labels=...)`, útil para evaluación.
- Integración con el runner del Decision Index kit.
- Capacidades multilingües: no disponibles (no declaradas).
- No es un modelo de generación libre: no se documenta tool calling, agentes ni visión funcional en el adaptador.

## Casos de uso

- Evaluación de decisiones en pipelines de benchmark: el motor Decision Index ejecuta garum sobre conjuntos de preguntas de opción múltiple y produce probabilidades comparables entre modelos, gracias al batching determinista y a la ausencia de truncación.
- Triaje de incidencias operativas: dada una descripción de estado y una pregunta con opciones (por ejemplo, escalar, posponer o resolver), el modelo devuelve la probabilidad de cada acción y permite fijar umbrales de decisión.
- Verificación de consistencia documental: preguntas de sí/no con definiciones explícitas (por ejemplo, comparar importes de factura y orden de compra) se responden con una probabilidad calibrada de "Yes" o "No".
- Selección entre múltiples alternativas en sistemas de recomendación internos: con más de 52 opciones el modelo opera en dos rondas, lo que permite clasificar entre catálogos amplios.
- Anotación asistida de datasets: el cálculo de log-verosimilitud de la opción correcta permite puntuar y filtrar ejemplos para revisión humana.
- Investigación en calibración probabilística: el cabezal bayesiano y la reproducibilidad del motor lo convierten en una base para estudiar la calibración de decisiones en modelos grandes.
- Automatización de cuestionarios estructurados: preguntas con criterios nombrados y opciones fijas se responden sin generación libre, reduciendo el riesgo de respuestas fuera de formato.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador y el cabezal ocupan 1,5 GB, pero requieren cargar el modelo base gemma-4-31B-it en bf16, lo que exige aproximadamente 62 GB de VRAM solo para los pesos base.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU para el modelo base completo.
- No cabe en GPU de consumo (RTX 4090 de 24 GB) sin cuantización del modelo base, que no está documentada para este adaptador.
- Despliegue mediante el código propio (`GarumForDecision`) con torch, transformers, peft, safetensors y numpy; probado con torch 2.13, transformers 5.12.1 y peft 0.21.2.
- Integración con el runner `decision_index` mediante `garum_engine:GarumEngine`.
- Atención SDPA por defecto de transformers; se recomienda modo eager para reproducibilidad.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| garum | LoRA sobre 31B | 32.768 | Adaptador de decisión con cabezal bayesiano | Apache-2.0 | Hugging Face |
| plantwaterer/garas | LoRA sobre 31B | no disponible | Adaptador predecesor | no disponible | Hugging Face |
| google/gemma-4-31B-it | 31B | no disponible | Modelo base generativo | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: los logits de las letras de opción no son la respuesta; es obligatorio usar el código y el cabezal proporcionados.
- Las peticiones que superan los 32.768 tokens se reportan como no soportadas; no hay truncación.
- La composición del batch puede alterar ligeramente las salidas en bf16 (aproximadamente un paso de bf16 en un logit de letra); `predict_proba` mitiga esto con un orden estable.
- No se declaran idiomas soportados; el comportamiento multilingüe es desconocido.
- No se documentan sesgos conocidos ni tasas de alucinación; al ser un clasificador de opciones, el riesgo se traslada a la calibración de las probabilidades.
- El uso comercial está permitido por Apache-2.0, pero el modelo base gemma-4-31B-it puede tener sus propias condiciones que deben verificarse por separado.
- La torre de visión está congelada y no se documenta soporte de entrada multimodal en el adaptador.
- Dependencia de versiones concretas de torch, transformers y peft para reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/plantwaterer/garum
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Adaptador predecesor: https://huggingface.co/plantwaterer/garas
- Decision Index kit: https://github.com/apolinario/decision-index
