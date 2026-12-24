# rodders81/c-daea

## Resumen

`rodders81/c-daea` es un adaptador LoRA de DreamBooth para la familia Krea 2, publicado por el usuario rodders81 el 24 de diciembre de 2026. No es un modelo generativo completo, sino un conjunto de pesos de ajuste fino (adaptador) que se carga sobre los checkpoints base de Krea, en concreto el modelo no destilado `krea/Krea-2-Raw`, sobre el que se ha entrenado, y que se ejecuta en inferencia sobre el checkpoint destilado `krea/Krea-2-Turbo`.

El adaptador está pensado para la generación de imágenes texto-a-imagen (pipeline `text-to-image`) mediante la librería `diffusers`. Su finalidad, como en cualquier DreamBooth LoRA, es inyectar un concepto concreto —activado por la palabra desencadenante `TOK`— sin reentrenar el modelo completo, lo que permite personalizar la salida con un coste computacional y de almacenamiento muy bajo.

Es relevante ahora porque la propia documentación de Krea 2 propone un flujo de trabajo concreto: entrenar el LoRA sobre RAW y ejecutarlo sobre Turbo con 8 pasos de inferencia y sin guidance (`guidance_scale=0.0`), lo que reduce drásticamente el coste de generación manteniendo la personalización. Es, por tanto, un ejemplo de la estrategia de adaptación eficiente que se está consolidando en los modelos de difusión de nueva generación.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (adaptador LoRA sobre un modelo de difusión texto-a-imagen de la familia Krea 2; el tipo exacto de backbone no se detalla) |
| Parámetros totales | No disponible (el tamaño del repositorio es de 1,0 GB, lo que incluye los pesos del adaptador) |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo texto-a-imagen; no hay ventana de contexto de tokens) |
| Tipos de cuantización | No disponible (los pesos se distribuyen como LoRA en safetensors; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | No disponible (la interacción con el texto de prompt se delega en el modelo base; la model card no declara idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (LoRA) |

## Arquitectura y entrenamiento

El repositorio contiene un adaptador LoRA obtenido mediante DreamBooth sobre `krea/Krea-2-Raw`, empleando el entrenador de Krea 2 de `diffusers` (`examples/dreambooth/README_krea2.md`). La model card no especifica el rango del LoRA, la estrategia de inserción de las matrices de bajo rango, ni la arquitectura interna del backbone de Krea 2 (tipo de red de difusión, espacio latente, codificador de texto asociado), por lo que estos datos se consideran no disponibles.

Krea 2 se distribuye en dos checkpoints: **RAW**, el modelo base no destilado empleado para el ajuste fino, y **Turbo**, un checkpoint destilado para inferencia en 8 pasos. Según la documentación del autor, los LoRA entrenados sobre RAW "expresan" (se manifiestan) con fuerza cuando se aplican sobre Turbo. El entrenamiento usa la palabra desencadenante `TOK`, que debe incluirse en el prompt para activar el concepto aprendido. No se detalla el conjunto de datos, el número de pasos, la tasa de aprendizaje ni si se aplicaron técnicas de regularización o validación; la model card conserva secciones genéricas sin completar (`[TODO]`).

## Capacidades

- Generación de imágenes texto-a-imagen personalizada: el LoRA permite sintetizar el concepto aprendido cuando se incluye la palabra `TOK` en el prompt.
- Compatibilidad con el checkpoint destilado `Krea-2-Turbo`: la inferencia recomendada es de 8 pasos y `guidance_scale=0.0`, lo que acelera la generación.
- Integración nativa con `diffusers` mediante `Krea2Pipeline` y `pipe.load_lora_weights(...)`.
- Carga, fusión y ponderación de adaptadores múltiples: la documentación de `diffusers` citada permite combinar LoRA con pesos escalares, así como fusionarlos en el modelo base.
- Compatibilidad con los flujos de entrenamiento locales o en HF Jobs (`diffusers-training`, `hf_jobs` en los tags).
- No dispone de las capacidades de razonamiento, código, tool calling, agentes, visión inversa ni procesamiento de texto libre propias de los modelos de lenguaje: es exclusivamente un modelo de imagen.
- No se documentan capacidades multilingües específicas ni modos de pensamiento (thinking).

## Casos de uso

- **Personalización de marca**: entrenar un LoRA con el logotipo, producto o rasgo estilístico de una marca y usarlo para generar variaciones visuales con `TOK` sobre `Krea-2-Turbo`, reduciendo el número de pasos a 8 con `guidance_scale=0.0`.
- **Creación de conceptos de personaje**: fijar la apariencia de un personaje ficticio a partir de un pequeño conjunto de imágenes y generar escenas coherentes en prompts posteriores mediante la palabra desencadenante.
- **Iteración rápida de estilo pictórico**: aplicar un LoRA de estilo entrenado sobre RAW y evaluar resultados en tiempo casi real sobre Turbo, lo que reduce el coste por imagen durante la experimentación.
- **Generación de material de marketing**: producir lotes de imágenes con un estilo de marca concreto dentro de un flujo de `diffusers` controlado por scripts, y combinar el adaptador con pesos escalares (`load_lora_weights` acepta ponderaciones) para ajustar la intensidad del concepto.
- **Prototipado de productos y conceptos**: generar variantes de un objeto concreto mediante prompts descriptivos combinados con `TOK`, usando el checkpoint Turbo como motor de inferencia para revisión iterativa.
- **Integración en pipelines de datos sintéticos**: usar el adaptador en un pipeline automatizado que genere imágenes etiquetadas para entrenar otros modelos (por ejemplo, clasificadores de visión), con la ventaja de que el LoRA es un artefacto de 1,0 GB cargable por encima del checkpoint base.
- **Ajuste de un LoRA existente**: servir de punto de partida o referencia para otros desarrolladores que entrenen adaptadores sobre la familia Krea 2, ya que la model card enlaza el flujo oficial de entrenamiento DreamBooth de Krea 2 en `diffusers`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada**: no disponible de forma explícita. Depende del checkpoint base `Krea-2-Turbo` (no cuantificado en la información) más el adaptador LoRA. El repositorio del adaptador ocupa 1,0 GB, pero no indica cuánta VRAM requiere la inferencia.
- **GPU recomendadas**: no se especifican en la información. La model card usa `torch_dtype=torch.bfloat16` y `.to("cuda")`, lo que apunta a una GPU con soporte de bf16 (arquitecturas Ampere o posteriores como A100, H100, RTX 30xx/40xx y superiores), pero no se ofrecen valores definitivos.
- **GPU de consumo**: no disponible. El LoRA pesa 1,0 GB y la documentación de la familia Krea 2 no se incluye, por lo que no se puede confirmar si el conjunto convive con una GPU de consumo (por ejemplo, RTX 4090).
- **Opciones de despliegue**: `diffusers` mediante `Krea2Pipeline` con `load_lora_weights`; `hf_jobs` como flujo soportado según los tags. No se documenta soporte de `llama.cpp`, `Ollama`, `vLLM` ni `TGI` (son herramientas orientadas a modelos de lenguaje).
- **Latencia y throughput**: la receta del autor es de 8 pasos de inferencia y `guidance_scale=0.0` sobre Turbo, lo que reduce el coste respecto a un modelo base no destilado; no se publican cifras concretas de latencia o throughput.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `rodders81/c-daea` | LoRA DreamBooth sobre Krea 2 | No disponible (repo 1,0 GB) | No aplica (texto-a-imagen) | Sin benchmarks publicados | Apache 2.0 | Hugging Face |
| `krea/Krea-2-Raw` | Checkpoint base Krea 2 (no destilado) | No disponible | No aplica | No disponible | No disponible en esta ficha | Hugging Face |
| `krea/Krea-2-Turbo` | Checkpoint destilado Krea 2 (inferencia en 8 pasos) | No disponible | No aplica | No disponible | No disponible en esta ficha | Hugging Face |
| Otros LoRA de la familia Krea 2 | Adaptadores DreamBooth | No disponible | No aplica | Sin benchmarks | Variable | Hugging Face |

Nota: no se dispone de datos de benchmarks ni de recuentos de parámetros de los emparejamientos en esta ficha; la comparativa solo puede establecerse por tipo de artefacto y licencia.

## Limitaciones y advertencias

- **Sesgos**: la model card deja la sección de limitaciones y sesgo sin completar (`[TODO]`), por lo que no hay información sobre sesgos conocidos del adaptador ni del modelo base.
- **Riesgo de alucinación**: al ser un modelo de difusión, no aplica el concepto clásico de alucinación de un LLM, pero sí puede producir resultados inconsistentes con el concepto aprendido si el LoRA no expresó bien o si la palabra `TOK` no se incluye en el prompt.
- **Uso de la palabra desencadenante**: es obligatorio incluir `TOK` en el prompt para activar el concepto; sin ella el adaptador puede alterar la salida sin corresponder al concepto, y usarlo fuera de ese contexto no está documentado.
- **Compatibilidad de checkpoints**: el LoRA está entrenado sobre `krea/Krea-2-Raw` pero se recomienda ejecutarlo sobre `Krea-2-Turbo`; usar otros checkpoints o modelos base puede degradar la calidad y no está soportado.
- **Receta de inferencia**: la model card recomienda 8 pasos y `guidance_scale=0.0`; otros valores pueden cambiar mucho el resultado y no hay guía para ajustarlos.
- **Datos de entrenamiento no documentados**: no se conoce el conjunto de imágenes, su procedencia, ni si los derechos de esas imágenes permiten su reutilización; existe riesgo legal/ético si el concepto se ha entrenado con material protegido.
- **Licencia**: el adaptador se publica bajo Apache 2.0, pero las licencias de los checkpoints base (`krea/Krea-2-Raw` y `krea/Krea-2-Turbo`) no están confirmadas en la información disponible y deben verificarse antes de un uso comercial.
- **Madurez del repositorio**: 0 descargas y 0 likes en el momento de la consulta, model card con secciones sin completar y bloque de código de ejemplo con `# TODO`; se trata de un artefacto experimental sin validación pública.
- **Idiomas**: no se declaran idiomas soportados; la calidad de seguimiento de prompts en castellano u otras lenguas depende del codificador de texto del modelo base y no está documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rodders81/c-daea
- Repositorio `diffusers`: https://github.com/huggingface/diffusers
- Guía de DreamBooth para Krea 2 en `diffusers`: https://github.com/huggingface/diffusers/blob/main/examples/dreambooth/README_krea2.md
- Documentación de DreamBooth: https://dreambooth.github.io/
- Documentación de carga de adaptadores LoRA en `diffusers`: https://huggingface.co/docs/diffusers/main/en/using-diffusers/loading_adapters
- Modelo base `krea/Krea-2-Raw`: https://huggingface.co/krea/Krea-2-Raw
- Modelo base `krea/Krea-2-Turbo`: https://huggingface.co/krea/Krea-2-Turbo
