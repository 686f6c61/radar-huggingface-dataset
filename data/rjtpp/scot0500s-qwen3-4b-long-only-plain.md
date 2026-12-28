# RJTPP/scot0500s-qwen3-4b-long-only-plain

## Resumen

`RJTPP/scot0500s-qwen3-4b-long-only-plain` es un adaptador LoRA (PEFT) publicado por el usuario RJTPP sobre el modelo base cuantizado `unsloth/Qwen3-4B-unsloth-bnb-4bit`. No se trata de un modelo completo, sino de un ajuste fino parametrizado eficiente (QLoRA) pensado como brazo de control en un experimento comparativo de razonamiento: entrena el modelo con cadenas de pensamiento "plain" (sin andamiaje SA-CoT) sobre el mismo conjunto de datos que otros adaptadores de la serie `scot0500s`.

El adaptador se ha entrenado sobre el split `sft` del dataset `RJTPP/adapt-v2-reclassify`, tarea 016, con 2.415 filas correspondientes a las filas "Long" del conjunto de control A de la tarea 013 (trazas R1, solo razonamiento y respuesta). La receta es QLoRA con rango 16 y una época, idéntica a la del resto de adaptadores `scot0500s`.

Su relevancia es metodológica más que de producto: permite aislar el efecto del andamiaje SA-CoT frente a un SFT con CoT convencional usando exactamente los mismos datos y base. Al ser un adaptador de 0,1 GB y sin descargas ni likes, debe considerarse un artefacto de investigación experimental y no un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3-4B; el detalle de la arquitectura del base no se detalla en la model card |
| Parametros totales | No disponible (el adaptador LoRA es de 0,1 GB; el base es Qwen3-4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card (heredada del base Qwen3-4B) |
| Tipos de cuantizacion | Base entrenado en 4 bits (bnb-4bit) via unsloth; cuantizaciones finales no disponibles |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador LoRA PEFT) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 16 entrenado con QLoRA (base en 4 bits, `unsloth/Qwen3-4B-unsloth-bnb-4bit`) durante una única época. El base es Qwen3-4B, un transformer denso de 4.000 millones de parámetros; el adaptador no modifica la arquitectura, solo añade matrices de bajo rango en las capas seleccionadas por la receta estándar de PEFT.

Los datos de entrenamiento provienen del split `sft` de `RJTPP/adapt-v2-reclassify`, tarea 016, con 2.415 filas. Según la model card, se corresponden con las filas "Long" del conjunto de control A de la tarea 013 (filas deduplicadas de la tarea 008, trazas R1 con razonamiento y respuesta únicamente). El adaptador se describe como un control "Plain CoT SFT": usa los mismos datos que otros adaptadores `scot0500s`, pero sin el andamiaje SA-CoT, lo que permite comparar el efecto del scaffold frente a un fine-tuning con CoT plano. No se documentan RLHF, DPO ni innovaciones técnicas adicionales.

## Capacidades

- Generación de texto y razonamiento mediante cadena de pensamiento "plain" (trazas R1), adquirida por SFT sobre el base Qwen3-4B.
- Herencia de las capacidades del base Qwen3-4B (generación, código, matemáticas, multilingüismo), aunque la model card no las detalla ni las verifica tras el ajuste.
- Soporte de tool calling y function calling: no documentado en la model card; depende de lo que conserve el adaptador respecto al base.
- Comportamiento en agentes y razonamiento multi-paso: no evaluado ni documentado.
- Capacidades multilingües: no disponibles (idiomas no declarados).
- Modo thinking: la model card menciona trazas R1, pero no se especifica el uso de etiquetas think ni se documenta un modo de pensamiento alternativo.

## Casos de uso

- Reproducción de experimentos de razonamiento: sirve como brazo de control "plain CoT" para comparar, con los mismos datos y base, frente a adaptadores con andamiaje SA-CoT en estudios de ablación.
- Evaluación de metodologías de SFT: permite medir la contribución del scaffold SA-CoT frente a un CoT convencional sobre el dataset `RJTPP/adapt-v2-reclassify`.
- Investigación académica sobre adaptadores LoRA: al ser un adaptador ligero (0,1 GB) sobre un base de 4B, es útil para estudiar la eficiencia de QLoRA r16 a una época en tareas de razonamiento.
- Prototipado rápido en pipelines de investigación: integrar el adaptador con el base Qwen3-4B mediante PEFT permite desplegar variantes experimentales con bajo coste de almacenamiento.
- Generación de trazas de razonamiento para análisis cualitativo: sus trazas R1 permiten inspeccionar el estilo de razonamiento generado sin scaffold para depurar datasets.
- Benchmarking interno de adaptadores: comparar tasas de acierto en las tareas del dataset frente a otros adaptadores `scot0500s` para validar decisiones de diseño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El adaptador LoRA en safetensors ocupa 0,1 GB; requiere cargar el base Qwen3-4B para inferencia.
- Base Qwen3-4B en FP16/BF16: aproximadamente 8 GB de VRAM; en cuantización 4 bits (bnb), en torno a 2,5-3 GB.
- GPU recomendadas para el base: A100, H100 o L40S para producción; RTX 4090/3090 para desarrollo.
- Cabe en GPU de consumo: RTX 3090, RTX 4090, RTX 4070 Ti y similares con 4 bits (según cuantización); no se documenta soporte de cuantizaciones alternativas del adaptador.
- Opciones de despliegue: PEFT + transformers (modo nativo del adaptador), vLLM o TGI con soporte LoRA si se fusiona o se sirve el adaptador; llama.cpp/Ollama solo si se fusiona el adaptador con el base y se convierte a GGUF (no documentado).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RJTPP/scot0500s-qwen3-4b-long-only-plain | Adaptador LoRA sobre Qwen3-4B | No disponible | No disponible | No disponible | Hugging Face, 0 descargas |
| Qwen3-4B (base) | 4B | No disponible | No disponible | No disponible en esta ficha | Hugging Face |
| unsloth/Qwen3-4B-unsloth-bnb-4bit | 4B en 4 bits | No disponible | No disponible | No disponible en esta ficha | Hugging Face |
| Otros adaptadores `scot0500s` de RJTPP | LoRA sobre Qwen3-4B | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo ni de licencias confirmadas en la información proporcionada.

## Limitaciones y advertencias

- Artefacto experimental de investigación: no hay benchmarks ni documentación de calidad tras el ajuste; no debe asumirse rendimiento competitivo en producción.
- Licencia no disponible: no consta permiso explícito para uso comercial; conviene verificar la licencia del base Qwen3-4B antes de cualquier despliegue, pero la del adaptador no está declarada.
- Sin datos de idiomas: no se garantiza soporte multilingüe tras el ajuste, aunque el base sí podría tenerlo.
- Riesgo de alucinación: no evaluado; con 2.415 filas de entrenamiento, es probable sobreajuste al formato R1 y escasa generalización fuera de la tarea.
- Contexto y cuantización del adaptador: el adaptador está entrenado sobre un base en 4 bits; fusionarlo con el base en FP16 puede introducir discrepancias de calidad no medidas.
- Sin likes, descargas ni pipeline declarado: el artefacto carece de validación externa.
- La model card no describe el formato esperado de prompts ni el uso de etiquetas think, por lo que la inferencia correcta requiere revisar el código de entrenamiento del autor.

## Enlaces

- Hugging Face: https://huggingface.co/RJTPP/scot0500s-qwen3-4b-long-only-plain
- Base: https://huggingface.co/unsloth/Qwen3-4B-unsloth-bnb-4bit
- Dataset de entrenamiento (referenciado en la model card): https://huggingface.co/datasets/RJTPP/adapt-v2-reclassify
- Modelo base Qwen3-4B: no disponible (enlace no presente en la información proporcionada)
- Papers, blogs, repos y demos: no disponible
