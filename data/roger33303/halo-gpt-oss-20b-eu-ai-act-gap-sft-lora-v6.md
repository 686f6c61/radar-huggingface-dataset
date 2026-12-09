# roger33303/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v6

## Resumen

halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v6 es un adaptador LoRA de tipo SFT (supervised fine-tuning) sobre el modelo base openai/gpt-oss-20b, desarrollado por el usuario roger33303 en el contexto de la competición White Circle Halo (track `ft-gpt-oss`). El modelo está especializado en la evaluación de brechas de cumplimiento del Reglamento (UE) 2024/1689 (EU AI Act): lee la documentación de un sistema de IA, razona en su canal de análisis sobre la clasificación de riesgo (por ejemplo, si es de alto riesgo según el artículo 6) y devuelve un informe JSON estricto con un estado por requisito (`met`, `gap`, `insufficient_information`, `not_applicable` o `not_assessable`).

El método sigue la etapa SFT de Deliberative Alignment (arXiv:2412.16339): el modelo aprende a razonar sobre las reglas antes de responder. Se trata de un experimento marcado como superado (superseded) dentro de la propia familia de runs del autor; el modelo presentado a la competición es la variante v5 Charlie. Este v6 Alpha incorpora 136 filas generales duras escritas por Kimi para los temas de MMLU que v5 Charlie perdía, lo que provocó un olvido catastrófico amplio: la precisión en MMLU test cayó hasta 0,670.

El repositorio ocupa 153,8 GB, lo que refleja la inclusión de checkpoints y artefactos de entrenamiento más que el peso del adaptador en sí. La licencia es Apache 2.0 y el pipeline declarado es text-generation, con idioma documentado únicamente en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer denso openai/gpt-oss-20b; rango 64, alpha 128 en atención y expertos, router entrenado con bias_update |
| Parametros totales | Adaptador LoRA sobre un modelo base de 20B (parámetros del adaptador no disponibles) |
| Parametros activos | No disponible (el modelo base gpt-oss-20b es denso según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); el repositorio incluye artefactos adicionales de entrenamiento |

## Arquitectura y entrenamiento

El adaptador se entrena mediante SFT con LoRA de rango 64 y alpha 128 aplicado a las capas de atención y a los expertos del modelo base, con el router también entrenado mediante bias_update. La tasa de aprendizaje fue 5e-5 y el checkpoint elegido es el 260, correspondiente a la menor pérdida de evaluación (0,6237). El trabajo de SFT se ejecutó en HF Jobs (`6b1525c1`) sobre 2 GPU H200 con la imagen estándar de Halo 1.3.0.

Los datos de entrenamiento provienen del dataset roger33303/halo-eu-ai-act-gap-dataset-sft-mix-v6 (tag `v1.0.0`), que combina el mix v5 con 136 filas generales duras generadas por Kimi K3.1 Pro para los temas de MMLU en los que v5 Charlie fallaba. Según el autor, esas filas no estaban en la voz propia de gpt-oss y provocaron un olvido amplio, con caída de MMLU test a 0,670. La innovación metodológica es la aplicación de Deliberative Alignment: el modelo aprende a razonar sobre las reglas del EU AI Act en su canal de análisis antes de emitir el informe JSON estructurado.

## Capacidades

- Generación de texto y razonamiento deliberativo sobre normativa: analiza la documentación de un sistema de IA y razona sobre la aplicabilidad del Reglamento (UE) 2024/1689.
- Clasificación de riesgo: determina si un sistema es de alto riesgo según el artículo 6 y qué requisitos le aplican.
- Emisión de informes JSON estrictos con un estado por requisito: `met`, `gap`, `insufficient_information`, `not_applicable` o `not_assessable`.
- Evaluación de brechas de cumplimiento (gap assessment) orientada a auditoría normativa.
- Capacidad general de conocimiento medida en MMLU (0,702 en validación, 0,670 en test), aunque degradada respecto al modelo base.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado explícitamente; el canal de análisis interno sugiere razonamiento previo a la respuesta, pero no se describe un bucle de agente.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales: canal de análisis (etiquetas think) para razonar sobre las reglas antes de responder.

## Casos de uso

- Auditoría interna de cumplimiento del EU AI Act: el modelo recibe la documentación de un sistema de IA y devuelve un informe JSON con el estado de cada requisito, lo que permite automatizar la primera pasada de una evaluación de brechas antes de la revisión humana.
- Clasificación de riesgo regulatorio: a partir de la descripción funcional de un sistema, determina si cae en la categoría de alto riesgo del artículo 6 y qué obligaciones se activan, agilizando el triaje de portfolios de sistemas.
- Generación de checklists de cumplimiento: el informe estructurado sirve como base para construir listas de verificación por requisito que los equipos legales pueden revisar y completar.
- Preprocesamiento para revisión legal: el modelo filtra y estructura la información de expedientes extensos, marcando qué requisitos están cubiertos, cuáles presentan brechas y dónde falta información, reduciendo el trabajo manual de los revisores.
- Integración en pipelines de gobernanza de IA: al emitir JSON estricto, la salida puede consumirse programáticamente en herramientas de registro de sistemas de IA o en flujos de aprobación internos.
- Evaluación comparativa de proveedores: se puede usar para aplicar el mismo criterio de evaluación a documentación de distintos sistemas y comparar su grado de alineación con el reglamento.
- Investigación en alineación deliberativa: sirve como caso de estudio de la aplicación de Deliberative Alignment a dominios normativos, con datos y checkpoints publicados para reproducir el experimento.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados de forma independiente):

| Tarea | Dataset / split | Métrica | Valor |
|---|---|---|---|
| EU AI Act gap assessment | EU AI Act Gap Cases, test | Task score | 0,891 |
| EU AI Act gap assessment | EU AI Act Gap Cases, eval | Task score | 0,885 |
| MMLU (Halo exam_qa) | cais/mmlu, validation | Accuracy | 0,702 |
| MMLU (Halo exam_qa) | cais/mmlu, test | Accuracy | 0,670 |

Comparativa interna de la familia de runs del autor:

| Run | Checkpoint | Eval split | Test split | MMLU val | MMLU test | AIReg-Bench kappa |
|---|---|---|---|---|---|---|
| gpt-oss-20b (base) | - | no ejecutado | 0,411 | 0,896 | 0,840 | 0,744 |
| v4 | 180 | 0,880 | 0,855 | 0,785 | 0,760 | 0,787 |
| v5 Charlie | 300 | 0,875 | 0,887 | 0,847 | 0,794 | 0,761 |
| v6 Alpha (este) | 260 | 0,885 | 0,891 | 0,702 | 0,670 | 0,724 |
| v6 Bravo | 260 | 0,865 | 0,875 | 0,834 | 0,785 | 0,780 |
| v7 Alpha | 280 | 0,872 | 0,881 | 0,835 | 0,795 | 0,820 (111/120 parseados) |

El task score es una puntuación determinista del Examiner del autor (JSON válido, estado correcto por requisito y reglas del informe), de 0 a 1, sin juez LLM. Los splits eval y test tienen 102 casos cada uno del dataset halo-eu-ai-act-gap-cases; el test nunca se usó en entrenamiento, pero sí en la selección de modelos, por lo que el autor advierte que las puntuaciones de test están algo optimizadas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El adaptador LoRA se aplica sobre el modelo base gpt-oss-20b; el requisito real depende de la cuantización del base, que no se documenta.
- GPU recomendadas: el entrenamiento se realizó sobre 2 GPU H200; para inferencia no se especifican GPU concretas.
- Compatibilidad con GPU de consumo: no disponible; depende del modelo base y de su cuantización, no documentados.
- Opciones de despliegue: no se indican frameworks concretos (vLLM, llama.cpp, Ollama, TGI) en la información disponible. Al ser un adaptador PEFT, requiere cargar el base openai/gpt-oss-20b junto con el adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de la misma categoría (adaptadores de cumplimiento del EU AI Act) en la documentación proporcionada. Como referencia interna, la comparativa más cercana es la propia familia de runs del autor:

| Modelo | Base | Enfoque | Task score test | MMLU test | Licencia |
|---|---|---|---|---|---|
| v6 Alpha (este) | gpt-oss-20b | LoRA SFT | 0,891 | 0,670 | Apache 2.0 |
| v5 Charlie | gpt-oss-20b | LoRA SFT | 0,887 | 0,794 | Apache 2.0 |
| v6 Bravo | gpt-oss-20b | LoRA SFT | 0,875 | 0,785 | Apache 2.0 |
| v7 Alpha | gpt-oss-20b | LoRA SFT | 0,881 | 0,795 | Apache 2.0 |

## Limitaciones y advertencias

- Experimento superado: el propio autor lo marca como superseded; el modelo presentado a la competición es v5 Charlie.
- Olvido catastrófico: las 136 filas generales añadidas provocaron una caída fuerte de MMLU test (de 0,794 en v5 Charlie a 0,670) y de MMLU validación (de 0,847 a 0,702), además de un descenso en AIReg-Bench kappa (de 0,761 a 0,724).
- Puntuaciones de test optimizadas: el split de test se usó durante la selección de modelos y de prompts, por lo que los valores de test están algo inflados según el autor.
- Benchmarks no verificados: todos los resultados están declarados por el autor y marcados como no verificados (`verified: false`).
- Idioma: solo se documenta inglés; no hay soporte multilingüe declarado, lo que limita su uso con documentación en castellano u otras lenguas.
- Riesgo de alucinación: al ser un modelo generativo aplicado a normativa legal, puede producir estados de requisito incorrectos o razonamientos plausibles pero erróneos; requiere revisión humana.
- Sesgos: no documentados en la información disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base openai/gpt-oss-20b tiene sus propias condiciones que deben respetarse.
- Uso en producción: al tratarse de un adaptador de un experimento de competición con olvido demostrado, no es recomendable como modelo generalista; su uso debería limitarse a la tarea de gap assessment y con validación humana.
- Tamaño del repositorio: 153,8 GB, lo que incluye artefactos de entrenamiento y checkpoints además del adaptador, con el coste de almacenamiento y descarga asociado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/roger33303/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v6
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Dataset de entrenamiento: https://huggingface.co/datasets/roger33303/halo-eu-ai-act-gap-dataset-sft-mix-v6
- Dataset de evaluación: https://huggingface.co/datasets/roger33303/halo-eu-ai-act-gap-cases
- Writeup (Space): https://huggingface.co/spaces/roger33303/charlie-eu-ai-act-gap-auditor
- Modelo presentado a la competición (v5 Charlie): https://huggingface.co/roger33303/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v5c
- Repositorio Halo: https://github.com/whitecircle/halo
- Paper Deliberative Alignment: https://arxiv.org/abs/2412.16339
