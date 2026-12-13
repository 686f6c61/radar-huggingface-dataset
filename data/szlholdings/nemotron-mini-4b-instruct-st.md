# SZLHOLDINGS/Nemotron-Mini-4B-Instruct-st

## Resumen

Nemotron-Mini-4B-Instruct-st es un adaptador LoRA publicado por SZLHOLDINGS sobre el modelo base nvidia/Nemotron-Mini-4B-Instruct. No se trata de un modelo completo, sino de un conjunto de pesos de adaptación (adapter) que debe combinarse con el modelo base para su uso. El autor lo presenta bajo el nombre de visualización "Illapa Mini-4B-Instruct-st", aunque el identificador del repositorio no cambia.

El adaptador se publica con el pipeline de text-generation y la librería peft, con licencia nvidia-open-model-license heredada del modelo base. La model card no incluye información sobre idiomas soportados, composición del dataset de entrenamiento ni evaluación de calidad; el autor declara explícitamente que no formula afirmaciones de calidad sobre el resultado.

La relevancia de esta ficha es limitada: se trata de un artefacto de entrenamiento con trazabilidad de recibos (receipts) que documenta un entrenamiento corto (200 pasos, 212,5 segundos de ejecución) sobre una única GPU. La información disponible permite describir el proceso registrado, pero no caracterizar capacidades funcionales propias más allá de las del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA adapter sobre transformer decoder-only (base: nvidia/Nemotron-Mini-4B-Instruct) |
| Parametros totales | 4.190.509.056 (modelo base; el adaptador LoRA añade un número no especificado de parámetros entrenables) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | nvidia-open-model-license |
| Formato de pesos | safetensors (adapter LoRA, librería peft) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA (r16, según la model card) entrenado sobre el modelo base nvidia/Nemotron-Mini-4B-Instruct. La arquitectura subyacente es la del modelo base, un transformer decoder-only de aproximadamente 4.190 millones de parámetros; el adaptador no modifica esa arquitectura, solo añade matrices de bajo rango en las capas seleccionadas.

El entrenamiento registrado en model_receipt.json consta de 200 pasos con una duración de 212,5 segundos en una única GPU (gpu=0). La pérdida pasó de 11,560990333557129 en el primer paso a 0,017616774141788482 en el mínimo, con un valor final de 0,08161876797676086. El autor indica que estos datos proceden de la cosecha de volumen de entrenamiento del estate (w33 wave, r16 resume) y que la ruta de origen del modelo base es una copia local del volumen de entrenamiento, no un identificador de Hugging Face. No se documentan composición del dataset, número de tokens, técnicas de alineación (RLHF/DPO) ni innovaciones técnicas adicionales.

## Capacidades

- Generación de texto: heredada del modelo base Nemotron-Mini-4B-Instruct; el adaptador no documenta capacidades propias adicionales.
- Razonamiento, código y matemáticas: no documentado en la información disponible; depende del modelo base.
- Tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no documentado; el campo de idiomas no está disponible.
- Capacidades especiales (modo thinking, visión, audio): no documentado.

## Casos de uso

- Experimentación con adaptadores LoRA: el artefacto permite estudiar el efecto de un entrenamiento corto (200 pasos) sobre un modelo de 4B, comparando la salida del adaptador con la del modelo base en tareas controladas.
- Reproducción de pipelines de ajuste fino: los recibos documentan pasos, pérdida y tiempo de ejecución, lo que facilita replicar el proceso en entornos con una sola GPU.
- Evaluación de trazabilidad y gobernanza de artefactos: el repositorio incluye model_receipt.json y auditoría de recibos, útil como ejemplo de publicación con procedencia verificable.
- Pruebas de integración con peft: sirve para validar flujos de carga de adaptadores LoRA sobre Nemotron-Mini-4B-Instruct en frameworks compatibles con peft.
- Docencia e investigación sobre ajuste fino de bajo rango: el tamaño reducido del adaptador y la documentación del entrenamiento lo hacen adecuado para demostraciones prácticas.
- Evaluación comparativa de adaptadores: puede emplearse como referencia en estudios que midan la degradación o mejora frente al modelo base, dado que el autor no formula afirmaciones de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del modelo base (4B) y de la cuantización elegida.
- GPU recomendadas: el entrenamiento registrado se ejecutó en una única GPU (gpu=0) sin especificar modelo; no se detallan GPU recomendadas para inferencia.
- ¿Cabe en GPU de consumo?: no disponible.
- Opciones de despliegue: al ser un adaptador peft, requiere cargar el modelo base nvidia/Nemotron-Mini-4B-Instruct y aplicar el adaptador; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; solo se registra runtime_s=212.5 para el entrenamiento, no para inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| SZLHOLDINGS/Nemotron-Mini-4B-Instruct-st | 4,19B (base) + adaptador LoRA | no disponible | nvidia-open-model-license | safetensors (adapter) | Adaptador LoRA, 200 pasos de entrenamiento |
| nvidia/Nemotron-Mini-4B-Instruct | 4,19B | no disponible | nvidia-open-model-license | safetensors | Modelo base completo |
| Otros adaptadores LoRA sobre modelos de 4B | variable | no disponible | variable | safetensors | No disponible comparación concreta |

La comparación con alternativas de la misma categoría no está disponible en la información proporcionada; solo se conoce el modelo base como referencia directa.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere el modelo base nvidia/Nemotron-Mini-4B-Instruct para funcionar; no puede desplegarse por sí solo.
- Sin evaluación de calidad: el autor declara explícitamente que no formula afirmaciones de calidad sobre el adaptador.
- Entrenamiento muy corto: 200 pasos y 212,5 segundos en una GPU; el alcance del ajuste es limitado y no se documenta el dataset.
- Sesgos conocidos: no documentados; se heredan los del modelo base, no caracterizados en esta ficha.
- Riesgo de alucinación: no evaluado para este adaptador; aplicable el del modelo base.
- Limitaciones de contexto o idioma: no documentadas; el campo de idiomas no está disponible.
- Restricciones de licencia: nvidia-open-model-license; deben revisarse los términos del acuerdo de junio de 2024 para uso comercial y redistribución.
- Caveat de producción: la procedencia del modelo base es una copia local del volumen de entrenamiento, no un identificador de Hugging Face, lo que complica la verificación de la cadena de custodia.
- Nombre de visualización ("Illapa") sin cambio de identificador de repositorio; puede generar confusión en búsquedas y referencias.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SZLHOLDINGS/Nemotron-Mini-4B-Instruct-st
- Modelo base: https://huggingface.co/nvidia/Nemotron-Mini-4B-Instruct
- Licencia nvidia-open-model-license: https://developer.download.nvidia.com/licenses/nvidia-open-model-license-agreement-june-2024.pdf
- Recibo de entrenamiento (model_receipt.json): https://huggingface.co/SZLHOLDINGS/Nemotron-Mini-4B-Instruct-st/blob/1381a58588e467905b017159a0f7cad68c6e5c4d/model_receipt.json
