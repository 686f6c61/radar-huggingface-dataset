# Okura66/Kahn1-Qwen3.5-4B-LoRA

## Resumen

Kahn1-Qwen3.5-4B-LoRA es un adaptador LoRA publicado por Okura66 sobre el modelo base Qwen/Qwen3.5-4B. No es un modelo generativo al uso: forma parte de Kahn1, un motor de decisiones calibrado que responde preguntas tipadas (Choice, Score, Noul) sobre un documento leyendo los logits de los tokens de opción, sin generar texto libre. El adaptador tiene rango 16 y alpha 32, pesa unos 57 MB y se distribuye con licencia Apache 2.0.

El modelo base Qwen3.5-4B emplea una arquitectura híbrida con capas de atención estándar y capas de atención lineal (Gated DeltaNet), y el adaptador se aplica tanto a las proyecciones q/k/v/o de la atención como a las proyecciones internas de las capas lineales. Kahn1 convierte el modelo en un clasificador de decisiones con distribución de probabilidad y confianza calibrada, orientado a tareas de clasificación y entailment en inglés y francés.

Su relevancia actual radica en la latencia y la calibración: con k = 3 órdenes de opciones, el modelo fusionado alcanza una mediana de 88,7 ms en una RTX 5070 Ti y un ECE de 0,072 en el conjunto held-out. El checkpoint fusionado independiente, que es el que sirve vLLM, es Okura66/Kahn1-Qwen3.5-4B, cuya model card contiene los benchmarks completos y los detalles de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre Qwen3.5-4B (transformer híbrido con atención estándar y atención lineal Gated DeltaNet) |
| Parametros totales | Adaptador LoRA de 57 MB; modelo base de 4B (parámetros totales del base no disponibles) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible para el adaptador; la demo web usa un GGUF de 4 bits del modelo de 3B |
| Idiomas soportados | Inglés, francés |
| Licencia | Apache 2.0 (pesos, heredada de Qwen3.5); código del motor MIT |
| Formato de pesos | safetensors (PEFT/LoRA) |
| Rango y alpha LoRA | r = 16, α = 32 |
| Pipeline | text-classification |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre las proyecciones q/k/v/o de las capas de atención de Qwen3.5-4B y sobre in_proj_qkv, in_proj_z, in_proj_b, in_proj_a y out_proj de las capas de atención lineal (Gated DeltaNet). Los prompts usan la plantilla de chat nativa del modelo base con el modo thinking desactivado, y el token de respuesta se lee justo después de la etiqueta think de cierre. El modelo base incorpora además un codificador de visión, que el script scripts/merge_qwen_lora.py elimina al fusionar el adaptador en un checkpoint solo de texto.

El entrenamiento consistió en dos épocas (2.010 pasos, lr 3e-5, batch efectivo 32) sobre 32.170 filas, de las cuales el 20,7 % son preguntas de decisión difíciles escritas por Claude Opus. La función de pérdida es una entropía cruzada restringida a los tokens candidatos, con un término ordinal (EMD al cuadrado) para las preguntas de tipo Score. El repositorio incluye calibration.json con las temperaturas que aplica el motor sysone.

## Capacidades

- Respuesta a preguntas tipadas sobre un documento: Choice (selección entre opciones), Score (puntuación ordinal) y Noul (respuesta negativa o nula).
- Salida con distribución de probabilidad sobre las opciones y confianza calibrada (ECE de 0,072 global, 0,015 en Choice).
- Clasificación y entailment de texto en inglés y francés.
- Lectura de decisiones a partir de los logits de los tokens de opción, sin generación de texto libre.
- Agregación sobre k = 3 órdenes de opciones para estabilizar la decisión.
- No dispone de tool calling ni de razonamiento multi-paso generativo: es un motor de decisión de un solo pase hacia delante.
- Capacidad de visión del modelo base no utilizable en el checkpoint fusionado solo de texto.

## Casos de uso

- Clasificación de documentos en producción: el modelo devuelve una etiqueta entre un conjunto cerrado de opciones con su distribución, lo que permite fijar umbrales de confianza y derivar casos dudosos a revisión humana.
- Moderación y filtrado de contenido: con preguntas Choice binarias o de pocas opciones y latencias de decenas de milisegundos, se puede aplicar en línea sobre cada mensaje.
- Entailment y verificación de afirmaciones: dado un texto de referencia y una hipótesis, el modelo responde si la hipótesis se sigue del texto, con una probabilidad calibrada que sirve para decidir si se acepta o se escala.
- Enrutamiento de consultas en un pipeline RAG: usar preguntas Score o Choice para decidir qué recuperador o qué plantilla de respuesta corresponde a cada consulta antes de invocar un modelo generativo mayor.
- Evaluación ordinal de calidad: las preguntas Score con término EMD permiten puntuar respuestas o documentos en una escala ordenada, útil para ranking y control de calidad.
- Agentes con decisiones discretas por paso: el ejemplo de Snake en la model card muestra el patrón de un Choice por tick con unos 130 ms por movimiento a k = 3, aplicable a políticas de decisión en entornos con acciones discretas.
- Extracción de señales estructuradas en flujos de atención al cliente: clasificar intención, urgencia o sentimiento con opciones predefinidas y confianza calibrada para activar reglas de negocio.

## Benchmarks y rendimiento

| Benchmark | Kahn1 4B | Kahn1 3B | JevK5 v0.2 | JEV 1.13.0 |
|---|:---:|:---:|:---:|:---:|
| JevBench público, 231 ítems | 87,4 % | 67,5 % | 86,1 % | 86,6 % |
| · nivel difícil, 111 ítems | 75,7 % | 42,3 % | 73,9 % | 73,0 % |
| Held-out, 14.663 ítems, comparación equivalente | 72,4 % | 70,3 % | no ejecutado | 73,2 % |

Las cifras de JevBench proceden de tres ejecuciones distintas sobre los mismos 231 ítems públicos: la del autor para Kahn1, la publicada por los autores de JevK5 y la de JevBench para JEV. En comparación por ítems, Kahn1 4B está a la par de la ejecución propia de JevK5 (13 frente a 10 ítems que solo acierta uno, McNemar exacto p = 0,68) y de JEV (13 frente a 11, p = 0,84). La calibración medida como ECE en held-out es de 0,072 global y 0,015 en Choice. La latencia con k = 3 en una RTX 5070 Ti es de p50 88,7 ms y p95 279,3 ms.

## Requisitos de hardware

- El adaptador LoRA ocupa 57 MB y requiere cargar el modelo base Qwen3.5-4B en bf16, lo que supone aproximadamente 8 GB de VRAM para los pesos.
- El checkpoint fusionado solo de texto es el recomendado para servir en producción; el adaptador por separado exige cargar base y adaptador con PEFT.
- GPU de referencia en las mediciones: RTX 5070 Ti, con p50 de 88,7 ms y p95 de 279,3 ms a k = 3.
- Cabe en GPU de consumo con 8 GB o más de VRAM en bf16; con cuantización de 4 bits el modelo base de 3B se ejecuta en el navegador según la model card.
- Despliegue recomendado con vLLM sobre el checkpoint fusionado; la carga del adaptador se documenta con transformers y peft. No se mencionan otras opciones de despliegue en la información disponible.
- El throughput no se publica; solo se ofrecen latencias por decisión a k = 3.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | JevBench público | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kahn1 4B (este adaptador) | 4B (LoRA r=16) | no disponible | 87,4 % | Apache 2.0 | Hugging Face, código MIT |
| Kahn1 3B | 3B | no disponible | 67,5 % | no disponible | Hugging Face, GGUF de 4 bits en demo web |
| JevK5 v0.2 | no disponible | no disponible | 86,1 % (85,3 % en la ejecución de JevBench) | no disponible | no disponible |
| JEV 1.13.0 | no disponible | no disponible | 86,6 % | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo no genera texto: solo responde preguntas tipadas con opciones predefinidas, por lo que no sirve como sustituto de un LLM conversacional.
- Solo admite inglés y francés; el rendimiento en otros idiomas no está documentado.
- La longitud de contexto no se publica en la información disponible, lo que impide planificar documentos largos con garantías.
- El ECE global de 0,072 indica calibración razonable pero no perfecta; en dominios alejados del conjunto de entrenamiento la confianza puede desviarse.
- El 20,7 % de los datos de entrenamiento fueron generados por Claude Opus, lo que puede introducir sesgos del modelo generador en las preguntas difíciles.
- Riesgo de alucinación acotado por el formato cerrado de opciones, pero la selección puede ser incorrecta en ítems ambiguos o fuera de distribución.
- El adaptador no incluye el codificador de visión del base; el checkpoint fusionado es solo de texto.
- La licencia Apache 2.0 permite uso comercial de los pesos, pero el código del motor es MIT y conviene revisar sus condiciones por separado.
- El número de descargas (9) y de likes (0) es muy bajo, por lo que la validación comunitaria es escasa.

## Enlaces

- Adaptador LoRA: https://huggingface.co/Okura66/Kahn1-Qwen3.5-4B-LoRA
- Checkpoint fusionado: https://huggingface.co/Okura66/Kahn1-Qwen3.5-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio de código: https://github.com/Okura66/kahn1
- Sitio web: https://kahn1.com/
- Playground: https://kahn1.com/playground/
