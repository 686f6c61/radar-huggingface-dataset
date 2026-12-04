# OpenLLM-France/Luciole-23B-Base

## Resumen

Luciole-23B-Base es un modelo de lenguaje causal de tipo decoder-only con 23.216 millones de parámetros, desarrollado por LINAGORA y el consorcio OpenLLM-France en el marco del proyecto OpenLLM France, financiado por BPI France a través del programa France 2030. Se entrenó en el supercomputador Jean Zay de GENCI, gestionado por IDRIS. Su propósito principal es servir como modelo base multilingüe con especial énfasis en francés e inglés, pensado para ser afinado posteriormente en tareas concretas.

El modelo se entrenó sobre aproximadamente 4,9 billones de tokens de datos multilingües, con una ventana de contexto declarada de 131.072 tokens. La composición del corpus incluye inglés (41,9%), francés (30,4%), alemán (3,8%), español (3,5%), italiano (1,9%), portugués (1,3%), neerlandés (1,0%), árabe (0,5%), lenguas regionales francesas y criollos (0,4%), datos paralelos (1,7%), lenguajes de programación (9,2%) y datos matemáticos en inglés (3,5%).

Su relevancia actual radica en que cubre un hueco poco atendido: un modelo base de tamano medio-grande con licencia Apache 2.0, entrenamiento soberano europeo y cobertura explícita de lenguas regionales de Francia (euskera, bretón, catalán, corso, franco-provenzal, occitano, picardo, tahitiano, valón y varios criollos). No está pensado para uso directo en generación, sino como punto de partida para fine-tuning e instrucción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only (etiqueta `nemotron` en Hugging Face) |
| Parámetros totales | 23.216.467.968 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens (declarada en la model card) |
| Tipos de cuantización | 4 bits soportada vía `load_in_4bit` en transformers; no se detallan otras en la información disponible |
| Idiomas soportados | fr, en, it, de, es, pt, nl, ar, más lenguas regionales francesas y criollos |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Pasos de entrenamiento | 1.170.080 |
| Tokens de entrenamiento | 4.907.671.224.320 (~4,9 B) |
| Tamano del repositorio | 46,4 GB |

## Arquitectura y entrenamiento

La model card etiqueta el modelo como `nemotron`, lo que sugiere una arquitectura transformer causal decoder-only con innovaciones asociadas a la familia Nemotron (atención y normalización optimizadas), aunque no se detallan en la información disponible ni el número de capas, ni las dimensiones ocultas, ni el número de cabezas de atención. Tampoco se especifica si emplea RoPE, GQA u otras variantes de atención.

El entrenamiento se realizó sobre aproximadamente 4,9 billones de tokens durante 1.170.080 pasos, con una ventana de contexto declarada de 131.072 tokens. La composición del dataset está dominada por inglés (41,9%) y francés (30,4%), con presencia notable de código (9,2%) y matemáticas en inglés (3,5%). Las lenguas regionales y criollos (0,4%) se seleccionaron de FineWeb 2 e incluyen euskera, bretón, catalán, corso, franco-provenzal, occitano, picardo, valón, tahitiano y criollos de Guadalupe, Guayana, Reunión, Santa Lucía y Seychelles. No se especifica en la información disponible si hubo RLHF, DPO ni etapas de alineación; de hecho, la model card indica que el modelo es únicamente preentrenado para predecir el siguiente token y que debe afinarse antes de usarse en producción.

## Capacidades

- Generación de texto autoregresiva multilingüe, con especial calidad esperada en francés e inglés.
- Modelo base: no incluye instrucciones, alineación ni modo de razonamiento; requiere fine-tuning para tareas.
- Cobertura de ocho idiomas principales (fr, en, it, de, es, pt, nl, ar) más lenguas regionales francesas y criollos.
- Entrenado con datos de código (9,2%) y matemáticas (3,5%), lo que le da cierta base para estas áreas, aunque la model card indica que no está optimizado para generación de código.
- Soporte de tool calling / function calling: no disponible (modelo base sin alineación).
- Soporte de agentes y razonamiento multi-paso: no disponible sin fine-tuning previo.
- Capacidades de visión o audio: no disponibles.
- Modo thinking: no disponible.

## Casos de uso

- Fine-tuning para asistentes en francés: el modelo parte de un corpus con un 30,4% de francés y cubre variantes regionales, por lo que es adecuado como base para entrenar asistentes conversacionales orientados al mercado francófono y a administraciones públicas.
- Modelo base para clasificación y etiquetado de textos multilingües: tras un fine-tuning supervisado, puede emplearse en tareas de moderación, análisis de sentimiento o extracción de información en los ocho idiomas soportados.
- Generación aumentada por recuperación (RAG) en contextos largos: la ventana declarada de 131.072 tokens permite concatenar documentación extensa y pasajes recuperados, útil en entornos legales, administrativos o técnicos en francés.
- Investigación en lenguas minorizadas: sirve como punto de partida para fine-tuning en euskera, bretón, catalán, corso, occitano, picardo, valón o criollos, gracias a la inclusión explícita de estas lenguas en el corpus.
- Traducción automática supervisada: los datos paralelos (1,7%) y la cobertura multilingüe lo hacen apropiado para entrenar modelos de traducción en pares con francés e inglés como eje.
- Generación de código asistida tras fine-tuning: aunque no está optimizado para código, el 9,2% de datos de programación permite adaptarlo a tareas de autocompletado o generación de scripts con un ajuste específico.
- Desarrollo de modelos soberanos europeos: organizaciones que necesiten un modelo con licencia Apache 2.0, entrenamiento trazable en infraestructura europea (Jean Zay) y sin restricciones de uso comercial pueden emplearlo como base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 46 GB solo para pesos, más overhead de activaciones y KV cache; se recomienda al menos 80 GB para contexto moderado.
- VRAM estimada en cuantización 4 bits: en torno a 12-14 GB para pesos, más KV cache; puede caber en GPUs consumer de 24 GB (RTX 3090, RTX 4090) con contexto limitado.
- GPU recomendadas: A100 80 GB, H100 80 GB para FP16 con contexto largo; RTX 4090 o A6000 para cuantización 4 bits con contexto reducido.
- Cabe en GPU consumer: sí, en cuantización 4 bits y con contexto limitado (RTX 4090, RTX 3090).
- Opciones de despliegue: transformers (con `device_map="auto"` y `load_in_4bit=True`), vLLM, TGI y llama.cpp son opciones habituales para safetensors; la model card solo documenta el flujo con transformers.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Idiomas destacados | Disponibilidad |
|---|---|---|---|---|---|
| Luciole-23B-Base | 23,2 B | 131.072 | Apache 2.0 | fr, en, +6 y lenguas regionales | Hugging Face |
| Mistral-7B / Mistral Small | 7 B / ~22 B | 32.768 | Apache 2.0 | en, fr, multilingüe | Hugging Face |
| Gemma 2 27B | 27 B | 8.192 | Gemma license | en, multilingüe | Hugging Face |
| Lucie-7B (OpenLLM-France) | 7 B | 4.096 | Apache 2.0 | fr, en | Hugging Face |

La comparativa se ofrece a modo orientativo: no se dispone de resultados de benchmarks del modelo en la información proporcionada, por lo que no es posible comparar rendimiento numérico con las alternativas.

## Limitaciones y advertencias

- Modelo exclusivamente preentrenado: no debe usarse directamente en producción sin fine-tuning e instrucción previos.
- Sesgos potenciales derivados del corpus web y de obras francesas de dominio público de otras épocas, con sesgos históricos y culturales.
- Riesgo de generar contenido tóxico u ofensivo pese a los filtrados aplicados al dataset; la model card recomienda DPO o RLHF para mitigarlo.
- Rendimiento desigual entre idiomas: el árabe, el neerlandés y las lenguas regionales tienen mucha menos presencia en el corpus que el francés y el inglés.
- No optimizado para generación de código pese a incluir un 9,2% de datos de programación.
- Licencia Apache 2.0 permite uso comercial, pero el modelo es base y requiere trabajo adicional antes de desplegarse.
- La longitud de contexto de 131.072 tokens está declarada en la model card; conviene validar empíricamente el rendimiento en contextos largos.
- No se dispone de informe técnico publicado ("coming soon") ni de resultados de benchmarks, lo que dificulta la evaluación objetiva.

## Enlaces

- Hugging Face: https://huggingface.co/OpenLLM-France/Luciole-23B-Base
- Dataset de entrenamiento: https://huggingface.co/datasets/OpenLLM-France/Luciole-Training-Dataset
- Repositorio de entrenamiento: https://github.com/OpenLLM-France/Luciole-Training
- OpenLLM-France: https://openllm-france.fr/
- LINAGORA Labs: https://labs.linagora.com/
- GENCI: https://www.genci.fr/
- IDRIS: http://www.idris.fr/docs/idris/missions
- BPI France: https://www.bpifrance.fr/
- France 2030: https://www.info.gouv.fr/grand-dossier/france-2030
- Dataset FineWeb 2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
