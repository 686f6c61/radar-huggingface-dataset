# sanggusti/gsm8k-jv-s01c_language_medium-llama32-3b-sft-r3

## Resumen

`sanggusti/gsm8k-jv-s01c_language_medium-llama32-3b-sft-r3` es un ajuste fino supervisado (SFT) del modelo base Llama 3.2 de 3.000 millones de parametros, publicado por el usuario sanggusti en Hugging Face. El identificador sugiere que el entrenamiento se ha realizado sobre el conjunto de datos GSM8K (problemas matematicos de primaria) con una variante linguistica o de idioma etiquetada como "jv" (posiblemente javanes) y un nivel de dificultad "medium", en una tercera ronda de entrenamiento. El modelo tiene 3.212.749.824 parametros reales segun los pesos en safetensors y ocupa 6,5 GB en el repositorio.

La relevancia de esta ficha es limitada: se trata de un experimento de ajuste fino de caracter personal o academico, sin model card sustantiva (la mayoria de campos estan marcados como "More Information Needed"), sin licencia declarada, sin idiomas declarados y sin benchmarks publicados. No obstante, por su base Llama 3.2 3B y su orientacion a razonamiento matematico, puede ser de interes para quienes investigan el ajuste fino de modelos pequenos en tareas de aritmetica y razonamiento de varios pasos.

La ficha se ha redactado a partir exclusivamente de los metadatos de Hugging Face y del contenido de la model card, que es una plantilla autogenerada sin informacion tecnica completada. Cualquier dato no confirmado se indica como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Llama 3.2 3B) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo base Llama 3.2 3B soporta 128.000 tokens, pero el ajuste fino no lo declara) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se han publicado GGUF ni otras variantes) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Llama 3.2 3B, un transformer decoder-only con atencion por grupos (GQA) y tokenizador BPE de Llama 3, disenado originalmente para contextos de hasta 128.000 tokens. Sobre esta base se ha aplicado un ajuste fino supervisado (SFT) mediante la libreria TRL, segun las etiquetas del repositorio (`trl`, `sft`). El nombre del modelo indica que el dataset de entrenamiento esta relacionado con GSM8K, un conjunto de problemas matematicos de nivel escolar que requieren razonamiento aritmetico de varios pasos.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset, hiperparametros, si hubo RLHF/DPO posterior, ni sobre innovaciones tecnicas adicionales. La model card es una plantilla autogenerada con todos los campos tecnicos sin completar. El sufijo "r3" sugiere una tercera iteracion o ronda de entrenamiento, pero no hay documentacion que lo confirme.

## Capacidades

- Generacion de texto conversacional, heredada del modelo base Llama 3.2 3B.
- Razonamiento matematico de varios pasos, presumiblemente reforzado por el ajuste fino sobre GSM8K (no verificado con benchmarks).
- Razonamiento aritmetico basico y resolucion de problemas verbales de nivel escolar.
- Soporte de tool calling y function calling: no disponible (el modelo base Llama 3.2 lo soporta, pero no se confirma que el ajuste fino lo preserve).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (el identificador "jv" podria indicar javanes, pero no se confirma).
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Investigacion sobre ajuste fino de modelos pequenos en matematicas: el modelo sirve como punto de comparacion para estudiar como el SFT sobre GSM8K afecta a un Llama 3.2 3B, midiendo la mejora en razonamiento aritmetico frente al base.
- Generacion de explicaciones paso a paso en problemas de primaria: util para prototipar tutores automaticos que muestren el razonamiento intermedio, aunque requiere validacion previa de calidad.
- Evaluacion de tecnicas de SFT con TRL: al estar entrenado con TRL, es un caso practico para reproducir pipelines de entrenamiento supervisado y comparar hiperparametros.
- Experimentos de destilacion o merging: su tamano de 3B permite fusionarlo con otros adaptadores o destilar su comportamiento en modelos menores.
- Pruebas de robustez y alucinacion en dominios acotados: util para estudiar como un modelo pequeno ajustado en un dataset especifico generaliza (o no) fuera de distribucion.
- Base para ajustes posteriores en un idioma concreto: si el sufijo "jv" corresponde a javanes, podria servir como punto de partida para tareas de matematicas en esa lengua, previa verificacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 6,5 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 8 y 10 GB para contextos cortos.
- VRAM en cuantizacion de 8 bits: alrededor de 3,5-4 GB; en 4 bits, alrededor de 2-2,5 GB (estimaciones teoricas, no publicadas por el autor).
- GPU recomendadas: A100, H100 o L40S para produccion; RTX 4090, RTX 3090 o RTX 4080 para desarrollo.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en fp16, y en tarjetas de 4-6 GB con cuantizacion (si se generan pesos GGUF, que no estan publicados).
- Opciones de despliegue: transformers (nativo), text-generation-inference (etiqueta `text-generation-inference` presente), vLLM, llama.cpp u Ollama solo si se convierten los pesos a GGUF.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| sanggusti/gsm8k-jv-s01c_language_medium-llama32-3b-sft-r3 | 3,21 B | no disponible | no disponible | Hugging Face (0 descargas) |
| meta-llama/Llama-3.2-3B | 3,21 B | 128.000 tokens | Llama 3.2 Community License | Hugging Face, ampliamente usado |
| meta-llama/Llama-3.2-3B-Instruct | 3,21 B | 128.000 tokens | Llama 3.2 Community License | Hugging Face, con benchmarks publicados |
| Qwen2.5-3B-Instruct | 3,09 B | 32.768 tokens | Apache 2.0 | Hugging Face, con benchmarks publicados |

La comparativa se limita a parametros y disponibilidad porque el modelo no publica benchmarks ni licencia. Frente a los modelos oficiales, carece de documentacion de evaluacion y de garantias de licencia.

## Limitaciones y advertencias

- Model card autogenerada y sin completar: no hay informacion sobre sesgos, riesgos ni recomendaciones de uso.
- Licencia no declarada: no se puede asumir uso comercial; el modelo base Llama 3.2 tiene su propia licencia comunitaria que podria aplicar, pero no se confirma.
- Sin benchmarks publicados: no hay evidencia de mejora sobre el modelo base ni de calidad en GSM8K.
- Riesgo de alucinacion: al ser un modelo de 3B ajustado en un dominio estrecho, es probable que generalice mal fuera de distribucion.
- Idiomas no declarados: no se puede confirmar el soporte multilingue ni el significado real del sufijo "jv".
- Sin variantes cuantizadas publicadas: el despliegue eficiente requiere conversion manual a GGUF o AWQ/GPTQ.
- 0 descargas y 0 likes: no hay evidencia de uso ni de validacion por parte de la comunidad.
- Fecha de creacion futura (2026-12-09) en los metadatos: posible error de marcado temporal, lo que anade incertidumbre sobre la trazabilidad.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-jv-s01c_language_medium-llama32-3b-sft-r3
- Modelo base Llama 3.2 3B: https://huggingface.co/meta-llama/Llama-3.2-3B
- Dataset GSM8K (paper original): https://arxiv.org/abs/2110.14168
- Libreria TRL: https://github.com/huggingface/trl
- Calculadora de impacto ambiental citada en la model card: https://mlco2.github.io/impact
- Paper de Lacoste et al. (2019) citado en la model card: https://arxiv.org/abs/1910.09700
