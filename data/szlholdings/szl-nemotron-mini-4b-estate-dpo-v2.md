# SZLHOLDINGS/SZL-Nemotron-Mini-4B-Estate-DPO-v2

## Resumen
SZL-Nemotron-Mini-4B-Estate-DPO-v2 es un adaptador LoRA (PEFT) publicado por SZLHOLDINGS sobre el modelo base nvidia/Nemotron-Mini-4B-Instruct, un transformer de 4.000 millones de parámetros orientado a generación de texto en inglés. El adaptador se presenta bajo el nombre de visualización "Illapa Mini-4B-Estate-DPO-v2" y forma parte de la "línea G" de la familia Illapa del autor. El repositorio no contiene pesos completos del modelo base, sino únicamente los pesos del adaptador en formato safetensors con librería PEFT.

El propósito declarado del adaptador es un ajuste DPO (Direct Preference Optimization) sobre un volumen de entrenamiento interno del autor ("estate training volume harvest, w33 wave, r16 resume"), sin que la model card haga ninguna afirmación de calidad sobre el resultado. El recibo de entrenamiento registra 200 pasos, una pérdida inicial de 14,41 y final de 13,76 (ratio 0,96), lo que indica que la pérdida apenas varió durante el ajuste. Su relevancia práctica es limitada: se trata de un artefacto experimental de gobernanza interna más que de un modelo listo para producción, y su uso requiere descargar por separado el modelo base Nemotron-Mini-4B-Instruct.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Nemotron-Mini-4B-Instruct) + adaptador LoRA (PEFT) |
| Parametros totales | 4B en el modelo base; tamaño del adaptador no disponible (repo de 0,0 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantización depende del modelo base) |
| Idiomas soportados | Inglés (en) |
| Licencia | nvidia-open-model-license (etiquetada como "other" en YAML) |
| Formato de pesos | safetensors (adaptador LoRA PEFT) |

## Arquitectura y entrenamiento
El artefacto es un adaptador LoRA de rango 16 ("r16 resume") montado sobre nvidia/Nemotron-Mini-4B-Instruct, un transformer decoder-only de 4.000 millones de parámetros de NVIDIA. El adaptador se entrenó mediante DPO sobre un volumen de datos interno del autor ("estate training volume harvest", oleada w33), con procedencia documentada en un archivo model_receipt.json incluido en el repositorio. No se especifican en la información disponible la composición del dataset, el número de tokens de entrenamiento ni detalles del proceso de alineación más allá de la mención DPO en el nombre del repositorio.

El recibo de entrenamiento registra estado "ok", 200 pasos, pérdida inicial de 14,409, pérdida mínima de 13,706 y pérdida final de 13,764, con un tiempo de ejecución de 207,4 segundos en la GPU 0. La relación pérdida final / pérdida inicial es de 0,96, lo que sugiere un ajuste muy superficial. La model card incluye además etiquetas de auditoría interna ("szl-audit:2026-12-21") y un sello de gobernanza ("measured truth doctrine") que no aportan garantías técnicas verificables sobre el rendimiento del adaptador.

## Capacidades
- Generación de texto en inglés heredada del modelo base Nemotron-Mini-4B-Instruct.
- Ajuste de preferencias mediante DPO, orientado a alinear respuestas según pares preferidos/no preferidos del dataset interno.
- Capacidades de instrucción (Instruct) del modelo base, sin que la model card documente capacidades adicionales específicas del adaptador.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según el campo de idiomas del repositorio.
- Capacidades especiales (modo thinking, visión, audio): no disponibles en la información proporcionada.

## Casos de uso
- Evaluación experimental de DPO sobre modelos pequeños: el adaptador sirve para reproducir el pipeline de ajuste por preferencias sobre Nemotron-Mini-4B-Instruct en entornos de investigación con GPU de gama media, dado su reducido tamaño de adaptador.
- Investigación de gobernanza y procedencia de artefactos: el repositorio incluye recibos de entrenamiento y etiquetas de auditoría que lo convierten en un caso de estudio sobre trazabilidad de adaptadores publicados en el Hub.
- Comparación de estrategias de alineación: permite contrastar el efecto de un ajuste DPO de 200 pasos frente al modelo base Instruct en tareas de generación de texto en inglés.
- Prototipado de asistentes conversacionales en inglés: combinado con el modelo base, puede usarse en pruebas de concepto de generación de texto donde no se requieran garantías de calidad.
- Base para ajustes posteriores: al ser un adaptador LoRA, puede fusionarse o combinarse con otros adaptadores sobre el mismo modelo base en experimentos de composición de adaptadores.
- Docencia y formación en PEFT: sirve como ejemplo práctico de estructura de repositorio PEFT con safetensors, configuración LoRA y recibos de entrenamiento para enseñar el ciclo completo de publicación de adaptadores.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se hacen afirmaciones de calidad ("no quality claims made on this card") y el recibo de entrenamiento muestra una variación de pérdida mínima (ratio 0,96 en 200 pasos).

## Requisitos de hardware
- VRAM estimada para inferencia: el adaptador LoRA es de tamaño reducido (repo de 0,0 GB), pero la inferencia requiere cargar el modelo base Nemotron-Mini-4B-Instruct de 4B parámetros. En fp16 se estiman aproximadamente 8-9 GB de VRAM; en cuantización de 4 bits, alrededor de 3-4 GB (estimación orientativa, no disponible en la información proporcionada).
- GPU recomendadas: no disponible en la información proporcionada; por tamaño del modelo base, cabría en GPUs consumer de gama alta (RTX 3090, RTX 4090) en fp16 y en GPUs de 8 GB en cuantización de 4 bits.
- Cabe en GPU consumer: sí, presumiblemente en RTX 3090/4090 en fp16 y en GPUs de 8 GB con cuantización, siempre que se cargue el modelo base.
- Opciones de despliegue: PEFT + transformers para cargar el adaptador sobre el modelo base; vLLM, llama.cpp, Ollama o TGI no están documentados para este adaptador en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| SZL-Nemotron-Mini-4B-Estate-DPO-v2 | 4B (base) + LoRA | No disponible | nvidia-open-model-license | Hub (adaptador PEFT) |
| nvidia/Nemotron-Mini-4B-Instruct | 4B | No disponible | nvidia-open-model-license | Hub (modelo base) |
| Modelos Instruct de 3-4B (p. ej. Llama-3.2-3B-Instruct) | 3B | No disponible en esta ficha | Licencia Llama | Hub |

La comparación directa con alternativas no está documentada en la información proporcionada; el único punto de referencia verificable es el propio modelo base Nemotron-Mini-4B-Instruct, del que este repositorio depende como adaptador.

## Limitaciones y advertencias
- La model card no hace ninguna afirmación de calidad y el recibo muestra que la pérdida apenas cambió (ratio 0,96), por lo que el efecto del ajuste DPO es incierto.
- No se documentan sesgos conocidos, pero al ser un ajuste sobre datos internos no publicados, no es posible auditar la composición del dataset de preferencias.
- Riesgo de alucinación: inherente al modelo base de 4B; no hay evaluaciones publicadas que lo cuantifiquen.
- Limitación de idioma: el repositorio declara únicamente inglés.
- Restricciones de licencia: la licencia nvidia-open-model-license impone condiciones de uso comercial que deben revisarse en el enlace oficial antes de desplegar en producción; el adaptador hereda las restricciones del modelo base.
- El adaptador no es autónomo: requiere descargar y cargar nvidia/Nemotron-Mini-4B-Instruct, y la procedencia del entrenamiento apunta a una ruta local del autor no verificable en el Hub.
- El repositorio incluye etiquetas de auditoría y gobernanza internas ("publication_eligible: UNKNOWN") que no equivalen a una validación técnica.
- Los campos de contexto, cuantización y benchmarks no están disponibles, lo que dificulta evaluar su idoneidad para producción.

## Enlaces
- Hugging Face: https://huggingface.co/SZLHOLDINGS/SZL-Nemotron-Mini-4B-Estate-DPO-v2
- Modelo base: https://huggingface.co/nvidia/Nemotron-Mini-4B-Instruct
- Licencia nvidia-open-model-license: https://developer.download.nvidia.com/licenses/nvidia-open-model-license-agreement-june-2024.pdf
- Recibo de entrenamiento: https://huggingface.co/SZLHOLDINGS/SZL-Nemotron-Mini-4B-Estate-DPO-v2/blob/2cc060bbed59d15a488a574d96d723a2a63f7dcc/model_receipt.json
