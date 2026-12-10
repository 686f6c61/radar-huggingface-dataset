# sanggusti/gsm8k-min-s01c_language_medium-llama32-3b-sft-r7

## Resumen
`sanggusti/gsm8k-min-s01c_language_medium-llama32-3b-sft-r7` es un ajuste fino supervisado (SFT) del modelo base Llama 3.2 de 3B de parámetros, publicado por el usuario sanggusti en el Hub de Hugging Face. El nombre del repositorio sugiere que el entrenamiento se ha realizado sobre el conjunto de datos GSM8K (problemas matemáticos de primaria con soluciones paso a paso), con una variante de configuración denominada `min-s01c_language_medium` y la revisión `r7`, aunque la model card no documenta ninguno de estos detalles.

El modelo se distribuye en formato safetensors con 3.212.749.824 parámetros totales (aproximadamente 3,2 mil millones) y un tamaño de repositorio de 6,5 GB, lo que es coherente con pesos en precisión de 16 bits. La arquitectura subyacente es la de Llama 3.2, un transformer decoder-only con atención por grupos (GQA) y RoPE, si bien la model card no aporta confirmación explícita de estos detalles ni de la longitud de contexto efectiva tras el ajuste.

La relevancia de esta ficha es limitada pero informativa: se trata de un modelo de investigación de autor individual, sin métricas publicadas, sin licencia declarada y sin documentación de entrenamiento. Resulta útil como ejemplo de ajuste fino ligero sobre Llama 3.2 3B orientado a razonamiento matemático, pero no es apto para producción sin una evaluación independiente y sin aclaración de la licencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Llama 3.2 3B, según el nombre del repositorio; no confirmado en la model card) |
| Parámetros totales | 3.212.749.824 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo base Llama 3.2 3B soporta 128k tokens; no se confirma tras el SFT) |
| Tipos de cuantización | no disponible en el repositorio (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamaño del repositorio | 6,5 GB |
| Librería | transformers (compatible con text-generation-inference y endpoints) |
| Técnica de entrenamiento | SFT (supervised fine-tuning) con TRL |

## Arquitectura y entrenamiento
El modelo parte de Llama 3.2 3B, un transformer decoder-only con normalización RMSNorm, activación SwiGLU, atención por grupos (GQA) y codificación posicional rotatoria (RoPE). El nombre del repositorio indica que se ha aplicado un ajuste fino supervisado (SFT) mediante la librería TRL sobre el dataset GSM8K, orientado a mejorar el razonamiento matemático de varios pasos. La etiqueta `language_medium` sugiere una configuración de entrenamiento con un nivel medio de datos lingüísticos, pero no hay documentación que lo confirme.

No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset, hiperparámetros (tasa de aprendizaje, épocas, precisión mixta), ni sobre si se aplicaron técnicas de alineación adicionales como RLHF o DPO. La model card es la plantilla automática de Hugging Face y no contiene ningún detalle técnico cumplimentado. Tampoco se documentan innovaciones como decodificación especulativa o atención lineal.

## Capacidades
- Generación de texto conversacional en formato chat (etiqueta `conversational`), presumiblemente con la plantilla de Llama 3.2.
- Razonamiento matemático de varios pasos, presumiblemente reforzado por el ajuste sobre GSM8K, aunque no hay evaluación publicada que lo confirme.
- Soporte de tool calling / function calling: no disponible de forma explícita; el modelo base Llama 3.2 3B lo soporta, pero no se confirma tras el SFT.
- Razonamiento agéntico multi-paso: no disponible de forma explícita.
- Capacidades multilingües: no disponibles (no se declaran idiomas).
- Modo thinking, visión o audio: no disponible (el modelo base 3B es solo texto).

## Casos de uso
- Experimentación académica con ajuste fino sobre GSM8K: el modelo sirve como referencia para comparar estrategias de SFT en modelos pequeños de razonamiento matemático, siempre que se valide su rendimiento con un conjunto de evaluación propio.
- Prototipado de tutores de matemáticas de primaria: podría emplearse en demos internas que resuelvan problemas aritméticos paso a paso, aunque requiere validación previa de la calidad de las soluciones generadas.
- Investigación sobre sobreajuste en SFT: al estar entrenado sobre un único dataset (GSM8K), es útil para estudiar la degradación de capacidades generales tras un ajuste fino estrecho.
- Generación de cadenas de razonamiento para destilación: las salidas del modelo podrían usarse como datos sintéticos para entrenar modelos menores, tras filtrar por corrección.
- Evaluación comparativa de modelos de 3B en tareas aritméticas: útil como línea base en un banco de pruebas interno frente a Llama 3.2 3B original y otros ajustes similares.
- Docencia y formación en ajuste fino con TRL: el repositorio ejemplifica un pipeline SFT mínimo sobre un modelo pequeño, útil para talleres prácticos.
- No se recomienda su uso en atención al cliente, producción empresarial ni aplicaciones críticas sin una evaluación independiente y sin aclaración de licencia.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de GSM8K, MMLU, HumanEval ni ninguna otra evaluación, y no hay informes externos asociados al repositorio.

## Requisitos de hardware

| Escenario | VRAM estimada | GPU recomendada |
|---|---|---|
| Inferencia en fp16/bf16 | ~6,5 GB de pesos + KV cache | RTX 3090, RTX 4090, A10, L4 |
| Inferencia en 8 bits (si se cuantiza) | ~3,5 GB | RTX 3060 12 GB, RTX 4060 Ti 16 GB |
| Inferencia en 4 bits (si se cuantiza) | ~2 GB | GTX 1660 6 GB, RTX 3050, portátiles con 8 GB |
| Ajuste fino completo | >24 GB | A100 40 GB, H100 |
| Ajuste fino con LoRA/QLoRA | 8-16 GB | RTX 3090, RTX 4090 |

- Cabe en GPU de consumo: sí, en cualquier GPU con 8 GB o más en fp16, y en 6 GB si se cuantiza a 4 bits (previa conversión a GGUF, no publicada).
- Opciones de despliegue: transformers, text-generation-inference (TGI), vLLM (compatible con arquitectura Llama), llama.cpp/Ollama tras conversión manual a GGUF.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| sanggusti/gsm8k-min-s01c_language_medium-llama32-3b-sft-r7 | 3,2B | no disponible | no disponible | Hugging Face | SFT sobre GSM8K, sin benchmarks |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128k | Llama 3.2 Community License | Hugging Face | Modelo base oficial, con benchmarks publicados |
| Qwen2.5-3B-Instruct | 3,1B | 32k | Apache 2.0 | Hugging Face | Alternativa abierta con licencia permisiva |
| Phi-3.5-mini-instruct | 3,8B | 128k | MIT | Hugging Face | Enfoque en razonamiento y matemáticas |

La comparación cuantitativa de rendimiento no es posible porque el modelo evaluado carece de métricas publicadas; los tres alternativos sí disponen de resultados oficiales en MMLU, GSM8K y HumanEval.

## Limitaciones y advertencias
- Licencia no declarada: no se puede asumir uso comercial permitido; hay que contactar con el autor o tratar el modelo como no licenciado para producción.
- Sin documentación de entrenamiento: se desconoce el dataset exacto, los hiperparámetros y si se aplicaron filtros de calidad, lo que impide reproducir el ajuste.
- Riesgo elevado de sobreajuste a GSM8K: al entrenarse sobre un único dataset matemático, es probable la degradación de capacidades generales y del multilingüismo, aunque no está cuantificado.
- Riesgo de alucinación en matemáticas: sin benchmarks, no se puede garantizar la corrección de las soluciones paso a paso; se recomienda verificación automática de resultados.
- Idiomas no declarados: no hay garantía de comportamiento correcto en castellano ni en otros idiomas distintos del inglés.
- Longitud de contexto no confirmada tras el SFT: aunque el modelo base soporta 128k, el ajuste podría haber reducido la ventana efectiva.
- Sesgos: heredados del corpus de preentrenamiento de Llama 3.2, no evaluados ni mitigados en este ajuste.
- Modelo de investigación con 0 descargas y 0 likes en el momento de la ficha: sin validación comunitaria.
- No apto para producción sin evaluación independiente, revisión de licencia y pruebas de robustez.

## Enlaces
- Hugging Face: https://huggingface.co/sanggusti/gsm8k-min-s01c_language_medium-llama32-3b-sft-r7
- Modelo base (referencia): https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset GSM8K (referencia): https://huggingface.co/datasets/openai/gsm8k
- Librería TRL: https://github.com/huggingface/trl
- Calculadora de impacto ambiental citada en la model card: https://mlco2.github.io/impact
- Paper de Lacoste et al. (2019) citado en la model card: https://arxiv.org/abs/1910.09700
