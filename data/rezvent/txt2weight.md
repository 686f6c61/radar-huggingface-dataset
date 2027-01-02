# rezvent/txt2weight

## Resumen

`rezvent/txt2weight` es un proyecto de investigación publicado por el usuario rezvent que implementa un "compilador neuronal": una red pequeña que transforma una descripción textual de una habilidad en pesos LoRA autónomos y ejecutables sobre un modelo base congelado. No se trata de un modelo generativo de propósito general, sino de un artefacto experimental compuesto por un compilador de texto a factores (461.184 parámetros entrenables), un banco de bases congeladas compartidas (634.892 valores), un router para cinco contratos de intención conocidos (7.685 coeficientes) y un adaptador LoRA generado de rango 4 (126.976 coeficientes en FP32).

El modelo base requerido es `Qwen/Qwen2.5-1.5B-Instruct` (1.543.714.304 parámetros), que no se entrena ni se incluye en el repositorio. El compilador embebe la descripción con el Qwen congelado, predice factores de bajo rango en subespacios aprendidos y los eleva a matrices LoRA reales que se aplican a `q_proj`, `v_proj` y `o_proj` en las capas 24 a 27. En inferencia, el especialista generado funciona sin el compilador, sin la descripción original y sin ejemplos de soporte.

Es relevante ahora porque propone mover instrucciones de tarea desde prompts repetidos hacia parámetros neuronales generados, un enfoque poco habitual frente a la tendencia dominante de sistemas multiagente con prompts largos. La fecha de publicación (1 de enero de 2027), las cero descargas y la ausencia de validación fuera del entorno original (Python 3.12 en CPU, PyTorch 2.16.0+cpu, Transformers 4.57.6) indican que se trata de una release temprana de investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Compilador neuronal (hiperred) de texto a factores LoRA; adaptador LoRA rango 4, alpha 8 sobre Qwen2.5-1.5B-Instruct |
| Parametros totales | 461.184 entrenables en el compilador; 126.976 coeficientes en el adaptador generado; base congelada de 1.543.714.304 parámetros |
| Parametros activos | No es MoE; no disponible |
| Longitud de contexto | No disponible (heredada del modelo base Qwen2.5-1.5B-Instruct; el repositorio no la especifica) |
| Tipos de cuantizacion | No disponible (el runtime verificado usa BF16 para la base; adaptador en FP32) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | SafeTensors (`phrase-invariant-single.safetensors`, `basis.safetensors`, `router.safetensors`, `adapter_model.safetensors`), más `adapter_config.json` y código Python |

## Arquitectura y entrenamiento

La arquitectura combina tres componentes. El núcleo es un "phrase-invariant compiler" (denominado A39 en la model card) que codifica la descripción textual mediante el Qwen congelado y predice factores de bajo rango en subespacios de módulos aprendidos; esos factores se aplican sobre bases compartidas congeladas para producir matrices LoRA reales. El adaptador resultante tiene rango 4 y alpha 8, y modifica `q_proj`, `v_proj` y `o_proj` en las capas 24 a 27 del modelo base. Un router congelado, que solo ve la entrada, selecciona entre cinco contratos de intención conocidos.

El entrenamiento se realizó con cinco contratos de intención (denominados "teacher contracts") que comparten la misma base aprendida; no hay datos públicos sobre número de tokens, composición del dataset ni si se empleó RLHF o DPO. La release incluye una demostración ("O3 generated organizer") en la que el compilador genera 24 tensores con 126.976 coeficientes que difieren sistemáticamente de una versión generada previamente, lo que sugiere que no se trata de una búsqueda en caché de adaptadores guardados. El proyecto cita el paper arXiv 2508.13633.

## Capacidades

- Clasificación de intenciones limitada a cinco contratos aprendidos previamente; en la demostración pública, las etiquetas son `reminder`, `calendar`, `todo list` y `shopping list`.
- Generación de adaptadores LoRA completos a partir de una descripción textual de una habilidad conocida.
- Regeneración reproducible de pesos: la reproducción verificada produjo 126.976 valores idénticos y un SHA256 de payload de `411f8c08005c0f3a1a8c4f07a5aca1ffe39fff190b39ce85a3738e04e3619568`.
- Separación compilador/inferencia: el especialista generado ejecuta en el modelo base sin el compilador ni la descripción original.
- No demuestra creación de habilidades arbitrarias no vistas, modelos de propósito general ni capacidades de frontera.
- Sin soporte documentado de tool calling, agentes o razonamiento multi-paso.
- Solo entrada y salida en inglés.

## Casos de uso

- Clasificación de peticiones de un asistente personal: el adaptador generado etiqueta cada entrada como `reminder`, `calendar`, `todo list` o `shopping list` con cuatro etiquetas de texto plano, sin invocar herramientas ni ejecutar acciones, integrándose como router previo a un orquestador.
- Investigación sobre compilación de instrucciones a pesos: el proyecto permite reproducir la generación de adaptadores LoRA a partir de descripciones textuales y comparar los coeficientes emitidos, sirviendo como banco de pruebas para habilidades de peso generado.
- Reproducibilidad y auditoría de artefactos: el repositorio incluye `compiler-manifest.json`, `organizer_generation.json` y `SHA256SUMS`, y el runtime verifica el SHA256 exacto del fichero de pesos de Qwen, lo que permite pipelines de verificación de integridad de modelos.
- Prototipos de sistemas sin repetición de prompt: en lugar de reintroducir la regla de clasificación en cada inferencia, el adaptador generado codifica el comportamiento en matrices de rango 4 aplicadas al modelo congelado.
- Entornos con recursos limitados de GPU: el runtime verificado se ejecuta en CPU con PyTorch 2.16.0+cpu, Transformers 4.57.6 y BF16 en el modelo base, usando cinco hilos, lo que facilita experimentación en máquinas sin aceleradora.
- Línea base educativa para comparar paradigmas: el enfoque de compilar descripciones a pesos puede contrastarse con fine-tuning clásico o con sistemas basados en prompts, usando el mismo modelo base y las mismas cinco etiquetas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Solo se documenta un caso de verificación funcional: con la entrada "Please alert me at noon so I remember to call the electrician.", el adaptador previamente generado devolvió `reminder` y terminó con EOS.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el runtime verificado usa BF16 en el modelo base Qwen2.5-1.5B-Instruct, que requiere varios GiB de memoria adicional según la model card.
- Configuración verificada: CPU con Python 3.12.16, PyTorch 2.16.0+cpu, Transformers 4.57.6 y SafeTensors 0.8.0, con cinco hilos de CPU.
- GPU recomendadas: no disponibles; GPU, Windows e iOS no fueron verificados en el experimento original.
- Cabe en GPU de consumo: no documentado; el tamaño del modelo base (1.543.714.304 parámetros) y el adaptador (126.976 coeficientes) son compatibles con GPUs de consumo con suficiente memoria en BF16, aunque no hay mediciones oficiales.
- Opciones de despliegue: runtime propio incluido en el repositorio (`compiler_model.py`, `runtime_core.py`, `compile_organizer.py`, `run_organizer.py`, `compile_texts.py`, `infer.py`); no es un modelo autónomo de un Hugging Face Inference Provider y requiere descargar aparte el modelo base en el commit `989aa7980e4cf806f80c7fef2b1adb7bc71aa306`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se identifican modelos comparables en la información proporcionada; la propuesta de compilar descripciones textuales en pesos LoRA no tiene referencias documentadas en esta release.

## Limitaciones y advertencias

- Solo soporta cinco contratos de intención previamente aprendidos; no genera habilidades arbitrarias no vistas ni modelos de propósito general.
- Una nueva formulación de una habilidad conocida no equivale a una habilidad nueva.
- El adaptador de la demostración clasifica peticiones en etiquetas, pero no crea eventos de calendario, ni envía recordatorios, ni ejecuta acción alguna.
- Solo inglés; sin datos sobre contexto máximo efectivo más allá del modelo base.
- La base requerida no se distribuye en el repositorio; hay que descargarla por separado con la revisión exacta y verificar su SHA256.
- El runtime verificado es solo en CPU y Python 3.12; otros sistemas operativos, GPU y versiones no fueron validados.
- Las dependencias de versión (Transformers 4.57.6, PyTorch 2.16.0+cpu, SafeTensors 0.8.0) son específicas y el proyecto no es un modelo autónomo de Hugging Face.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero la base Qwen2.5-1.5B-Instruct tiene su propia licencia que debe respetarse por separado.
- El proyecto se presenta como una release de investigación; no hay evidencia publicada de robustez, manos, alucinación o rendimiento en producción.
- Riesgo de alucinación no evaluado: no hay benchmarks ni evaluaciones de calidad en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/rezvent/txt2weight
- Modelo base requerido: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct/tree/989aa7980e4cf806f80c7fef2b1adb7bc71aa306
- Paper citado en tags: arXiv:2508.13633 (https://arxiv.org/abs/2508.13633)
