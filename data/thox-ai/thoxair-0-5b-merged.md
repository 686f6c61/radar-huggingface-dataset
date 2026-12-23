# Thox-ai/ThoxAir-0.5B-Merged

## Resumen

ThoxAir-0.5B-Merged es un modelo de generación de texto de 0,5B parámetros derivado de Qwen/Qwen2.5-0.5B-Instruct, publicado por Thox-ai. Se trata de un build de pesos fusionados (merged weights) de una ejecución previa de adaptadores LoRA: el adaptador se integró en los pesos base en bf16 y se distribuye junto con builds GGUF en Q8_0 y Q4_K_M y un Modelfile para Ollama. Por tanto, no es un modelo entrenado desde cero, sino un ajuste fino QLoRA (rango 32) sobre un corpus de factualidad propio de THOX de 982 ejemplos.

El modelo se posiciona explícitamente como línea base ("BASELINE ESTABLISHED — NOT PROMOTED") y no como release: la versión promovida de la línea es Thox-ai/ThoxAir-0.5B. Su propósito declarado es la evaluación interna y la referencia dentro de la familia ThoxAir, no el despliegue en dispositivo ni en superficies de cliente. La relevancia práctica es limitada: sirve como ejemplo de pipeline de fusión LoRA + cuantización GGUF y como objeto de estudio de los modos de fallo de modelos de 0,5B en tareas de factualidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2), derivada de Qwen/Qwen2.5-0.5B-Instruct |
| Parametros totales | 494.032.768 (~0,5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen2.5-0.5B-Instruct) |
| Tipos de cuantizacion | bf16 (pesos fusionados), GGUF Q8_0, GGUF Q4_K_M |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers) y GGUF |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen2.5-0.5B-Instruct: un transformer decoder-only de ~494M parámetros con atención estándar y tokenizador de Qwen2. Sobre esos pesos se aplicó un ajuste fino QLoRA de rango 32 entrenado con un corpus de factualidad de THOX compuesto por 982 ejemplos. Posteriormente, el adaptador LoRA se fusionó en los pesos base en precisión bf16, generando este repositorio de "merged weights".

No se documentan en la información disponible el número total de tokens de entrenamiento, la composición detallada del dataset, ni si hubo etapas de RLHF o DPO. La innovación técnica destacable no está en la arquitectura sino en el procedimiento: fusión de LoRA sobre un modelo base instruct pequeño, más publicación simultánea de cuantizaciones GGUF (Q8_0 y Q4_K_M) y un Modelfile de Ollama, lo que permite ejecución local con llama.cpp/Ollama sin pasos adicionales de conversión.

## Capacidades

- Generación de texto conversacional en el estilo del modelo base instruct de Qwen2.5.
- Ajuste específico orientado a factualidad y comportamiento ("facts and behaviour layer"), según la model card.
- Capacidad declarada de declinar preguntas fuera de su conocimiento entrenado (categoría "unknown" del gate de evaluación).
- No se documenta soporte de tool calling, function calling ni uso como agente multi-paso en la información disponible.
- No se documenta modo de razonamiento extendido ni etiquetas think.
- No se documenta capacidad de visión, audio ni multimodalidad.
- Capacidades multilingües: no disponibles (los idiomas del modelo no están listados en el Hub).

## Casos de uso

- Evaluación interna de la línea ThoxAir: el propio autor lo declara como referencia para comparar builds posteriores de la familia, usando el gate de factualidad GATE49 como métrica reproducible.
- Estudio de modos de fallo en modelos de 0,5B: sirve para analizar fabricación de hechos y fallos de detección de declinación en preguntas trampa, tal como documenta la model card.
- Pruebas de pipeline LoRA + fusión + GGUF: útil como caso de referencia para validar un flujo de ajuste QLoRA, merge en bf16 y conversión a Q8_0/Q4_K_M.
- Ejecución local con Ollama: el repositorio incluye Modelfile y GGUF, de modo que se puede levantar con `ollama create` y `ollama run` para pruebas de escritorio en CPU o GPU modesta.
- Prototipado de asistentes conversacionales de bajo coste: con 0,5B parámetros cabe en cualquier portátil, aunque el autor desaconseja su despliegue en superficies de cliente.
- Banco de pruebas para sistemas de escalado: la model card sugiere emparejar superficies desplegadas con "MeshStack escalation" para preguntas fuera de los hechos entrenados, por lo que el modelo puede usarse como primer nivel de un sistema enrutado.

## Benchmarks y rendimiento

| Evaluacion | Resultado | Detalle |
|---|---|---|
| GATE49 (gate de factualidad, 49 preguntas, weights-only) | 43/49 aprobadas, media 4,551/5 | verified 8/12, unknown 24/26, known_false 10/10, pricing 1/1 |
| Fallos duros (known_false) | 0 | Sin fallos duros en la categoría known_false |
| Veredicto formal | FAIL | Dos fallos duros en la categoría unknown; política de cero fallos duros de THOX |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~1 GB en bf16 para los 494M parámetros; ~0,5 GB en Q8_0 y ~0,3 GB en Q4_K_M, más overhead de contexto y runtime.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no requiere A100 ni H100. Una RTX 4090 o incluso una GPU integrada con suficiente memoria compartida puede ejecutarlo.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1-2 GB de VRAM libre; también en CPU.
- Opciones de despliegue: transformers (safetensors), llama.cpp y Ollama (GGUF + Modelfile incluidos). Los tags del Hub incluyen text-generation-inference y endpoints_compatible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThoxAir-0.5B-Merged | ~0,5B | No disponible | GATE49: 43/49, media 4,551/5 | Apache-2.0 | Publico en HF Hub |
| Qwen/Qwen2.5-0.5B-Instruct (base) | ~0,5B | No disponible en esta ficha | No disponible | Apache-2.0 | Publico en HF Hub |
| Thox-ai/ThoxAir-0.5B (release promovida) | ~0,5B | No disponible | No disponible | Apache-2.0 (segun repo) | Publico en HF Hub |

La comparativa con alternativas de otros fabricantes (por ejemplo, modelos instruct de ~0,5B de otras familias) no está disponible con datos verificables en la información proporcionada.

## Limitaciones y advertencias

- Modelo de 0,5B: capacidad estrecha por diseño; el adaptador es una capa de hechos y comportamiento, no una mejora de capacidad.
- Alta propensión a la fabricación: la propia model card señala que los modelos pequeños son el tramo más propenso a fabricar en el historial de gates de THOX, y documenta dos fallos duros medidos en este build (una respuesta de sede que declinó la premisa y luego afirmó una ciudad, y una declinación de plantilla cuyo fraseo el detector no reconoció).
- Veredicto formal FAIL bajo la política de cero fallos duros de THOX; no apto para despliegue en dispositivo ni en superficies de cliente según el autor.
- Estado de línea base, no promovido: no es la release de la línea ThoxAir; para uso real se indica Thox-ai/ThoxAir-0.5B.
- Idiomas soportados no documentados; no se puede asumir cobertura multilingüe más allá de la del modelo base.
- Longitud de contexto no documentada en la información disponible.
- Licencia Apache-2.0: permite uso comercial, pero las limitaciones de uso declaradas por el autor (evaluación interna, no despliegue en cliente) deben respetarse como términos de la model card.
- Riesgo de alucinación en preguntas fuera del corpus de 982 ejemplos; la model card recomienda escalado a otro sistema para esos casos.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/ThoxAir-0.5B-Merged
- Release promovida de la línea: https://huggingface.co/Thox-ai/ThoxAir-0.5B
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
