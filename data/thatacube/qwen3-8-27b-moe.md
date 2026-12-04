# thatacube/Qwen3.8-27B-MoE

## Resumen

Qwen3.8-27B-MoE es una conversión del modelo denso Qwen/Qwen3.8-27B (27.300 millones de parámetros) en una arquitectura de mezcla de expertos (MoE) realizada por el usuario thatacube. No se trata de un modelo entrenado desde cero: los pesos originales se reagrupan en 32 expertos por capa feed-forward, cada uno con 512 neuronas, más un experto compartido de 1.024 neuronas, con un router que activa 19 de los 32 expertos por token. El resultado es que el modelo usa 17.800 millones de parámetros no de embedding por token en lugar de los 24.400 millones del original, lo que se traduce en una generación entre 1,2 y 1,7 veces más rápida según el hardware.

La propuesta es relevante para quienes quieren ejecutar un modelo de 27B en GPUs de consumo: en una RTX 5060 de 8 GB con parte del modelo en RAM del sistema, pasa de 3,2-4,1 tok/s a 5,4-6,1 tok/s con cuantización Q4_K_M, manteniendo una calidad cercana al original (MMLU 78,6 frente a 83,5; GSM8K 83,6 frente a 79,9). El modelo conserva el codificador de visión, los modos de razonamiento (thinking y non-thinking) y la cabeza de predicción multi-token del modelo base, y se distribuye con licencia Apache 2.0 y pesos en bf16 (55,6 GB) más cuantizaciones GGUF en un repositorio separado.

La ficha se basa únicamente en la información publicada en Hugging Face; los datos no presentes se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso original convertido a MoE (32 expertos × 512 neuronas + experto compartido de 1.024; 19 de 32 activos por token) |
| Parametros totales | 27.792.410.352 (27,8B; el autor indica 27,3B para el modelo base) |
| Parametros activos | 17,8B no de embedding por token (frente a 24,4B del denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de despliegue usa 16.384 tokens) |
| Tipos de cuantizacion | bf16 (repo principal); GGUF Q8_0, Q4_K_M, IQ4_XS e IQ3_XXS-mac16 en el repo GGUF |
| Idiomas soportados | en, multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16) y GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-27B y aplica una "moefication": los pesos de las capas feed-forward densas se reagrupan en 32 expertos de 512 neuronas cada uno más un experto compartido de 1.024 neuronas. El router selecciona 19 de los 32 expertos por token, de modo que cada token recorre solo una parte de la capa feed-forward. La cabeza de predicción multi-token (MTP) del modelo base también se convierte a MoE y se "cura" para seguir funcionando como modelo borrador en decodificación especulativa con llama.cpp. El codificador de visión se mantiene sin cambios y no fue evaluado.

El autor indica que hay un LoRA fusionado en los pesos y redondeado a bf16; frente al modelo exacto sin redondear, la divergencia es KL 0,0044 y top-1 del 98,0% sobre 4.096 tokens reservados, aproximadamente el doble del ruido bf16 del propio original (KL 0,0022 / 99,0%) y menos del 2% de la distancia al original. Los benchmarks publicados se ejecutaron sobre el modelo exacto, no sobre los pesos redondeados. La lista de datasets de la model card (fineweb-edu, fineweb-2, FinePDFs, finemath, pg19, stackv2, commitpackft, WildChat, oasst2, aya, HelpSteer3, OpenMathReasoning, NuminaMath, OpenCodeReasoning, Nemotron-Agentic, When2Call, smoltalk2, OpenThoughts3, entre otros) corresponde a los datos asociados al modelo base; no se documenta un entrenamiento adicional específico más allá de la fusión del LoRA mencionada.

## Capacidades

- Generación de texto conversacional en inglés y multilingüe.
- Razonamiento en dos modos: thinking (temperatura 1,0, top_p 0,95, top_k 20) y non-thinking (temperatura 0,7, top_p 0,8, top_k 20, presence_penalty 1,5), con la misma plantilla de chat que el modelo base.
- Razonamiento matemático: GSM8K del 83,6% en la evaluación del autor.
- Llamada a herramientas (tool calling / function calling): 95,8% de llamadas válidas según la model card.
- Capacidades de agente y razonamiento multi-paso, heredadas del modelo base y de los datasets de entrenamiento tipo Nemotron-Agentic y When2Call.
- Generación de código, con datasets de instrucción de código en la composición del modelo base.
- Visión: el codificador de imagen se conserva (pipeline image-text-to-text), aunque el autor indica explícitamente que no fue evaluado.
- Decodificación especulativa mediante su propia cabeza MTP en llama.cpp, útil cuando el modelo completo reside en GPU.
- Conocimiento general (MMLU 78,6%).

## Casos de uso

- Inferencia local en GPU de consumo: con una RTX 5060 de 8 GB y 32 GB de RAM, el archivo Q4_K_M permite generar a 5,4-6,1 tok/s manteniendo los expertos en RAM del sistema; adecuado para asistentes personales y prototipado sin servidor dedicado.
- Despliegue en servidores con 2× T4: con el modelo completo en GPU y Q4_K_M se alcanzan 16,3 tok/s, suficiente para APIs internas de baja concurrencia.
- Atención al cliente automatizada: el modelo conserva el contexto conversacional del base y el modo non-thinking, lo que permite respuestas rápidas multi-turno; el contexto real usado en los ejemplos de despliegue es de 16k tokens.
- Agentes con tool calling: el 95,8% de llamadas válidas lo hace apto para pipelines que consultan APIs, bases de datos o servicios internos mediante function calling.
- Asistencia en código: generación y revisión en editores o pipelines de CI/CD, aprovechando los datasets de código del modelo base y la ventana de contexto moderada.
- Razonamiento matemático y científico: resolución de problemas de GSM8K y matemáticas de competición en modo thinking, útil en herramientas educativas o de análisis.
- Experimentación con arquitecturas MoE: el repositorio sirve como base para estudiar moefication, enrutado de expertos y decodificación especulativa con MTP sobre un modelo denso conocido.
- Procesamiento de documentos con imagen: al conservar el codificador visual, puede usarse en tareas image-text-to-text, aunque el autor no garantiza su calidad al no haberlo evaluado.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (modelo exacto, sin redondear):

| Benchmark | Qwen3.8-27B (denso) | Qwen3.8-27B-MoE |
|---|---|---|
| MMLU | 83,5 | 78,6 |
| GSM8K | 79,9 | 83,6 |
| Llamadas a herramienta válidas | 93,8% | 95,8% |

Rendimiento de generación medido por el autor:

| Hardware | Cuantización | Denso | MoE |
|---|---|---|---|
| RTX 5060 8 GB + RAM | Q4_K_M | 3,2-4,1 tok/s | 5,4-6,1 tok/s (1,47-1,68×) |
| 2× T4, modelo completo en GPU | Q4_K_M | 13,5 tok/s | 16,3 tok/s (1,21×) |

Calidad de las cuantizaciones GGUF frente a Q8_0 (llama-perplexity, 19,8k tokens reservados):

| GGUF | Tamano | KL / top-1 vs Q8_0 |
|---|---|---|
| Q8_0 | 29,1 GB | referencia |
| Q4_K_M | 16,85 GB | 0,031 / 93,3% |
| IQ4_XS | 15,35 GB | 0,033 / 92,4% |
| IQ3_XXS-mac16 | 9,35 GB | 0,217 / 80,3% |

Decodificación especulativa con MTP: en 2× T4 con el modelo completo en GPU se aceptaron el 67% de los borradores y se obtuvo 1,08× de aceleración; con los expertos en RAM (RTX 5060) se aceptaron el 35-40% y la velocidad bajó de 5,7 a 5,0-5,4 tok/s, por lo que el autor recomienda desactivarla en ese caso.

## Requisitos de hardware

- VRAM estimada: el modelo en bf16 ocupa 55,6 GB; Q8_0 29,1 GB; Q4_K_M 16,85 GB; IQ4_XS 15,35 GB; IQ3_XXS-mac16 9,35 GB.
- GPU de 8-12 GB con 32 GB de RAM: Q4_K_M o IQ4_XS, con todos los expertos en RAM del sistema (`-ngl 99 -ncmoe 65`); medido en RTX 5060 a 5,4-6,1 tok/s. El modelo con caché KV de 16k en q8_0 ocupa unos 7,3 GB; añadir dos capas de expertos en GPU desborda la VRAM y reduce la velocidad a la mitad.
- GPU de 16 GB: IQ4_XS (14,3 GiB de pesos); con contexto real algunas capas de expertos van a RAM (no medido).
- GPU de 24 GB o 2× 16 GB: Q4_K_M con el modelo completo en GPU; medido en 2× T4 a 16,3 tok/s.
- Mac con 16 GB de memoria unificada: solo cabe IQ3_XXS-mac16, con calidad claramente inferior; no probado en hardware Apple. Mac con 24 GB: IQ4_XS, tampoco probado.
- 32 GB o más de memoria unificada o más VRAM: Q4_K_M o Q8_0.
- Opciones de despliegue: llama.cpp (b12110 o superior), LM Studio, transformers y vLLM para los pesos bf16. En llama.cpp, `--fit on` coloca en GPU lo que cabe y mueve primero los tensores de expertos a RAM; alternativa manual `-ngl 99 -ncmoe N`.
- En LM Studio: GPU Offload al máximo, "Number of layers for which to force MoE weights onto CPU" a todas las capas en GPU de 8 GB, Number of Experts a 19 (valor del archivo; con menos el modelo empeora claramente), decodificación especulativa MTP desactivada con expertos en RAM y CPU Thread Pool Size igual al número de núcleos físicos. Medición: 5,68 tok/s en RTX 5060 8 GB con contexto 16k y KV q8_0.
- Latencia y throughput: los valores anteriores son de un solo flujo; no se publican datos de concurrencia ni de throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Activos por token | Contexto | MMLU | GSM8K | Licencia | Formato |
|---|---|---|---|---|---|---|---|
| Qwen3.8-27B-MoE (este) | 27,8B | 17,8B | no disponible | 78,6 | 83,6 | Apache 2.0 | safetensors, GGUF |
| Qwen3.8-27B (base denso) | 27,3B | 24,4B | no disponible | 83,5 | 79,9 | Apache 2.0 | safetensors, GGUF |
| Otras conversiones MoE de modelos densos | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa con el modelo base es la más informativa: la conversión MoE sacrifica 4,9 puntos de MMLU, gana 3,7 puntos en GSM8K y mejora el tool calling en 2 puntos porcentuales, a cambio de una reducción del 27% en parámetros activos por token y ganancias de velocidad de 1,2-1,7×. No se dispone de datos de benchmarks de otras conversiones MoE comparables en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo entrenado desde cero: es una reorganización de pesos de Qwen3.8-27B con un LoRA fusionado; la calidad depende enteramente del modelo base y del proceso de conversión.
- Pérdida de calidad medible: MMLU baja de 83,5 a 78,6 y el redondeo a bf16 introduce KL 0,0044 frente al modelo exacto (el doble del ruido bf16 del original).
- El codificador de visión se conserva pero no fue evaluado; no hay garantía sobre su comportamiento tras la conversión.
- El contexto máximo no se documenta; los ejemplos de despliegue usan 16k tokens y en GPU de 8 GB el contexto real está limitado por la VRAM disponible.
- El idioma principal es el inglés; el soporte multilingüe se declara pero no se cuantifica con benchmarks.
- Riesgo de alucinación inherente a un modelo de 27B sin datos específicos de evaluación de fidelidad; no se publican métricas de honestidad o calibración.
- Sesgos: no se documentan evaluaciones de sesgo ni de seguridad; los datasets del modelo base incluyen datos web y conversacionales sin filtrado descrito en esta ficha.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el usuario debe verificar las condiciones del modelo base Qwen3.8-27B y de los datasets citados.
- En hardware de 8 GB, mantener los expertos en RAM es obligatorio para un contexto real; configuraciones alternativas pueden degradar la velocidad a la mitad. La decodificación especulativa MTP debe desactivarse cuando los expertos están en RAM.
- La cuantización IQ3_XXS-mac16 reduce la calidad de forma notable (KL 0,217, top-1 80,3%) y no fue probada en hardware Apple.
- El repositorio tiene muy poca tracción (697 descargas, 1 like en el momento de la consulta) y un único autor; no hay revisión independiente de los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thatacube/Qwen3.8-27B-MoE
- Cuantizaciones GGUF: https://huggingface.co/thatacube/Qwen3.8-27B-MoE-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
