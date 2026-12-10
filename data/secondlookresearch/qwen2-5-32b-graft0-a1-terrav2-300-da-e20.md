# SecondLookResearch/Qwen2.5-32B-graft0-a1-terrav2-300-da-e20

## Resumen

Qwen2.5-32B-graft0-a1-terrav2-300-da-e20 es un adaptador LoRA publicado por SecondLookResearch sobre el modelo base Qwen/Qwen2.5-32B. Forma parte de "Teaching Qwen Why", una replicación en modelos de pesos abiertos del trabajo de Anthropic "Teaching Claude Why", cuyo objetivo es estudiar técnicas de alineación y de corrección de comportamiento en asistentes conversacionales. El adaptador no es un modelo autónomo: requiere el modelo base, un parche de filas del terminador ChatML (el "graft") y, segun la model card, debe servirse en cadena sobre el adaptador anterior de instrucciones.

El repositorio contiene unicamente los pesos del adaptador en formato safetensors (2,2 GB) con rango 64, alpha 128 y todas las capas lineales entrenadas. La relevancia actual es de investigacion: permite reproducir experimentos de alineacion sobre un modelo denso de 32 000 millones de parametros con licencia Apache 2.0, algo poco habitual en la literatura de alineacion, que suele publicar resultados sobre modelos propietarios.

La informacion disponible es limitada: no se publican resultados de benchmarks, ni idiomas soportados, ni detalles sobre el dataset de entrenamiento mas alla de su identificador y del numero de conversaciones de la etapa final.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-32B) con adaptador LoRA (PEFT) |
| Parametros totales | 32 000 millones en el modelo base; el adaptador LoRA ocupa 2,2 GB en disco (parametros del adaptador no disponibles) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen2.5-32B; no confirmada en la informacion proporcionada) |
| Tipos de cuantizacion | no disponible (el repositorio publica safetensors del adaptador; no se documentan GGUF ni cuantizaciones del adaptador) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA); incluye base_row_patch.safetensors con el parche de filas del terminador ChatML |

## Arquitectura y entrenamiento

El modelo base es Qwen2.5-32B, un transformer decoder-only denso de 32 000 millones de parametros. Sobre el se aplica un adaptador LoRA con rango 64, alpha 128 y todas las capas lineales entrenables, con learning rate 1e-4, schedule coseno y batch efectivo de 8 secuencias empaquetadas. El entrenamiento se organiza en etapas encadenadas: cada etapa entrena un adaptador que se fusiona en el modelo antes de la siguiente. La primera etapa usa una mezcla de ajuste de instrucciones de 13 000 ejemplos durante 2 epocas; la segunda, que corresponde a este repositorio, usa 285 conversaciones de "consejo dificil" generadas por GPT-5.6 Terra durante 20 epocas. En ambas etapas la perdida se calcula solo sobre los turnos del asistente.

La innovacion tecnica destacable es el "graft": antes de la etapa de ajuste de instrucciones se reparan las filas no entrenadas del terminador ChatML del modelo base, y el parche resultante se almacena como base_row_patch.safetensors. Este detalle sugiere que el trabajo estudia como el terminador de turno, que no recibe gradiente en el ajuste estandar, afecta al comportamiento del asistente. No se documentan tecnicas de RLHF ni DPO; el pipeline es exclusivamente de ajuste supervisado con LoRA.

## Capacidades

- Generacion de texto conversacional en formato ChatML, heredada del modelo base Qwen2.5-32B.
- Ajuste de instrucciones mediante la mezcla de 13 000 ejemplos de la primera etapa de la cadena.
- Respuesta a escenarios de "consejo dificil" a partir de las 285 conversaciones de la etapa final.
- Capacidades de codigo, matematicas y razonamiento del modelo base: no verificadas en la informacion proporcionada para este adaptador.
- Soporte de tool calling y function calling: no documentado para el adaptador.
- Soporte de agentes y razonamiento multi-paso: no documentado; la model card menciona un script de evaluacion de "agentic misalignment", pero no se publican resultados.
- Capacidades multilingues: no disponibles.
- Modo thinking, vision o audio: no disponibles.

## Casos de uso

- Investigacion en alineacion: servir el adaptador en cadena sobre el modelo base con el graft aplicado para reproducir los experimentos de "Teaching Qwen Why" y comparar el comportamiento con y sin el parche del terminador ChatML.
- Estudio de robustez ante consejos dificiles: evaluar como responde el modelo a peticiones ambiguas o eticamente delicadas usando las 285 conversaciones de la etapa final como referencia de estilo.
- Analisis de cadenas de adaptadores: medir el efecto acumulado de fusionar adaptadores LoRA sucesivos sobre un modelo denso de 32 000 millones, comparando la perplejidad y la calidad conversacional en cada etapa.
- Reproducibilidad de resultados academicos: el codigo y los datos estan publicados, lo que permite reentrenar el adaptador y verificar las cifras del articulo en un entorno controlado.
- Evaluacion de misalignment agentico: el repositorio de codigo incluye un script de servicio para pruebas de "agentic misalignment", util para estudiar comportamientos no deseados en pipelines de agentes.
- Docencia y formacion: usar el modelo como ejemplo practico de ajuste supervisado con LoRA, incluida la reparacion de filas del tokenizador y el encadenamiento de adaptadores en vLLM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente referencia que el adaptador se usa en la Figura 16 del articulo "Teaching Qwen Why", sin incluir cifras en el repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 32 000 millones de parametros en precision BF16 requiere aproximadamente 64 GB solo para los pesos, mas overhead de KV cache; en cuantizacion de 8 bits, alrededor de 32-35 GB; en 4 bits, alrededor de 18-20 GB. Estas cifras son estimaciones para el modelo base, no se documentan para el adaptador.
- GPU recomendadas: A100 80 GB o H100 para BF16 sin cuantizar; A100 40 GB o dos RTX 4090 en paralelo para 8 bits; una RTX 4090 (24 GB) puede alojar el modelo base en 4 bits, aunque el adaptador debe servirse sobre el modelo completo.
- Cabe en GPU de consumo: si, en configuracion cuantizada a 4 bits en GPUs de 24 GB o superiores, siempre que la herramienta de despliegue soporte la fusion de adaptadores LoRA.
- Opciones de despliegue: la model card prescribe vLLM mediante el script serve_model.sh del repositorio de codigo, que aplica el graft, fusiona los adaptadores en orden y arranca el servidor. No se documentan otras opciones (llama.cpp, Ollama, TGI) para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen2.5-32B-graft0-a1-terrav2-300-da-e20 (este) | 32 000 M (base) + LoRA | no disponible | Apache 2.0 | safetensors (LoRA) | Adaptador de alineacion, requiere cadena y graft |
| Qwen/Qwen2.5-32B | 32 000 M | no disponible en la informacion | Apache 2.0 | safetensors | Modelo base sin ajuste de alineacion especifico |
| SecondLookResearch/Qwen2.5-32B-instruct-mix | 32 000 M (base) + LoRA | no disponible | Apache 2.0 | safetensors (LoRA) | Primera etapa de la cadena, ajuste de instrucciones |
| SecondLookResearch/Qwen2.5-32B-instruct-mix-difficult-advice-gpt-5.6-terra-285-20ep | 32 000 M (base) + LoRA | no disponible | Apache 2.0 | safetensors (LoRA) | Etapa anterior de la cadena, mismo dataset de consejo dificil |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador no es utilizable de forma autonoma: requiere el modelo base Qwen2.5-32B, el parche base_row_patch.safetensors y, segun la model card, el adaptador de la etapa anterior fusionado en orden.
- El entrenamiento se realizo sobre 285 conversaciones generadas por GPT-5.6 Terra durante 20 epocas, un volumen muy pequeno que aumenta el riesgo de sobreajuste al estilo y contenido de ese dataset concreto.
- No se documentan evaluaciones de sesgo, toxicidad ni tasas de alucinacion para este adaptador.
- Los idiomas soportados no estan declarados; el comportamiento multilingue depende del modelo base y no ha sido verificado tras el ajuste.
- La licencia Apache 2.0 permite uso comercial, pero el adaptador esta pensado para investigacion en alineacion; no hay garantias de calidad en produccion.
- El uso de un adaptador encadenado sobre otro anade complejidad operativa y puede degradar capacidades del modelo base no evaluadas en la informacion disponible.
- No se publican resultados de benchmarks, por lo que no es posible comparar su rendimiento con el modelo base ni con alternativas.

## Enlaces

- Repositorio del adaptador en Hugging Face: https://huggingface.co/SecondLookResearch/Qwen2.5-32B-graft0-a1-terrav2-300-da-e20
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-32B
- Adaptador de la primera etapa: https://huggingface.co/SecondLookResearch/Qwen2.5-32B-instruct-mix
- Adaptador de la etapa anterior: https://huggingface.co/SecondLookResearch/Qwen2.5-32B-instruct-mix-difficult-advice-gpt-5.6-terra-285-20ep
- Dataset de entrenamiento: https://huggingface.co/datasets/SecondLookResearch/teaching-qwen-why-data
- Codigo del proyecto: https://github.com/uchicago-xlab/TeachingClaudeWhyReplication
